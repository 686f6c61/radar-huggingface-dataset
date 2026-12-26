# akrett/LFM3-1.7B-extraction-GGUF

## Resumen
LFM3-1.7B-extraction-GGUF es la conversión a formato GGUF del modelo akrett/LFM3-1.7B-extraction, un ajuste fino mediante LoRA SFT durante 1 época sobre LiquidAI/LFM3-1.7B, especializado en extracción estructurada de información en JSON. Lo publica el usuario akrett y está pensado para inferencia en llama.cpp, Apple Silicon Metal y placas Linux ARM64 de gama edge como el Arduino UNO Q de 4 GB.

El modelo resuelve el problema de convertir documentos no estructurados en JSON válido y fiel a un esquema, con 1.728.801.600 parámetros y soporte para 16 idiomas (inglés, árabe, chino, francés, alemán, italiano, japonés, coreano, portugués, español, vietnamita, tailandés, indonesio, hindi, ruso y polaco). Es relevante ahora porque demuestra que un modelo de 1,7B cuantizado a Q4_K_M (1,10 GB) puede alcanzar 100% de JSON válido y 100% de exactitud de campo en un conjunto de 20 tipos de documento no vistos, ejecutándose en hardware muy limitado.

La versión publicada es v1.0, un baseline de 1 época; futuras ejecuciones con más épocas actualizarán main y añadirán etiquetas como v2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de LiquidAI/LFM3-1.7B, no se detalla en la información disponible) |
| Parámetros totales | 1.728.801.600 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4096 tokens en los benchmarks principales; se recomienda 8192 con prompts densos no latinos |
| Tipos de cuantización | F16, Q8_0, Q4_K_M (también se mencionan Q4_0 y Q8_0 para borradores especulativos) |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl (16 idiomas) |
| Licencia | lfm1.0 (license: other) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El modelo es un ajuste fino de LiquidAI/LFM3-1.7B mediante LoRA SFT durante 1 época (versión v1.0 baseline) sobre el dataset LiquidAI/structured-extraction, orientado a extracción estructurada y generación de JSON conforme a esquema. No se proporcionan detalles sobre la arquitectura interna del modelo base (transformer, híbrido, etc.), el número de tokens de entrenamiento ni si hubo RLHF o DPO.

Como innovación técnica, la model card documenta el uso de decodificación especulativa con borradores neuronales DFlash2 y DSpark, que en AMD Radeon RX 9070 proporcionan aceleraciones de hasta 2,81× (Q4_K_M + DFlash2 Q8) y 4,28× (F16 + DFlash2 Q8) sin pérdida apreciable de exactitud. En cambio, en la CPU Kryo-V2 del Arduino UNO Q la decodificación especulativa degrada el rendimiento (0,45×–0,48× respecto a la línea base). Requiere llama.cpp >= v0.8.0 (build b11940+) con soporte nativo de lfm3.

## Capacidades
- Generación de texto y extracción estructurada de información en JSON a partir de documentos.
- Cumplimiento de esquema JSON: 100,0% de JSON válido en los benchmarks de la model card.
- Conversacional (tag conversational), con soporte de modo razonamiento desactivable mediante --reasoning off.
- Multilingüe en 16 idiomas, con notas específicas para prompts densos no latinos (por ejemplo, nóminas en hindi).
- Compatible con endpoints de Hugging Face (endpoints_compatible).
- Decodificación especulativa con borradores DFlash2/DSpark (en GPU) y n-gram (mencionado en la model card para CPU).
- No se documentan capacidades de visión, audio, tool calling ni uso de agentes en la información disponible.

## Casos de uso
- Extracción de datos de facturas y recibos en dispositivos edge: el modelo convierte el texto de la factura en JSON conforme a un esquema con 100% de JSON válido y 100% de exactitud de campo en Q4_K_M sobre 20 tipos de documento no vistos, ejecutándose en el Arduino UNO Q de 4 GB con un RSS de ~1,55 GB a ctx=4096.
- Procesamiento de nóminas multilingües: con soporte para 16 idiomas y la recomendación de usar --ctx-size 8192 en prompts densos no latinos (por ejemplo, nóminas en hindi con prompt_n de hasta 4.415 tokens), es adecuado para extraer campos estructurados de documentos en varios idiomas.
- Normalización de formularios a JSON en pipelines de ingestión: integrado vía llama.cpp en servidores Linux ARM64 o Apple Silicon, puede convertir documentos de distintos tipos (los 20 tipos no vistos del conjunto test_unseen) a JSON con 99,6%–100% de esquema correcto en el dataset completo test (n=500) y test_unseen (n=300).
- Extracción en tiempo real en placas embebidas: en el Arduino UNO Q con CPU-only (-ngl 0 -t 4) se obtienen 4,0–4,8 t/s de decodificación y 14,0–14,5 t/s de evaluación de prompt a ctx=2048, suficiente para extracciones puntuales con --cache-prompt activado para reutilizar el prefijo del prompt de sistema.
- Servicio de extracción de alto rendimiento en GPU: en AMD Radeon RX 9070 con Q4_K_M + DFlash2 Q8 se alcanzan 643,5 t/s de decodificación (2,81× de aceleración), 96,58% de exactitud de campo y 303,0 ms de latencia mediana, adecuado para cargas de extracción masiva.
- Clasificación y estructuración de documentos diversos con esquema forzado: el formato Q4_K_M+schema alcanza 100,0% de esquema correcto tanto en test como en test_unseen, con 96,52% y 95,95% de exactitud de campo, lo que lo hace apto para validación automática con esquemas estrictos.

