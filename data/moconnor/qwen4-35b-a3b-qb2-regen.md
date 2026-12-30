# moconnor/qwen4-35b-a3b-qb2-regen

## Resumen
`moconnor/qwen4-35b-a3b-qb2-regen` es un bundle de despliegue (y no un conjunto de pesos nuevo en sentido estricto) publicado por el usuario `moconnor` para ejecutar el modelo multimodal Qwen4-35B-A3B sobre hardware Tenstorrent Blackhole QuietBox 2. El paquete incluye un motor de inferencia en C++20 bare-metal denominado `tt-lab`, firmware embebido y un módelo de visión de 480 núcleos Tensix, empaquetado como bundle v6 de `tt-model-manager`.

El objetivo declarado es la ejecución auto-contenida del modelo base Qwen4-35B-A3B (35.000 millones de parámetros totales, ~3.000 millones activos, coherente con la nomenclatura A3B y la descripción de arquitectura MoE con Gated DeltaNet y sparse QSA) en un QuietBox 2 de 4 chips Blackhole, con contexto de 1.048.576 tokens, cuantización BFP8 y sin dependencias de Python, PyTorch, TT-Metal ni Docker en el host.

Su relevancia es experimental: el repositorio ocupa 0,0 GB, no expone pesos y depende de un repositorio de pesos aparte (`moconnor/Qwen4-35B-A3B-QB2-ttq`, ~42 GB), por lo que debe entenderse como una receta de servido y evaluación de calidad sobre silicio Tenstorrent más que como un modelo descargable convencional.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE derivada de Qwen/Qwen4-35B-A3B; el autor menciona Gated DeltaNet y sparse QSA. Motor de inferencia `tt-lab` en C++20 bare-metal sobre Tensix Blackhole |
| Parametros totales | 35B (según la denominación del modelo base; no disponible como dato numérico en la ficha) |
| Parametros activos | ~3B (según la denominación A3B; no disponible como dato numérico en la ficha) |
| Longitud de contexto | 1.048.576 tokens (1M), con pool KV paginado CoW unificado de 3,75M tokens y 64 instantáneas de caché de prefijo GDN |
| Tipos de cuantizacion | BFP8 (tabla PLE BFP8 mmap'd); no se detallan más esquemas |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | No disponible (la ficha no describe pesos; remite a un paquete de pesos pre-cuantizados de ~42 GB en un repositorio separado) |

## Arquitectura y entrenamiento
La model card describe el paquete como un motor de inferencia nativo en C++20 (`tt-lab`) para Qwen/Qwen4-35B-A3B, con decodificación especulativa Adaptive MTP-3/1 activada por defecto, soporte opcional de RadixArk/Qwen4-35B-A3B-Dflash2 y una tower de visión de 480 núcleos. El motor se distribuye junto con firmware Blackhole (BRISC/TRISC/ERISC1) y no requiere Python, PyTorch, TT-Metal, Docker ni compilación JIT en el host.

Entre los detalles técnicos citados figuran: carga única compartida en GDDR6 (30,81 GiB por chip, 8,6 s de carga en frío) sobre 480 núcleos Tensix activos en 2× p300c; batching continuo B=1..8; validador en dispositivo de JSON Schema Draft 2020-12; tool calling XML de `qwen4` sin orden; logprobs exactos sobre un vocabulario de 248.320 tokens; invarianza bit-exacta de batch a T=0; y DVFS con 1.100 MHz en prefill y 1.350 MHz en decode con cuatro puertas de potencia ARC CSM a 1 kHz.

No se proporcionan en la información disponible datos sobre el entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO), ni detalles adicionales de la arquitectura interna más allá de las menciones a Gated DeltaNet, sparse QSA y MTP/DFlash2 como mecanismos de decodificación especulativa.

## Capacidades
- Generación de texto y razonamiento de largo alcance: la ficha reporta AIME 2025 con 96,7% (29/30) y GPQA Diamond con 88,9% (176/198) con `reasoning_effort=high` y hasta 81.920 tokens de salida.
- Capacidad multimodal de imagen a texto: pipeline `image-text-to-text`, tower de visión de 480 núcleos con redimensionado inteligente hasta 1024×1024 y MMMU-Pro reportado en 76,5% (153/200).
- Resolución de problemas de código: SWE-100 (Verified) con 78,0% en configuración por defecto y 83,0% con `--dflash2`, mediante `mini-swe-agent` y `swebench`.
- Tool calling: llamadas a funciones en XML de `qwen4` sin orden, con validador de JSON Schema Draft 2020-12 en dispositivo (suite en vivo 16/16).
- Agentes y razonamiento multi-paso: el modo pensamiento está activado en las evaluaciones (`Thinking ON`) y se apoya en ventanas de contexto de hasta 1M tokens.
- Salida estructurada y logprobs exactos sobre un vocabulario de 248.320 tokens.
- Servidor compatible con la API de OpenAI en `http://127.0.0.1:20000` vía `tt-model serve`, con hasta 8 usuarios concurrentes y `prompt_cache_key` (91,5% de aciertos en la suite AutoExacto).
- Comprobaciones integradas de texto, herramientas y visión mediante `tt-model check`.

