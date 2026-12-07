# moconnor/Qwen4-35B-A3B-QB2-ttq

## Resumen

Qwen4-35B-A3B-QB2-ttq es un paquete de pesos pre-cuantizados del modelo Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) desarrollado originalmente por el equipo Qwen de Alibaba. Esta variante concreta, publicada por el usuario moconnor, adapta el modelo base para su ejecución en hardware Tenstorrent Blackhole, concretamente en una QuietBox 2 con cuatro chips (2× p300c). El paquete incluye además el drafter DFlash2 para decodificación especulativa, la torre de visión y una tabla de embeddings por capa (PLE) residente en RAM del host.

El modelo resuelve el problema de desplegar un MoE multimodal de gran tamano en aceleradores no convencionales: los pesos se han cuantizado en una sola pasada round-to-nearest a formatos nativos Block Floating-Point (BFP4 para los expertos enrutados y BFP8 para las partes densas), sin calibración ni doble cuantización. El resultado son ficheros `.ttq` listos para servir con el runtime `tt-model` de Tenstorrent.

La relevancia actual reside en que demuestra una ruta de despliegue para modelos de 35B parámetros totales con 3B activos, contexto de 256K, visión integrada, tool calling y decodificación especulativa sobre silicio alternativo a las GPU. La licencia Apache-2.0 del modelo base facilita su uso comercial, aunque el formato de pesos está atado al ecosistema Tenstorrent.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atencion QSA, capas GDN, torre de vision ViT y decodificador especulativo DFlash2 |
| Parametros totales | 35B (segun denominacion del modelo base) |
| Parametros activos | 3B (segun denominacion del modelo base) |
| Longitud de contexto | 256K tokens |
| Tipos de cuantizacion | BFP4 (expertos enrutados), BFP8 (densas, compartidas, QSA, GDN, LM-head, MTP), BF16 (router y embeddings), BFP8 en tabla PLE |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.ttq` (Tenstorrent), `.bin` para tabla PLE, safetensors BF16 como origen upstream |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parámetros totales y 3B activos por token, lo que permite un coste de cómputo por inferencia comparable a un modelo denso de 3B. Incorpora mecanismos de atención QSA y capas GDN, además de un router de expertos mantenido en BF16 en esta cuantización. La variante DFlash2 añade un drafter de 5 capas densas de tipo Qwen3 con un selector de rango 256, pensado para decodificación especulativa, y se complementa con decodificación especulativa adaptativa MTP-2/1 y SAM.

Esta distribución concreta no ha sido reentrenada: todos los tensores se han cuantizado en una sola pasada RTN desde los safetensors BF16 upstream (`Qwen/Qwen4-35B-A3B` en el commit `849378c8` y `RadixArk/Qwen4-35B-A3B-Dflash2` en el commit `cb9d9b21`), sin dataset de calibración ni doble cuantización. La torre de visión es un ViT de 27 capas con merger espacial 2×2 cuantizado a BFP8. La tabla PLE (Per-Layer Embedding) es una tabla n-gram de 160.003.584 × 128 entradas en BFP8, mapeada en memoria del host mediante `mmap`. No se dispone de información sobre el dataset de entrenamiento original, número de tokens ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento multi-turno con ventana de 256K tokens.
- Procesamiento de imagen y texto combinados (pipeline `image-text-to-text`), con torre de visión ViT de 27 capas.
- Tool calling y function calling, según la model card.
- Decodificación restringida por JSON Schema (Draft 2020-12).
- Decodificación especulativa con DFlash2, SAM y MTP adaptativo 2/1.
- Capacidades multilingües: no disponible en detalle.
- Modo de razonamiento extendido: no disponible en detalle.

## Casos de uso

- Servicio de inferencia multimodal en hardware Tenstorrent: el paquete está pensado para lanzarse con `tt-model serve` sobre una QuietBox 2, permitiendo desplegar un MoE de 35B con visión sin GPU NVIDIA.
- Generación de JSON estructurado en pipelines de datos: la decodificación restringida por JSON Schema (Draft 2020-12) permite producir salidas válidas para integraciones de API, extracción de entidades o rellenado de formularios sin post-procesado.
- Análisis de documentos largos con imágenes: la ventana de 256K y la torre de visión permiten procesar informes, contratos o artículos con figuras en una sola pasada.
- Agentes con tool calling: el soporte de function calling y razonamiento multi-paso encaja en orquestadores que necesitan invocar APIs externas y mantener contexto largo entre llamadas.
- Asistentes de código en entornos con aceleradores Tenstorrent: el modelo puede integrarse en pipelines de CI/CD mediante su API de serving, siempre que el hardware objetivo sea Blackhole.
- Investigación en cuantización BFP: los ficheros `.ttq` y la tabla PLE en BFP8 sirven como referencia reproducible para estudiar el impacto de la cuantización RTN sin calibración en MoE multimodales.
- Despliegue en entornos con restricciones de memoria de GPU: al residir la tabla PLE en RAM del host, se libera presión sobre la memoria del acelerador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: 4 chips Tenstorrent Blackhole en configuración QuietBox 2 (2× p300c). No es un paquete para GPU convencionales.
- VRAM/acelerador: el fichero principal `.ttq` ocupa 20,88 GiB (22,42 GB); el drafter DFlash2 515,2 MiB; la torre de visión 456,2 MiB.
- RAM del host: la tabla PLE en BFP8 requiere 20,27 GiB (21,76 GB) mapeados con `mmap`.
- Tamaño total del repo: 45,2 GB.
- GPU recomendadas: no aplica; el formato `.ttq` es específico de Tenstorrent. Para GPU habría que recurrir a los pesos BF16 upstream.
- Opciones de despliegue: `tt-model serve moconnor/qwen4-35b-a3b-qb2-regen` mediante `tt-model-manager`. No compatible con vLLM, llama.cpp, Ollama ni TGI en su formato actual.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Vision | Licencia | Formato / hardware |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-QB2-ttq (este) | 35B / 3B | 256K | Si | Apache-2.0 | `.ttq` / Tenstorrent Blackhole |
| Qwen4-35B-A3B (upstream) | 35B / 3B | 256K | Si | Apache-2.0 | safetensors BF16 / GPU |
| Qwen4-35B-A3B-Dflash2 | 35B / 3B + drafter | 256K | Si | no disponible | safetensors / GPU |

La comparativa se limita a las variantes del mismo modelo base, ya que no se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- El formato `.ttq` está atado al runtime `tt-model` y al hardware Tenstorrent Blackhole; no es portable a GPU ni a otros aceleradores sin reconversión desde los pesos BF16 upstream.
- La cuantización es RTN sin calibración, lo que puede degradar la calidad frente a los pesos BF16 originales, especialmente en tareas sensibles a precisión numérica.
- La tabla PLE reside en RAM del host y requiere 21,76 GB adicionales, lo que condiciona el dimensionado del servidor.
- No se han publicado benchmarks ni evaluaciones de calidad para esta cuantización concreta.
- Riesgo de alucinación inherente al modelo base; no se dispone de datos específicos sobre sesgos.
- Idiomas soportados no documentados en la información proporcionada.
- Aunque la licencia es Apache-2.0, conviene verificar el fichero `LICENSE` del repo y las condiciones del modelo base y del drafter DFlash2 antes de uso comercial.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/moconnor/Qwen4-35B-A3B-QB2-ttq
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Runtime de serving: https://huggingface.co/moconnor/qwen4-35b-a3b-qb2-regen
- Gestor de modelos Tenstorrent: https://github.com/tenstorrent/tt-model-manager
