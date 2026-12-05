# AborgABORG/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) publicado por el usuario AborgABORG en Hugging Face bajo licencia Apache 2.0. Segun la model card, forma parte de la serie abierta Qwen4 y emplea una arquitectura hibrida que combina atencion lineal (Gated DeltaNet) con atencion dispersa (Qwen Sparse Attention), ademas de un esquema Mixture of Experts con 256 expertos y embeddings de n-gramas. El nombre comercial sugiere 35.000 millones de parametros totales con 3.000 millones activos, aunque el peso real de los safetensors del repositorio asciende a 56.823.261.843 parametros (unos 56,8 mil millones), lo que incluye los embeddings de n-gramas y el modulo MTP.

El modelo esta disenado para inferencia eficiente en contextos largos, con una ventana nativa de 1.048.576 tokens y un sesgo claro hacia tareas agenticas de largo horizonte, generacion de codigo y flujos de trabajo profesionales. Incorpora un codificador de vision, lo que lo habilita para tareas image-text-to-text. Es relevante ahora porque representa la continuacion de la arquitectura Qwen4 en formato abierto, pensada para despliegue autoalojado con motores como vLLM, SGLang o TokenSpeed.

La informacion publica disponible es limitada: el repositorio no registra descargas ni interacciones, no declara idiomas soportados y no incluye resultados numericos de benchmarks mas alla de una imagen externa. Esta ficha recoge exclusivamente los datos verificables en la model card y en los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con codificador de vision; hibrido de atencion lineal (Gated DeltaNet) y atencion dispersa (Qwen Sparse Attention), con Mixture of Experts y embeddings de n-gramas |
| Parametros totales | 56.823.261.843 segun safetensors (35B en el modelo de lenguaje + 20B de embeddings de n-gramas + 2B de MTP, segun la model card) |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256 totales) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | no disponible (la model card no detalla formatos; el repo contiene safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura se organiza en 40 capas con un patron repetido de 10 bloques, cada uno compuesto por tres subcapas de Gated DeltaNet seguidas de una subcapa de Qwen Sparse Attention, todas intercaladas con capas MoE. La dimension oculta es 2048. Gated DeltaNet emplea 32 cabezas de atencion lineal para V y 16 para QK, con dimension de cabeza 128. Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV, dimension de cabeza 256, dimension de RoPE de 64 y un indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida, con un presupuesto de 512 bloques o 2048 tokens. El MoE cuenta con 256 expertos, 8 enrutados mas 1 compartido activados por token, y dimension intermedia de experto de 512. Se anade un residual con compuerta de 4 ramas y rango de cuello de botella 256.

El vocabulario de tokens es de 248.320 entradas (con padding), y se incorporan 10.000.000 de embeddings de bigramas y trigramas en la capa 2, lo que aporta calidad sin coste adicional de computo ni memoria de acelerador. El modulo MTP (multi-token prediction) consta de una capa entrenada con multiples pasos. La model card indica que el modelo ha pasado por preentrenamiento y postentrenamiento, pero no detalla el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion principal declarada es la combinacion de atencion lineal y dispersa para reducir la huella de cache y acelerar la inferencia en secuencias largas.

## Capacidades

- Generacion de texto y razonamiento en contextos de hasta 1.048.576 tokens.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante codificador de vision.
- Generacion de codigo, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales, segun la model card.
- Capacidades agenticas de largo horizonte: ejecucion de tareas sostenidas y flujos de trabajo multipaso.
- Soporte declarado de tool calling y function calling a traves de la API oficial Qwen Cloud (con herramientas integradas); la model card no detalla el formato exacto en despliegue local.
- Modo de razonamiento con niveles de esfuerzo configurables y thinking mas conciso segun el nivel, segun la model card (etiquetas think).
- Eficiencia de tokens mejorada: menos rondas de interaccion por tarea.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Compatibilidad con Transformers, vLLM, SGLang y TokenSpeed.

## Casos de uso

- Asistentes de conocimiento de largo horizonte: el modelo puede mantener una tarea abierta durante horas o dias gracias a su ventana de 1.048.576 tokens, lo que permite cargar historiales completos de proyecto, correos y documentos sin truncar.
- Analisis de repositorios de codigo completos: con contexto de un millon de tokens es posible ingerir un monorepo entero y realizar tareas de refactorizacion, revision o generacion de pruebas con vision global del codigo.
- Desarrollo frontend y creativo: la model card destaca su rendimiento en entregables visuales y desarrollo con herramientas profesionales, adecuado para generar interfaces, escenas 3D o prototipos de juego a partir de bocetos o imagenes.
- Automatizacion de flujos agenticos: integrado con vLLM o SGLang, puede orquestar pipelines multipaso con tool calling para tareas de investigacion, extraccion de datos o gestion documental.
- Atencion al cliente multimodal: al aceptar imagen y texto, puede procesar capturas de pantalla, facturas o fotos de producto dentro de conversaciones multi-turno.
- Procesamiento de documentacion tecnica extensa: lectura de manuales, normativas o contratos de cientos de miles de tokens con preguntas y respuestas sobre el contenido completo.
- Despliegue autoalojado con requisitos de eficiencia: su naturaleza MoE con 3B activos y su cache reducida lo hacen apto para servir cargas concurrentes en infraestructura propia con menor coste que modelos densos equivalentes.

## Benchmarks y rendimiento

La model card incluye una imagen externa con resultados de benchmarks (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy), pero no proporciona los valores numericos en texto. No se han publicado resultados de benchmarks en la informacion disponible en formato tabular.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, los pesos en safetensors ocupan 113,7 GB en el repositorio; en FP16 el modelo completo requiere del orden de 110-120 GB, y en cuantizaciones de 8 bits o 4 bits la huella se reduce aproximadamente a la mitad o a un cuarto, respectivamente.
- GPU recomendadas: para FP16 se necesitan configuraciones multi-GPU de clase A100 80 GB o H100 80 GB; para cuantizacion de 4 bits podria caber en una sola GPU de 80 GB o en configuraciones de 48 GB con cuantizacion agresiva, aunque no hay cifras oficiales.
- GPU de consumo: no cabe en GPU de consumo de 24 GB en precision completa; seria necesario recurrir a cuantizacion de 4 bits y offloading, con rendimiento degradado. No hay datos oficiales que confirmen compatibilidad.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed, segun la model card. No se menciona soporte explicito de llama.cpp u Ollama.
- Latencia y throughput: no disponibles. La model card afirma mejoras de eficiencia en secuencias largas gracias a la atencion hibrida y la reduccion de cache, pero sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B | 56,8B (35B LM + 20B n-gram + 2B MTP) / 3B | 1.048.576 | Apache 2.0 | Hugging Face, vLLM, SGLang, TokenSpeed |
| Qwen4-Max | no disponible | no disponible | no disponible | API Qwen Cloud |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | mencionado en la model card |

No se dispone de datos de rendimiento comparativos en la informacion proporcionada para establecer una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- La model card no declara los idiomas soportados ni el nivel de calidad por idioma, lo que impide garantizar un rendimiento adecuado en castellano sin evaluacion previa.
- No se detalla la composicion del dataset de entrenamiento ni si se aplicaron tecnicas de alineacion como RLHF o DPO, por lo que se desconocen los sesgos potenciales.
- Riesgo de alucinacion inherente a los modelos generativos; en tareas agenticas de largo horizonte los errores pueden acumularse a lo largo de multiples pasos.
- El repositorio no registra descargas ni interacciones y fue creado y actualizado en la misma fecha, lo que sugiere una publicacion reciente sin validacion comunitaria.
- Aunque la licencia es Apache 2.0 y permite uso comercial, conviene verificar la procedencia de los pesos y la autoria real del modelo antes de usarlo en produccion, dado que el autor del repositorio no coincide con la organizacion oficial de Qwen.
- El modelo requiere infraestructura de gama alta (multi-GPU o cuantizacion agresiva); no es viable en hardware de consumo sin degradacion significativa.
- El soporte de tool calling en despliegue local no esta documentado con detalle; la model card remite a la API oficial para funciones de produccion como herramientas integradas.
- No hay resultados numericos de benchmarks verificables en texto, lo que dificulta la evaluacion objetiva frente a alternativas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AborgABORG/Qwen4-35B-A3B
- Qwen Cloud (servicio API): https://www.qwencloud.com
- Pagina del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookbook/autoregressive/Qwen/Qwen4-35B-A3B
- SGLang: https://www.sglang.io/
- vLLM: https://vllm.ai/
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de resultados de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
