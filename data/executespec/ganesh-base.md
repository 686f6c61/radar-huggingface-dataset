# Executespec/ganesh-base

## Resumen

`ganesh-base` es un modelo de lenguaje causal de 360,8 millones de parámetros desarrollado por Navneet Prabhakar (bajo la cuenta de Hugging Face Executespec) y entrenado desde cero con inicialización aleatoria, sin pesos heredados de otros modelos. Está diseñado como un tronco base ligero y orquestador para especialistas de dominio compactos (entre 360,8M y 500M de parámetros) orientados a código, revisión de código, STEM con herramientas y enseñanza guiada.

Arquitectura transformer densa con 24 capas, dimensión de modelo de 1024, atención con GQA 16/4, QK-RMSNorm, SwiGLU con `ffn_dim=3584` y ventana de contexto de 4096 tokens. Se entrenó con 13,89 mil millones de tokens aislados por documento y sin repetición (zero-replay). Su relevancia actual radica en ser una alternativa de código abierto (Apache 2.0) que, con un presupuesto de entrenamiento muy inferior al de modelos comparables como OPT-350M (180B tokens) o Pythia-410M (300B tokens), reporta un rendimiento superior en una evaluación zero-shot de seis benchmarks.

Incluye soporte explícito para tool calling y orquestación de agentes mediante MCP (Model Context Protocol), con etiquetas especiales dedicadas a chat, pensamiento y herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (GQA 16/4, QK-RMSNorm, SwiGLU, FlashAttention-2 causal nativa por segmento con aislamiento `<|bos|>` intra-documento) |
| Parametros totales | 360.763.392 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4096 tokens (`rope_theta = 100000.0`) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |
| Vocabulario | 32768 tokens (`climbmix_32k.tiktoken` + 9 tokens especiales de chat/thought/tool) |
| Capas / dimension | 24 capas, `d_model=1024`, `ffn_dim=3584` |
| Embeddings atados | Si (`tie_embeddings=True`) |
| Tokens de pretraining | 13,89 mil millones (zero-replay, aislados por documento) |

## Arquitectura y entrenamiento

`ganesh-base` es un transformer causal denso de 24 capas con dimensión de modelo de 1024 y feed-forward SwiGLU de 3584. Emplea atención con query grouping 16/4 (GQA) con normalización QK-RMSNorm y RoPE con `rope_theta=100000.0` para una ventana máxima de 4096 tokens. La atención es FlashAttention-2 causal nativa por segmento, con aislamiento intra-documento mediante `<|bos|>`, lo que evita contaminación entre documentos durante el entrenamiento. Los embeddings están atados con la cabeza de salida, de modo que el 90,7 % de los pesos activos corresponden al bloque no-embedding.

El modelo se entrenó desde cero con inicialización 100 % aleatoria (cero parámetros heredados de pesos abiertos) sobre 13,89 mil millones de tokens aislados por documento y sin repetición. No se informa de fases de SFT, RLHF ni DPO: la evaluación publicada es zero-shot sobre el modelo base puro. El vocabulario usa el tokenizador `climbmix_32k.tiktoken` ampliado con 9 tokens especiales para chat, pensamiento y herramientas, lo que facilita su uso como orquestador en pipelines de tool calling y MCP.

## Capacidades

- Generación de texto causal en inglés.
- Razonamiento simbólico y aritmético: la model card reporta 40/40 en álgebra verificada y 30/30 en BODMAS simétrico en el examen Confirm-240.
- Lectura fundamentada (grounded reading) con abstención: 60/60 en el examen Confirm-240 de dos entidades.
- Soporte de tool calling y orquestación mediante MCP, con tokens especiales dedicados.
- Etiquetas think para modo de razonamiento explícito.
- Papel de orquestador: tronco base para especialistas de dominio compactos (360,8M–500M).
- Capacidades multilingües limitadas al inglés.

## Casos de uso

