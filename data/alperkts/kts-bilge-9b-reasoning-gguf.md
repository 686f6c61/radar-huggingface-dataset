# AlperKTS/KTS-Bilge-9B-Reasoning-GGUF

## Resumen

KTS-Bilge-9B-Reasoning-GGUF es la versión cuantizada en formato GGUF del modelo experimental KTS-Bilge-9B-Reasoning, desarrollado por el autor independiente AlperKTS sobre el modelo base BILGEM-AI/Bilge-9B-base. Se trata de un modelo de lenguaje de 9.031 millones de parámetros orientado a generación de texto y razonamiento, con soporte bilingüe turco-inglés y un modo de pensamiento (thinking) configurable en cuatro niveles: off, low, medium y high.

El modelo se distribuye exclusivamente en formato GGUF para su uso con llama.cpp, Ollama, LM Studio y servidores compatibles, con cuatro cuantizaciones publicadas (BF16, Q8_0, Q5_K_M y Q4_K_M). La cuantización Q5_K_M se presenta como la recomendada y emplea un proceso dinámico con matriz imatrix y capas de embedding/output en Q8_0.

Su relevancia actual radica en que ofrece un modelo de razonamiento de tamaño medio (9B) optimizado para turco, un idioma con menos recursos que el inglés, y con un control explícito del esfuerzo de razonamiento, lo que permite equilibrar latencia y calidad según la tarea. El autor lo etiqueta explícitamente como experimental y aclara que no es una publicación oficial de TÜBİTAK ni de TÜBİTAK BİLGEM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3, según tags; detalles finos no disponibles) |
| Parametros totales | 9.031.693.312 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | 8.192 tokens (configuración recomendada en los ejemplos de uso) |
| Tipos de cuantizacion | BF16, Q8_0, Q5_K_M (recomendada), Q4_K_M |
| Idiomas soportados | Turco (tr) e inglés (en) |
| Licencia | bilge-community-1.0 (licencia "other", enlazada a LICENSE) |
| Formato de pesos | GGUF (los pesos completos en BF16 están en el repo base AlperKTS/KTS-Bilge-9B-Reasoning) |

## Arquitectura y entrenamiento

La información disponible indica que el modelo deriva de BILGEM-AI/Bilge-9B-base y que los tags lo asocian a la familia Qwen3. No se detalla en la model card la arquitectura interna exacta (número de capas, dimensión oculta, tipo de atención) ni la composición del corpus de preentrenamiento en términos de número de tokens.

El ajuste se realizó sobre un conjunto amplio de datasets en turco, entre los que figuran MarulAI/Marul-SFT-TR, cisimcik/turkish-chat-max-25k, serhatkagans/turkish-chat-sft-v3, AlicanKiraz0/Turkce-Atlas-Instruct, AlicanKiraz0/Turkish-SFT-Dataset-v1.0, AlicanKiraz0/Turkish-CoT-Instruct-Dataset, erythropygia/ThinkingData-200K-Turkish, yeniguno/turkish-university-entrance-exam-questions, husnu/tquad2, además de varios conjuntos de DPO en turco (cbarkinozer/LFM3-1.7B-Turkish-DPO-Constraint-Following-Dataset, malhajar/distilabel-intel-orca-dpo-pairs-tr, veripazari/Turkish-STEM-DPO-Dataset y malhajar/orca_dpo_pairs-tr). La presencia de datasets de DPO y de CoT (chain-of-thought) sugiere un entrenamiento en varias fases orientado a razonamiento y preferencias, aunque no se especifican los volúmenes ni los hiperparámetros.

La innovación técnica destacable es el control del esfuerzo de razonamiento mediante el parámetro reasoning_effort (off, low, medium, high) y la posibilidad de desactivar el pensamiento con enable_thinking=False. La cuantización emplea una matriz imatrix dinámica con capas de embedding y output en Q8_0 para preservar calidad.

## Capacidades

- Generación de texto conversacional multi-turno en turco e inglés.
- Razonamiento explícito con modo de pensamiento configurable en cuatro niveles (off, low, medium, high).
- Razonamiento matemático y resolución de problemas de varios pasos (el modo medium se recomienda para matemáticas y algoritmos).
- Generación y razonamiento sobre código (modo medium recomendado).
- Razonamiento de tipo chain-of-thought, entrenado con datasets CoT en turco.
- Preguntas de opción múltiple y conocimiento general (modo low recomendado).
- Soporte de plantilla de chat Jinja con etiquetas think para separar el razonamiento de la respuesta final.
- Integración con llama.cpp, llama-server, Ollama, LM Studio, vLLM y Transformers.
- Parseo de razonamiento en vLLM mediante --reasoning-parser qwen3, que expone reasoning_content separado del contenido.
- No se documenta soporte explícito de tool calling, function calling, visión, audio ni agentes multi-paso en la información disponible.

## Casos de uso

