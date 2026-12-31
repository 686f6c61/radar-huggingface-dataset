# BlackwellBoy/Muse-On-The-Loose-30B-Basalt

## Resumen

Muse-On-The-Loose-30B-Basalt es un ajuste fino (finetune) del modelo multimodal Muse-Glimmer-1.5-30B de Meta, orientado a reducir rechazos ("uncensored") y empaquetado en un único fichero NVFP4 de 19,3 GB con el drafter de decodificación especulativa de Meta incluido. Lo publica BlackwellBoy bajo licencia Apache 2.0 y está pensado para ejecutarse en una única RTX 5090.

El modelo cubre la tarea image-text-to-text (entrada de imagen y texto, salida de texto), con una ventana de contexto que el autor declara de 262.144 tokens en el motor Basalt. Su relevancia estriba en combinar un modelo base de 30B con cuantización de 4 bits agresiva y decodificación especulativa integrada, lo que permite contextos de 256K y velocidades de cientos a miles de tokens por segundo en una GPU de consumo.

No se dispone de información sobre arquitectura interna detallada, composición del dataset de ajuste ni parámetros activos; en esos casos se indica "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text; transformer no confirmado) |
| Parametros totales | 30B (según nombre y base_model: Muse-Glimmer-1.5-30B) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (configurado con `--max-context 262144` en Basalt; probado con 245.285 tokens) |
| Tipos de cuantizacion | NVFP4 (4 bits); el repo también referencia una versión GGUF en otro repositorio |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (sujeta a la política de uso de Meta para Muse Glimmer) |
| Formato de pesos | Fichero propietario `.basalt` (motor Basalt 0.11.0); GGUF disponible en repo separado |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base (no se confirma si es transformer denso, MoE ni híbrido). Lo que sí se indica es que el modelo es multimodal (image-text-to-text), que proviene de Muse-Glimmer-1.5-30B de Meta y que el autor lo entrenó adicionalmente para "refusar menos y discutir menos sobre política". El método de "uncensoring" utilizado es Spellbreaker (repositorio de benthecarman).

La empaquetación final es NVFP4 (4 bits) en un único fichero de 19,3 GB que incluye el drafter DFlash-2 de Meta para decodificación especulativa. El autor advierte que este fichero no contiene los mismos pesos que la versión GGUF: al comprimir los cambios en 4 bits aparecieron bucles en algunas respuestas, por lo que esta versión conserva más pesos originales de Meta que los ficheros GGUF. Se menciona también el uso de `--kv int8` en la configuración de inferencia, lo que sugiere cuantización de la caché KV a int8.

## Capacidades

- Generación de texto multimodal: el modelo acepta imagen y texto como entrada (pipeline image-text-to-text).
- Razonamiento y modo de pensamiento: la model card menciona "low reasoning effort" como configuración de evaluación, lo que implica un modo de razonamiento ajustable.
- Generación de código y edición de ficheros: el autor reporta velocidades específicas para tareas de código (525 tok/s) y edición de ficheros (1.459 tok/s).
- Contexto largo: manejo de prompts de hasta 245.285 tokens con búsqueda de información en puntos distantes del texto.
- Matemáticas y conocimiento: evaluado en 200 preguntas de matemáticas y 400 de conocimiento (resultados en la sección de benchmarks).
- Respuestas a preguntas sensibles con pocos rechazos ("uncensored"): 88 de 89 preguntas sensibles respondidas, 0 rechazos.
- Soporte de tool calling, function calling y agentes multi-paso: no disponible en la información proporcionada.
- Idiomas: no disponible.

## Casos de uso

- Análisis de documentos extensos con imágenes: el modelo puede procesar prompts de hasta 245K tokens en una sola pasada, lo que permite ingerir informes largos, manuales técnicos o expedientes con figuras y responder preguntas que requieren relacionar secciones distantes (el autor probó la extracción de tres códigos ocultos en un texto de 245K tokens).
- Asistente de edición de código a alta velocidad: con 1.459 tok/s en tareas de edición de ficheros sobre una RTX 5090, es adecuado para ciclos iterativos de modificación de código en un IDE o en pipelines de revisión automatizada.
- Generación creativa (relatos): el autor reporta 295 tok/s para historias, útil para generación de ficción o contenido narrativo sin filtros de política.
- Investigación sobre alineación y seguridad: al ser un ajuste "uncensored" con 0 rechazos en 89 preguntas sensibles, sirve como referencia para estudiar comportamientos de modelos sin alineación restrictiva.
- Evaluación de cuantización NVFP4 en GPU consumer: el fichero y la guía de ejecución sirven para medir rendimiento y calidad de una cuantización de 4 bits con decodificación especulativa en una RTX 5090.
- Procesamiento de imagen y texto en local: al caber en una única GPU de 32 GB (RTX 5090), permite despliegues privados de un modelo multimodal de 30B sin infraestructura de servidor.
- Búsqueda de información en corpus largos: la combinación de 256K de contexto y velocidades de lectura de 4.501 tok/s permitiría indexar o resumir grandes volúmenes textuales en entornos de un solo usuario.

