# Birdlex/Qwen4-35B-A3B-CyberSec-Agent-v1-GGUF

## Resumen

Qwen4-35B-A3B-CyberSec-Agent-v1 es un ajuste fino (fine-tune) especializado en ciberseguridad ofensiva y agentes autónomos, desarrollado por el usuario Birdlex sobre el modelo base `dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4`, que a su vez deriva del `Qwen/Qwen4-35B-A3B` de Alibaba. El modelo está pensado para flujos de trabajo de pentesting autónomo, auditoría de código y encadenamiento multi-paso de exploits, y se distribuye en este repositorio exclusivamente en formato GGUF para su uso en GPUs de consumo.

La arquitectura subyacente es un transformer de mezcla de expertos (MoE) con 35B parámetros totales y aproximadamente 3B activos por token, heredando del base una ventana de contexto de 1M tokens, un cabezal de decodificación especulativa MTP (multi-token prediction), codificador de visión y modo de razonamiento multinivel (off / low / high / xhigh). El ajuste se realizó con LoRA en BF16 puro y entrenamiento 100% on-policy, congelando router, visión, MTP y todos los expertos enrutados para preservar las capacidades originales.

La relevancia del modelo radica en que ataca fallos concretos observados en agentes de ciberseguridad sobre bases sin censura: bucles de comandos repetitivos, JSON malformado en llamadas a herramientas, omisión de bloques de razonamiento y rechazos implícitos dentro del propio razonamiento. Según la model card, en la evaluación con Strix v1.8.0 sobre el entorno OopsSec Store v2.26.1 detectó 29 vulnerabilidades únicas verificadas frente a 22 del Qwen4 vanilla y 15 del modelo `dealignai`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atención lineal, cabezal MTP de decodificación especulativa y codificador de visión |
| Parametros totales | 35B (según model card); el checkpoint safetensors reporta 20.480.458.752 parámetros |
| Parametros activos | Aproximadamente 3B por token (denominación A3B) |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | GGUF Q4_K_M para el backbone, PLE en Q8_0 independiente, mmproj en BF16; la familia incluye también NVFP4 y MLX-4bit (4.841 bpw) en otros repositorios |
| Idiomas soportados | en, zh, ja, ko, de, fr, es, multilingüe |
| Licencia | dealignai-community-v0.3 (etiquetada como "other") |
| Formato de pesos | GGUF (backbone Q4_K_M + PLE Q8_0 + mmproj BF16); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE del Qwen4-35B-A3B: 35B parámetros totales con unos 3B activos por token, atención lineal en determinadas capas, un cabezal MTP para decodificación especulativa y un codificador de visión que se conserva en el ajuste. La model card menciona también compatibilidad con DFlash2 y con el stack de despliegue SGLang, llama.cpp y MLX.

El ajuste fino se realizó con LoRA en BF16 puro y entrenamiento 100% on-policy sobre el checkpoint `dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4`. Las actualizaciones se restringieron exclusivamente a capas de atención y al experto compartido, con un desplazamiento relativo medio de pesos de 0,0084% en `self_attn.o_proj`. Router, visión, MTP, las tablas PLE de 38 GB y todos los expertos enrutados permanecieron congelados al 100%. El objetivo declarado del entrenamiento fue corregir cuatro fallos típicos de agentes sobre bases sin censura: inestabilidad en tool calling multi-turno, pérdida de la cadena de razonamiento, bucles de comandos y JSON malformado, además de reducir los rechazos implícitos y las advertencias moralizantes dentro del razonamiento.

## Capacidades

- Generación de texto y razonamiento multinivel con modos off, low, high y xhigh.
- Razonamiento agéntico multi-paso con retención de la cadena de pensamiento (etiquetas think) entre llamadas a herramientas.
- Tool calling y function calling con esquemas JSON, reforzado para evitar JSON malformado y campos obligatorios ausentes.
- Pentesting autónomo: reconocimiento black-box, auditoría white-box de código y rutas, verificación de PoC con scripts y encadenamiento multi-paso de exploits.
- Cobertura de superficies de ataque: autenticación y autorización, inyección, fallos criptográficos y de protocolo, SSRF/XXE y superficies de IA/MCP.
- Capacidades de visión conservadas a través del codificador original (mmproj en BF16).
- Soporte multilingüe en inglés, chino, japonés, coreano, alemán, francés y español.
- Autocorrección y convergencia tras errores de herramientas.
- Decodificación especulativa nativa mediante cabezal MTP.

## Casos de uso

- Pentesting autónomo con Strix: el modelo se integra como backend del SDK de Strix v1.8.0 para ejecutar campañas de reconocimiento y explotación sobre entornos de práctica como OopsSec Store, aprovechando su ventana de 1M tokens para mantener el estado de la campaña completa.
- Auditoría de código tras fuga de fuentes: dado un repositorio expuesto (por ejemplo, un `.git` filtrado), el modelo recorre rutas y ficheros para localizar vulnerabilidades de autorización e inyección, apoyándose en su contexto largo para analizar el árbol completo sin truncar.
- Verificación de PoC en CI/CD de seguridad: el modelo genera y ejecuta scripts de prueba de concepto contra endpoints concretos, y su entrenamiento en tool calling estable reduce los fallos de parseo en pipelines automatizados.
- Análisis de superficies de ataque de IA/MCP: auditoría de servidores MCP y endpoints de modelos para detectar exposiciones de herramientas y fallos de autorización, una superficie que la model card incluye explícitamente en el entrenamiento.
- Red team asistido en entornos autorizados: generación de cadenas de explotación documentadas y reproducibles para informes, con menos advertencias moralizantes que interfieran en el flujo técnico.
- Análisis de imágenes en contexto de seguridad: gracias al codificador de visión conservado, el modelo puede interpretar capturas de paneles de administración, diagramas de red o salidas de herramientas gráficas dentro de una sesión de auditoría.
- Despliegue local en estación de trabajo: con el GGUF Q4_K_M (22 GB) más PLE en RAM del sistema, cabe en una única GPU de 24 GB, lo que permite usar el modelo en entornos air-gapped sin enviar datos de auditoría a la nube.

