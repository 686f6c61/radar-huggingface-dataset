# achand45/small_tf_w512_c50_p5_neuron_lr1.5e-3_shared1.5e-4

## Resumen

Small transformer: Run 6 es un modelo de lenguaje de tipo causal, construido sobre la arquitectura OLMo-2 (`Olmo2ForCausalLM`), desarrollado por el usuario achand45 y publicado en Hugging Face. Se trata de un experimento de investigación sobre memorización selectiva de datos sinteticos y asignacion de neuronas a grupos de datos, no de un modelo de proposito general. Con 169,9 millones de parametros, 16 capas, anchura 512 y 8 cabezas de atencion, su escala es deliberadamente pequena para facilitar el analisis mecanistico.

El modelo parte de un checkpoint base (`achand45/small_tf_base_w512_lr4e-3`) y se afina durante una epoca sobre el pack `pack_c50_p5` del dataset `achand45/small_tf_packs`, que mezcla documentos y preguntas sinteticas sobre personas (procedentes de PANORAMA y PANORAMA-Plus) con texto web. La innovacion central es la separacion de neuronas MLP por grupos: las personas se dividen en seis grupos (0 a 5) y cada grupo posee el 7,9% de las neuronas MLP de las capas 0 a 13, de modo que solo esas neuronas se actualizan con las filas de su grupo.

Su relevancia es fundamentalmente academica: sirve como banco de pruebas para estudiar como un transformer pequeño memoriza informacion sensible (PII sintetica), como se distribuye esa memorizacion por neuronas y como afecta el ajuste fino selectivo. Incluye artefactos poco habituales en modelos publicados, como un ajuste EK-FAC del hessiano, puntuaciones de atribucion por capa y por neurona, y un mapa de propietario de neurona.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (OLMo-2, `Olmo2ForCausalLM`) |
| Parametros totales | 169.902.592 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrenado con filas de 1.024 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |

Detalles adicionales de configuracion: 16 capas, anchura 512, 8 cabezas de atencion, anchura MLP de 2.048 y vocabulario de OLMo-2. El repositorio no incluye tokenizer; debe usarse el de `allenai/OLMo-2-0425-1B`.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con la arquitectura OLMo-2, de 16 capas, dimension de modelo 512, 8 cabezas de atencion y MLP de 2.048 unidades. Se entrena desde el checkpoint base durante una sola epoca sobre el pack `pack_c50_p5`, compuesto por documentos y preguntas sinteticas sobre personas mezclados con texto web. Las filas de texto web entrenan todos los pesos excepto los embeddings, que permanecen congelados.

La innovacion tecnica es la asignacion de neuronas por grupo: las personas del dataset se reparten en seis grupos (0 a 5) y cada grupo es propietario del 7,9% de las neuronas MLP de las capas 0 a 13; las filas de un grupo solo actualizan las neuronas de ese grupo. Se emplea una tasa de aprendizaje de 1,5e-3 sobre los pesos propiedad del grupo y de 1,5e-4 sobre el resto, con lotes de 64 filas de 1.024 tokens. El repositorio incluye artefactos de analisis: un ajuste EK-FAC sobre 5.000 filas de entrenamiento (2,4 GB), puntuaciones de atribucion por capa y por neurona, un fichero `neuron_owner.npy` con el grupo propietario de cada neurona de las capas 0-13 y `memorization_model.csv` con la tasa de acierto por grupo.

## Capacidades

- Generacion de texto autoregresiva basica, limitada por su escala (169,9 M de parametros).
- Memorizacion y recuperacion de atributos de personas sinteticas del dataset de entrenamiento (PANORAMA y PANORAMA-Plus).
- Respuesta a preguntas sobre los documentos sinteticos vistos durante el entrenamiento.
- Capacidad de texto web generico, adquirida por las filas de texto web del pack.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No se documenta modo thinking, vision ni audio.
- Capacidades multilingues: no documentadas.

## Casos de uso

