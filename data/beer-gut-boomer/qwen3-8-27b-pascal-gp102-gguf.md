# Beer-Gut-Boomer/Qwen3.8-27B-Pascal-GP102-GGUF

## Resumen
Qwen3.8-27B-Pascal-GP102-GGUF es una recuantización en formato GGUF del modelo base Qwen/Qwen3.8-27B, publicada por el usuario Beer-Gut-Boomer dentro de su iniciativa "Pascal Factory". No se trata de un modelo nuevo entrenado desde cero, sino de una conversión destinada a ejecutar el modelo en GPUs NVIDIA Pascal (arquitectura sm_61, como la GTX 1080 Ti, la Tesla P40 o la Quadro P6000) y en equipos con CPU de microarquitectura antigua, mediante cuantizaciones lineales K-quant y calibración con imatrix.

El modelo base cuenta con 27.320.697.856 parámetros (unos 27,3 mil millones) y está orientado a generación de texto y conversación. La model card declara una ventana de contexto oficial de 131.072 tokens y un presupuesto de razonamiento de 32.768 tokens, con un interruptor `enable_thinking` que activa o desactiva el modo de razonamiento extendido. La relevancia de esta publicación radica en que ofrece una alternativa auditable para desplegar un modelo de 27B en hardware que no dispone de Tensor Cores ni de operaciones de precisión reducida nativas modernas, algo relevante para usuarios con GPUs de segunda mano ampliamente disponibles.

El repositorio ocupa 85,8 GB e incluye cuatro variantes GGUF: dos recuantizadas con pipeline Tier-3 (Q4_K_M y Q8_0), dos con recuantización directa Tier-1 (Q4_K_M y Q6_K), y un sistema de auditoría que certifica la ausencia de tensores prohibidos (BF16, F16, IQ*, Q3_K, Q5_K, MXFP4) para asegurar compatibilidad total con sm_61.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle (modelo base Qwen3.8-27B; metadatos GGUF sin ficha arkitectonica explicita) |
| Parametros totales | 27.320.697.856 |
| Parametros activos | No disponible (no se especifica si es MoE) |
| Longitud de contexto | 131.072 tokens (32.768 tokens de presupuesto de razonamiento) |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0 (solo K-quants lineales de anchura par) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF v3 (safetensors en el modelo base) |

## Arquitectura y entrenamiento
No se detalla en la información proporcionada la arquitectura interna del modelo base Qwen/Qwen3.8-27B (si es un transformer denso, MoE o híbrido). Los metadatos GGUF indican que se emplean tensores F32 para norms, routers y SSM, lo que sugiere, aunque no confirma, la presencia de componentes de tipo SSM o de enrutado. El número total de parámetros es de 27.320.697.856.

La parte diferencial de este repositorio no es el entrenamiento, sino el pipeline de cuantización en cuatro niveles (Tier-1 a Tier-4). Las variantes publicadas pertenecen a dos niveles:

- Tier-1 (Pascal Requant Only): conversión lineal directa a formatos K-quant compatibles con sm_61, sin imatrix ni adaptadores. Aplicado a `qwen38_27b-pascal-Q4_K_M.gguf` (14,94 GiB) y `qwen38_27b-pascal-Q6_K.gguf` (21,18 GiB).
- Tier-3 (FP64 I-Matrix + QDoRA -> Pascal Requant): calibración imatrix en FP64, entrenamiento de adaptador QDoRA de 250 pasos, fusión exacta en FP64 y recuantización en una sola pasada. Aplicado a `qwen3.8-27b-PF-Q4_K_M.gguf` (16,72 GiB) y `qwen3.8-27b-PF-Q8_0.gguf` (27,05 GiB).

La calibración imatrix se realizó sobre un corpus de unos 630K tokens denominado `imatrix_pascal_coding.txt`, compuesto por un 40 % de código Python/C++17/CUDA sm_61, un 25 % de tool calls/JSON, un 20 % de matemáticas y razonamiento y un 15 % de prosa. La model card indica explícitamente que no se aplicó entrenamiento con gradientes al modelo base (`do_lora = False`), por lo que los pesos subyacentes no se modifican más allá del proceso de cuantización y fusión de los adaptadores QDoRA.

## Capacidades
- Generación de texto conversacional, con dominio del razonamiento extendido cuando se activa el interruptor `enable_thinking`.
- Razonamiento matemático y de varios pasos, según el presupuesto de 32.768 tokens declarado.
- Generación de código, con calibración específica para Python, C++17 y CUDA sm_61.
- Soporte de tool calling y emisión de JSON estructurado (el corpus de calibración incluye un 25 % de tool calls y JSON).
- Compatible con endpoints estándar (`endpoints_compatible` en los tags del Hub), lo que facilita su integración en servidores tipo llama.cpp o vLLM con interfaz OpenAI.
- Modo de razonamiento conmutable mediante `enable_thinking`.
- Capacidades de idioma no documentadas en la información disponible.
- No se documentan capacidades de visión, audio ni multimodalidad.