## Benchmarks y rendimiento

Evaluación en Apple M2 Pro (16 GB, Metal), llama.cpp build b1b70d90/12359, 20 tipos de documento no vistos, ctx=4096, temperatura 0,0:

| Archivo | Tamaño | RSS servidor (ctx=4096) | pp512 (t/s) | tg128 (t/s) | JSON válido | Exactitud de campo | Exact Match |
|---|---:|---:|---:|---:|---:|---:|---:|
| LFM3-1.7B-extraction-f16.gguf | 3,47 GB (3,22 GiB) | 3.798 MB | 1.770,9 | 43,3 | 100,0% | 99,6% | 95,0% |
| LFM3-1.7B-extraction-Q8_0.gguf | 1,85 GB (1,71 GiB) | 2.151 MB | 1.444,8 | 76,2 | 100,0% | 100,0% | 100,0% |
| LFM3-1.7B-extraction-Q4_K_M.gguf | 1,10 GB (1,02 GiB) | 1.553 MB | 1.362,5 | 111,4 | 100,0% | 100,0% | 100,0% |

Evaluación en AMD Radeon RX 9070 (16 GB VRAM, ROCm, llama.cpp 1.2.0-dev), dataset completo test (n=500) / test_unseen (n=300):

| Modelo / configuración | Esquema OK (test / unseen) | Exactitud de campo (test / unseen) | Exact Match (test / unseen) | Decodificación (t/s) | Latencia mediana (test / unseen) |
|---|---:|---:|---:|---:|---:|
| LFM3-1.7B-extraction Q8_0 | 99,6% / 99,7% | 97,23% / 96,49% | 80,8% / 76,0% | 180 | 804 / 814 ms |
| LFM3-1.7B-extraction F16 | 99,6% / 99,7% | 97,19% / 96,52% | 80,8% / 76,3% | 120 | 1.160 / 1.171 ms |
| LFM3-1.7B-extraction Q4_K_M+schema | 100,0% / 100,0% | 96,52% / 95,95% | 78,6% / 73,0% | 209 | 723 / 728 ms |
| LFM2.5-350M Q4_K_M+schema | 100,0% / 100,0% | 61,39% / 60,85% | 4,0% / 4,0% | 445 | 361 / 366 ms |
| LFM2-350M-Extract Q4_K_M+schema | 99,8% / 98,7% | 62,58% / 59,24% | 3,4% / 2,3% | 401–407 | 407 / 410 ms |

Decodificación especulativa (subconjunto n=100, RX 9070):

| Configuración | Exactitud de campo | Decodificación (t/s) | Aceleración | Paridad | Latencia mediana |
|---|---:|---:|---:|---:|---:|
| Q4_K_M + DFlash2 Q8 (+schema) | 96,58% | 643,5 | 2,81× | 99,0% | 303,0 ms |
| Q4_K_M + DFlash2 Q8 | 96,58% | 644,9 | 2,80× | 99,0% | 303,3 ms |
| F16 + DFlash2 Q8 | 97,11% | 534,4 | 4,28× | 100,0% | 335,5 ms |
| Q4_K_M (sin especulación) | 96,38% | 230,0 | 1,00× | — | 649,1 ms |
| LFM3-1.7B base_q4 + DFlash2 Q8 | 40,45% | 575,3 | 2,39× | 56,0% | 825,3 ms |
| LFM3-1.7B base_q4 (sin especulación) | 38,56% | 240,2 | 1,00× | — | 1.957,2 ms |