- Asistencia conversacional en turco: el modelo gestiona diálogos multi-turno con una ventana de 8.192 tokens, adecuada para conversaciones de atención al cliente con historial amplio en turco.
- Resolución de problemas matemáticos y de lógica: con reasoning_effort en medium, el modelo genera cadenas de razonamiento antes de responder, útil en herramientas educativas o de tutoría.
- Generación y revisión de código: el modo medium permite abordar tareas de algoritmia y explicación de código en entornos de desarrollo, ejecutándose localmente con llama.cpp u Ollama.
- Preparación de exámenes y preguntas tipo test: el modo low está pensado para preguntas de opción múltiple y conocimiento general, encajando en aplicaciones de práctica de exámenes de acceso a la universidad (el dataset de yeniguno apunta a este dominio).
- Despliegue local en estaciones de trabajo con GPU de consumo: la cuantización Q4_K_M (5,56 GiB) permite ejecutar el modelo en GPUs de 8 GB de VRAM, útil para prototipos y entornos sin infraestructura en la nube.
- Servicio de inferencia con API compatible con OpenAI: mediante vLLM con --reasoning-parser qwen3 se puede exponer un endpoint que separe reasoning_content del contenido, integrándose en aplicaciones existentes.
- Investigación en modelos de razonamiento para turco: al ser un modelo experimental con datasets CoT y DPO turcos, sirve como base para estudiar el comportamiento del razonamiento en idiomas de bajos recursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente proporciona datos de throughput medidos en una RTX 3090:

| Cuantizacion | Tamano | VRAM recomendada | Throughput en RTX 3090 |
|---|---:|---|---:|
| BF16 | 16,83 GiB | 20-24 GB | 40,6 tok/s (+17,3 GiB VRAM) |
| Q8_0 | 8,94 GiB | 12 GB+ | 72,3 tok/s (+10,0 GiB VRAM) |
| Q5_K_M | 6,34 GiB | 8-12 GB | 93,8 tok/s (+7,3 GiB VRAM) |
| Q4_K_M | 5,56 GiB | 8 GB | 108,0 tok/s (+6,5 GiB VRAM) |

## Requisitos de hardware

- VRAM estimada para inferencia: 8 GB con Q4_K_M, 8-12 GB con Q5_K_M, 12 GB o más con Q8_0, y 20-24 GB con BF16.
- GPU recomendadas: RTX 3090 (datos de throughput publicados), RTX 4090, A100 y H100 para BF16 o servicio concurrente.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB con Q4_K_M y de 12 GB con Q5_K_M o Q8_0.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama (ollama run hf.co/AlperKTS/KTS-Bilge-9B-Reasoning-GGUF:Q5_K_M), LM Studio, vLLM (con --reasoning-parser qwen3) y Transformers.
- Latencia y throughput: 108,0 tok/s con Q4_K_M, 93,8 tok/s con Q5_K_M, 72,3 tok/s con Q8_0 y 40,6 tok/s con BF16 en RTX 3090.
- Configuración recomendada de muestreo: repetition_penalty=1.0, temperature=0.6, top_p=0.95, top_k=20, presence_penalty=0.0; para el modo high se sugiere --dry-multiplier 0.8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---:|---|---|---|---|
| KTS-Bilge-9B-Reasoning-GGUF | 9,03B | 8.192 | tr, en | bilge-community-1.0 | GGUF |
| Qwen3 (modelos de 8B, referencia de familia) | ~8B | no disponible en esta ficha | multilingüe | Apache 2.0 (según familia Qwen3) | safetensors, GGUF |
| Modelos turcos de 7-9B de la comunidad (p. ej. derivados de LFM3 o Llama) | ~1,7B-9B | no disponible | tr, en | variable | variable |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada; los datos de contexto, licencia y rendimiento de los modelos de referencia no se detallan en la model card. El modelo se posiciona como una opción de razonamiento bilingüe turco-inglés en el rango de 9B con licencia comunitaria propia.

## Limitaciones y advertencias

- Modelo explícitamente etiquetado como experimental; el autor advierte que no es una publicación oficial de TÜBİTAK ni de TÜBİTAK BİLGEM y no cuenta con certificación.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan evaluaciones de fidelidad factual.
- Sesgos conocidos: no documentados en la información disponible; al entrenarse mayoritariamente con datasets turcos, puede presentar sesgos culturales y lingüísticos de ese corpus.
- Limitaciones de idioma: soporte declarado solo para turco e inglés; el rendimiento en otros idiomas no está garantizado.
- Limitación de contexto: los ejemplos de despliegue fijan 8.192 tokens; no se confirma una ventana mayor.
- Licencia bilge-community-1.0: es una licencia "other" con términos propios; es imprescindible revisar el archivo LICENSE antes de cualquier uso comercial.
- El modo high se marca como experimental y requiere ajustes adicionales (--dry-multiplier 0.8) para evitar degradación.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica escasa validación por parte de la comunidad.
- El tamaño del repo (40,4 GB) incluye todas las cuantizaciones; conviene descargar solo el archivo necesario.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-GGUF
- Modelo base completo (BF16): https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning
- Modelo base original: BILGEM-AI/Bilge-9B-base (referenciado en la model card; sin URL directa en la información disponible)
- Licencia Bilge: https://bilge.gov.tr/license
- Banner del modelo: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-GGUF/resolve/main/banner.jpg
- Modelfile para Ollama: incluido en el repositorio del modelo (Modelfile)
