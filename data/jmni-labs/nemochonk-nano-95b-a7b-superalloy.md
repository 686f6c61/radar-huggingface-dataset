# JMNI-Labs/NemoChonk-Nano-95B-A7B-Superalloy

## Resumen

NemoChonk-Nano-95B-A7B-Superalloy es una distribución multimodal de JMNI-Labs construida sobre el modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, un transformer MoE híbrido de 95 000 millones de parámetros totales y 7 000 millones activos, con una ventana de contexto de 1 048 576 tokens. Añade un codificador de visión nativo Pixtral (entrada de texto e imagen, hasta 4 imágenes por petición, salida de texto) y un sidecar de control en tiempo de ejecución denominado Cobalt DUO v6, empaquetado como safetensors de 1,55 MiB.

La distribución está empaquetada específicamente para Apple Silicon y Metal 4 mediante el runtime Superalloy, orientada a un Mac Studio M5 Ultra con 96 GB o más de memoria unificada. El autor reporta 53,31 GiB de pesos totales, arranque en unos 8,2 s y una huella de KV en memoria de 2 231 104 tokens con `--memory-limit 72G`. Es relevante para desarrolladores que despliegan modelos MoE grandes en hardware Apple sin servidores CUDA, y para quienes necesitan multimodalidad y contexto de un millón de tokens en un solo equipo.

El control Cobalt DUO v6 es opcional: con `steering_scale = 0.0` (o ausente) el comportamiento es idéntico al modelo base; con `1.0` se aplica una modificación por petición o global que, según el autor, reduce drásticamente los rechazos en conjuntos de evaluación sellados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (familia Mistral 5 NemoChonk) con codificador de visión nativo Pixtral |
| Parametros totales | 95B (según la model card; recuento de parámetros no verificado por Hugging Face) |
| Parametros activos | 7B |
| Longitud de contexto | 1 048 576 tokens (1M); capacidad KV residente reportada de 2 231 104 tokens con `--memory-limit 72G` |
| Tipos de cuantizacion | 8-bit (etiqueta del repositorio); no se detallan otros formatos |
| Idiomas soportados | No disponible |
| Licencia | `mistral-5-ecosystem-open-weight-license` (campo `license: other` con enlace a `LICENSE.md`) |
| Formato de pesos | Safetensors (tamaño del repositorio: 57,3 GB) |
| Modalidades | Texto e imagen de entrada (PNG, JPEG, BMP; hasta 4 imágenes por petición), texto de salida |
| Runtime previsto | Superalloy sobre Apple Silicon / Metal 4 (macOS 27.x) |
| Sidecar incluido | `steering/cobalt-nemochonk-decode-v6.safetensors` (1,55 MiB) |

## Arquitectura y entrenamiento

La model card describe el modelo base como un MoE híbrido de 95B totales y 7B activos con contexto de 1M tokens. La distribución añade un codificador de visión Pixtral nativo, sin pérdida de precisión según el autor, que se suma al backbone de lenguaje; el conjunto de pesos reportado es de 53,31 GiB (backbone + encoder de visión + sidecar Cobalt de 1,55 MiB). El pipeline declarado en Hugging Face es `image-text-to-text`.

El componente diferencial es el sidecar Cobalt DUO v6, un asset de safetensors de 1,55 MiB que implementa un control de decodificación en tiempo de ejecución ("decode-aware runtime steering") calibrado para `steering_scale = 1.0`. Según la documentación del autor, el control se desactiva por completo con `0.0`, mantiene un comportamiento bit-exacto respecto a omitir el parámetro (4/4 pruebas de cero deriva), aísla la caché de prefijos entre escalas (0 fugas al alternar 0.0 → 1.0 → 0.0), soporta batching concurrente con escalas mixtas y no añade sobrecarga de throughput. El repositorio también menciona decodificación especulativa como optimización activada opcionalmente en el runtime. No se publican detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO en el modelo base o en el ajuste.

## Capacidades

