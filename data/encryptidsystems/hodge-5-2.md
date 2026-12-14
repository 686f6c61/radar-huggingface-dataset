# EncryptidSystems/hodge-5.2

## Resumen

Hodge-5.2 es un modelo de lenguaje causal publicado por EncryptidSystems bajo el identificador `EncryptidSystems/hodge-5.2`. Se distribuye como un transformer denso con mezcla de expertos (MoE) de 42 capas, tamano oculto 2560, tamano intermedio 6912, 20 cabezas de atencion y 5 cabezas key-value (atencion con consultas agrupadas, GQA). Incorpora 128 expertos locales con 4 expertos activos por token, vocabulario de 563206 entradas y una ventana de contexto de 4096 tokens. La activacion declarada es relu2.

El modelo se publica con pesos en formato `hodge-5.2.bnz.ternary.safetensors`, es decir, pesos ternarios empaquetados, junto con un fichero de configuracion `hodge-5.2.bnz.yaml` y cuatro cabezas de capacidad lineales (`cap.gob`, `reasoning.gob`, `math.gob`, `code.gob`) que clasifican entre etiquetas como fact, command, talk, cyber, causal, reasoning, math o code. La model card advierte de que el paquete completo (`hodge-5.2.bnz`), los directorios de shards de expertos, la mezcla `e4b` y la copia `.before-tail` no estan incluidos en el repositorio.

La relevancia de este lanzamiento es limitada y debe interpretarse con cautela: el repositorio tiene 0 descargas y 0 likes, no declara licencia ni idiomas, y la propia model card indica que faltan artefactos necesarios para la inferencia completa. Ademas, las cabezas `math.gob` y `code.gob` se ajustaron sobre una muestra corta de preguntas y registran rutas absolutas de embeddings de la maquina de entrenamiento que no se distribuyen. Todo ello sugiere un artefacto de investigacion incompleto mas que un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con mezcla de expertos (MoE), atencion con consultas agrupadas (GQA), embeddings atados (tied embeddings), activacion relu2 |
| Parametros totales | no disponible (no se declara el recuento; 42 capas, hidden 2560, 128 expertos) |
| Parametros activos | 4 expertos por token de 128 totales (no se declara el recuento de parametros activos) |
| Longitud de contexto | 4096 tokens |
| Tipos de cuantizacion | pesos ternarios empaquetados (`.bnz.ternary.safetensors`); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors ternario empaquetado (`hodge-5.2.bnz.ternary.safetensors`); cabezas en formato `.gob`; configuracion en YAML |

## Arquitectura y entrenamiento

La arquitectura es un `HodgeForCausalLM` con embeddings atados, 42 capas, dimension oculta 2560, dimension intermedia 6912, 20 cabezas de atencion y 5 cabezas key-value, lo que implica una relacion de 4:1 en GQA. La capa MoE contiene 128 expertos locales de los que se activan 4 por token. La funcion de activacion es relu2 (ReLU al cuadrado), una variante que incrementa la no linealidad y suele emplearse en modelos recientes de tipo MoE. El vocabulario es de 563206 entradas y el contexto maximo de 4096 tokens.

No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones de decodificacion. La model card unicamente describe la estructura de pesos y las cabezas de capacidad. Los pesos se almacenan en formato ternario empaquetado, lo que reduce el tamano del repositorio a 6,7 GB, pero no se documenta el proceso de cuantizacion ni la receta de entrenamiento. Las cabezas de capacidad son clasificadores lineales (`ocs-cap/1`) entrenados para etiquetar la intencion o dominio de una consulta; `math.gob` y `code.gob` se ajustaron sobre una muestra corta de preguntas, lo que limita su fiabilidad.

## Capacidades

- Generacion de texto causal y conversacional, segun las etiquetas del repositorio (`text-generation`, `conversational`).
- Clasificacion de intencion o dominio mediante cuatro cabezas lineales: `cap.gob` (fact, command, talk, cyber, causal), `reasoning.gob` (fact, command, talk, reasoning), `math.gob` (fact, command, talk, math) y `code.gob` (fact, command, talk, code).
- Razonamiento multi-paso y matematicas: no confirmado; las cabezas existen pero no se documenta el rendimiento del modelo base en estas tareas.
- Generacion de codigo: no confirmado; la cabeza `code.gob` sugiere soporte, pero no hay evidencia de calidad.
- Tool calling / function calling: no disponible.
- Soporte de agentes: no disponible.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Capacidades especiales (vision, audio, modo thinking): no disponible.

