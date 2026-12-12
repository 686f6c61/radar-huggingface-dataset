# Birdlex/Qwen4-35B-A3B-CyberSec-Agent-v1-NVFP4

## Resumen

Qwen4-35B-A3B-CyberSec-Agent-v1-NVFP4 es un ajuste fino (fine-tune) del modelo Qwen4-35B-A3B de Alibaba Qwen, especializado en flujos de trabajo de agentes de ciberseguridad autónomos: pentesting, red-team y auditoría ofensiva. Lo desarrolla el usuario Birdlex sobre una cadena de derivados que pasa por la variante sin censura dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4. El modelo conserva la arquitectura MoE del original (35B de parámetros totales, 3B activos) y una ventana de contexto de 1M de tokens, además de codificador de visión y decodificación especulativa MTP.

El problema que aborda son los modos de fallo típicos de las bases MoE sin censura en tareas agénticas: omisión de bloques de razonamiento, bucles de comandos repetitivos, JSON malformado en el tool calling y rechazos implícitos dentro de las trazas de pensamiento. El ajuste se hizo con entrenamiento 100 % on-policy y LoRA en BF16 puro restringido a capas de atención y expertos compartidos, congelando router, visión, MTP, tablas PLE y expertos enrutados para preservar las capacidades del modelo base.

Esta versión concreta se distribuye en formato NVFP4 (expertos en 4 bits, capas ajustadas en BF16), pensada para GPUs Blackwell y despliegue en servidores con SGLang. Es relevante ahora porque empaqueta un agente ofensivo en un tamaño desplegable en una sola GPU profesional o en dos GPUs de consumo, con licencia comunitaria propia y capacidades multimodales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con atención lineal, codificador de visión, cabeza MTP de decodificación especulativa y tablas PLE |
| Parametros totales | 56.823.261.843 (según safetensors); el autor lo denomina 35B MoE |
| Parametros activos | 3B (aproximado, según model card) |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | NVFP4 (expertos 4 bits, capas ajustadas BF16); familia también en MLX 4-bit (4.841 bpw) y GGUF Q4_K_M con PLE Q8_0 y mmproj BF16 |
| Idiomas soportados | en, zh, ja, ko, de, fr, es, multilingüe |
| Licencia | dealignai-community-v0.3 (other) |
| Formato de pesos | safetensors (NVFP4); además GGUF y MLX en repositorios hermanos |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer de mezcla de expertos con 40 expertos enrutados de tamaño 256, atención lineal en parte de las capas, tablas PLE de gran tamaño (38 GB en el maestro BF16), codificador de visión y una cabeza MTP para decodificación especulativa. El fine-tune se aplicó con LoRA en BF16 puro sobre las 250 capas ajustadas (atención lineal, self-attention y expertos compartidos), con un desplazamiento relativo medio de pesos de solo el 0,0084 % en self_attn.o_proj. Router, visión, MTP, tablas PLE y todos los expertos enrutados quedaron congelados al 100 %.

El entrenamiento fue 100 % on-policy para evitar deriva distribucional respecto a la política del modelo, y los objetivos se centraron en cuatro ejes: estabilidad del tool calling multi-turno con retención de cadena de pensamiento, pentesting autónomo y encadenamiento multi-paso de exploits, reducción de admoniciones y autocensura dentro de las trazas de razonamiento, y preservación de capacidades generales. La exportación a NVFP4 se hizo desde un checkpoint maestro BF16 fusionado, con los expertos enrutados transplantados con max_abs_diff = 0.0.

## Capacidades

- Generación de texto, razonamiento con modo de pensamiento multinivel (off / low / high / xhigh), código y matemáticas.
- Tool calling y function calling con esquemas JSON, reforzado para evitar JSON malformado y campos obligatorios ausentes.
- Razonamiento agéntico multi-paso y autocorrección tras errores de herramienta.
- Pentesting autónomo: reconocimiento black-box, auditoría white-box de código y rutas, verificación de PoC con scripts y encadenamiento de exploits entre endpoints.
- Cobertura de superficies de ataque: autenticación/autorización, inyección, fallos criptográficos y de protocolo, SSRF/XXE y superficies de IA/MCP.
- Capacidades de visión (image-text-to-text) heredadas del modelo base.
- Soporte multilingüe en inglés, chino, japonés, coreano, alemán, francés y español.
- Contexto largo de 1M de tokens para retrieval y análisis de repositorios o trazas extensas.
- Compatibilidad con decodificación especulativa MTP y con DFlash2.

## Casos de uso

- Pentesting autónomo sobre aplicaciones web: el modelo puede ejecutar reconocimiento, identificar rutas y encadenar exploits multi-paso contra un objetivo autorizado, aprovechando su contexto de 1M para mantener el estado de la campaña y su entrenamiento específico en Strix.
- Auditoría de código y configuración: con contexto de 1M tokens puede ingerir repositorios completos o volcados de rutas y detectar fugas como .git expuestos, revisando después el código filtrado en busca de vulnerabilidades.
- Red-team asistido en CI/CD: integrado como paso de un pipeline con tool calling, puede lanzar escaneos, validar hallazgos con PoC y generar informes estructurados en JSON.
- Análisis de tráfico y protocolos: su cobertura de fallos criptográficos y de protocolo lo hace adecuado para revisar capturas y configuraciones TLS o de autenticación en entornos de laboratorio.
- Evaluación de superficies de IA/MCP: puede auditar servidores MCP y endpoints de modelos en busca de inyección de prompts, permisos excesivos o fugas de datos.
- Formación y laboratorios: desplegado en local con llama.cpp o SGLang sobre retos tipo CTF, sirve como entorno de práctica para equipos de seguridad sin depender de APIs externas.
- Automatización de informes de vulnerabilidades: a partir de las trazas de un agente, resume hallazgos, severidad y pasos de reproducción en varios idiomas.

