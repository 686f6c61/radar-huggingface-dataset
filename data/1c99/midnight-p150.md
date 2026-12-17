# 1c99/midnight-p150

## Resumen

`1c99/midnight-p150` es un paquete de despliegue para hardware Tenstorrent p150 del modelo `kaiko-ai/midnight` (Midnight-12k), un ViT-g/14 de 1.140 millones de parámetros con arquitectura DINOv2 (MLP con SwiGLU y sin tokens de registro) entrenado sobre imágenes de histología por kaiko.ai. No es un modelo de lenguaje ni un generador de texto: es un extractor de características visuales que convierte una tesela RGB de 224 x 224 píxeles a 0,5 micrómetros por píxel en un vector de 3072 valores (token CLS y media de los 256 tokens de parche, concatenados).

El paquete no modifica los pesos originales (licencia MIT) y añade todo lo necesario para ejecutar la inferencia sobre una tarjeta Tenstorrent p150 mediante `tt-model-manager` 0.1.0, con dos perfiles de servicio (`fast` y `accurate`) y un servidor HTTP propio en el puerto 20000. Es relevante para equipos de patología computacional que quieran acelerar la extracción de embeddings de teselas y diapositivas completas fuera de GPU convencionales, con latencias medidas de 20,9 ms por tesela en modo `fast` y un rendimiento de hasta 101,7 teselas por segundo en lotes de 64.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision Transformer ViT-g/14 con arquitectura DINOv2, MLP con SwiGLU, sin tokens de registro |
| Parámetros totales | 1,14 mil millones (1.14B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplicable (modelo de visión; entrada de una tesela de 224 x 224 RGB) |
| Tipos de cuantización | `bfloat8_b` para pesos de matmul en bloque (excepto fc2 en bf16) en el perfil `fast`; bf16 en el perfil `accurate` |
| Idiomas soportados | no disponible (modelo de imagen, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`, descargado en tiempo de servicio desde `kaiko-ai/midnight` en el commit `adc6b15679c981cce6f9b018bbad09d16eeeda9f`) |

## Arquitectura y entrenamiento

El modelo base es Midnight-12k, un ViT-g/14 de 1.140 millones de parámetros con arquitectura DINOv2 y MLP con SwiGLU, sin tokens de registro, entrenado por kaiko.ai sobre imágenes de histología. La entrada es una tesela RGB de 224 x 224 píxeles a 0,5 micrómetros por píxel, normalizada con media y desviación estándar de 0,5. La salida es un embedding de 3072 valores formado por el token CLS y la media de los 256 tokens de parche tras la LayerNorm final, concatenados según recomienda la model card original. Los detalles de entrenamiento y evaluación se remiten a Karasikov et al. 2025 (arXiv:2504.05186).

El paquete `midnight-p150` no reentrena ni modifica los pesos: los descarga en tiempo de servicio y los ejecuta sobre Tenstorrent p150 con dos perfiles de precisión. El perfil `fast` usa pesos `bfloat8_b` en matmul en bloque (salvo fc2 en bf16), matmuls en HiFi3, atención y LayerNorm en HiFi4, acumulación en fp32, activaciones de matmul en bf16 y flujo residual en fp32. El perfil `accurate` (por defecto) usa pesos bf16 y todos los matmuls, atención y LayerNorm en HiFi4 con acumulación fp32. La primera ejecución compila kernels para el dispositivo, lo que tarda varios minutos.

## Capacidades

- Extracción de características de imágenes: genera un embedding de 3072 valores por tesela de histología de 224 x 224 a 0,5 mpp.
- Procesamiento de diapositivas completas: la API Python `embed_slide` trocea una diapositiva en el host (máscara de tejido Otsu, rejilla de 0,5 mpp) y embebe todas las teselas.
- Inferencia por lotes: `tt_midnight.api.Midnight.embed_tiles` embebe un lote de teselas en una sola llamada al dispositivo.
- Servicio HTTP propio: `POST /predict` acepta una tesela en JSON (imagen en base64 PNG o JPEG) y devuelve `model`, `backend`, `profile`, `embedding` (3072 valores), `embedding_norm` y `timing_ms`. `GET /health` y `GET /info` informan del estado.
- No expone una API de chat compatible con OpenAI: los formatos de petición y respuesta son propios del modelo.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Recuperación de teselas de patología: indexar los embeddings de 3072 valores de miles de teselas y usarlos para búsqueda por similitud y recuperación de regiones morfológicamente parecidas en una colección de diapositivas.
- Agrupamiento no supervisado de tejidos: aplicar clustering sobre los embeddings para descubrir patrones histológicos y segmentar regiones de una diapositiva sin etiquetas.
- Entrenamiento de sondas lineales: usar los embeddings congelados como características de entrada para clasificadores lineales de tareas histológicas concretas, aprovechando que el modelo base ya está preentrenado en histología.
- Agregadores a nivel de diapositiva: combinar los embeddings de todas las teselas de una diapositiva con `embed_slide` para construir representaciones de diapositiva completa destinadas a modelos de clasificación o pronóstico en investigación.
- Aceleración en hardware Tenstorrent: desplegar la extracción de características en una p150 cuando no se dispone de GPU, con 20,9 ms por tesela en modo `fast` y 101,7 teselas por segundo en lotes de 64.
- Procesamiento por lotes de biobancos: embeder lotes grandes de teselas con `embed_tiles` en una sola llamada al dispositivo para construir un índice de características de un conjunto de diapositivas.
- Validación de pipelines de patología computacional: comparar los embeddings del dispositivo con la referencia en fp32 sobre CPU mediante la comprobación de precisión v2 incluida en el repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card indica explícitamente que no se ejecutó evaluación de tareas en el dispositivo y que la precisión aguas abajo es la de la model card original.

Sí se publican medidas de velocidad y una comprobación de precisión numérica frente a la referencia en fp32 sobre CPU:

| Medida | Perfil `fast` | Perfil `accurate` |
|---|---|---|
| Codificador, replay de traza, lote 1 (p50, N=50) | 20,9 ms | 23,3 ms |
| Codificador, replay de traza, lote 64 (p50, N=50) | 629,1 ms | 751,6 ms |
| Rendimiento del codificador, lote 64 | 101,7 teselas/s | 85,1 teselas/s |
| `Midnight.embed_tiles` en modo eager, lote 1 (p50, N=50) | 21,6 ms | 23,7 ms |
| `POST /predict` servido, tiempo de cliente (p50, N=50) | 25,5 ms | 27,9 ms |
| Comprobación de precisión v2 (WAVEFIVE p150a, 2026-12-15) | 9 PASS, 3 NOT-GATED | 9 PASS, 3 NOT-GATED |

Las medidas de velocidad se tomaron en un p150a del PC de pruebas WAVEFIVE (AMD Ryzen 7 9700X, 64 GB DDR5, PCIe Gen5 x16, Ubuntu 24.04.5, tt-metal v0.81.0-rc1 `18b718f8`), con lote 1 salvo indicación. La comprobación de precisión mide la concordancia con el mismo modelo en fp32 sobre CPU, no la precisión clínica.

## Requisitos de hardware

- Hardware obligatorio: Tenstorrent p150 (malla P150). No hay soporte para GPU NVIDIA, AMD ni CPU como destino de inferencia.
- Espacio en disco: 4,5 GB libres para la descarga de pesos (`kaiko-ai/midnight`, `model.safetensors`), que no van incluidos en la imagen Docker.
- Software: CLI de Tenstorrent `tt` (`uv tool install tenstorrent`), Docker y `tt-model-manager` 0.1.0 (esquema de manifiesto 5.1). Alternativa sin `tt-cli`: `tt-model serve 1c99/midnight-p150`.
- Despliegue: `tt serve 1c99/midnight-p150` descarga la imagen Docker y los pesos, arranca el servidor HTTP en el puerto 20000 (o el siguiente libre) y compila kernels en el primer arranque, que tarda varios minutos.
- Latencia y rendimiento: 20,9 ms por tesela en `fast` y 23,3 ms en `accurate` (lote 1); 101,7 y 85,1 teselas por segundo en lote 64, respectivamente.
- No cabe en GPU de consumo: el destino es exclusivamente la p150.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `1c99/midnight-p150` | 1,14B | Tesela 224 x 224 RGB a 0,5 mpp | Extracción de características de histología sobre p150 | MIT | Hugging Face, requiere hardware Tenstorrent p150 |
| `kaiko-ai/midnight` (Midnight-12k) | 1,14B | Tesela 224 x 224 RGB a 0,5 mpp | Extracción de características de histología (modelo base) | MIT | Hugging Face, ejecutable en CPU/GPU con transformers |
| Otros extractores ViT de patología | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa es con su propio modelo base: `midnight-p150` usa exactamente los mismos pesos y la misma salida de 3072 valores, pero sustituye la ejecución en CPU/GPU por un paquete optimizado para p150 con perfiles de precisión y servidor HTTP propio. No se dispone en la información proporcionada de datos de otros modelos comparables.

## Limitaciones y advertencias

- Uso exclusivamente de investigación: no es un dispositivo médico, no sirve para diagnóstico ni para ninguna decisión clínica. Los embeddings son características para sondas y agregadores de investigación, no un diagnóstico.
- La entrada debe ser una única tesela RGB de 224 x 224 píxeles a 0,5 micrómetros por píxel; teselas de otro tamaño lanzan `ValueError`.
- `POST /predict` acepta una sola tesela por petición; los lotes solo se procesan mediante la API Python (`embed_tiles`, `embed_slide`).
- No se ejecutó evaluación de tareas en el dispositivo: la precisión aguas abajo es la de la model card original de `kaiko-ai/midnight`.
- Las medidas se tomaron en un único host p150a: velocidad el 2026-12-10, comprobación de precisión v2 el 2026-12-15 y comprobación de bits el 2026-12-17. No se ejecutó el simulador ttsim.
- Dependencia estricta de hardware Tenstorrent p150 y de Docker; no hay ruta de despliegue en GPU ni en CPU dentro de este paquete.
- Los pesos no se redistribuyen en el repositorio: se descargan en tiempo de servicio desde `kaiko-ai/midnight` en un commit fijado, por lo que la disponibilidad del paquete depende de que ese repositorio siga accesible.
- Sin capacidades lingüísticas ni multilingües: no es adecuado para tareas de texto, chat o agentes.
- Riesgo de alucinación no aplicable en el sentido habitual, pero los embeddings no deben interpretarse como evidencia clínica ni usarse para decisiones sobre pacientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/1c99/midnight-p150
- Modelo base: https://huggingface.co/kaiko-ai/midnight
- Artículo de referencia (Karasikov et al. 2025): https://arxiv.org/abs/2504.05186
- Repositorio del paquete: https://github.com/1c99/midnight-p150
- Documentación de precisión: https://github.com/1c99/midnight-p150/blob/main/docs/ACCURACY.md
- Documentación de rendimiento: https://github.com/1c99/midnight-p150/blob/main/docs/PERFORMANCE.md
- `tt-model-manager`: https://github.com/tenstorrent/tt-model-manager
- Prerrequisitos de la CLI de Tenstorrent: https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
- Tesela de ejemplo (CC0, de openslide-testdata CMU-1.svs): https://huggingface.co/1c99/midnight-p150/resolve/main/code/tt_midnight/samples/cmu1_t0.png
