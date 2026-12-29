# MajorProg/Muse-Glimmer-1.5-30B-MIX-IQ2-1M-T4-GGUF

## Resumen
Muse-Glimmer-1.5-30B-MIX-IQ2-1M-T4-GGUF es una cuantización comunitaria (no oficial) del modelo multimodal denso Muse Glimmer 1.5 30B de Meta, publicada por el usuario MajorProg. El paquete está diseñado específicamente para que el modelo completo, su asistente DFlash para decodificación especulativa y una caché KV de 1.048.576 tokens quepan íntegramente en una GPU Tesla T4 de 16 GB, dejando el proyector de visión (`mmproj`) en CPU.

El formato es GGUF mixto de 2/3 bits (2,7668 BPW) generado con cuantización guiada por imatrix a partir de los pesos BF16 oficiales de `meta-models/Muse-Glimmer-1.5-30B`. Incluye un archivo LLM de 9,65 GB y un archivo asistente de 882,6 MiB, más los ficheros imatrix y el script de servicio verificado. La relevancia actual reside en que demuestra inferencia multimodal con contexto de 1M de tokens y tool calling sobre hardware de gama profesional antigua (sm75), algo poco habitual con modelos de este tamaño.

Los metadatos del Hub declaran 2.772.159.744 parámetros de pesos completos, una discrepancia notable frente al nombre comercial "30B" y frente a los 9,65 GB del archivo principal: conviene tratar el dato con cautela y considerarlo no verificado de forma independiente.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (LLM con layers globales de atención y capas SWA; proyector de visión separado) + asistente DFlash para decodificación especulativa |
| Parámetros totales | 2.772.159.744 según metadatos del Hub; la model card nombra el modelo base como 30B (dato discrepante, no verificado) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.048.576 tokens (1M), verificado con needle-in-a-haystack |
| Tipos de cuantización | GGUF mixto IQ2/IQ3: `iq3_xxs` (243 tensores), `iq2_s` (130), `iq2_xxs` (21), `iq2_xs` (11), `iq3_s` (10), `q2_K` (2), `q3_K` (1); 2,7668 BPW. Asistente: IQ2_M, 2,63 BPW. KV cache: q4_0 (capas globales), f16 (capas SWA). Proyector visión INT4 (externo) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 (obra derivada; incluye USAGE_POLICY.md de Meta) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento
El modelo base es un transformer denso multimodal de Meta (diciembre de 2026) que combina capas de atención global (13) y capas de atención cooperativa con ventana deslizante SWA (39), lo que permite una ventana efectiva de 1.048.576 tokens con una caché KV reducida. Incorpora un proyector de visión (`mmproj`) para tareas image-text-to-text y un modelo asistente DFlash que actúa como drafter para decodificación especulativa (`--spec-type draft-dflash`), configurado con hasta 15 tokens de borrador.

La cuantización se realizó en un único paso de redondeo: BF16 → F16 GGUF → cuantización 2/3 bits guiada por imatrix (matriz de importancia de 416 entradas para el LLM y 49 para el asistente). No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF/DPO del modelo base.

## Capacidades
- Generación de texto en inglés con contexto de hasta 1M de tokens (verificado en 128K, 512K y 1M en pruebas needle-in-a-haystack 3/3).
- Capacidades multimodales image-text-to-text mediante el proyector de visión `mmproj` (INT4, ejecutado en CPU en el recipe T4).
- Tool calling / function calling: la model card reporta 3/3 válidos en la prueba "Glimmer ATEM tool-call smoke".
- Decodificación especulativa con el asistente DFlash integrado (aceptación de borrador del 7,5% en T4).
- Conversación multi-turno (tag `conversational`).
- Despliegue compatible con la API de endpoints de Hugging Face.
- Razonamiento multi-paso y modo de pensamiento: no disponible (no se mencionan en la información).

## Casos de uso
- Análisis de documentos largos en inglés: con 1M de tokens de contexto, el modelo puede procesar libros completos, expedientes o registros extensos en una sola pasada, útil para resumen y búsqueda factual sobre corpus muy grandes.
- Atención al cliente con historial extenso: la ventana de 1M tokens permite mantener conversaciones multi-turno con cientos de páginas de contexto sin truncar, y el soporte de tool calling facilita integrar consultas a sistemas internos.
- Procesamiento multimodal de bajo coste: pares imagen-texto (descripción de imágenes, extracción de información de documentos escaneados) usando el proyector en CPU y el LLM en GPU, adecuado para entornos con GPUs Tesla T4 de 16 GB.
- Generación asistida en pipelines CI/CD: el soporte de tool calling validado permite invocar herramientas de compilación, tests o consultas a repositorios desde agentes automatizados.
- Investigación sobre cuantización extrema: el paquete incluye imatrix.dat, parches de llama.cpp y script de servicio, lo que lo convierte en un caso reproducible para estudiar el impacto de cuantizaciones 2/3 bits en perplejidad (3,1599 frente a 3,1791 del Q4_K oficial, −0,60%).
- Evaluación de contextos de 1M en hardware restringido: needle-in-a-haystack verificada hasta 1.030.000 tokens de prompt sobre una T4 lo hace idóneo para validar métodos de atención de largo alcance en entornos con VRAM limitada.
- Prototipado de agentes conversacionales con decodificación especulativa: el asistente DFlash mejora el throughput (8,73 frente a 7,71 tok/s) y permite medir el impacto de la decodificación especulativa en producción.

