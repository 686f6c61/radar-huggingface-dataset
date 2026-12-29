# emirhanakcay/Qwen3-0.6B-Base-nester-es-gender

## Resumen

Qwen3-0.6B-Base-nester-es-gender es un modelo de lenguaje de 0,6 mil millones de parámetros derivado de Qwen/Qwen3-0.6B-Base mediante una edición quirúrgica de pesos. Lo publica el desarrollador emirhanakcay como ejemplo práctico de NEŞTER, una herramienta de "model editing" que predice los efectos secundarios de una modificación antes de aplicarla. El objetivo concreto es corregir un fallo gramatical en español: el modelo original elige mal la forma *bajo / baja* en casi la mitad de los sustantivos inventados que no ha visto nunca.

La edición se realizó con un adaptador LoRA de rango 4 aplicado a las salidas de los bloques MLP, entrenado sobre frases cortas con sustantivos generados sintéticamente y frases de Wikipedia para preservar el resto del comportamiento. Tras la reparación, los errores en la forma enseñada bajan de 49 a 1 por cada 100 frases y las demás formas de la misma regla (*nuevo / nueva*, *alto / alta*) mejoran sin haber sido mostradas explícitamente.

Es relevante ahora porque demuestra un flujo de edición de modelos pequeño, medible y de bajo coste energético (3,4 kJ para la edición completa) sobre un modelo base abierto con licencia Apache 2.0. No es un modelo mejor en general: es una reparación puntual y verificada de una regla gramatical concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3-0.6B-Base, decoder-only) |
| Parametros totales | 0,6 mil millones (según el nombre del modelo base; el recuento de parámetros del repo no está verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | no disponible (pesos publicados en 32 bits; el adaptador LoRA se distribuye por separado en `adapter/`, 1,8 MB) |
| Idiomas soportados | es, en (según tags; se midieron además reglas de turco y húngaro como control) |
| Licencia | Apache 2.0 (heredada de Qwen/Qwen3-0.6B-Base; edición © 2026 Emirhan Akçay) |
| Formato de pesos | safetensors (transformers); incluye subcarpeta `adapter/` con el LoRA en formato PEFT |
| Base | Qwen/Qwen3-0.6B-Base, revisión `da87bfb608c14b7cf20ba1ce41287e8de496c0cd` |
| Pipeline | text-generation |
| Tamaño del repo | 2,4 GB |

## Arquitectura y entrenamiento

Se parte del transformer decoder-only Qwen3-0.6B-Base sin cambios estructurales. La edición se limita a las matrices de salida de los bloques MLP: un adaptador LoRA de rango 4, learning rate 0,001, batches de 16 frases, detenido automáticamente tras 140 pasos de un máximo de 160. El adaptador se fusiona en los pesos del modelo, que se almacenan en precisión de 32 bits tal como se midió. No se usa texto generado por modelos de lenguaje en el entrenamiento.

Los datos de entrenamiento combinan frases cortas con sustantivos inventados por un generador (para enseñar la regla *bajo / baja* en contexto) con frases ordinarias de Wikipedia (para anclar el resto del modelo). La predicción previa de NEŞTER no detectó otras reglas en riesgo, por lo que no hubo que proteger ninguna. El coste energético medido fue de 64 julios para el pronóstico sin entrenamiento y 3,4 kilojulios para la edición.

## Capacidades

- Generación de texto en español e inglés sobre una base de 0,6B parámetros, con las capacidades limitadas del modelo original.
- Aplicación correcta de la concordancia de género en el par *bajo / baja* en frases con sustantivos no vistos (49 → 1 errores por 100 frases).
- Generalización parcial a otras formas de la misma regla (*nuevo / nueva*, *alto / alta*): 9,4 → 1,1 errores por 100 frases.
- Mejora en la concordancia en palabras reales: 15,0 → 1,7 errores por 100 frases.
- Comportamiento preservado en reglas no objetivo: concordancia de número en español (9,9 → 6,8), en inglés (3,4 → 3,0) y armonía vocálica en turco (9,0 → 7,6) y húngaro (0,8 → 0,6).
- Compatible con el pipeline estándar de transformers, text-generation-inference y endpoints compatibles.
- Sin soporte declarado de tool calling, agentes, visión ni audio en la información proporcionada.

## Casos de uso

- Evaluación de técnicas de model editing: sirve como caso reproducible y medido para comparar NEŞTER con métodos de edición adversarial o prompt-based, gracias a los números por regla y por conjunto público (`nerster-results`).
- Generación de texto en español con control de concordancia de género: adecuado para prototipos donde se emiten adjetivos como *bajo / baja* en contextos controlados.
- Docencia e ingeniería de modelos: permite mostrar en un TFG o asignatura cómo cuantificar efectos colaterales de un LoRA sobre reglas no entrenadas.
- Inferencia en hardware de gama baja: al ser un modelo de 0,6B parámetros, se puede desplegar en CPU o GPU consumer para pruebas y demostraciones, no para producción seria.
- Investigación sobre degradación selectiva de conocimiento: los conjuntos de control (turco, húngaro, inglés) permiten medir olvido catastrófico en ediciones de una sola regla.
- Empaquetado y reproducibilidad de ediciones: la estructura repo + LoRA (`adapter/`) sirve de plantilla para distribuir reparaciones sobre modelos base Qwen3 sin publicar pesos completos.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre frases con palabras inventadas no vistas durante la edición (Tesla T4, media precisión; errores por cada 100 frases):

| Regla / conjunto | Original | Reparado | Pronóstico del cambio |
|---|---|---|---|
| *bajo / baja* (forma enseñada) | 49 | 1 | — |
| Otras formas de la misma regla (*nuevo / nueva*, *alto / alta*) | 9,4 | 1,1 | −7,8 |
| Misma regla sobre palabras reales | 15,0 | 1,7 | −6,7 |
| Excepciones (*el problema*, etc.) | 12,7 | 10,9 | 0,0 |
| Concordancia de número en español | 9,9 | 6,8 | −0,1 |
| Concordancia de número en inglés | 3,4 | 3,0 | +0,3 |
| Armonía vocálica en turco | 9,0 | 7,6 | +0,4 |
| Armonía vocálica en húngaro | 0,8 | 0,6 | 0,0 |

Nota del autor: un segundo conjunto de 96 frases mostró que el par inglés *do / does* empeoró de 6,2 a 12,5 errores por 100, aunque la media de la regla apenas se movió.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; se indica que la medición se hizo en una Tesla T4 a media precisión y que los pesos se almacenan en 32 bits. El tamaño del repo es de 2,4 GB.
- GPU recomendadas: no disponible; la única GPU citada en las pruebas es NVIDIA Tesla T4.
- Cabe en GPU consumer: probablemente sí por el orden de magnitud (0,6B parámetros), pero no hay cifras oficiales publicadas.
- Opciones de despliegue: transformers (`AutoModelForCausalLM`), PEFT para cargar solo el adaptador LoRA sobre el modelo base, y compatibilidad con text-generation-inference y endpoints compatibles.
- Latencia y throughput: no disponibles. Sí se reporta consumo energético del proceso de edición: 64 J para el pronóstico y 3,4 kJ para el entrenamiento/edición.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia |
|---|---|---|---|---|
| Qwen3-0.6B-Base-nester-es-gender (este) | 0,6B | no disponible | 1 error / 100 frases en *bajo / baja* inventados | Apache 2.0 |
| Qwen/Qwen3-0.6B-Base (original) | 0,6B | no disponible | 49 errores / 100 frases en la misma tarea | Apache 2.0 |
| Alternativas de 0,5–1B con edición de género en español | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la información proporcionada otros modelos comparables de la misma categoría (edición quirúrgica sobre modelos pequeños para concordancia de género en español).

## Limitaciones y advertencias

- Es un modelo base de 0,6B parámetros: hereda las limitaciones del Qwen3-0.6B-Base original en conocimiento, razonamiento, textos largos y seguridad.
- Solo se han medido las seis reglas del informe; el resto del comportamiento no se ha evaluado y no debe asumirse mejorado.
- La mejora en la regla objetivo tiene efectos secundarios medibles en reglas no objetivo: el par inglés *do / does* empeoró en un segundo conjunto de 96 frases.
- En las excepciones de género (*el problema*, etc.) la tasa de error sigue siendo alta tras la edición (10,9 / 100).
- El autor advierte explícitamente que es "un ejemplo trabajado de una reparación pequeña y comprobada, no un modelo general mejor".
- Riesgo de alucinación no medido; no hay análisis de sesgos publicado.
- Licencia Apache 2.0 heredada del modelo base (© Alibaba Cloud); la edición es © 2026 Emirhan Akçay. Se debe conservar el texto de la licencia al redistribuir.
- El repo mezcla pesos completos (32 bits) y adaptador LoRA; hay que verificar cuál se carga en producción y bajo qué precisión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/emirhanakcay/Qwen3-0.6B-Base-nester-es-gender
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- Herramienta NEŞTER: https://huggingface.co/emirhanakcay/nester
- Dataset de resultados: https://huggingface.co/datasets/emirhanakcay/nester-results
- Repositorio NEŞTER: https://github.com/emirhanakcay001-ai/nester
- Informe completo de la edición (turco): https://github.com/emirhanakcay001-ai/nester/blob/main/results/arac/Qwen3-0.6B-Base_es_gender_low_onar.md
- Licencia original: https://huggingface.co/Qwen/Qwen3-0.6B-Base/blob/main/LICENSE
