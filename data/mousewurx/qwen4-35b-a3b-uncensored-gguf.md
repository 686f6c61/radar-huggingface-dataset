# MouseWurX/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF es una coleccion de cuantizaciones GGUF preparadas por el usuario MouseWurX a partir de OpenUncensored/Qwen4-35B-A3B-Uncensored (revision `5b438b3`), que a su vez es una version con los mecanismos de rechazo eliminados ("abliterated") de Qwen/Qwen4-35B-A3B. El modelo subyacente es un transformer de mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, lo que lo situa en la categoria de modelos de alta capacidad con coste de inferencia reducido.

Su relevancia practica radica en dos factores: por un lado, la arquitectura MoE permite ejecutar un modelo de 35B con el coste computacional de uno de 3B activos; por otro, las cuantizaciones GGUF (Q4_K_M, Q5_K_M, Q6_K, Q8_0, IQ4_XS, Q3_K_M y BF16) lo hacen desplegable en hardware local con llama.cpp y derivados. La variante "uncensored" busca eliminar los filtros de rechazo del modelo original, algo demandado en entornos de investigacion y generacion creativa, aunque con implicaciones relevantes de seguridad.

No obstante, los artefactos emplean una arquitectura `qwen4exp` que requiere un fork especifico de llama.cpp (Lamplight, commit `8465b72`) hasta que el soporte de Qwen 4 se integre en el repositorio principal. El repo ocupa 397,2 GB y acumula 171.097 descargas y 12 "likes". Se trata de una cuantizacion, no de un modelo entrenado desde cero: todo el merito del modelo base corresponde a OpenUncensored y al equipo de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE); arquitectura GGUF `qwen4exp` |
| Parametros totales | 56.376.690.560 (metadatos del Hub); la nomenclatura del modelo indica 35B-A3B |
| Parametros activos | 3.000 millones (segun la nomenclatura 35B-A3B) |
| Longitud de contexto | No disponible en la model card; el ejemplo de ejecucion usa `-c 32768` |
| Tipos de cuantizacion | BF16 (dividido en partes), Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (BF16 y cuantizados); archivos divididos en partes para BF16 y Q8_0 |
| Tamano del repositorio | 397,2 GB |
| Tabla de n-gramas | Incluida en cada archivo; requiere `-ot per_layer_token_embd=CPU` para mantenerla en RAM |
| Cabecera MTP | Incluida en cada archivo |
| Vision | No (solo texto; sin proyector de vision) |
| Revision del modelo base | `5b438b3` |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos (MoE) de la familia Qwen 4, identificada en los archivos GGUF como `qwen4exp`. Con 35.000 millones de parametros totales y 3.000 millones activos por token segun su denominacion (35B-A3B), activa solo una fraccion de los expertos en cada paso, lo que reduce el coste de inferencia respecto a un modelo denso equivalente. Los archivos incluyen ademas una tabla de n-gramas y una cabecera MTP (multi-token prediction), detalles de la arquitectura Qwen 4 que el autor del repo no documenta en detalle.

Los detalles de entrenamiento —numero de tokens, composicion del dataset, uso de RLHF o DPO— no estan disponibles en la informacion proporcionada. Se sabe que el modelo base Qwen4-35B-A3B fue entrenado por el equipo de Qwen y que la variante `OpenUncensored/Qwen4-35B-A3B-Uncensored` aplica abliteration (eliminacion de la direccion de rechazo) sobre ese modelo. La cuantizacion se realizo con el conversor Lamplight (fork de llama.cpp, commit `8465b72`) y, para Q4_K_M y otras cuantizaciones del mismo lote, se utilizo la matriz de importancia imatrix de Unsloth (`unsloth/Qwen4-35B-A3B-GGUF`, revision `baa46a4`). No se aportan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en modo texto, con finalidad de chat multi-turno (etiqueta `conversational`).
- Razonamiento y generacion de codigo presumiblemente heredados del modelo base Qwen4, aunque la model card no detalla estas capacidades.
- Capacidad de multiples pasos y agentes: no documentada explicitamente en la informacion disponible.
- Soporte de tool calling / function calling: no documentado en la informacion proporcionada.
- Multilingue: no disponible (los idiomas no se especifican; Qwen suele soportar varios, pero no se confirma aqui).
- Variante "uncensored/abliterated": el comportamiento de rechazo ante contenido sensible esta atenuado por diseño.
- Sin capacidades de vision ni audio: el autor indica explicitamente "solo texto".

## Casos de uso