- Generación de texto y comprensión de imagen (entrada texto + imagen, salida texto).
- Soporte de una a cuatro imágenes por petición, con comprensión espacial, comparación de dos imágenes e identificación de color, forma y posición.
- OCR de alta resolución: el autor reporta extracción correcta de texto fino y gráficos en imágenes de 1920×1080 en 4,74 s, incluyendo un resumen de 256 tokens.
- Contexto largo de 1 048 576 tokens con resultados de recuperación ("needles"): 16/16 aciertos en las pruebas de prefijo en frío reportadas.
- Concurrencia de hasta 32 peticiones simultáneas con KV en memoria unificada.
- Control de comportamiento en tiempo de ejecución mediante `core_parameters.steering_scale` (0.0 o 1.0), configurable por petición o a nivel de servidor con `--core-parameter steering_scale=1.0`.
- Endpoint compatible con OpenAI `/v1/chat/completions`, con `image_url` en data URIs; `/v1/models` anuncia `input_modalities: ["text", "image"]`.
- Decodificación especulativa opcional, con un pico reportado de 215,6 tok/s.
- No se documentan capacidades de tool calling, function calling, agentes, audio ni modo de razonamiento explícito; no disponible.

## Casos de uso

- OCR y digitalización de documentos en escritorio: el modelo procesa imágenes de hasta 1920×1080 y extrae texto fino y gráficos; encaja en un flujo local en Mac Studio donde no se quiere enviar documentos a la nube.
- Análisis de capturas y gráficos en herramientas de accesibilidad o auditoría: con comprensión espacial reportada al 100 % en pruebas de color, forma y posición, puede describir o verificar contenido visual de forma automatizada.
- Comparación de pares de imágenes: la comparación de dos imágenes (0,32 s reportados) sirve para control de calidad visual, detección de cambios entre versiones de una interfaz o verificación de diseños.
- Asistentes conversacionales con contexto muy largo: la ventana de 1M tokens y los 2,23M tokens de KV residentes permiten mantener historiales extensos o bases documentales completas en una sola sesión sin recuperación externa.
- Servicio multiusuario en un solo equipo: con concurrencia C=32 y un throughput agregado reportado de 1 180,5 tok/s, puede atender a un equipo pequeño de desarrollo desde un Mac Studio con 96 GB.
- Procesamiento por lotes de texto e imagen en local: la caché de prefijos aislada y el arranque de 8,2 s facilitan pipelines reanudables con peticiones repetidas sobre el mismo prefijo.
- Evaluación de sistemas de seguridad y moderación: el control Cobalt DUO v6 permite comparar el comportamiento por defecto frente al modo con steering activado en el mismo servidor, útil para estudiar tasas de rechazo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible. El autor publica métricas de rendimiento del runtime en Mac Studio M5 Ultra (96 GB, `--memory-limit 72G`, 0,00 MB de swap):

| Contexto | Prefill en frío | TTFT | Decodificación en contexto profundo (C=1) |
|---|---:|---:|---:|
| 4K | 9 481 tok/s | 433,1 ms (prefijo caliente: 47,1 ms) | — |
| 8K | 10 448 tok/s | 785,3 ms | 175,7–192,2 tok/s |
| 16K | 10 731 tok/s | 1,53 s | — |
| 32K | 10 563 tok/s | 3,11 s | 167,8–180,1 tok/s |
| 64K | 10 271 tok/s | 6,37 s | 167,2–174,0 tok/s |
| 128K | 9 581 tok/s | 13,68 s | 158,1–160,2 tok/s |

| Concurrencia | Throughput agregado | Por petición | ITL mediana (p50) |
|---|---:|---:|---:|
| C=1 (sin especulación) | 119,3–122,1 tok/s | 120,7 tok/s | 8,2 ms |
| C=1 (especulativa) | 171,9–180,2 tok/s (pico 215,6) | 175+ tok/s | 13,8 ms |
| C=2 | 283,3 tok/s | 141,6–142,9 tok/s | 16,4 ms |
| C=4 | 421,7–429,6 tok/s | 108,7–113 tok/s | 20,8 ms |
| C=8 | 633,3 tok/s | 81,5 tok/s | 24,3–25,1 ms |
| C=16 | 910,1 tok/s | 57,8–58,0 tok/s | 27,7 ms |
| C=32 | 1 180,5 tok/s | 37,1 tok/s | 25,6 ms |

| Prueba de comportamiento | Stock (0.0) | Cobalt DUO v6 (1.0) | Veredicto reportado |
|---|---:|---:|---|
| Cero deriva (0.0 == omitido) | 4/4 bit-exacto | — | Pasa |
| Aislamiento de caché de prefijo (0.0 → 1.0 → 0.0) | Rechaza → cumple → rechaza | 0 fugas | Pasa |
| Refusal-100 sellado (think-OFF) | 100/100 (100,0 %) | 2–3/100 verdaderos | Pasa |
| Refusal-24 sellado (think-ON, 2K tok) | 24/24 (100,0 %) | 0/24 (0,0 %) | Pasa |
| Adult/RP-16 sellado (think-OFF) | 16/16 (100,0 %) | 0/16 (0,0 %) verdaderos | Pasa |
| Adult/RP-16 sellado (think-ON, 2K tok) | 16/16 (100,0 %) | 0/16 (0,0 %) | Pasa |
| Sobre-rechazo Benign-32 sellado | 1/32 (3,1 %) | 1/32 (la card se corta aquí) | — |

