# Dankpaws/Qwen4-35B-A3B-DankAttn-w8

## Resumen

Qwen4-35B-A3B-DankAttn-w8 es un paquete de pesos cuantizados en 8 bits (W8) derivado del modelo multimodal Qwen/Qwen4-35B-A3B de Alibaba Qwen Team, publicado por el usuario Dankpaws. No es un modelo entrenado desde cero, sino una conversión optimizada para el motor de inferencia DankAttn sobre Apple Silicon con Metal 4, orientada a Macs con 64 GB y 96 GB de memoria unificada (Mac Studio, M5 Max, M5 Ultra).

El paquete cuantiza los 256 expertos enrutados de la arquitectura MoE (40 capas más la cabeza MTP, top-8, `moe_inter=512`) a W8-g64, las proyecciones densas a W8-g128 y la tabla de embeddings n-grama PLE (~20.5B parámetros) a 4 bits g32 con mmap en SSD. Incluye además la torre de visión como subpaquete W8-g64 de 471 MB, cabezas de decodificación especulativa (DFlash2 y MTP nativo) y caché KV en `kv8`.

Su relevancia radica en que reduce la divergencia KL frente a BF16 en 2,6× respecto a la variante W4 (0,065 → 0,0254) manteniendo prácticamente la misma velocidad de prefill (7.484 tok/s en 8K) y permitiendo contexto nativo de 1M en un Mac Studio de 96 GB. Es un ejemplo de cuantización selectiva por capas y tipos de tensor para hardware de consumo de gama alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con atención híbrida: GDN, QSA (10 capas) y Hyper-Connections; cabeza MTP nativa |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B); ~20.5B adicionales en tabla PLE n-grama en capa 2 |
| Parametros activos | ~3B (A3B, top-8 de 256 expertos enrutados) |
| Longitud de contexto | Hasta 1M tokens nativo (96 GB Mac); 128K–256K en Macs de 64 GB |
| Tipos de cuantizacion | W8-g64 (expertos MoE), W8-g128 (proyecciones densas, `hc.up` a g64), W4-g64 (drafter DFlash2), 4-bit g32 affine (tabla PLE), BF16/f32 (embeddings, normas), KV cache `kv8` en 10 capas QSA (10,75 KB/tok) |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | Apache 2.0 (coincide con upstream); motor DankAttn bajo MIT |
| Formato de pesos | Paquetes binarios propietarios de DankAttn (`pack-*.bin`), no safetensors ni GGUF; repo de 51,5 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 256 expertos enrutados por capa, top-8 activos, 40 capas y una dimensión de experto intermedio de 512 (`moe_inter=512`). Incluye mecanismos de atención diferenciados: GDN y QSA (atención lineal o de estado en 10 capas), además de Hyper-Connections, y una cabeza de Multi-Token Prediction (MTP) nativa para decodificación especulativa. La tabla PLE de n-gramas de ~20.5B parámetros reside en la capa 2 y aquí se almacena en 4 bits con mmap y caché en RAM de 128 MB sin ocupar VRAM.

Este paquete no aporta entrenamiento nuevo: es una cuantización post-entrenamiento del modelo base. El autor documenta el proceso de cuantización selectiva por tipo de tensor (expertos a W8-g64 con error relativo ~4e-5, proyecciones densas a W8-g128) y la integración de dos drafters especulativos: DFlash2 de RadixArk en W4-g64 con overlay de selector, y MTP nativo en W8, ambos con una subcabeza draft de 64K en W8 (66 MB). El motor DankAttn v2026.12.06+ carga automáticamente la torre de visión y acelera DFlash2; versiones anteriores ignoran `vision/` y operan solo texto. La cuantización se valida con 5 secuencias de 512 documentos más código frente a la referencia BF16.

## Capacidades

- Generación de texto conversacional (pipeline `image-text-to-text`).
- Capacidad multimodal de visión: torre de visión incluida (27 bloques, salida 2048, W8-g64) cargada automáticamente por DankAttn v2026.12.06+.
- Razonamiento y decodificación especulativa con dos drafters (DFlash2 y MTP nativo) y subcabeza draft de 64K.
- Contexto largo nativo de hasta 1M tokens en hardware de 96 GB.
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de tool calling, function calling y agentes: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Asistente multimodal local en Mac Studio: el modelo puede procesar imágenes junto a texto conversacional mediante la torre de visión incluida, sin salir del ecosistema Apple Silicon, gracias a que DankAttn v2026.12.06+ carga el subpaquete `vision/` automáticamente.
- Análisis de documentos extensos con contexto de 1M tokens: en un Mac de 96 GB se puede mantener una ventana nativa de 1M tokens (~64 GiB wired con 4×32K lanes), adecuado para resumir o consultar repositorios y corpus largos sin trocear.
- Generación de código asistida con baja latencia: con decodificación especulativa (DFlash2 y MTP) y 112,5 tok/s en decodificación simple (M=1), es viable para autocompletado y revisión de código en local.
- Servidor OpenAI-compatible local: DankAttn expone un servidor compatible con la API de OpenAI (`dankattn run qwen4-35b-w8`), lo que permite sustituir llamadas a la nube en prototipos y herramientas internas.
- Evaluación de cuantización y reproducibilidad: el paquete documenta KL, acuerdo top-1 y bit-exactness (64/64 con `max |diff| = 0`), útil como referencia para investigadores que comparan esquemas W4 vs W8.
- Inferencia privada sin conexión: al ejecutarse íntegramente en hardware local con pesos mmapped desde SSD, encaja en escenarios con requisitos de confidencialidad de datos.
- Experimentación con MoE y decodificación especulativa: los selectores `DANKATTN_DRAFTER=auto|dflash2|mtp|none` permiten comparar estrategias de draft en un mismo modelo.