- Investigacion sobre memorizacion de PII: el modelo permite medir, mediante `memorization_model.csv` y las puntuaciones de atribucion, que proporcion de los atributos sinteticos de cada grupo recuerda correctamente, util para estudiar privacidad en LLMs.
- Analisis mecanistico de redes neuronales: los ficheros `S_*.npy` y `s_n_*.npy` permiten localizar que capas y neuronas contribuyen a la recuperacion de informacion concreta.
- Estudio de ajuste fino selectivo: el mapa `neuron_owner.npy` y la separacion por grupos permiten experimentar con actualizaciones parciales de parametros y medir su efecto.
- Investigacion sobre interferencia entre tareas: al aislar grupos de neuronas por subconjunto de datos, sirve para estudiar como evitar el olvido catastrofico al anadir nuevos datos.
- Pruebas de calibracion y hessiano: el ajuste EK-FAC incluido facilita experimentos de estimacion de curvatura, poda o regularizacion sobre un modelo pequeno.
- Docencia y prototipado en entornos con pocos recursos: con 169,9 M de parametros en float32, el modelo cabe en cualquier GPU de consumo y permite reproducir experimentos de investigacion a bajo coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de evaluacion presente es la tasa de memorizacion por grupo recogida en `memorization_model.csv`, cuyos valores numericos no se detallan en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 0,7 GB de pesos (169,9 M de parametros x 4 bytes), mas overhead de activaciones y cache KV.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090, entre otras, e incluso en CPU para inferencia a baja velocidad.
- GPU recomendadas para entrenamiento o analisis: cualquier GPU con al menos 8-16 GB de VRAM; para cargar el hessiano EK-FAC (2,4 GB) se recomienda margen adicional.
- Opciones de despliegue: `transformers` con `Olmo2ForCausalLM` (requiere tokenizer de OLMo-2); no se documenta soporte especifico de vLLM, llama.cpp, Ollama o TGI, y al no haber pesos GGUF publicados la cuantizacion requeriria conversion manual.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Small transformer: Run 6 (este) | 169,9 M | no disponible | CC BY 4.0 | Investigacion sobre memorizacion y neuronas por grupo |
| OLMo-2-0425-1B (AllenAI) | ~1.000 M | no disponible en esta ficha | Apache 2.0 (segun modelo original) | Modelo base de proposito general |
| achand45/small_tf_base_w512_lr4e-3 | no disponible | no disponible | CC BY 4.0 | Checkpoint base del que parte este modelo |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada; la comparacion se limita a escala, licencia y proposito.

## Limitaciones y advertencias

- Modelo de investigacion: no esta pensado para uso en produccion ni como asistente general; su calidad de generacion de texto es limitada por su escala.
- Sesgos conocidos: no documentados, pero el entrenamiento con texto web y personas sinteticas puede introducir sesgos presentes en esos datos.
- Riesgo de alucinacion: alto en consultas fuera del dominio de entrenamiento; el modelo esta optimizado para memorizar, no para generalizar de forma fiable.
- Privacidad: el modelo memoriza deliberadamente atributos de personas sinteticas; aunque los datos son sinteticos (PANORAMA y PANORAMA-Plus), el modelo ilustra el riesgo de memorizacion de PII en LLMs.
- Limitaciones de contexto e idioma: la longitud de contexto no esta documentada y el entrenamiento usa filas de 1.024 tokens; los idiomas soportados no se especifican.
- Licencia CC BY 4.0: permite uso comercial con atribucion, pero el modelo base y el tokenizer de OLMo-2 tienen sus propias condiciones que deben respetarse.
- El repositorio no incluye tokenizer; es obligatorio cargar el de `allenai/OLMo-2-0425-1B`, lo que introduce una dependencia externa.
- Los pesos estan en float32 y no hay versiones cuantizadas publicadas; el despliegue eficiente requeriria conversion manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/achand45/small_tf_w512_c50_p5_neuron_lr1.5e-3_shared1.5e-4
- Modelo base: https://huggingface.co/achand45/small_tf_base_w512_lr4e-3
- Dataset de packs: https://huggingface.co/datasets/achand45/small_tf_packs
- Dataset PANORAMA: https://huggingface.co/datasets/srirxml/PANORAMA
- Dataset PANORAMA-Plus: https://huggingface.co/datasets/srirxml/PANORAMA-Plus
- Coleccion Small transformer: https://huggingface.co/collections/achand45/small-transformer-6b0c56b8e2e7a5eed7a66e00
- Tokenizer de referencia (OLMo-2): https://huggingface.co/allenai/OLMo-2-0425-1B
- Paper de PANORAMA: https://arxiv.org/abs/2505.12238