## Requisitos de hardware
- VRAM estimada: 1,02 GiB de pesos (Q4_K_M) hasta 3,22 GiB (F16); con los pesos cargados en memoria, el RSS del servidor a ctx=4096 varía entre 1.553 MB (Q4_K_M), 2.151 MB (Q8_0) y 3.798 MB (F16).
- GPU recomendadas: Apple M2 Pro con Metal (16 GB), AMD Radeon RX 9070 con ROCm (16 GB, gfx1201). No se documentan mediciones en NVIDIA.
- Cabe en GPU de consumo: sí, los tres cuantizados caben en tarjetas con 3,5 GB de VRAM libres o más; Q4_K_M cabe en placas con ~2 GB disponibles.
- Placa edge validada: Arduino UNO Q de 4 GB (QRB2210, 4 núcleos Kryo-V2, Debian ARM64), con Q4_K_M y RSS de ~1,55 GB a ctx=4096, dejando ~2,4 GB para el sistema y la aplicación; en modo CPU-only (-ngl 0 -t 4) a ctx=2048 se obtienen 4,0–4,8 t/s de decodificación y 14,0–14,5 t/s de prompt eval con ~1,97 GiB de RSS pico.
- Backends GPU/NPU en el UNO Q no utilizables en llama.cpp b13638: Vulkan (Turnip Adreno 702) falla con "device lost on Vulkan0" y hunde el prefill a 0,26–0,74 t/s; OpenCL descarta FD702 por no soportado; Hexagon HTP no dispone de libcdsprpc.so/CDSP.
- Decodificación especulativa en CPU Kryo-V2: degrada el rendimiento a 0,45×–0,48× de la línea base (0,70–0,92 t/s en prosa, 3,31–3,54 t/s en JSON sintético, con 75–84% de aceptación del borrador) y eleva el RSS a 2,4–2,6 GiB.
- Opciones de despliegue: llama.cpp (requiere >= v0.8.0, build b11940+, con soporte nativo de lfm3), Apple Silicon Metal, placas Linux ARM64, servidor con endpoints compatibles de Hugging Face.
- Latencia y throughput: ver tablas de benchmarks; en RX 9070 Q4_K_M+schema da 723–728 ms de latencia mediana y 209 t/s; con DFlash2 Q8 sube a 643,5 t/s y 303,0 ms.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Exactitud de campo (test / unseen) | Exact Match (test / unseen) | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| LFM3-1.7B-extraction (Q4_K_M+schema) | 1,7B | 4096 (recomendado 8192 en prompts no latinos) | 96,52% / 95,95% | 78,6% / 73,0% | lfm1.0 | GGUF en Hugging Face |
| LFM2.5-350M (Q4_K_M+schema) | 350M | no disponible | 61,39% / 60,85% | 4,0% / 4,0% | no disponible | no disponible |
| LFM2-350M-Extract (Q4_K_M+schema) | 350M | no disponible | 62,58% / 59,24% | 3,4% / 2,3% | no disponible | no disponible |
| LFM3-1.7B base (base_q4, sin ajuste) | 1,7B | no disponible | 38,56% (subconjunto n=100) | no disponible | lfm1.0 | GGUF en Hugging Face |

En velocidad, el Q4_K_M+dFlash2 Q8 de la versión ajustada es 1,45× más rápido que LFM2.5-350M Q4_K_M+schema (303 ms frente a 361 ms de latencia mediana) con +35 puntos de exactitud de campo (96,6% frente a 61,4%).

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan en la información disponible.
- Riesgo de alucinación: los benchmarks muestran 99,6%–100% de JSON válido y ~96%–97% de exactitud de campo en datos de evaluación, lo que implica que entre el 3% y el 4% de los campos pueden ser incorrectos; en Exact Match la tasa de fallo ronda el 20%–27% en el dataset completo.
- Limitaciones de contexto e idioma: el contexto de evaluación es 4096 tokens; los prompts densos en lenguas no latinas (como hindi) requieren ampliarlo a 8192. No se documenta el comportamiento fuera de los 16 idiomas soportados.
- Restricciones de licencia: licencia lfm1.0 (license: other). Debe revisarse el enlace de licencia de LiquidAI antes de uso comercial; no se detallan las condiciones en la información proporcionada.
- La versión publicada es v1.0 (baseline de 1 época); se anuncian futuras ejecuciones con más épocas (v2.0), por lo que el rendimiento puede variar con actualizaciones de main.
- Dependencia de la versión de llama.cpp: requiere >= v0.8.0 (build b11940+) con soporte nativo lfm3; versiones anteriores no son compatibles.
- En el Arduino UNO Q, los backends GPU/NPU probados (Vulkan, OpenCL, Hexagon) no son utilizables; el modo CPU-only es el único fiable. La decodificación especulativa empeora el rendimiento en esa CPU.
- Las nuevas mediciones en UNO Q se hicieron con el modelo base LiquidAI/LFM3-1.7B-QAD-Q4_0.gguf, no con el archivo Q4_K_M ajustado, por lo que el rendimiento exacto del modelo final en esa placa aún no está medido.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/akrett/LFM3-1.7B-extraction-GGUF
- Modelo base del ajuste: https://huggingface.co/akrett/LFM3-1.7B-extraction
- Modelo base original: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/LICENSE
- Dataset: LiquidAI/structured-extraction