## Casos de uso

- Clasificacion de intencion en asistentes conversacionales: las cabezas `cap.gob` y `reasoning.gob` permiten etiquetar una consulta entrante como hecho, comando, conversacion, ciberseguridad, causal o razonamiento, lo que facilita el enrutado hacia distintos flujos de un chatbot.
- Filtrado de consultas de dominio tecnico: la etiqueta `cyber` de `cap.gob` puede usarse para derivar consultas de seguridad a un modulo especializado o a un revisor humano.
- Enrutado de peticiones de matematicas y codigo: `math.gob` y `code.gob` permiten separar consultas que requieren un solucionador simbolico o un modelo de codigo dedicado, aunque su ajuste sobre una muestra corta exige validacion previa.
- Generacion de texto conversacional de contexto corto: con 4096 tokens de ventana, el modelo base puede emplearse en respuestas de chat de una sola sesion sin necesidad de memoria larga.
- Prototipado e investigacion sobre MoE ternario: el formato de pesos ternarios empaquetados y la estructura de 128 expertos lo hacen util para estudiar tecnicas de cuantizacion extrema y enrutado de expertos en entornos academicos.
- Experimentacion con embeddings atados: al compartir matriz de entrada y salida, sirve para analizar el efecto del atado en modelos con vocabulario grande (563206 entradas) en tareas de generacion y clasificacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision. El repositorio ocupa 6,7 GB en pesos ternarios empaquetados, pero la model card indica que el paquete `hodge-5.2.bnz`, los shards de expertos y la mezcla `e4b` no estan incluidos, por lo que no puede estimarse la VRAM real de un despliegue completo.
- GPU recomendadas: no disponible. Con 128 expertos y 4 activos por token, un despliegue completo previsiblemente requeriria GPU de centro de datos (A100, H100) para alojar todos los expertos, pero no hay datos que lo confirmen.
- Cabe en GPU consumer: no confirmado. El tamano del repositorio (6,7 GB) es compatible con GPUs de 8-12 GB si los pesos fueran completos, pero la ausencia de artefactos impide verificarlo.
- Opciones de despliegue: la libreria declarada es `hodge`, no estandar. No se documenta soporte para vLLM, llama.cpp, Ollama, TGI ni transformers.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables con arquitectura `HodgeForCausalLM`, pesos ternarios empaquetados y cabezas de capacidad en formato `.gob`. Los MoE abiertos habituales (Mixtral, Qwen MoE, DeepSeek MoE) difieren en tamano, licencia y ecosistema de despliegue, y no se dispone de datos de rendimiento de Hodge-5.2 para establecer una comparacion rigurosa.

## Limitaciones y advertencias

- Repositorio incompleto: la model card confirma que el paquete `hodge-5.2.bnz`, los directorios de shards de expertos, la mezcla `e4b` y la copia `.before-tail` no estan en el repositorio, por lo que no puede ejecutarse la inferencia completa solo con lo publicado.
- Cabezas de capacidad poco fiables: `math.gob` y `code.gob` se ajustaron sobre una muestra corta de preguntas y registran rutas absolutas de embeddings de la maquina de entrenamiento (`runs/full/embed/*.safetensors`) que no se distribuyen; el fichero de speaker no es ese embedding.
- Licencia no declarada: no se especifica licencia, lo que impide determinar si el uso comercial esta permitido.
- Idiomas no declarados: se desconoce la cobertura linguistica y el rendimiento fuera del ingles.
- Riesgo de alucinacion: sin datos de evaluacion ni de alineacion (RLHF/DPO no documentados), el riesgo es desconocido y potencialmente alto.
- Sesgos: no documentados.
- Contexto limitado a 4096 tokens, insuficiente para tareas de contexto largo o agentes con memoria extensa.
- Sin adopcion verificable: 0 descargas y 0 likes, sin comunidad ni issues que permitan validar el comportamiento.
- Formato no estandar: la libreria `hodge` y los ficheros `.gob` no forman parte del ecosistema habitual (transformers, GGUF), lo que complica la integracion en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EncryptidSystems/hodge-5.2
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