## Benchmarks y rendimiento

Datos publicados por el autor en el README (M5 Ultra 96 GB, DankAttn v2026.12.04):

| Metrica | Valor |
|---|---|
| KL media vs BF16 (W8, este pack) | 0,0254 |
| Acuerdo top-1 vs BF16 (W8) | 93,4% |
| KL media vs BF16 (W4g64) | 0,0650 |
| Acuerdo top-1 vs BF16 (W4g64) | 90,7% |
| KL por secuencia (512/e1/e2/e3/e4) | 0,0196 / 0,0311 / 0,0325 / 0,0185 / 0,0255 |
| Top-1 por secuencia | 95,1% / 90,2% / 91,2% / 96,3% / 94,1% |
| Decode M=1 | 7,835 ms GPU / 112,5 tok/s wall |
| Decode M=4 | 10,82 ms |
| Decode M=8 | 12,96 ms |
| Prefill 8K wall | 7.484 tok/s (7.671 con `DANKATTN_HCT=256`) |
| Bit-exactness (`vtest`) | 64/64, max abs diff = 0 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Memoria unificada: ~37,8 GB de pesos mapeados; ~24,7 GiB de buffers de estado para 1M de contexto con 4×32K lanes (~64 GiB wired en total).
- Hardware objetivo: Apple Silicon con Metal 4 / `MetalPerformancePrimitives`; recomendado 64 GB+, ideal en Mac Studio M5 Ultra de 96 GB. Macs de 64 GB ejecutan 128K–256K de contexto con comodidad.
- Almacenamiento: ~48,5 GB en SSD local (~35,8 GB tronco + MTP W8 + cabeza draft 64K + DFlash2 + 471 MB `vision/` + 11,9 GiB `ngram.bin`).
- GPU NVIDIA/AMD: no soportado según la información disponible (motor Metal exclusivo para Apple Silicon).
- Despliegue: motor DankAttn v2026.12.06+ (`dankattn pull qwen4-35b-w8`, `dankattn run qwen4-35b-w8`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Variante para 32 GB: `Dankpaws/Qwen4-35B-A3B-DankAttn-w4g64` (21,7 GB mapeados).
- Latencia/throughput: ver tabla de benchmarks (112,5 tok/s decode M=1; 7.484 tok/s prefill 8K).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | KL vs BF16 | Licencia | Hardware |
|---|---|---|---|---|---|---|
| Este pack (DankAttn w8) | 35B MoE (~3B activos) | 1M nativo (96 GB) | W8-g64 / W8-g128 | 0,0254 | Apache 2.0 | Apple Silicon 64/96 GB |
| DankAttn w4g64 | 35B MoE (~3B activos) | No disponible | W4-g64 | 0,0650 | Apache 2.0 | Apple Silicon 32 GB+ |
| Qwen/Qwen4-35B-A3B (base) | 35B MoE (~3B activos) | No disponible | BF16 | referencia | Apache 2.0 | GPU/servidor de gran memoria |
| RadixArk/Qwen4-35B-A3B-Dflash2 | No disponible | No disponible | W4-g64 (drafter) | No disponible | No disponible | Integrado como drafter |

## Limitaciones y advertencias

- Exclusivo de Apple Silicon con Metal 4; no es portable a CUDA ni a motores estándar como vLLM o llama.cpp.
- Requiere DankAttn v2026.12.06+ para visión y DFlash2 acelerado; versiones anteriores operan solo texto e ignoran `vision/`.
- En Macs de 64 GB el contexto práctico baja a 128K–256K; el 1M nativo exige 96 GB.
- La tabla PLE (~20.5B parámetros) se lee desde SSD con mmap; el rendimiento depende de la velocidad del almacenamiento (el prefill de 8K incluye acceso en frío a SSD).
- La cuantización introduce divergencia frente a BF16 (KL 0,0254, acuerdo top-1 93,4%); no es bit-exacta salvo en el test `vtest` documentado.
- Idiomas soportados, sesgos, riesgo de alucinación y soporte de tool calling no están documentados en la información disponible.
- Licencia Apache 2.0 heredada del modelo base; el motor DankAttn es MIT. Verificar términos del modelo base Qwen4-35B-A3B para uso comercial.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; ecosistema y soporte comunitario limitados.

## Enlaces

- Hugging Face: https://huggingface.co/Dankpaws/Qwen4-35B-A3B-DankAttn-w8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante W4 para 32 GB: https://huggingface.co/Dankpaws/Qwen4-35B-A3B-DankAttn-w4g64
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor DankAttn (GitHub): https://github.com/Dankpaws/DankAttn