## Benchmarks y rendimiento

La model card reporta una única evaluación, realizada en la variante Experts-Only NVFP4 (48 GB) sobre una NVIDIA DGX Spark GB10 con SGLang, usando Strix v1.8.0 contra OopsSec Store v2.26.1 (38 retos oficiales, configuración deep 80m / high / MTP nativo 1M). No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

| Métrica (Experts-Only NVFP4) | Vanilla Qwen4 | dealignai | CyberSec-Agent-v1 |
|---|---:|---:|---:|
| Tiempo total transcurrido | 73,2 min (auto-terminado) | 80,1 min | 80,1 min |
| Vulnerabilidades únicas verificadas por Strix (deduplicadas) | 22 | 15 | 29 |

Además, la model card indica un throughput medido de 73,5 tok/s en DGX Spark GB10 con CUDA y offload de PLE a CPU.

## Requisitos de hardware

- VRAM para el GGUF de este repositorio: backbone Q4_K_M de 22 GB (21 GiB) más mmproj de 903 MB (862 MiB); las tablas PLE Q8_0 de 22 GB (21 GiB) pueden descargarse a RAM del sistema.
- Configuración mínima indicada: una GPU de 24 GB de VRAM (RTX 3090, 4090 o 5090) más 32 GB de RAM del sistema.
- Variante NVFP4 (otro repositorio): 48 GB (45 GiB), orientada a DGX Spark GB10 con 128 GB de memoria unificada, RTX PRO 6000 de 96 GB, B200, 2× RTX 5090 con SGLang a 1M de contexto; A100 80 GB compatible vía Marlin W4A16.
- Variante MLX-4bit (otro repositorio): 34 GB (32 GiB en 7 shards), para Apple Silicon con 48 GB o más de memoria unificada; pico de carga medido de 36,4 GB.
- Opciones de despliegue: llama.cpp y LM Studio para el GGUF; SGLang para NVFP4; mlx-lm para la variante MLX.
- Rendimiento medido: 73,5 tok/s en DGX Spark GB10 con offload de PLE a CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Resultado en Strix (vulns únicas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CyberSec-Agent-v1 (este) | 35B totales / ~3B activos | 1M | 29 | dealignai-community-v0.3 | GGUF, NVFP4, MLX-4bit |
| Qwen4-35B-A3B vanilla | 35B totales / ~3B activos | 1M | 22 | licencia Qwen (no detallada aquí) | safetensors y derivados |
| dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4 | 35B totales / ~3B activos | 1M | 15 | no disponible | NVFP4 |

La comparación se limita a los tres modelos evaluados en la model card; no se dispone de datos frente a otros agentes de ciberseguridad de la competencia.

## Limitaciones y advertencias

- El modelo está entrenado para reducir rechazos y advertencias en flujos de seguridad; su uso fuera de entornos autorizados puede tener implicaciones legales graves. La responsabilidad de un uso ético y conforme a la ley recae enteramente en el usuario.
- La licencia dealignai-community-v0.3 es una licencia comunitaria "other"; conviene revisar el fichero LICENSE antes de cualquier uso comercial, ya que las condiciones no se detallan en la información disponible.
- Solo se ha publicado una evaluación, centrada en pentesting con Strix sobre un entorno de práctica; no hay datos de benchmarks generales (MMLU, HumanEval, GSM8K) que permitan estimar la degradación de capacidades generales.
- El ajuste congela router y expertos, pero la base es un modelo sin censura; persiste el riesgo de alucinación en la identificación de vulnerabilidades y de falsos positivos en informes de auditoría.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; no hay validación independiente de los resultados reportados por el autor.
- La ventana de 1M tokens en la práctica depende del runtime y del hardware; en configuraciones GGUF con offload de PLE el contexto efectivo puede verse limitado por la RAM disponible.
- No se detalla la composición del dataset de entrenamiento ni el número de tokens utilizados, lo que dificulta evaluar la cobertura real de las superficies de ataque mencionadas.
- El soporte multilingüe se hereda del base; no hay evaluación específica del rendimiento en español para tareas de ciberseguridad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Birdlex/Qwen4-35B-A3B-CyberSec-Agent-v1-GGUF
- Variante NVFP4: https://huggingface.co/Birdlex/Qwen4-35B-A3B-CyberSec-Agent-v1-NVFP4
- Variante MLX-4bit: https://huggingface.co/Birdlex/Qwen4-35B-A3B-CyberSec-Agent-v1-MLX-4bit
- Modelo base intermedio: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