## Benchmarks y rendimiento
| Métrica | Valor | Referencia / comparación |
|---|---|---|
| Perplejidad (eval personalizada de 25.868 tokens) | 3,1599 ± 0,0655 | Q4_K oficial: 3,1791 ± 0,0669 (−0,60%, estadísticamente comparable según el autor) |
| Needle-in-a-haystack 128K | 3/3 | — |
| Needle-in-a-haystack 512K | 3/3 | — |
| Needle-in-a-haystack 1M (1.030.000 tokens de prompt) | 3/3 | — |
| Tool-call smoke (Glimmer ATEM) | 3/3 válidos | — |
| Velocidad de decodificación (512 tokens, T4) | 8,73 tok/s con DFlash (aceptación 7,5%); 7,71 tok/s sin borrador | — |
| VRAM pico a 1M en T4 | 14.819 MiB en reposo / 14.877–14.881 MiB pico | Límite de la T4: 15.360 MiB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM estimada: 14,88 GB pico a contexto de 1M (LLM 9,65 GB + asistente 882,6 MiB + caché KV + buffers CUDA de ~1,16 GiB). Con contextos menores la VRAM se reduce de forma proporcional (la caché Q4_0 de las 13 capas globales ocupa ~3.744 MiB a 1M).
- GPU verificada: Tesla T4 de 16 GB (sm75), con el proyector de visión en CPU (1,66 GB de RAM adicional).
- GPU recomendadas: cualquier GPU con ≥14 GB de VRAM para el recipe de 1M; para contextos más cortos podría caber en tarjetas consumer de 12–16 GB.
- Cabe en consumer GPU: no hay datos verificados; la T4 no es consumer, pero la cifra de VRAM pico sugiere que GPUs con 16 GB (p. ej. serie RTX 40/50 de 16 GB) podrían ser candidatas, aunque no está validado.
- Opciones de despliegue: llama-server de llama.cpp con un fork parcheado (PRs #35153 y #35154, build verificado 1.2.0-dev build 13493, commit 19aeb4e48, CUDA 13.5 sobre Ubuntu, kernel 7.0, driver 620.73). Se requieren los flags híbridos de caché SWA (`--cache-type-k-swa`, `--cache-type-v-swa`) que no existen en upstream master.
- Parámetros críticos de servicio: `-ctk q4_0 -ctv q4_0 --cache-type-k-swa f16 --cache-type-v-swa f16`, `-np 1 -b 64 -ub 64`, `-ngl 999 -ngld 999`, `--no-mmproj-offload`.
- Throughput/latencia: 7,71–8,73 tok/s en T4 a 512 tokens; no se reportan datos de prefill ni latencia por token.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-MIX-IQ2-1M-T4-GGUF (este) | 2,77B según Hub (30B nominales) | 1M | Perplejidad 3,1599; 8,73 tok/s en T4 | Apache-2.0 | Hugging Face (GGUF) |
| Muse-Glimmer-1.5-30B (oficial, BF16) | No disponible en la información | No disponible en la información | No disponible en la información | Apache-2.0 | Hugging Face (`meta-models/Muse-Glimmer-1.5-30B`) |
| Q4_K oficial (baseline citado por el autor) | No disponible en la información | No disponible en la información | Perplejidad 3,1791 | Apache-2.0 | Referenciado en la model card |
| Alternativas de la misma categoría (cuantizaciones GGUF 2/3 bits de modelos multimodales de ~30B) | No disponible en la información | No disponible en la información | No disponible en la información | No disponible en la información | No disponible en la información |

## Limitaciones y advertencias
- Discrepancia significativa en el recuento de parámetros: los metadatos del Hub indican 2.772.159.744 parámetros, mientras que el nombre comercial y la model card hablan de 30B; el archivo principal pesa 9,65 GB. No está clara la razón y debe validarse antes de usar el modelo en producción.
- La cuantización es extrema (2/3 bits, IQ2/IQ3) y, aunque la perplejidad es comparable al Q4_K en una evaluación personalizada de 25.868 tokens, no hay benchmarks estándar que confirmen calidad equivalente en tareas complejas.
- Sesgos: no disponibles; el modelo base es de Meta y solo se documenta inglés como idioma soportado.
- Alucinación: no hay evaluación de factualidad publicada; el contexto de 1M puede agravar el riesgo en consultas con mucho ruido.
- Licencia: Apache-2.0 para la cuantización, pero incluye `USAGE_POLICY.md` de Meta que puede imponer restricciones de uso; revisar antes de uso comercial productivo.
- Es una obra derivada no oficial de Meta; no hay soporte, SLA ni garantías del autor original sobre este paquete.
- Dependencia de un fork no fusionado de llama.cpp: los PRs #35153 y #35154 no están en upstream master, por lo que el despliegue requiere compilar un build específico (CUDA 13.5, sm75).
- Contexto de 1M solo viable con la configuración exacta verificada en T4; avecinarse a 1M con otros parámetros (mayor batch, caché q4_1, offload del mmproj) provoca OOM en 16 GB.
- El proyector de visión corre en CPU: la latencia multimodal puede ser elevada y consume RAM del sistema (1,66 GB adicionales).
- Solo inglés: no hay soporte multilingüe documentado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria independiente.

## Enlaces
- Hugging Face (este repositorio): https://huggingface.co/MajorProg/Muse-Glimmer-1.5-30B-MIX-IQ2-1M-T4-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Repositorio GGUF oficial (proyector de visión): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- Código de llama.cpp: https://github.com/ggml-org/llama.cpp
- PR #35153 de llama.cpp: https://github.com/ggml-org/llama.cpp/pull/35153
- PR #35154 de llama.cpp: https://github.com/ggml-org/llama.cpp/pull/35154
- Repositorios de Meta (no se proporcionan más URLs específicas en la información disponible)