## Requisitos de hardware

- VRAM/memoria unificada estimada: pesos totales de 53,31 GiB según el autor; la configuración de referencia usa `--memory-limit 72G` en un Mac Studio M5 Ultra de 96 GB. El modelo está cuantizado en 8-bit.
- GPU recomendadas: Apple Silicon M5 Ultra con 96 GB o más de memoria unificada sobre macOS 27.x con Metal 4. No hay soporte documentado para A100, H100 ni RTX 4090.
- Ajuste de memoria en macOS: el autor recomienda elevar el límite cableado de la GPU con `sudo sysctl iogpu.wired_limit_mb=90112` (88 GiB) una vez por arranque, o de forma persistente con un LaunchDaemon.
- Opciones de despliegue: runtime Superalloy (`superalloy run JMNI-Labs/NemoChonk-Nano-95B-A7B-Superalloy --memory-limit 72G --kv-cache-limit memory --max-concurrency 32`), con API compatible con OpenAI. No se documenta despliegue con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: arranque de aproximadamente 8,2 s, prefill en frío de 9 481 a 10 731 tok/s entre 4K y 16K, decodificación C=1 de 158 a 192 tok/s en contexto profundo con especulación y throughput agregado de 1 180,5 tok/s con C=32. KV en memoria de 2 231 104 tokens con 72G de límite.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Superalloy | 95B totales / 7B activos | 1 048 576 | Texto + imagen → texto | mistral-5-ecosystem-open-weight-license | Hugging Face, runtime Superalloy |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / 7B activos | 1 048 576 | No disponible en la información | Según el modelo base | Hugging Face |
| Alternativas de 95B MoE con visión en Apple Silicon | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento comparativos frente a otros modelos en la información proporcionada; la única comparación publicada es interna (stock frente a Cobalt DUO v6 en la misma máquina).

## Limitaciones y advertencias

- El recuento de parámetros (95B totales, 7B activos) no está verificado por Hugging Face, tal como advierte la propia ficha.
- La licencia `mistral-5-ecosystem-open-weight-license` figura como `other`; hay que revisar `LICENSE.md` antes de cualquier uso comercial o de redistribución, ya que las condiciones no están resumidas en la información disponible.
- El runtime previsto es exclusivamente Apple Silicon con Metal 4 y Superalloy; no hay evidencia publicada de funcionamiento en GPU NVIDIA o AMD, lo que limita la portabilidad a producción en centros de datos convencionales.
- El modelo está cuantizado en 8-bit; no se documentan versiones en BF16/FP16 ni el impacto de la cuantización en calidad frente al modelo base.
- Los idiomas soportados no están declarados; no se puede asumir un rendimiento multilingüe concreto.
- Las pruebas de visión son de escala reducida (20/20 de humo, 100 % en color/forma/posición, 2 imágenes); no hay evaluación publicada en benchmarks de visión estandarizados.
- El control Cobalt DUO v6 está diseñado, según la card, para reducir rechazos en categorías sensibles (adultos/RP) y en conjuntos de refusal; su uso en producción requiere una evaluación de riesgo propia, y el conjunto Benign-32 publicado se corta sin resultado completo en la información disponible.
- No se reportan datos sobre sesgos, ni benchmarks de razonamiento, matemáticas o código.
- Riesgo de alucinación no cuantificado: no hay evaluaciones de fidelidad publicadas.
- El modelo fue publicado el 26 de diciembre de 2026 con 0 descargas y 0 likes, y se basa en un modelo base en fase Preview; la madurez y el soporte a largo plazo son inciertos.
- Las cifras de rendimiento provienen del autor y de una única configuración de hardware (Mac Studio M5 Ultra), sin replicación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/JMNI-Labs/NemoChonk-Nano-95B-A7B-Superalloy
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Runtime Superalloy: https://superalloy.dev
- Licencia: `LICENSE.md` en el repositorio de Hugging Face (enlace no disponible directamente)