## Casos de uso
- Asistente de programación en equipos con GPU Pascal: ejecución local de Qwen3.8-27B en Q4_K_M sobre una GTX 1080 Ti o Tesla P40 usando llama.cpp con la recuantización Tier-3, aprovechando la calibración en código para mantener la precisión en tareas de autocompletado y refactorización.
- Sustitución de servidores de inferencia obsoletos: emplazamiento en estaciones con drivers 580 LTS y CUDA 12.6-12.9 para servir un modelo de 27B sin necesidad de migrar a Ampere o Hopper.
- Automatización de flujos con tool calling: la emisión de JSON y tool calls calibrada permite integrar el modelo en agentes locales que llaman a APIs o ejecutan herramientas, usando la variante Q8_0 cuando la VRAM lo permita (27,05 GiB).
- Razonamiento multi-paso con modo thinking activado: el presupuesto de 32.768 tokens de razonamiento se adapta a análisis de problemas técnicos, depuración de errores complejos o resolución de ejercicios matemáticos.
- Procesamiento de documentos extensos: la ventana de 131.072 tokens permite resumir o hacer preguntas sobre informes largos en un único contexto, en la variante Q4_K_M de 16,72 GiB para GPUs de 24 GB o en despliegue partido en dos GPU.
- Investigación reproducible sobre cuantización: el repositorio cuenta con auditoría `pascal_gguf_audit.py` y checksums SHA256 que permiten validar la integridad de la cuantización, útil en laboratorios que estudian el impacto de imatrix y adaptadores DoRA/QDoRA en modelos grandes.
- Despliegue en CPU con AVX1+F16C: la model card menciona soporte para estaciones con microarquitectura Ivy Bridge sin AVX2 ni BMI2, lo que abre la puerta a servidores antiguos con 24-48 GB de RAM para tareas de baja concurrencia.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni comparativas numéricas contra otros modelos; únicamente aporta datos de tamaño de fichero y auditoría de tensores permitidos.

## Requisitos de hardware
- VRAM estimada: Q4_K_M de 14,94 GiB (Tier-1) o 16,72 GiB (Tier-3) permite ejecución en una GPU de 24 GB con margen para el contexto; Q6_K de 21,18 GiB requiere al menos 24 GB libres; Q8_0 de 27,05 GiB requiere GPUs de 32 GB o más, o reparto entre dos tarjetas.
- GPUs recomendadas: Tesla P40 (24 GB), Quadro P6000 (24 GB), GTX 1080 Ti (11 GB, solo con Q4 de menor contexto o reparto), GTX 1070/1080 (8 GB, insuficiente para Q4 completo), Quadro P5000 (16 GB), Quadro P2000/P2200 y GT 1030 (solo para modelos muy pequeños o contexto reducido).
- Uso en GPU de consumo: parcialmente compatible con GTX 1080 Ti mediante Q4_K_M con ventana reducida; no cabe un Q4_K_M completo en 11 GB.
- Opciones de despliegue: llama.cpp (principal, por ser formato GGUF con tensores compatibles sm_61), servidores compatibles con endpoints OpenAI; no se menciona vLLM, Ollama, TGI ni TensorRT-LLM.
- Requisitos de software: driver NVIDIA 580 LTS o `nvdriver` P2P, CUDA 12.6-12.9 (inferior a 13.0), GGUF v3 estándar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| Qwen3.8-27B-Pascal-GP102-GGUF | 27,3 B | 131.072 tokens | Apache 2.0 | GGUF en Hugging Face | Sin benchmarks publicados |
| Qwen/Qwen3.8-27B (base) | 27,3 B | No disponible en la informacion | Apache 2.0 | Hugging Face | No disponible en la informacion |
| Otras cuantizaciones GGUF del mismo tier (Ampere/Hopper) | 27,3 B | 131.072 tokens | Apache 2.0 | GGUF, tipicamente | No disponible en la informacion |

No se dispone de comparativas numéricas con modelos de 27B alternativos (Llama, Mistral, Gemma) en la información proporcionada; la ficha se limita a señalar que el modelo base es Qwen/Qwen3.8-27B y que la diferencia principal frente a otras cuantizaciones es el pipeline de recuantización orientado a sm_61 con auditoría de tensores prohibidos.

## Limitaciones y advertencias
- Riesgo de alucinación inherente a los modelos de lenguajes de 27B; no se han publicado evaluaciones de fidelidad.
- Sesgos de idioma: no hay información sobre cobertura multilingüe ni de sesgos culturales o de dominio.
- La model card declara que no se aplicó entrenamiento con gradientes al modelo base, pero los adaptadores QDoRA (250 pasos) sí introducen modificaciones; en Tier-3 existe el riesgo, aunque mitigado, de deriva de comportamiento frente al modelo original.
- Restricción de software: funciona con CUDA 12.6-12.9 y driver 580 LTS; versiones más recientes de CUDA (13.0 o superiores) no están soportadas según la model card.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales conocidas, pero debe verificarse la compatibilidad con el modelo base Qwen/Qwen3.8-27B (la model card declara Apache 2.0 tanto para el derivado como para el base).
- Los formatos prohibidos en la auditoría (BF16, F16, IQ*, Q3_K, Q5_K, MXFP4) no se distribuyen; usuarios que necesiten mayor precisión que Q8_0 o formatos IQ no encontrarán esa variante en este repositorio.
- Algunos archivos proceden de un pipeline Tier-1 (sin imatrix ni QDoRA) y otros Tier-3; la calidad de cuantización puede diferir y la model card no cuantifica esa diferencia.
- El tamaño del repositorio (85,8 GB) implica una descarga considerable y espacio en disco más allá de la VRAM necesaria.
- Compatibilidad P2P entre GPUs: requiere `nvdriver` P2P o driver 580 LTS con la configuración adecuada.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Beer-Gut-Boomer/Qwen3.8-27B-Pascal-GP102-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Guía y buscador de arquitectura sm_61: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/index.html
- Pipeline FP64: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/training.html
- Colección Pascal Factory GP102 Flagship Tier: https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-gp102-flagship-tier-1148-gb-6b28a1b89c724b64abd44f31
- Colección completa sm_61: https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-by-beer-gut-boomer-complete-sm-61-suite-6b201cb3437f5c528d392120
- Espacio de auditoría `pascal_gguf_audit.py`: https://huggingface.co/spaces/Beer-Gut-Boomer/Pascal-sm61-Architecture-Guide
