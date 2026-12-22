# moconnor/Qwen3.8-27B-QB2-ttq

## Resumen

Repositorio de pesos pre-cuantizados en formato `.ttq` (Tenstorrent Tensor Quantized) más un tokenizador `vocab.gguf`, derivados de Qwen3.8-27B y del drafter DFlash2. El objetivo es servir el modelo completo (texto, imagen, vídeo, tool calling y decodificación especulativa) en un Tenstorrent Blackhole QuietBox 2 de 4 chips mediante el stack `qwen-tt` / `tt-model`.

El paquete incluye tres artefactos cuantizados: el modelo principal en BFP4 (MLP y capas GDN) con BFP8 en atención y cabeza de salida, un drafter DFlash2 de 5 capas en BFP8 y el codificador de visión (ViT de 27 bloques con merger 2×2) también en BFP8. El repositorio ocupa 21,1 GB en total y está publicado bajo Apache-2.0, lo que permite uso comercial sin restricciones adicionales.

Es relevante porque no es una cuantización GGUF genérica para GPU: está orientada específicamente al hardware Tenstorrent Blackhole y a un flujo de despliegue concreto (`tt-model serve`), con hashes SHA-256 y revisión de origen documentados para cada fichero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.8-27B) con capas GDN y atención; incluye ViT de 27 bloques con merger 2×2 y drafter DFlash2 de 5 capas |
| Parametros totales | 27B (modelo base Qwen3.8-27B); drafter DFlash2 y ViT no detallados |
| Parametros activos | no disponible |
| Longitud de contexto | 262K tokens (según model card) |
| Tipos de cuantizacion | BFP4 (RTN) en MLP/GDN, BFP8 en atención, cabeza de salida, drafter y visión |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.ttq` (Tenstorrent) + `vocab.gguf` (tokenizador GGUF) |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo nuevo: redistribuye pesos ya entrenados de `Qwen/Qwen3.8-27B` (revisión `1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0`) y del drafter `incoai/Qwen3.8-27B-DFlash2` (revisión `dedf8df68adfb1afeaf7b7480c0a0243108177b4`), convertidos a formatos de cuantización de bloque propios de Tenstorrent (BFP4/BFP8, es decir, coma flotante de bloque).

La cuantización aplicada es RTN (round-to-nearest) con BFP4 para los bloques MLP y GDN y BFP8 para atención y cabeza de salida. El drafter DFlash2 se mantiene en BFP8 con 5 capas más un selector, y el ViT de 27 bloques con merger 2×2 también en BFP8. La decodificación especulativa se apoya en ese drafter de 5 capas. No se documentan en la información disponible detalles sobre datos de entrenamiento, número de tokens, composición del dataset ni fases de RLHF/DPO del modelo base.

## Capacidades

- Generación de texto y razonamiento conversacional (pipeline `image-text-to-text`).
- Procesamiento de imagen y vídeo mediante el codificador de visión incluido.
- Tool calling / function calling, según la model card.
- Decodificación especulativa con el drafter DFlash2 de 5 capas.
- Ventana de contexto de 262K tokens.
- Capacidades multilingües: no disponible.
- Modo thinking u otras capacidades especiales: no disponible (la model card no las menciona).

## Casos de uso

- Despliegue en hardware Tenstorrent Blackhole: servir el modelo con `tt-model serve moconnor/qwen3.8-27b-qb2-regen` en un QuietBox 2 de 4 chips, evitando la conversión manual de pesos.
- Asistente multimodal con contexto largo: análisis de documentos extensos combinando texto e imágenes dentro de la ventana de 262K tokens.
- Automatización con tool calling: integrar el modelo en flujos de agentes que invocan funciones externas (APIs, bases de datos) gracias al soporte declarado de function calling.
- Procesamiento de vídeo e imagen en local: clasificación, descripción o extracción de información de fotogramas usando el ViT incluido en BFP8.
- Evaluación de cuantización BFP4/BFP8: comparar la calidad del modelo cuantizado frente al original Qwen3.8-27B para decidir si la pérdida de precisión es aceptable en producción.
- Inferencia de baja latencia con decodificación especulativa: usar el drafter DFlash2 para reducir el coste por token en cargas interactivas.
- Reproducibilidad y auditoría: verificar los ficheros mediante los SHA-256 publicados antes de desplegar en entornos regulados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware objetivo: Tenstorrent Blackhole QuietBox 2 con 4 chips (requisito explícito de la model card).
- Tamaño en disco: 21,1 GB en total (18 GiB modelo principal, 2,1 GiB drafter, 473 MiB visión, 11 MiB tokenizador).
- VRAM en GPU: no disponible; los pesos `.ttq` están pensados para el stack de Tenstorrent, no para CUDA.
- GPU consumer (RTX 4090, etc.): no soportado por el formato `.ttq`; requeriría reconvertir a GGUF u otro formato.
- Opciones de despliegue: `tt-model serve` (tt-model-manager de Tenstorrent) y el repositorio `moconnor/qwen3.8-27b-qb2-regen`. vLLM, llama.cpp, Ollama o TGI no están documentados para este paquete.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| moconnor/Qwen3.8-27B-QB2-ttq | 27B | 262K | `.ttq` + GGUF tokenizer | Apache-2.0 | Tenstorrent Blackhole QB2 |
| Qwen/Qwen3.8-27B | 27B | 262K | safetensors (no disponible en detalle) | Apache-2.0 | GPU / TPU genéricos |
| incoai/Qwen3.8-27B-DFlash2 | 27B + drafter | no disponible | no disponible | Apache-2.0 (según este repo) | GPU genéricas |

La diferencia clave frente a los modelos base es el formato y el hardware: este repositorio no aporta un modelo nuevo, sino una conversión cuantizada y empaquetada para Blackhole. No hay datos de benchmarks que permitan comparar rendimiento entre las tres variantes.

## Limitaciones y advertencias

- Formato propietario `.ttq`: no es portable a GPUs NVIDIA/AMD sin reconversión; el uso queda atado al stack `tt-model` y a hardware Tenstorrent.
- Cuantización agresiva: BFP4 en MLP y GDN puede degradar la calidad frente al modelo original; no se publican evaluaciones que cuantifiquen la pérdida.
- Sin benchmarks: no hay datos de MMLU, HumanEval, GSM8K ni similares en la información disponible.
- Idiomas soportados no declarados: no se puede asumir cobertura multilingüe sin verificar.
- Riesgo de alucinación: inherente a modelos de 27B; no hay documentación específica de mitigaciones.
- Sesgos conocidos: no disponibles.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones de los repositorios de origen (`Qwen/Qwen3.8-27B` e `incoai/Qwen3.8-27B-DFlash2`).
- Repositorio con 649 descargas y 0 likes: poca validación comunitaria; el autor no es el desarrollador original del modelo.
- La model card no documenta el pipeline de conversión ni scripts de reproducción más allá de los hashes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/moconnor/Qwen3.8-27B-QB2-ttq
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Drafter DFlash2: https://huggingface.co/incoai/Qwen3.8-27B-DFlash2
- Stack de servicio: https://huggingface.co/moconnor/qwen3.8-27b-qb2-regen
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
