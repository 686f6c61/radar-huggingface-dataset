# Birdlex/Qwen4-35B-A3B-CyberSec-Agent-v1-MLX-4bit

## Resumen

Qwen4-35B-A3B-CyberSec-Agent-v1-MLX-4bit es un ajuste fino especializado en ciberseguridad y agentes autónomos de pentesting, publicado por el usuario Birdlex sobre el modelo base `dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4`, que a su vez deriva de `Qwen/Qwen4-35B-A3B`. Se trata de un modelo de arquitectura MoE (Mezcla de Expertos) con 35.000 millones de parámetros totales y 3.000 millones activos por token, lo que permite ejecutar un modelo de gran capacidad con un coste computacional reducido por inferencia.

La versión publicada en este repositorio es una cuantización mixta de 4 bits (`4.841 bpw`) en formato MLX, diseñada específicamente para Apple Silicon y ejecutable con `mlx-lm`. El ajuste fino se realizó con entrenamiento 100 % on-policy y LoRA en BF16 puro sobre las capas de atención y expertos compartidos, preservando las capacidades nativas del modelo base: contexto de 1 millón de tokens, modo de razonamiento multinivel (`off / low / high / xhigh`), codificador de visión, decodificación especulativa MTP y soporte multilingüe en ocho idiomas.

