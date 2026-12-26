# CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-oMLX

## Resumen

Swift-Qwen4-35B-A3B-Multilingual-Fix-oMLX es una compilación cuantizada para Apple Silicon del modelo Qwen4-35B-A3B en su variante Swift, publicada por el usuario CreeJee. El modelo base es un Mixture of Experts (MoE) de 35.000 millones de parámetros totales con 3.000 millones activos, derivado de la familia Qwen4 y ajustado por ukisai, con correcciones posteriores de fuga entre idiomas ("langleak-fix") y multilingüismo aplicadas mediante LoRA por Baguvics y LPFchan. El pipeline declarado es image-text-to-text, por lo que el modelo incorpora capacidad de visión.

El repositorio consolida en un único espacio de Hugging Face cinco niveles de cuantización oQh v2 en formato Trellis para el motor oMLX, con el objetivo de que Xet deduplique automáticamente los shards BF16 de 41,0 GB correspondientes a la tabla PLE de N-gramas. Cada carpeta de nivel contiene únicamente los pesos residentes en memoria más los metadatos necesarios para descargar esos shards por separado.

Su relevancia es operativa: permite ejecutar un MoE multimodal de 35B en Macs de 24 GB de RAM mediante descarga en SSD de la tabla PLE, además de soportar decodificación especulativa con MTP ("Lightning MTP") y cuantizaciones oQh específicas del motor oMLX a partir de la versión 0.8.6rc2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) tipo Qwen4, con tabla PLE de N-gramas y soporte multimodal (visión); formato de inferencia MLX |
| Parametros totales | 35.000 millones (35B), según el identificador del modelo |
| Parametros activos | 3.000 millones (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQh v2 Trellis en cinco niveles: oQ2h, oQ2.5h, oQ3h, oQ4h y oQ6h; módulo PLE en BF16 (41,0 GB, descargable en SSD) |
| Idiomas soportados | no disponible (la variante incorpora "Multilingual-Fix" y un tag "korean", sin lista explícita de idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería MLX, formato oMLX oQh Trellis); repo de 141,7 GB con los cinco niveles |

Tabla de niveles de cuantización disponibles:

| Nivel | Carpeta | Pesos residentes | Tabla PLE BF16 (offload SSD) | Tamano total | Mac recomendado |
|---|---|---|---|---|---|
| oQ2h-ngram-mtp | `oQ2h-ngram-mtp/` | ~14,6 GB | 41,0 GB (0 GB RAM) | 55,53 GB | 24 GB+ |
| oQ2.5h-ngram-mtp | `oQ2.5h-ngram-mtp/` | ~15,1 GB | 41,0 GB (0 GB RAM) | 56,05 GB | 24 GB+ |
| oQ3h-ngram-mtp | `oQ3h-ngram-mtp/` | ~18,2 GB | 41,0 GB (0 GB RAM) | 59,25 GB | 32 GB+ |
| oQ4h-ngram-mtp | `oQ4h-ngram-mtp/` | ~22,4 GB | 41,0 GB (0 GB RAM) | 63,50 GB | 36 GB+ |
| oQ6h-ngram-mtp | `oQ6h-ngram-mtp/` | ~30,6 GB | 41,0 GB (0 GB RAM) | 71,59 GB | 48 GB+ |

## Arquitectura y entrenamiento

El modelo es un MoE de la familia Qwen4 con 35B parámetros totales y 3B activos por token, lo que reduce el coste de cómputo por paso a una fracción del de un modelo denso de tamaño equivalente. Incorpora una tabla PLE (probablemente "Position/Language Embedding" o similar) de N-gramas almacenada en BF16 y de 41,0 GB que el motor oMLX puede descargar en SSD para no consumir RAM. Los tags confirman soporte de MTP (Multi-Token Prediction) para decodificación especulativa, capacidad de visión y una arquitectura orientada a image-text-to-text.

El entrenamiento parte de ukisai/Swift-Qwen4-35B-A3B y se complementa con dos LoRA: Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA, orientada a corregir filtraciones entre idiomas, y LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA, centrada en calidad multilingüe. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La innovación técnica destacable es la cuantización Trellis oQh v2 junto con la descarga en SSD de la tabla PLE y la decodificación especulativa MTP.

## Capacidades

- Generación de texto y razonamiento en el dominio de un MoE Qwen4.
- Comprensión de imágenes y entrada image-text-to-text (visión).
- Decodificación especulativa mediante MTP ("Lightning MTP") para aumentar throughput.
- Capacidades multilingües reforzadas por la variante Multilingual-Fix, con mención explícita al tag `korean`.
- Corrección de fugas entre idiomas ("langleak-fix") respecto al modelo Swift original.
- Soporte de cuantización mixta con tabla N-gram PLE descargable desde SSD.
- Tool calling y capacidades de agente: no se documentan explícitamente en la información disponible.

## Casos de uso

- Asistente multimodal en un Mac de 24 GB: desplegando el nivel oQ2h con offload en SSD de la tabla PLE se puede servir un modelo de 35B (3B activos) con capacidad de visión, adecuado para análisis de capturas y documentos escaneados en local sin nube.
- Analítica de documentos con imágenes: recibir capturas o páginas escaneadas como image-text-to-text y extraer contenido estructurado, aprovechando que solo 3B parámetros se activan por token para reducir latencia en hardware Apple Silicon.
- Traducción y atención multilingüe: la variante Multilingual-Fix reduce la fuga interlingüe del modelo base; útil en aplicaciones que atienden a usuarios en coreano y otros idiomas no ingleses.
- Inferencia local de alta calidad en Mac Studio: en configuraciones de 48 GB+ se puede cargar oQ6h (más de 30,6 GB residentes) manteniendo la tabla PLE en SSD, y usar MTP para aumentar la tasa de generación en tareas de resumen o análisis largo.
- Fine-tuning y prototipado: al estar bajo licencia Apache-2.0 y en MLX/safetensors, es una base razonable para experimentar con LoRA en Apple Silicon sin depender de GPUs NVIDIA.
- Evaluación comparativa de cuantizaciones: los cinco niveles oQh (14,6 GB a 30,6 GB residentes) permiten medir el compromiso calidad-memoria en un mismo pipeline oMLX antes de fijar una cuantización de producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM equivalente (memoria unificada en Apple Silicon): entre ~14,6 GB (oQ2h) y ~30,6 GB (oQ6h) de pesos residentes, más la tabla PLE de 41,0 GB en SSD que no ocupa RAM con `qwen4_ple_ssd_offload: true`.
- Macs recomendados por el autor: 24 GB+ para oQ2h y oQ2.5h; 32 GB+ para oQ3h; 36 GB+ para oQ4h; 48 GB+ para oQ6h.
- GPU: no se soporta en NVIDIA ni en GPUs convencionales; el autor publica repositorios separados en GGUF (para llama.cpp, LM Studio y Ollama), Basalt (Blackwell) y Strata para esas plataformas.
- Motor de inferencia: requiere oMLX v0.8.6rc2+ (v0.8.9+ recomendado) con motor MLX in-process (`external_engine: None`), `trust_remote_code: true`, `qwen4_ple_ssd_offload: true` y `mtp_enabled: true`. No es compatible con Splash ni con `mlx-lm` estándar.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Multilingual-Fix-oMLX (este) | 35B totales / 3B activos | no disponible | MLX oQh Trellis (safetensors) | apache-2.0 | Hugging Face (CreeJee) |
| CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ{3,5,6,8}e-mtp | 35B / 3B | no disponible | MLX Splash | apache-2.0 | Hugging Face (CreeJee) |
| CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-GSQ-RCO-GGUF | 35B / 3B | no disponible | GGUF | apache-2.0 | Hugging Face (CreeJee) |
| ukisai/Swift-Qwen4-35B-A3B (modelo base) | 35B / 3B | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- El autor indica explícitamente que el modelo no es compatible con Splash ni con `mlx-lm` estándar; requiere oMLX v0.8.6rc2+ y configuración específica.
- La descarga completa del repositorio son 141,7 GB; hay que usar `--include` para traer solo la carpeta de un nivel.
- La tabla PLE ocupa 41 GB en disco aunque no en RAM; hace falta espacio de SSD real y un SSD razonablemente rápido para que el offload no penalice la latencia.
- Es una compilación de cuantizaciones sobre un modelo derivado a partir de dos LoRA de terceros; la procedencia y calidad exactas del ajuste no están detalladas en la model card.
- No se publican benchmarks, longitud de contexto ni lista de idiomas; se desconoce la degradación real de las cuantizaciones oQ2h/oQ2.5h en tareas sensibles a precisión.
- Riesgo de alucinación y sesgos: no documentados por el autor; al estar bajo licencia Apache-2.0 no hay restricciones específicas de uso comercial más allá de las del modelo base Qwen4 (no detalladas aquí).
- La variante se publica sin datos de descargas ni validación de la comunidad (0 descargas, 0 likes en el momento de la consulta), por lo que conviene validar antes de usarla en producción.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-oMLX
- GGUF (GSQ-RCO): https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-GSQ-RCO-GGUF
- GGUF (Unsloth-UD): https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Unsloth-UD-GGUF
- GGUF (Heretic): https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-GGUF
- GGUF (Heretic-Cyber): https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-GGUF
- Basalt: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Basalt
- Strata: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Strata
- MLX Splash oQ3e: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ3e-mtp
- MLX Splash oQ5e: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ5e-mtp
- MLX Splash oQ6e: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ6e-mtp
- MLX Splash oQ8e: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ8e-mtp
- oMLX Heretic: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-oMLX
- oMLX Heretic-Cyber: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-oMLX
- Modelo base Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- LoRA langleak-fix: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