## Casos de uso
- Servicio de razonamiento matemático de alta exigencia: el modelo alcanza 96,7% en AIME 2025 con hasta 65.536 tokens de salida, por lo que resulta adecuado para pipelines de resolución de problemas con verificación posterior.
- Evaluación de agentes de software sobre repositorios reales: el 78–83% en SWE-100 con `mini-swe-agent` y `swebench` permite usarlo como banco de pruebas para agentes de parcheo de código en entornos controlados.
- Procesamiento de documentos largos con contexto de 1M tokens: el pool KV paginado CoW de 3,75M tokens y las 64 instantáneas de caché de prefijo GDN lo hacen apto para consultas repetidas sobre corpus extensos con reutilización de prefijo.
- Atención al cliente multimodal con batching: el servidor OpenAI-compatible con B=1..8 y 691,9 tok/s agregados a B=8 en 8K ISL permite servir conversaciones concurrentes con imágenes adjuntas.
- Generación de salidas estrictamente estructuradas: el validador JSON Schema Draft 2020-12 en dispositivo (16/16 en la suite en vivo) lo hace utilizable en integraciones que exigen esquemas estrictos sin post-procesado en servidor.
- Inferencia con tool calling en flujos automatizados: las llamadas XML sin orden y el modo herramientas verificable con `tt-model check --tools` facilitan la integración en orquestadores de agentes.
- Investigación de decodificación especulativa en hardware no convencional: la comparación entre Adaptive MTP-3/1 y DFlash2 + SAM con métricas de tok/s por usuario y consumo de placa (664–738 W) sirve para estudiar compromisos de rendimiento y potencia en Tenstorrent Blackhole.
- Prototipado de visión de alta resolución: la tower de 480 núcleos con PCC 0,999766 y 69,8 ms para 224×224 permite evaluar tareas de imagen a texto en el propio dispositivo.

## Benchmarks y rendimiento
Los datos publicados en la ficha provienen de ejecuciones en silicio QuietBox 2 (4 chips), con T=1.0, top_p=0.95, top_k=20 y modo pensamiento activado, salvo indicación contraria.

| Suite | QuietBox 2 (MTP-3/1 por defecto) | Referencia | Detalles |
|---|---:|---:|---|
| AIME 2025 (30 preguntas) | 96,7% (29/30), 5,6 min | 96,7% | max_tokens=65536; 940,5 tok/s agregados; 0 errores |
| GPQA Diamond (198 preguntas) | 88,9% (176/198), 29,5 min | 86,9% / 88,4% | max_tokens=81920; reasoning_effort=high; 1.025,7 tok/s agregados |
| SWE-100 (Verified) | 78,0% (78/100) / 83,0% con `--dflash2` | 75,0% | mini-swe-agent + swebench; 0 errores de servidor |
| MMMU-Pro Vision (200) | 76,5% (153/200), 33,5 min | 79,5% | Cap 16K; smart_resize 1024×1024; 0 truncamientos |
| OpenRouter AutoExacto | 61/61 (100,0%) | >= 96,0% | En vivo con `--mtp 3 --vision`, C=8, T=0.0 |
| JSON Schema Live Suite | 16/16 (100,0%) | 16/16 | Draft 2020-12 estricto; 98,5% de aciertos en cola CoW |
| Vision Tower 480c | PCC 0,999766 | >= 0,998 | 69,8 ms para codificación 224×224 con 16 hilos AVX2+FMA |

Rendimiento de servido (SPEED-Bench low_entropy, caché en frío, 8K ISL):

| Configuración | B=1 E2E / decode | B=2 agregado (E2E) | B=4 agregado (E2E) | B=8 agregado (E2E) | Potencia de placa | tok/s/$1K (B=1..8) |
|---|---:|---:|---:|---:|---:|---:|
| Adaptive MTP-3/1 (por defecto) | 386,0 / 484,9 | 407,3 (199,9) | 565,2 (147,7) | 691,9 (91,3) | 664–738 W | 38,3–69,2 |
| DFlash2 + SAM (opcional) | 407,1 / 537,4 | 426,2 (206,2) | 532,4 (141,7) | 611,2 (81,2) | 685–719 W | 38,6–61,1 |

Decodificación a lote 1 según longitud de contexto (tok/s por usuario y TTFT p50): 399,5 tok/s (0,10 s) a 1K; 439,4 (0,15 s) a 2K; 429,3 (0,54 s) a 8K; 455,2 (1,08 s) a 16K; 473,9 (2,25 s) a 32K; 443,5 (4,80 s) a 64K; 430,1 (10,56 s) a 128K, en configuración MTP-3/1. Con DFlash2 + SAM: 529,4 a 1K, 554,5 a 2K, 527,2 a 8K, 411,1 a 16K, 565,9 a 32K, 441,5 a 64K y 463,0 a 128K.

