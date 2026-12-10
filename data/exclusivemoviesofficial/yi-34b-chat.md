# ExclusiveMoviesOfficial/Yi-34B-Chat

## Resumen

Yi-34B-Chat es un modelo de lenguaje de gran escala desarrollado originalmente por 01.AI, un laboratorio de inteligencia artificial fundado por Kai-Fu Lee. Este repositorio concreto es una república de los pesos originales publicada por ExclusiveMoviesOfficial (EXCLUSIVE MOVIES LTD.), que según su propia model card no ha entrenado, ajustado ni modificado el modelo: los 23 archivos compartidos con el repositorio fuente `01-ai/Yi-34B-Chat` son byte-idénticos según verificación sha256. Se trata, por tanto, de una copia espejo de los pesos oficiales.

El modelo resuelve tareas de generación de texto conversacional y razonamiento en inglés y chino, con una ventana de contexto de 200.000 tokens según la documentación de 01.AI. Con 34.400 millones de parámetros en una arquitectura transformer densa, se posiciona en la gama de modelos de 30-35B que requieren hardware de gama alta para inferencia en precisión completa, pero que pueden desplegarse en GPUs de consumo mediante cuantización agresiva.

Su relevancia actual radica en que ofrece pesos abiertos bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales, y en que su contexto extendido lo hace útil para tareas de recuperación de información y análisis de documentos largos. No obstante, conviene señalar que el modelo original data de finales de 2023 y ha sido superado por generaciones posteriores en benchmarks de razonamiento y código.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (familia Llama) |
| Parámetros totales | 34.388.917.248 (34,4B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 200.000 tokens (según documentación de 01.AI) |
| Tipos de cuantización | No especificados en la información disponible; compatibles vía llama.cpp/GGUF y GPTQ/AWQ por la comunidad |
| Idiomas soportados | Inglés y chino (modelo bilingüe según 01.AI); no disponible detalle adicional |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Yi-34B-Chat emplea una arquitectura transformer decoder-only densa, con un diseño derivado de la familia Llama pero con modificaciones propias de 01.AI. El modelo base fue entrenado desde cero sobre un corpus multilingüe de 3 billones (3T) de tokens, según declara la model card original. La variante Chat incorpora un proceso de ajuste supervisado (SFT) y optimización por preferencias humanas (RLHF) para alinear las respuestas con instrucciones conversacionales.

La innovación técnica más destacable es la ventana de contexto de 200.000 tokens, implementada mediante ajuste de las frecuencias de RoPE (Rotary Position Embeddings) para extender el contexto más allá del rango nativo de entrenamiento. El modelo utiliza el tokenizador de Llama con un vocabulario ampliado para cubrir chino de forma eficiente. No se dispone en la información proporcionada de detalles sobre la composición exacta del dataset, la mezcla de datos de RLHF ni innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y chino.
- Razonamiento de sentido común y comprensión lectora, según los benchmarks declarados por 01.AI.
- Generación de código y matemáticas básicas (capacidad presente en modelos de su generación, aunque no se detallan métricas específicas en la información disponible).
- Soporte de contexto largo de hasta 200.000 tokens para análisis de documentos extensos.
- Capacidad bilingüe inglés-chino, con tokenizador adaptado a ambos idiomas.
- No se documenta en la información disponible soporte explícito de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Análisis de documentos largos: gracias a su ventana de 200.000 tokens, puede procesar contratos, informes o expedientes completos en una sola pasada sin necesidad de fragmentación, lo que reduce la pérdida de contexto entre secciones.
- Atención al cliente bilingüe: adecuado para entornos que requieran conversaciones multi-turno en inglés y chino, con la ventaja de que la licencia Apache 2.0 permite integrarlo en productos comerciales sin royalties.
- Resumen y extracción de información: útil para condensar actas, transcripciones o artículos extensos y extraer entidades o datos clave, aprovechando el contexto largo.
- Asistente de documentación técnica: puede generar y reformular explicaciones técnicas en inglés y chino, integrándose en plataformas de documentación internas.
- Prototipado de chatbots especializados: al ser una copia de pesos abiertos con licencia permisiva, sirve como base para fine-tuning ligero en dominios concretos (legal, sanitario, financiero) sin coste de licencia.
- Investigación académica en PLN: útil como línea base de 34B parámetros para experimentos de evaluación comparativa, análisis de sesgos o estudios de contexto largo, dado que los pesos son reproducibles y verificables.
- Generación de contenido editorial bilingüe: redacción y adaptación de textos entre inglés y chino para publicaciones o marketing, con revisión humana posterior.

## Benchmarks y rendimiento

La model card original de 01.AI declara que Yi-34B-Chat alcanzó el segundo puesto (tras GPT-4 Turbo) en el leaderboard de AlpacaEval, superando a GPT-4, Mixtral y Claude en esa evaluación concreta. Sin embargo, en la información proporcionada no se incluyen las tablas numéricas detalladas de MMLU, HumanEval, GSM8K ni otros benchmarks, por lo que no se presentan cifras específicas.

No se han publicado resultados de benchmarks detallados en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 68-70 GB (coincide con el tamaño del repositorio de 68,8 GB), lo que requiere una GPU A100 80GB, H100 80GB o dos GPUs de 48GB en paralelo.
- Cuantización a 8 bits (INT8/GPTQ): en torno a 35-38 GB de VRAM, viable en una A100 40GB o en dos RTX 4090 de 24GB.
- Cuantización a 4 bits (GGUF Q4_K_M): aproximadamente 20-22 GB, lo que permite ejecución en una única RTX 4090 (24GB) o RTX 3090 (24GB) con margen limitado para el contexto.
- Cuantización a 3 bits o inferior: podría caber en GPUs de 16GB, con degradación de calidad apreciable.
- No cabe en GPUs de consumo de 8-12 GB ni en configuraciones de VRAM reducida sin cuantización extrema.
- Opciones de despliegue: vLLM, TGI (Text Generation Inference), llama.cpp, Ollama (si existe conversión GGUF comunitaria), además de transformers con accelerate para inferencia multi-GPU.
- Latencia y throughput: no disponibles en la información proporcionada; dependerán del backend y del hardware. Como referencia orientativa de la clase de modelo, en una A100 80GB con vLLM se espera un throughput de decenas de tokens por segundo por petición, pero no se confirma con datos del repositorio.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Yi-34B-Chat (esta copia) | 34,4B | 200.000 | Apache 2.0 | Hugging Face (copia espejo) | Pesos idénticos al original de 01.AI |
| Yi-34B-Chat (original 01-ai) | 34,4B | 200.000 | Apache 2.0 | Hugging Face (repo oficial) | Fuente canónica, con soporte y actualizaciones |
| Mixtral 8x7B Instruct | 46,7B totales / 12,9B activos | 32.768 | Apache 2.0 | Hugging Face | MoE, más eficiente en inferencia por parámetro activo |
| Llama 2 70B Chat | 70B | 4.096 | Llama 2 Community License | Hugging Face (Meta) | Mayor tamaño, contexto mucho menor y licencia con restricciones |
| Qwen 72B Chat | 72B | 32.768 (extensible) | Tongyi Qianwen License | Hugging Face | Bilingüe inglés-chino, licencia no Apache |

La comparativa se basa en datos públicos de cada modelo; no se dispone de métricas de rendimiento comparativas verificadas en la información proporcionada para esta ficha.

## Limitaciones y advertencias

- Repositorio espejo sin mantenimiento: ExclusiveMoviesOfficial no ha entrenado ni evaluado el modelo; cualquier corrección o actualización debe buscarse en el repositorio oficial `01-ai/Yi-34B-Chat`.
- Sesgos conocidos: al entrenarse sobre corpus web multilingüe, puede reproducir sesgos de género, culturales y políticos presentes en los datos; no se documenta mitigación específica en la información disponible.
- Riesgo de alucinación: como todo LLM de su generación, puede generar información factual incorrecta con aparente seguridad, especialmente en dominios especializados.
- Limitaciones de idioma: el modelo está optimizado para inglés y chino; su rendimiento en castellano y otras lenguas no está garantizado ni documentado.
- Contexto largo: aunque se declaran 200.000 tokens, el rendimiento en el extremo superior de la ventana puede degradarse; conviene validar empíricamente para cada caso de uso.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero el publicador de esta copia no ofrece garantías ni soporte.
- Sin datos de benchmarks verificables en este repositorio: las afirmaciones de rendimiento provienen de la model card original y deben contrastarse en la fuente.
- Fecha de creación del repositorio (diciembre de 2026) posterior a la del modelo original: verificar que los pesos corresponden a la revisión declarada antes de usarlos en producción.

## Enlaces

- Repositorio de esta copia: https://huggingface.co/ExclusiveMoviesOfficial/Yi-34B-Chat
- Repositorio original: https://huggingface.co/01-ai/Yi-34B-Chat
- Organización 01.AI en Hugging Face: https://huggingface.co/01-ai
- Informe técnico de Yi (arXiv): https://arxiv.org/abs/2403.04652
- Repositorio GitHub de Yi: https://github.com/01-ai/Yi
- Discusiones en GitHub: https://github.com/01-ai/Yi/discussions
- Discord de 01.AI: https://discord.gg/hYUwWddeAu
- ModelScope: https://www.modelscope.cn/organization/01ai/
- WiseModel: https://wisemodel.cn/organization/01.AI
- Referencia arXiv adicional (citada en tags): https://arxiv.org/abs/2311.16502
- Referencia arXiv adicional (citada en tags): https://arxiv.org/abs/2401.11944