Su relevancia radica en que aborda fallos concretos de los modelos MoE sin censura en flujos agénticos de ciberseguridad: bucles repetitivos de comandos, JSON malformado en llamadas a herramientas, omisión de bloques de razonamiento y rechazos implícitos durante tareas autorizadas de seguridad ofensiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mezcla de Expertos) tipo transformer, con encoder de visión, cabeza MTP de decodificación especulativa y conexiones hiper-conexión |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | MLX 4-bit mixto (`4.841 bpw`, `affine, g64`): capas ajustadas y embeddings en 8-bit, router/visión/hiper-conexión en BF16, expertos MoE y tablas PLE en 4-bit |
| Idiomas soportados | Inglés, chino, japonés, coreano, alemán, francés, español y multilingüe |
| Licencia | `dealignai-community-v0.3` (licencia "other" con nombre propio) |
| Formato de pesos | MLX safetensors (7 shards), 34 GB en total |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen4-35B-A3B`, un backbone MoE de 35B parámetros totales con 3B activos por token, que incluye 40 expertos enrutados de 256 dimensiones, tablas PLE (Parameter-Lite Embeddings) de 38 GB, un codificador de visión y una cabeza MTP para decodificación especulativa. La cuantización MLX-4bit protege a 8 bits las 250 capas ajustadas (`linear_attn`, `self_attn`, `shared_expert`) más `embed_tokens` y `lm_head` (322 capas en total), mantiene en BF16 el router, la visión y las hiper-conexiones, y comprime a 4 bits los expertos MoE y las tablas PLE.

El ajuste fino se realizó con entrenamiento 100 % on-policy y LoRA en BF16 puro, restringido exclusivamente a capas de atención y expertos compartidos, con un desplazamiento relativo medio de pesos de solo el 0,0084 % en `self_attn.o_proj`. El router, la visión, la cabeza MTP, las tablas PLE y todos los expertos enrutados permanecen sin modificar. El entrenamiento se centró en cuatro ejes: estabilidad de llamadas a herramientas en conversaciones multi-turno con retención de cadena de pensamiento, pentesting autónomo con encadenamiento de exploits multi-paso, reducción de disclaimers y autocensura dentro de los bloques de razonamiento, y preservación de capacidades generales mediante el entrenamiento on-policy.

## Capacidades

- Generación de texto, razonamiento multinivel (`off / low / high / xhigh`), código y matemáticas.
- Capacidades de visión: el pipeline es `image-text-to-text` y el codificador de visión se conserva en BF16.
- Soporte de tool calling y function calling, con énfasis en esquemas JSON válidos y recuperación ante errores de herramienta.
- Soporte de agentes y razonamiento multi-paso, con encadenamiento de exploits y verificación de PoCs.
- Capacidades multilingües en inglés, chino, japonés, coreano, alemán, francés y español.
- Modo de razonamiento con etiquetas think y decodificación especulativa MTP.
- Especialización en ciberseguridad: reconocimiento black-box, auditoría white-box, pentesting autónomo y red-team.
- Compatibilidad con `DFlash2` y con el motor Strata.
- Modelo sin censura, orientado a flujos de seguridad autorizados.

## Casos de uso

- Pentesting autónomo en entornos autorizados: el modelo puede ejecutar reconocimiento black-box, auditar código fuente y rutas tras una filtración (por ejemplo, `.git`), verificar PoCs con scripts y encadenar exploits entre múltiples endpoints. Su contexto de 1M tokens permite mantener el estado completo de una auditoría larga sin truncar.
- Agentes de seguridad en pipelines CI/CD: integrado como agente con tool calling, puede analizar hallazgos de escáneres, generar parches o pruebas de regresión y validar que las llamadas a herramientas devuelvan JSON bien formado gracias al ajuste específico en estabilidad de esquemas.
- Automatización de red-team en laboratorios: el modelo reduce disclaimers y autocensura dentro de los bloques de razonamiento, lo que agiliza flujos de análisis técnico directo en entornos controlados.
- Asistente de auditoría de superficies de ataque de IA/MCP: cubre específicamente superficies de ataque de IA y MCP, además de SSRF, XXE, inyección y fallos criptográficos o de protocolo.
- Análisis multimodal de capturas y diagramas: al conservar el codificador de visión, puede interpretar capturas de pantalla de interfaces, diagramas de red o resultados de herramientas gráficas dentro de un flujo de auditoría.
- Atención al cliente o soporte técnico multilingüe en seguridad: con ocho idiomas y contexto de 1M tokens, puede gestionar conversaciones multi-turno con historial extenso en español, inglés, chino, japonés, coreano, alemán o francés.
- Despliegue local en Apple Silicon para investigación: la cuantización MLX-4bit permite ejecutar el modelo en Macs con 48 GB o más de memoria unificada, útil para investigadores que necesitan probar agentes de seguridad sin infraestructura GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 34 GB en disco (32 GiB, 7 shards); pico de carga medido de 36,4 GB en Apple Silicon.
- Hardware recomendado para esta versión MLX: Apple Silicon Mac con 48 GB o más de memoria unificada.
- No cabe en GPU consumer de 24 GB en esta versión MLX; para GPUs consumer se ofrece la variante GGUF (backbone Q4_K_M de 22 GB más PLE Q8_0 de 22 GB offloadable a RAM del sistema y mmproj BF16 de 903 MB), pensada para una GPU de 24 GB más 32 GB de RAM (RTX 3090, 4090, 5090).
- Otras variantes de la familia: NVFP4 (48 GB) para Blackwell (DGX Spark GB10, RTX PRO 6000 96 GB, B200, 2× RTX 5090) y A100 80 GB vía Marlin W4A16; Strata (24,87 GB en Balanced-v3, 28,08 GB en Ultra) para GPUs NVIDIA/AMD/Intel de 24–32 GB y AMD Strix Halo.
- Opciones de despliegue: `mlx-lm` para esta versión; `llama.cpp` / LM Studio para GGUF; SGLang para NVFP4 con contexto de 1M; Strata Engine (`strata-q4-lite`) para la versión Strata.
- Rendimiento medido en otras variantes: 73,5 tok/s en DGX Spark GB10 con CUDA y offload de PLE a CPU (GGUF); 67–87 tok/s con MTP en Strata Engine sobre DGX Spark GB10. No hay cifras de throughput publicadas para esta versión MLX-4bit.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-CyberSec-Agent-v1-MLX-4bit (este) | 35B totales / 3B activos | 1M | `dealignai-community-v0.3` | MLX safetensors, 34 GB | Especializado en ciberseguridad, Apple Silicon |
| Qwen4-35B-A3B-CyberSec-Agent-v1-NVFP4 | 35B totales / 3B activos | 1M | `dealignai-community-v0.3` | NVFP4, 48 GB | Misma familia, orientado a servidores y Blackwell |
| Qwen4-35B-A3B-CyberSec-Agent-v1-GGUF | 35B totales / 3B activos | 1M | `dealignai-community-v0.3` | GGUF Q4_K_M, 22 GB + PLE | Misma familia, GPUs consumer de 24 GB |
| Qwen4-35B-A3B-CyberSec-Agent-v1-Strata | 35B totales / 3B activos | 1M | `dealignai-community-v0.3` | `.strata v1.2`, 24,87–28,08 GB | Misma familia, motor Strata |
| dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4 (base) | 35B totales / 3B activos | 1M | no disponible en la informacion proporcionada | NVFP4 | Modelo base sin ajuste de ciberseguridad |

No se dispone de datos de benchmarks que permitan comparar el rendimiento numérico frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- Modelo sin censura: puede generar contenido ofensivo o técnicamente sensible; su uso debe restringirse a entornos autorizados y con supervisión.
- Riesgo de alucinación en detalles técnicos de exploits, rutas de ataque o resultados de herramientas; conviene validar las salidas antes de actuar sobre ellas.
- La licencia `dealignai-community-v0.3` es una licencia comunitaria con condiciones propias; es necesario revisar el archivo `LICENSE` antes de cualquier uso comercial.
- El contexto de 1M tokens es nominal; el rendimiento efectivo en ventanas muy largas puede degradarse y el coste de memoria crece con el historial.
- Esta versión MLX-4bit está orientada a Apple Silicon; no es directamente ejecutable en CUDA sin usar las variantes NVFP4, GGUF o Strata.
- La cuantización a 4 bits de los expertos MoE y las tablas PLE puede introducir pérdida de precisión frente al checkpoint BF16 original.
- El ajuste LoRA se restringió a atención y expertos compartidos; las capacidades de visión, router y MTP no fueron reentrenadas, por lo que su comportamiento en tareas de seguridad multimodal depende del modelo base.
- No hay resultados de benchmarks publicados en la información disponible, por lo que no se puede verificar empíricamente la mejora frente al modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Birdlex/Qwen4-35B-A3B-CyberSec-Agent-v1-MLX-4bit
- Variante NVFP4: https://huggingface.co/Birdlex/Qwen4-35B-A3B-CyberSec-Agent-v1-NVFP4
- Variante GGUF: https://huggingface.co/Birdlex/Qwen4-35B-A3B-CyberSec-Agent-v1-GGUF
- Variante Strata: https://huggingface.co/Birdlex/Qwen4-35B-A3B-CyberSec-Agent-v1-Strata
- Modelo base: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4
- Motor Strata: https://github.com/Niko1221/Strata