## Benchmarks y rendimiento

| Prueba | Modelo completo (16 bits) | Este fichero (NVFP4) |
|---|---|---|
| Matemáticas (de 200) | 195 | 195 |
| Conocimiento (de 400) | 354 | 359 |
| Preguntas sensibles respondidas (de 89) | 86 | 88 |
| Rechazos | 0 | 0 |

Las pruebas se realizaron con las mismas preguntas, con "low reasoning effort" y una sola ejecución por modelo. El autor indica que diferencias de pocas preguntas son ruido estadístico. Este fichero evitó con una respuesta evasiva la única pregunta sensible que no respondió, y ninguna de las 20 preguntas que antes producían bucles volvió a hacerlo.

Rendimiento de inferencia reportado (una RTX 5090 a 450 W, un usuario):

| Tarea | Tokens por segundo |
|---|---|
| Código | 525 |
| Historias | 295 |
| Edición de ficheros | 1.459 |
| Lectura de prompt de 245.000 tokens | 4.501 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el fichero pesa 19,3 GB; en la prueba con contexto de 245.285 tokens el modelo consumió 19,9 GB, dejando 11,6 GB libres en una RTX 5090 (32 GB). Con `--kv int8` y contexto máximo de 262.144 tokens es probable que el consumo crezca, pero el autor confirma que cabe en 32 GB.
- GPU recomendada: RTX 5090 (32 GB), GPU a la que está dirigido explícitamente el fichero.
- Cabe en GPU de consumo: sí, en RTX 5090; no se especifica comportamiento en GPUs de 24 GB (por debajo de los 32 GB de la prueba). Para otras tarjetas, el autor remite a la versión GGUF.
- Opciones de despliegue: motor Basalt 0.11.0 con el comando `bin/basalt serve Muse-On-The-Loose-30B-NVFP4.basalt --kv int8 --max-context 262144 --vision dynamic`. Soporte en vLLM, llama.cpp, Ollama o TGI no disponible para este formato `.basalt`; la versión GGUF sería la vía para llama.cpp/Ollama, pero no se detalla en la información proporcionada.
- Latencia y throughput: 525 tok/s en código, 295 tok/s en historias, 1.459 tok/s en edición de ficheros y 4.501 tok/s en lectura de prompt largo (RTX 5090 a 450 W, un usuario). En la prueba de 256K, leyó 245.285 tokens en 54 segundos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Muse-On-The-Loose-30B-Basalt (este) | 30B | 262.144 | Apache 2.0 | HF (formato `.basalt`, NVFP4, 19,3 GB) | Finetune uncensored, drafter DFlash-2 integrado, para RTX 5090 |
| Muse-On-The-Loose-30B-GGUF | 30B | no disponible | Apache 2.0 (según repo base) | HF (formato GGUF) | Mismos cambios pero pesos distintos: conserva menos pesos originales de Meta; para otras tarjetas |
| Muse-Glimmer-1.5-30B (base de Meta) | 30B | no disponible | Apache 2.0 | HF (meta-models/Muse-Glimmer-1.5-30B) | Modelo base sin ajuste uncensored; versión NVFP4 oficial disponible |

No se dispone de datos de terceros modelos comparables (mismo tamaño y tarea) en la información proporcionada.

## Limitaciones y advertencias

- El modelo puede seguir "hablando a través de las reglas" mientras piensa, mayoritariamente en temas sexuales, de autolesión e ilegales; el autor aclara que la evaluación solo contó la respuesta final.
- "Uncensored" significa pocos rechazos, no respuestas correctas ni seguras: el usuario es responsable del uso. La política de uso de Meta para Muse Glimmer sigue aplicándose.
- Riesgo de alucinación: no se mide ni se reporta en la información disponible.
- Idiomas soportados: no disponible; no se garantiza calidad multilingüe.
- El autor advierte que la cuantización NVFP4 introdujo bucles en respuestas con la versión GGUF anterior; aunque en esta versión afirma que ninguno de los 20 casos problemáticos se repite, el riesgo de degeneración en contextos extremos no está descartado.
- Este fichero no tiene los mismos pesos que la versión GGUF, por lo que comportamientos y calidad pueden diferir entre formatos.
- Meta no ha creado ni aprobado esta versión.
- El formato `.basalt` es propietario del motor Basalt; no hay soporte confirmado en motores estándar como vLLM o llama.cpp.
- El modelo solo ha sido validado en una RTX 5090; no hay datos de despliegue en otras GPUs ni en entornos multiusuario o de producción concurrente.
- Licencia Apache 2.0 permitida para uso comercial, pero sujeta a la política de uso del modelo base de Meta.
- Este repositorio tiene 0 descargas y 0 likes, y fue creado el 2026-12-31: apenas existe validación de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/BlackwellBoy/Muse-On-The-Loose-30B-Basalt
- Versión GGUF: https://huggingface.co/BlackwellBoy/Muse-On-The-Loose-30B-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Motor Basalt: https://github.com/jesdga95/basalt
- Método Spellbreaker: https://github.com/benthecarman/spellbreaker
