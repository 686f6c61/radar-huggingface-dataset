# 60k41p/nemochonk-nano-95b-a7b-preview-native

## Resumen
NemoChonk-Nano-95B-A7B-Preview-native es una conversión cuantizada y autocontenida al formato nativo de Radiance (`.rad`) del modelo multimodal mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario 60k41p. El objetivo es ofrecer un contenedor listo para servir en GPUs AMD RDNA4 (ROCm) sin necesidad de reconversión, con la torre de visión Pixtral, el tokenizador, la plantilla de chat y un borrador especulativo MTP incluidos en un único fichero de 58,80 GiB.

El modelo subyacente es un MoE de 95 000 millones de parámetros totales con 7 000 millones activos, arquitectura tipo `mistrallarge5` y ventana de contexto de hasta 1 048 576 tokens, orientado a tareas image-text-to-text. Es relevante ahora porque permite ejecutar un modelo de ese tamaño con destilación de expertos y decodificación especulativa sobre dos Radeon AI PRO R9700, algo poco común en el ecosistema abierto dominado por CUDA.

Se trata de una conversión, no de un entrenamiento nuevo: el troncal se conserva en BF16 y los expertos enrutados mantienen el formato Mistral MXFP4 sin recuantización IQ8R.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | mistrallarge5 (transformer MoE) |
| Parámetros totales | 95B (según el nombre del modelo) |
| Parámetros activos | 7B (A7B) |
| Longitud de contexto | 1 048 576 tokens (configuración de servido) |
| Tipos de cuantización | BF16 (troncal), MXFP4 (expertos enrutados) |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License |
| Formato de pesos | `.rad` (contenedor nativo de Radiance) |

## Arquitectura y entrenamiento
El modelo emplea una arquitectura transformer con mezcla de expertos, identificada en el contenedor como `mistrallarge5`. El troncal se almacena en BF16 y los expertos enrutados en MXFP4 copiados bit a bit desde el modelo original, sin recuantización adicional. Incluye una torre de visión Pixtral para entrada image-text-to-text y un borrador especulativo MTP para decodificación especulativa.

No se dispone en la información proporcionada de datos sobre el volumen de entrenamiento, la composición del dataset ni el procedimiento de alineación (RLHF/DPO) del modelo base. La conversión se realizó con Radiance 2.13.0 aplicando una receta (`nemochonk-nano-preview.recipe`) que preserva el formato de los expertos.

## Capacidades
- Generación de texto y razonamiento, con niveles de esfuerzo configurables mediante `reasoning_effort` (`low`, `high`, `max`).
- Entrada multimodal imagen-texto: procesamiento de imágenes mediante la torre de visión Pixtral.
- Contexto extenso de hasta 1 048 576 tokens, apto para documentos largos y conversaciones multi-turno.
- Decodificación especulativa mediante borrador MTP (4 tokens especulativos en la configuración recomendada).
- Muestreo configurable con `temperature=1.0`, `top_p=1.0` y `min_p=0.005`.
- Despliegue en ROCm/RDNA4 con paralelismo tensorial (`tp: 2`) y colocación escalonada de expertos (`expert_tiered`).
- Soporte de tool calling y capacidades de agente: no disponible en la información proporcionada.

## Casos de uso
- Servicio de inferencia multimodal en infraestructura AMD: el contenedor `.rad` se carga directamente en Radiance 2.13.0 o superior sobre 2x Radeon AI PRO R9700 con `tp: 2`, sin conversión previa, lo que simplifica el despliegue en entornos ROCm.
- Análisis de documentos e imágenes de larga extensión: la ventana de 1 048 576 tokens permite procesar informes completos con figuras en una sola pasada.
- Razonamiento en varios niveles: ajustando `reasoning_effort` entre `low` y `max` se puede equilibrar latencia y profundidad de razonamiento según la tarea.
- Generación acelerada con decodificación especulativa: el borrador MTP incluido reduce el número de pasos de decodificación en escenarios de generación larga.
- Investigación sobre cuantización híbrida: útil para estudiar la preservación de calidad con troncal BF16 y expertos MXFP4 sin recuantización.
- Evaluación de rendimiento en RDNA4: el contenedor sirve de referencia reproducible para medir throughput y latencia en GPUs AMD con colocación de torre de visión y embeddings en RAM.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: el contenedor pesa 58,80 GiB; la configuración probada emplea `host-pool-mib: 16384` (16 GiB de pool en RAM) y colocación escalonada de expertos.
- GPUs recomendadas: 2x Radeon AI PRO R9700 (configuración de referencia probada con `tp: 2`); otros accelerators AMD con ROCm compatibles, no especificados.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: Radiance 2.13.0 o superior con carga directa del `.rad`; otros runtimes (vLLM, llama.cpp, Ollama, TGI) no están indicados.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-native | 95B totales / 7B activos | 1 048 576 | `.rad` | Mistral 5 Ecosystem Open-Weight | HF, 23 descargas |
| NemoChonk-Nano-95B-A7B-Preview | 95B totales / 7B activos | no disponible | no disponible | Mistral 5 Ecosystem Open-Weight | HF (mistralai) |

No hay datos de benchmarks del modelo base en la información proporcionada, por lo que no se puede comparar su rendimiento relativo. Otras alternativas de la misma categoría: no disponible.

## Limitaciones y advertencias
- Es una conversión de un modelo en vista previa ("Preview"), con 23 descargas y 0 likes en Hugging Face; fiabilidad en producción no verificada.
- La licencia Mistral 5 Ecosystem Open-Weight License impone condiciones de uso comercial definidas en `LICENSE.md`; revisarlas antes de usar comercialmente.
- La licencia Apache-2.0 de Radiance no se traslada a los pesos del modelo.
- No se especifican idiomas soportados; el rendimiento multilingüe es desconocido.
- Riesgo de alucinación y sesgos no evaluado en la información disponible.
- El uso de `max-model-len: 1048576` exige recursos de KV cache elevados en BF16; la ventana real alcanzable depende del hardware.
- Otros runtimes distintos de Radiance 2.13.0 no están soportados en la configuración documentada.

## Enlaces
- Hugging Face: https://huggingface.co/60k41p/nemochonk-nano-95b-a7b-preview-native
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Ficheros de conversión en el repo: `nemochonk-nano-preview.recipe`, `mistrallarge5.jinja`, `SHA256SUMS`, `LICENSE.md`.
- Otros enlaces (papers, blogs, repositorios, demos): no disponible en la información proporcionada.
