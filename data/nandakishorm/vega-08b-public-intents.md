# nandakishorm/vega-08b-public-intents

## Resumen

Vega 0.8B (public intents) es un modelo de decisión de tipo "system-one" desarrollado por Embedding Space (Nandakishorm M.), construido sobre el backbone congelado Qwen/Qwen3.5-0.8B. A diferencia de un LLM generativo convencional, Vega no produce texto libre: recibe un estado (texto, y opcionalmente una imagen) y devuelve decisiones tipadas con probabilidades calibradas, en tres formatos posibles: `choice` (elegir entre opciones), `boolean` (probabilidad de que una afirmación sea cierta) y `score` (puntuación numérica). El backbone lingüístico nunca se entrena; todo el aprendizaje reside en un pequeño "motor" de unos 14,3 millones de parámetros (57 MB) más un adaptador de tarea de 835.937 parámetros.

La propuesta es relevante por tres razones concretas: ventana de contexto de 73.728 tokens con prefix caching de lectura única, soporte de imágenes mediante el codificador visual congelado del backbone, y latencia de 22 ms por decisión en el modelo de 0,8B (28 ms en la variante de 4B). Todo ello cabe en una sola GPU T4 en fp16 y en Apple Silicon en fp32, lo que permite desplegar el modelo dentro del propio proceso de la aplicación sin depender de un servicio alojado.

El mismo repositorio incluye una variante de 4B bajo el subdirectorio `4b/`, con mejor exactitud (0,803 frente a 0,763 con adaptador en el split de test de `LocalLLaMA/typed-decisions`) a costa de algo más de latencia y tamaño. La licencia es Apache 2.0 y el paquete de inferencia (`vegaml`) también lo es; el aprendizaje continuo no forma parte del paquete.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de decisión no autorregresivo sobre backbone transformer congelado (Qwen3.5), con motor de decisión propio y adaptadores condicionados por compuerta |
| Parametros totales | 0,8B de backbone congelado + 14.342.512 parámetros del motor (57 MB) + 835.937 del adaptador de tarea |
| Parametros activos | No aplica (no es MoE); el backbone está congelado y solo se entrenan motor y adaptadores |
| Longitud de contexto | 73.728 tokens (el backbone soporta 262.144 posiciones rotatorias) |
| Tipos de cuantizacion | No disponible (la model card solo documenta ejecución en fp16 y fp32) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (repositorio de 0,2 GB; se carga mediante la librería `vegaml`) |

## Arquitectura y entrenamiento

Vega no es un transformer generativo al uso. El backbone Qwen3.5-0.8B (24 capas, dimensión 1024) permanece congelado y fijado por SHA-256; sobre él se monta un motor de decisión entrenado de 14,3 millones de parámetros que produce distribuciones calibradas sobre respuestas tipadas. La variante 4B usa Qwen3.5-4B (32 capas, dimensión 2560) con un motor de 30,9 millones de parámetros. La arquitectura está diseñada explícitamente para contexto largo: el estado de entrada se procesa una sola vez con caché KV y las sucesivas preguntas parten de una copia de ese estado, de modo que doce preguntas sobre un contrato de 73k tokens cuestan aproximadamente una lectura. Además, un "lector de memoria" divide los estados largos en 16 fragmentos, aplica mean-pooling en la capa de características más profunda y los introduce en el motor junto con los spans agrupados, de forma que la evidencia situada al final del documento sigue influyendo en la decisión. Los inputs que no caben se rechazan en lugar de truncarse silenciosamente.

El entrenamiento se centra en calibración de probabilidades: la model card reporta un error de calibración de 0,026 (0,8B) y 0,019 (4B), y un Brier score de 0,314 y 0,270 respectivamente. El trabajo se describe en el preprint "From Laya to Vega: Open Non-Autoregressive Decision Models with Calibrated Probabilities" (DOI 10.20944/preprints202611.0781.v1). No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO.

## Capacidades