## Requisitos de hardware
- Hardware objetivo exclusivo: Tenstorrent Blackhole QuietBox 2 con 2× p300c (4 chips), KMD >= 2.11.0 y al menos 32 GiB de RAM de host para la tabla PLE BFP8 mapeada en memoria.
- Memoria en dispositivo: 30,81 GiB por chip de carga compartida en GDDR6, con inicio en frío de 8,6 s sobre 480 núcleos Tensix activos.
- Los pesos pre-cuantizados (~42 GB) se descargan por separado mediante `tt-model pull --with-weights` desde `moconnor/Qwen4-35B-A3B-QB2-ttq`.
- No apto para GPU comercial: el bundle es específico de silicio Tenstorrent y no describe despliegue en A100, H100 ni RTX 4090.
- Opciones de despliegue: `tt-model-manager` v6 (`tt-model pull`, `serve`, `check`, `stop`) con servidor compatible con OpenAI en el puerto 20000; no se mencionan vLLM, llama.cpp, Ollama ni TGI como alternativas (la etiqueta `vllm` aparece en los tags, pero el despliegue descrito usa `tt-lab`).
- Parámetros de servicio por defecto: `--users 8`, `--context 1048576`, `--mtp 3`, `--vision`; `--dflash2` y `--host 0.0.0.0` son opcionales.
- Consumo de placa medido: 664–738 W en MTP-3/1 y 685–719 W en DFlash2 + SAM.
- Referencia de coste: 9.999 USD por QuietBox 2, con 38,3–69,2 tok/s por cada 1.000 USD.

## Comparativa con modelos similares

| Aspecto | Este bundle (Qwen4-35B-A3B en QuietBox 2) | Qwen/Qwen4-35B-A3B (modelo base) | RadixArk/Qwen4-35B-A3B-Dflash2 |
|---|---|---|---|
| Parámetros | 35B totales / ~3B activos (según nombre) | 35B totales / ~3B activos (según nombre) | Derivado de Qwen4-35B-A3B; no disponible |
| Contexto | 1.048.576 tokens en servido | No disponible | No disponible |
| Rendimiento | 96,7% AIME 2025; 88,9% GPQA-D; 76,5% MMMU-Pro (en QuietBox 2) | No disponible | Usado como decodificador especulativo opcional; mejora SWE-100 a 83,0% |
| Licencia | apache-2.0 | No disponible en esta ficha | No disponible en esta ficha |
| Disponibilidad | Bundle v6 de ~20 MB; pesos aparte (~42 GB); repo de modelo 0,0 GB | Repositorio en Hugging Face | Repositorio en Hugging Face |

## Limitaciones y advertencias
- Dependencia de hardware propietario: el despliegue requiere QuietBox 2 (2× p300c), KMD >= 2.11.0 y binarios `tt-model-manager` v6; no se documenta ruta alternativa para GPU o CPU.
- El repositorio no contiene pesos (tamaño 0,0 GB): los cerca de 42 GB de pesos cuantizados viven en `moconnor/Qwen4-35B-A3B-QB2-ttq` y deben descargarse explícitamente.
- Los idiomas soportados figuran como no disponibles, por lo que no hay garantía documentada de cobertura multilingüe más allá del modelo base.
- Los benchmarks de calidad son ejecuciones del autor en silicio concreto con muestreo (T=1,0, top_p=0,95, top_k=20); no son cifras verificadas de forma independiente ni equivalen a las de la ficha del modelo base.
- En MMMU-Pro el resultado (76,5%) queda por debajo de la referencia citada (79,5%).
- Al ser un MoE cuantizado en BFP8, pueden existir diferencias de calidad frente al modelo en precisión completa; no se reporta una comparación directa contra pesos sin cuantizar.
- Decodificación especulativa ligada al hardware: MTP y DFlash2 + SAM son mecanismos de dispositivo y su ganancia depende de la configuración; en 16K DFlash2 rinde menos (411,1 tok/s frente a 455,2 tok/s en MTP-3/1).
- Uso comercial: la licencia declarada es apache-2.0, pero la ficha no detalla obligaciones derivadas de los modelos base encadenados ni del firmware embebido; conviene revisar las licencias de Qwen/Qwen4-35B-A3B y de los binarios Tenstorrent.
- Modo pensamiento activado en las evaluaciones: el razonamiento consume hasta 65.536–81.920 tokens de salida, con impacto directo en latencia y coste.
- Riesgo de alucinación inherente a modelos de razonamiento con salidas largas; no se publican tasas de error ni análisis de sesgos.

## Enlaces
- Hugging Face: https://huggingface.co/moconnor/qwen4-35b-a3b-qb2-regen
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo de decodificación especulativa: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Pesos pre-cuantizados: https://huggingface.co/moconnor/Qwen4-35B-A3B-QB2-ttq
- Gestor de despliegue: https://github.com/tenstorrent/tt-model-manager
- Código fuente en el repositorio: `extra_code/qwen4_regen/`
- Imagen de resultados: `assets/summary_comparison_2x2.png`