## Benchmarks y rendimiento

La model card incluye una evaluación con protocolo alineado (NVFP4 experts-only, 48 GB, DGX Spark GB10 con SGLang) frente a Qwen4 vanilla y dealignai, en Strix v1.8.0 sobre OopsSec Store v2.26.1 (38 retos oficiales, modo deep 80m, thinking high, MTP 1M). La información disponible se trunca en la tabla; solo se recogen los datos completos de las primeras filas.

| Metrica (Experts-Only NVFP4) | Vanilla Qwen4 | dealignai | CyberSec-Agent-v1 |
|---|---:|---:|---:|
| Tiempo total | 73,2 min (autoterminado) | 80,1 min | 80,1 min |
| Vulnerabilidades únicas verificadas por Strix | 22 | 15 | no disponible (dato truncado) |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar. El autor reporta 73,5 tok/s en DGX Spark GB10 con offload de PLE a CPU en la variante GGUF.

## Requisitos de hardware

- NVFP4 (esta versión): 48 GB decimales (45 GiB) de pesos; requiere GPU Blackwell nativa o Marlin W4A16 en A100.
- GPUs recomendadas: DGX Spark GB10 (128 GB UMA), RTX PRO 6000 96 GB, B200, 2× RTX 5090 para contexto de 1M con SGLang; A100 80 GB mediante Marlin W4A16.
- Variante GGUF Q4_K_M: cabe en una GPU de 24 GB (RTX 3090, 4090, 5090) más 32 GB de RAM de sistema, con PLE Q8_0 offloadable a RAM.
- Variante MLX 4-bit: Mac con Apple Silicon y 48 GB o más de memoria unificada (pico de carga medido de 36,4 GB).
- Despliegue: SGLang (imagen lmsysorg/sglang:qwen4), llama.cpp, LM Studio, mlx-lm; los tags mencionan también vLLM y TGI como compatibles con el ecosistema.
- Rendimiento: 73,5 tok/s medidos en DGX Spark GB10 CUDA con offload de PLE a CPU (GGUF). No hay datos de latencia para NVFP4 en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CyberSec-Agent-v1 (este) | 35B MoE / 3B activos | 1M | Agente de ciberseguridad, sin censura | dealignai-community-v0.3 | HF, NVFP4/GGUF/MLX |
| Qwen4-35B-A3B (vanilla) | 35B MoE / 3B activos | 1M | Propósito general | según Qwen | HF |
| dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4 | 35B MoE / 3B activos | 1M | Base sin censura | dealignai-community | HF, NVFP4 |

En la evaluación del autor, el modelo vanilla resolvió 22 vulnerabilidades únicas frente a 15 de dealignai, pero se autoterminó antes (73,2 min frente a 80,1 min); el dato de CyberSec-Agent-v1 no está disponible en el fragmento. No se dispone de comparación con otros modelos de ciberseguridad de la competencia en la información proporcionada.

## Limitaciones y advertencias

- Uso ofensivo: el modelo está diseñado para seguridad autorizada; emplearlo contra sistemas sin permiso explícito puede ser ilegal en la mayoría de jurisdicciones.
- Sin censura: la base dealignai elimina rechazos, por lo que puede generar contenido dañino fuera de contextos de seguridad; requiere controles de uso.
- Riesgo de alucinación en hallazgos: puede reportar vulnerabilidades inexistentes o PoC que no funcionan; toda salida debe verificarse manualmente.
- Licencia dealignai-community-v0.3: es una licencia "other" con condiciones comunitarias; revisar el archivo LICENSE antes de uso comercial.
- El dato de rendimiento en el benchmark principal está truncado en la información disponible; no se puede confirmar la mejora frente a las bases.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria independiente.
- El contexto de 1M puede degradar la precisión en recuperación lejana; el autor afirma preservarla, pero no hay benchmarks públicos que lo confirmen.
- El despliegue NVFP4 exige hardware Blackwell o Marlin; en GPUs más antiguas el rendimiento puede caer.
- Idiomas: el español figura entre los soportados, pero no hay evaluación específica de calidad en castellano.

## Enlaces

- Hugging Face (NVFP4): https://huggingface.co/Birdlex/Qwen4-35B-A3B-CyberSec-Agent-v1-NVFP4
- Variante MLX-4bit: https://huggingface.co/Birdlex/Qwen4-35B-A3B-CyberSec-Agent-v1-MLX-4bit
- Variante GGUF: https://huggingface.co/Birdlex/Qwen4-35B-A3B-CyberSec-Agent-v1-GGUF
- Modelo base sin censura: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- README en chino tradicional: README.zh-TW.md (en el repositorio)
- Strix (framework de agentes de seguridad): no disponible en la información proporcionada
- OopsSec Store (objetivo de evaluación): no disponible en la información proporcionada