- Clasificación y decisión tipada: respuestas `choice`, `boolean` (probabilidad de veracidad de una afirmación) y `score`.
- Probabilidades calibradas, aptas para umbrales operativos y para conformal prediction.
- Procesamiento de contexto largo de hasta 73.728 tokens con prefix caching de lectura única.
- Entrada multimodal de imágenes mediante el codificador visual congelado del backbone (requiere el extra `vision` con Pillow y torchvision).
- Inferencia local en hardware propio, incluida una T4 y Apple Silicon.
- Rechazo explícito de entradas que exceden el contexto, sin truncamiento silencioso.
- No disponible: soporte de tool calling, razonamiento multi-paso o modo thinking; el modelo no genera texto libre.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Clasificación de intenciones en asistentes conversacionales: el modelo recibe el turno del usuario y devuelve una distribución calibrada sobre un conjunto cerrado de intenciones (por ejemplo, las 77 clases de banking77), con 0,714 de exactitud con adaptador en el modelo de 0,8B.
- Enrutamiento de llamadas a herramientas: el workflow when2call alcanza 0,904 (0,8B) y 0,946 (4B), lo que permite decidir si una consulta requiere invocar una API antes de lanzar el pipeline.
- Revisión de contratos y documentos largos: con 73.728 tokens de contexto y lectura única, se pueden formular varias preguntas booleanas sobre un mismo contrato sin reprocesarlo.
- Clasificación documental con imagen: `decide_image` permite distinguir facturas, recibos y contratos a partir de la imagen, útil en pipelines de digitalización.
- Moderación y verificación de afirmaciones: la salida `boolean` con calibración de 0,026 de error permite fijar umbrales de aceptación con garantías estadísticas.
- Clasificación de productos en catálogos de comercio electrónico: el workflow esci obtiene 0,564 (0,8B) y 0,644 (4B), adecuado para taxonomías amplias cuando se combina con revisión humana.
- Despliegue embebido en aplicaciones de escritorio o móviles: 57 MB de motor y 22 ms por decisión en T4 permiten ejecutar el modelo dentro del propio proceso.

## Benchmarks y rendimiento

Resultados sobre el split de test de `LocalLLaMA/typed-decisions` (2.050 decisiones), con adaptador de tarea:

| Metrica | Vega 0.8B | Vega 4B |
|---|---|---|
| Exactitud con adaptador | 0,763 | 0,803 |
| Exactitud suave | 0,680 | 0,725 |
| Brier score | 0,314 | 0,270 |
| Error de calibración | 0,026 | 0,019 |
| Latencia por decisión | 22 ms | 28 ms |

Por workflow (con adaptador):

| Workflow | Vega 0.8B | Vega 4B |
|---|---|---|
| apibank | 0,895 | 0,965 |
| when2call | 0,904 | 0,946 |
| appliances | 0,851 | 0,891 |
| banking77 | 0,714 | 0,749 |
| esci | 0,564 | 0,644 |
| clinc150 | 0,880 | 0,867 |

La model card menciona una comparación contra una referencia alojada (3.841 decisiones por sistema, dos Tesla T4, 11 de octubre de 2026) sin desglosar aquí los resultados completos. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio completo ocupa 0,2 GB y la inferencia se ha validado en T4 en fp16.
- GPU recomendadas: Tesla T4 (validada, 0,267 s por decisión en fp16); Apple Silicon en fp32 (0,28 s por decisión).
- Cabe en GPU de consumo: sí, por el tamaño del repositorio (0,2 GB) y la latencia reportada en T4; no se especifican modelos concretos de consumo.
- Opciones de despliegue: librería `vegaml` (carga con `vegaml.load()` o `vegaml.load("4b")`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia: 22 ms por decisión (0,8B) y 28 ms (4B) según la tabla de la model card; 0,267 s/decisión en T4 fp16 en la medición global.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vega 0.8B (public intents) | 0,8B congelado + 14,3M entrenados | 73.728 | Decisión tipada calibrada, multimodal | Apache 2.0 | Hugging Face, paquete `vegaml` |
| Vega 4B | 4B congelado + 30,9M entrenados | 73.728 | Decisión tipada calibrada, multimodal | Apache 2.0 | Hugging Face (subdirectorio `4b/`) |
| Qwen3.5-0.8B (backbone base) | 0,8B | No disponible en esta ficha | LLM generativo | No disponible en esta ficha | Hugging Face |

No se dispone de datos de benchmarks de modelos de decisión comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre, solo respuestas tipadas (`choice`, `boolean`, `score`); no sirve para tareas de generación.
- El backbone está congelado y no se entrena; la calidad está acotada por Qwen3.5-0.8B y por el motor de decisión superpuesto.
- El aprendizaje continuo no forma parte del paquete `vegaml`; no se puede adaptar en producción con ese paquete.
- El soporte de imágenes requiere el extra `vision` (Pillow y torchvision); sin él, el procesador del backbone se niega a ejecutarse.
- Los inputs que exceden 73.728 tokens se rechazan; hay que gestionar ese error en la aplicación.
- No hay información publicada sobre sesgos, idiomas soportados ni riesgo de alucinación específico de este modelo.
- La exactitud en workflows de taxonomías amplias es moderada (esci: 0,564 en 0,8B); conviene validar por workflow antes de desplegar.
- El preprint y las comparaciones proceden del propio autor; no se han localizado evaluaciones independientes en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nandakishorm/vega-08b-public-intents
- Preprint: https://doi.org/10.20944/preprints202611.0781.v1
- Notebook de Colab: https://colab.research.google.com/drive/1ZxS_Ee4-oyfo8ePKiAgbehv5I1Rh3F7O?usp=sharing
- Embedding Space: https://embedding.in
- Backbone base: https://huggingface.co/Qwen/Qwen3.5-0.8B