- Orquestador de agentes ligeros: el modelo actúa como tronco central que enruta peticiones a especialistas de dominio (código, revisión, STEM) mediante MCP y tool calling, aprovechando su diseño explícito para ese papel y su huella reducida.
- Enrutamiento de herramientas en pipelines de automatización: con 360,8M de parámetros y soporte de tokens especiales de tool, puede desplegarse en entornos con recursos limitados para decidir qué función invocar en cada paso.
- Evaluación de razonamiento aritmético y simbólico: su rendimiento reportado en BODMAS y álgebra verificada lo hace adecuado para prototipos de resolución de expresiones y comprobación de pasos intermedios.
- Lectura y respuesta fundamentada con abstención: útil en tareas de QA sobre pasajes donde se requiere responder "no sé" cuando la información no está en el contexto (60/60 en el examen de grounding).
- Base para fine-tuning de especialistas compactos: al ser un modelo base puro con licencia Apache 2.0 y 360,8M de parámetros, es un punto de partida económico para adaptar a dominios concretos con presupuestos de cómputo reducidos.
- Investigación en entrenamiento eficiente: su comparación con OPT-350M y Pythia-410M (entrenados con 180B y 300B tokens frente a 13,89B) lo convierte en referencia para estudiar eficiencia de datos en modelos pequeños.
- Prototipado en hardware de consumo: cabe en GPU de gama media y en Apple Silicon (MPS), lo que permite experimentar localmente con tool calling y orquestación sin infraestructura de servidor.

## Benchmarks y rendimiento

Evaluación zero-shot del modelo base sin pasos de SFT (macro de 6 benchmarks con `acc_norm`):

| Benchmark | Resultado |
|---|---|
| Macro 6 benchmarks (acc_norm) | 51,60 % |
| PIQA (n=250) | 70,0 % |
| BoolQ (n=250) | 62,4 % |
| ARC-Easy (n=250) | 58,8 % acc / 54,8 % acc_norm |
| WinoGrande (n=250) | 57,6 % acc / 50,4 % acc_norm |
| HellaSwag (n=250) | 41,2 % acc_norm |
| ARC-Challenge (n=250) | 30,8 % acc_norm |
| Confirm-240 (examen congelado) | 78,8 % (189/240) |

El autor afirma que supera a OPT-350M (entrenado con 180B tokens) y Pythia-410M (300B tokens) con solo 13,89B tokens. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 0,72 GB solo de pesos (360,8M × 2 bytes), más overhead de activaciones y KV cache para 4096 tokens; en la práctica, alrededor de 1,5–2 GB.
- En fp32: aproximadamente 1,44 GB de pesos, más overhead; en torno a 2,5–3 GB en total.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM es suficiente; RTX 3060, RTX 4090, A100 y H100 lo ejecutan sin problemas.
- Cabe en GPU de consumo: sí, en tarjetas de gama media y alta (RTX 3060 en adelante) y en Apple Silicon vía MPS (el quickstart oficial usa `mps` si está disponible).
- Opciones de despliegue: el quickstart oficial usa la librería propia `ganesh_core` (`GaneshLM`, `GaneshTokenizer`) con PyTorch en CUDA, MPS o CPU. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tokens de entrenamiento | Licencia | Rendimiento reportado |
|---|---|---|---|---|---|
| ganesh-base | 360,8M | 4096 | 13,89B | Apache 2.0 | Macro 6-bench 51,60 % (acc_norm) |
| OPT-350M | 350M | 2048 | 180B | Apache 2.0 | Inferior según el autor (sin cifra detallada) |
| Pythia-410M | 410M | 2048 | 300B | Apache 2.0 | Inferior según el autor (sin cifra detallada) |

La comparativa se basa únicamente en las afirmaciones de la model card; no se dispone de resultados numéricos detallados de OPT-350M y Pythia-410M en la información proporcionada para verificar la comparación.

## Limitaciones y advertencias

- Modelo base sin SFT: no está alineado con instrucciones ni con preferencias humanas; para uso conversacional requiere fine-tuning o prompting específico.
- Solo inglés: no hay soporte multilingüe declarado.
- Ventana de contexto de 4096 tokens: insuficiente para documentos largos o conversaciones extensas sin estrategias de recuperación.
- Riesgo de alucinación: al ser un modelo base de 360,8M entrenado con 13,89B tokens, la fiabilidad factual en conocimiento abierto es limitada (ARC-Challenge 30,8 %).
- Evaluaciones con muestras pequeñas (n=250 por benchmark): los resultados tienen margen de error y no equivalen a evaluaciones completas.
- Sin cuantizaciones publicadas ni integración documentada con motores de inferencia estándar (vLLM, llama.cpp, Ollama): el despliegue depende de la librería propia `ganesh_core`.
- Licencia Apache 2.0: permite uso comercial con atribución y cumplimiento de sus términos; no hay restricciones adicionales declaradas.
- Modelo muy reciente (creado en diciembre de 2026) y con adopción mínima (61 descargas, 0 likes): ecosistema y soporte comunitario limitados.

## Enlaces

- Hugging Face: https://huggingface.co/Executespec/ganesh-base
- Código fuente: https://github.com/navneetprabhakar/inference