- Investigacion sobre seguridad y alineacion: la variante abliterated permite estudiar el comportamiento de un modelo sin filtros de rechazo, comparandolo con el original Qwen4-35B-A3B en tareas de evaluacion de seguridad, red-teaming u observacion de sesgos.
- Generacion creativa y escritura sin filtrado excesivo: en entornos de ficcion, guiones o narrativa que el modelo orientado a politicas podria rechazar, la variante uncensored reduce las respuestas de negativa, manteniendo la capacidad del modelo base.
- Despliegue local en estaciones de trabajo: gracias a las cuantizaciones Q4_K_M o Q5_K_M y al coste reducido del MoE (3B activos), el modelo puede ejecutarse con llama.cpp/Lamplight en GPUs de consumo con suficiente VRAM, sin depender de APIs en la nube.
- Analisis y extraccion de informacion sobre corpus tecnicos o sensibles: el modelo puede procesar documentos sin que los filtros interrumpan tareas de resumen o clasificacion sobre contenido delicado (por ejemplo, notas forenses o estudios clinicos), siempre bajo control del operador.
- Prototipado de asistentes conversacionales de dominio: para pruebas internas de bots con contexto de 32.768 tokens (segun el ejemplo del autor), la combinacion MoE + GGUF permite iterar rapidamente en local antes de escalar a un modelo de produccion.
- Evaluacion de cuantizaciones e imatrix: al ser un repo con varias cuantizaciones (Q3_K_M, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0, BF16) y usar la imatrix de Unsloth, sirve como banco de pruebas para medir la perdida de calidad frente al BF16 en distintos planes de cuantizacion.
- Base para fine-tuning posterior: el fichero BF16 dividido en partes puede servir de punto de partida para ajustes supervisados o LoRA en tareas especializadas, si bien el repo es solo de inferencia cuantizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al repositorio de OpenUncensored/Qwen4-35B-A3B-Uncensored para "cómo se hizo y cómo puntua", pero no incluye cifras concretas de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible un dato exacto en la model card. Como referencia orientativa basada en el tamano del modelo y la cuantizacion, Q4_K_M se situa en torno a los 20-22 GB de pesos, Q5_K_M en ~24-26 GB, Q6_K en ~29-31 GB, Q8_0 en ~36-38 GB y BF16 en ~70-112 GB (el repo completo ocupa 397,2 GB por incluir todas las variantes). Con contexto de 32.768 tokens hay que sumar el cache KV.
- GPU recomendadas: BF16 y Q8_0 requieren GPU de datacenter (A100 80 GB, H100, H200) o configuraciones multi-GPU. Q6_K y Q5_K_M encajan en RTX 4090 (24 GB) Solo en cuantizaciones mas bajas o con contextos reducidos.
- Compatibilidad con GPU de consumo: Q4_K_M o Q3_K_M caben en RTX 4090/5090 (24-32 GB) y, con contextos cortos, en tarjetas de 16 GB aproximadas; Q3_K_M o IQ4_XS son las opciones mas conservadoras.
- Opciones de despliegue: el autor exige el fork Lamplight de llama.cpp (commit `8465b72`) con soporte `qwen4exp` y `llama-server`; el ejemplo del README compila con `-DGGML_CUDA=ON`. Hasta que el soporte Qwen 4 se integre en llama.cpp upstream, otros motores (Ollama, vLLM, TGI) no pueden cargar estos archivos.
- Parametro obligatorio: `-ot per_layer_token_embd=CPU` para mantener la tabla de n-gramas en RAM en lugar de VRAM; usar `-ngl 99` para volcar todas las capas a GPU.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad | Notas |
|---|---|---|---|---|---|
| MouseWurX/Qwen4-35B-A3B-Uncensored-GGUF (este) | 35B totales / 3B activos (metadatos Hub: 56,4B) | No disponible (ejemplo con 32.768) | Apache 2.0 | GGUF (varias cuantizaciones) | Requiere fork Lamplight; uncensored |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B / 3B activos | No disponible | Apache 2.0 | Pesos originales (fuente del GGUF) | Modelo base abliterated, sin cuantizar |
| Qwen/Qwen4-35B-A3B | 35B / 3B activos | No disponible | Apache 2.0 | Pesos originales | Modelo oficial, con politicas de rechazo |
| unsloth/Qwen4-35B-A3B-GGUF | 35B / 3B activos | No disponible | Apache 2.0 | GGUF (provee la imatrix usada) | Cuantizaciones de referencia de Unsloth sobre el modelo oficial |

## Limitaciones y advertencias

- La variante "uncensored" ha eliminado los filtros de rechazo mediante abliteration: en produccion puede generar contenido sensible, peligroso o inapropiado, y no esta recomendada como asistente publico sin moderacion adicional.
- Riesgo de alucinacion propio de un LLM de su tamano, sin datos de evaluacion que lo cuantifiquen en esta ficha.
- Compatibilidad restringida: los archivos usan la arquitectura `qwen4exp` y solo se cargan en el fork Lamplight de llama.cpp en el commit indicado. Otros motores (Ollama, vLLM, TGI, llama.cpp upstream) fallaran con "unknown model architecture" hasta que se integre el soporte.
- El repositorio ocupa 397,2 GB, por lo que descargar el conjunto completo es costoso; conviene seleccionar una unica cuantizacion.
- No se documentan idiomas soportados ni resultados de benchmark; la informacion para decidir el despliegue en produccion es insuficiente.
- Solo texto: no hay proyector de vision ni capacidades multimodales en este repo.
- Requisito de la tabla de n-gramas: sin `-ot per_layer_token_embd=CPU` el modelo puede consumir mas VRAM de la prevista.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de filtros traslada al operador toda la responsabilidad sobre el contenido generado.
- La model card no garantiza soporte ni actualizaciones; el soporte para Qwen 4 en motores estandar es dependiente de terceros y puede variar.

## Enlaces

- Hugging Face: https://huggingface.co/MouseWurX/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base (uncensored): https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo oficial Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repo de imatrix Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Motor Lamplight (fork de llama.cpp): https://github.com/mousewurx/lamplight
- Issue/feedback en Lamplight: https://github.com/MouseWurX/lamplight/issues/new
- Discusiones en Hugging Face: https://huggingface.co/MouseWurX/Qwen4-35B-A3B-Uncensored-GGUF/discussions
- Perfil de MouseWurX en Hugging Face: https://huggingface.co/MouseWurX
- Repo WickTrim: https://github.com/MouseWurX/WickTrim
- Repo Lightsmith: https://github.com/MouseWurX/Lightsmith
- Repo Bob: https://github.com/MouseWurX/Bob
- Datasets de lecciones: https://huggingface.co/MouseWurX/datasets
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
