# b2z/Qwen3.5-4B-oQ6h-mtp

## Resumen

Qwen3.5-4B-oQ6h-mtp es una cuantización mixta del modelo base Qwen/Qwen3.5-4B, publicada por el usuario b2z mediante la herramienta oQ (oMLX v0.8.6rc2). El checkpoint resultante ocupa 4.296 GB (4.001 GiB) en disco y emplea una combinación de formatos de cuantización —affine 6-bit, trellis 6-bit, affine 8-bit y BF16— para alcanzar un promedio efectivo de 7,375 bits por peso sobre 4.660B parámetros lógicos.

La particularidad del modelo es que conserva la cabeza MTP (multi-token prediction) del modelo base, lo que permite decodificación especulativa nativa, y mantiene el componente de visión (0.334B parámetros lógicos). Está empaquetado en formato MLX, orientado a ejecución en Apple Silicon, y se distribuye en safetensors.

Su relevancia radica en ofrecer una versión reducida de un modelo multimodal de 4B con decodificación especulativa integrada, pensada para despliegue local en hardware con memoria unificada limitada. La ficha se basa exclusivamente en la información disponible del repositorio; muchos datos del modelo base (licencia, idiomas, benchmarks) no están reflejados en la model card de esta cuantización.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5) con cabeza MTP y componente de visión; cuantización mixta oQ |
| Parámetros totales | 4.660B lógicos (4.206B lenguaje + 0.334B visión + 0.121B cabeza MTP) |
| Parámetros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Affine 6-bit (grupo 64), trellis 6-bit (escala por fila), affine 8-bit (grupo 64), BF16; promedio efectivo 7,375 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (formato MLX) |

Distribución de bits por componente:

| Formato de almacenamiento | Pesos lógicos | Porcentaje | Almacenamiento | Bits/peso efectivos |
|---|---|---|---|---|
| Affine 6-bit, grupo 64 | 0.739B | 15,864% | 0.559 GiB | 6,50 |
| Trellis 6-bit, escala por fila | 2.559B | 54,906% | 1.790 GiB | 6,01 |
| Affine 8-bit, grupo 64 | 1.014B | 21,771% | 1.004 GiB | 8,50 |
| BF16 | 0.348B | 7,459% | 0.647 GiB | 16,00 |
| Total | 4.660B | 100% | 4.001 GiB | 7,375 |

Desglose por componente:

| Componente | Pesos lógicos | Almacenamiento |
|---|---|---|
| Modelo de lenguaje | 4.206B | 3.514 GB / 3.273 GiB |
| Visión | 0.334B | 0.667 GB / 0.621 GiB |
| Cabeza MTP | 0.121B | 0.115 GB / 0.107 GiB |
| Total | 4.660B | 4.296 GB / 4.001 GiB |

## Arquitectura y entrenamiento

El modelo es una cuantización del checkpoint Qwen/Qwen3.5-4B, no un entrenamiento nuevo. La cuantización se realizó con oQ (oMLX v0.8.6rc2) en precisión mixta: las capas se asignan a distintos formatos según su sensibilidad, con un 54,9% de los pesos en trellis 6-bit (2.559B parámetros), un 21,8% en affine 8-bit (1.014B), un 15,9% en affine 6-bit (0.739B) y un 7,5% mantenido en BF16 (0.348B). El promedio efectivo es de 7,375 bits por peso.

La arquitectura subyacente es la del Qwen3.5-4B: un transformer con componente de visión (0.334B parámetros lógicos) y una cabeza MTP de 0.121B parámetros lógicos que habilita multi-token prediction, aprovechable para decodificación especulativa. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni métodos de alineación (RLHF/DPO) en la documentación proporcionada. La versión publicada el 2026-12-14 es una recuantización de una versión anterior; se recomienda descargar de nuevo si se tenía una copia previa.

## Capacidades

- Generación de texto y razonamiento, heredados del modelo base Qwen3.5-4B (capacidades específicas no detalladas en la model card).
- Procesamiento de visión: el checkpoint incluye el componente de visión (0.334B parámetros lógicos), por lo que conserva capacidad multimodal de entrada de imagen.
- Decodificación especulativa mediante la cabeza MTP (multi-token prediction) incluida en el checkpoint.
- Ejecución en Apple Silicon mediante la librería MLX.
- Soporte de tool calling, agentes, modo thinking o capacidades multilingües: no disponible en la información proporcionada (dependen del modelo base, no documentadas aquí).

## Casos de uso

- Inferencia local en Mac con memoria unificada: el checkpoint de 4.296 GB cabe en equipos Apple Silicon con 8 GB o más de memoria unificada, permitiendo ejecutar un modelo multimodal de 4B sin GPU dedicada mediante MLX.
- Decodificación especulativa en producción local: la cabeza MTP incluida permite acelerar la generación token a token en entornos MLX, reduciendo la latencia percibida en asistentes interactivos.
- Asistentes multimodales de escritorio: el componente de visión conservado permite tareas de pregunta-respuesta sobre imágenes (capturas de pantalla, documentos escaneados) en aplicaciones de escritorio para macOS.
- Prototipado de pipelines de agentes en local: un modelo de 4B cuantizado a ~7,4 bits/peso sirve para iterar sobre flujos de tool calling y razonamiento multi-paso antes de escalar a modelos mayores en servidor.
- Experimentación con cuantización mixta: el checkpoint documenta la distribución exacta de bits por formato, lo que lo convierte en una referencia práctica para comparar calidad y tamaño frente a cuantizaciones uniformes de 4 o 8 bits.
- Evaluación de la técnica oQ/trellis: útil para investigadores que quieran medir el impacto de la cuantización trellis 6-bit frente a affine en un modelo multimodal concreto.
- Despliegue en entornos con restricciones de almacenamiento: 4 GB de pesos facilitan la distribución de un modelo multimodal en imágenes de contenedor o dispositivos con disco limitado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Almacenamiento: 4.296 GB (4.001 GiB) para los pesos en safetensors.
- VRAM/memoria unificada estimada: al menos ~5-6 GB para inferencia con overhead de runtime MLX; no se proporcionan cifras oficiales.
- Hardware objetivo: Apple Silicon (librería MLX); no se indica compatibilidad con CUDA.
- GPU recomendadas: no disponible (el formato MLX está orientado a chips Apple M-series; no hay datos para A100, H100 o RTX).
- Cabe en consumer GPU: no aplica directamente por el formato MLX; en Apple Silicon cabe en equipos con 8 GB o más de memoria unificada.
- Opciones de despliegue: MLX / oMLX; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la cabeza MTP está pensada para decodificación especulativa, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| b2z/Qwen3.5-4B-oQ6h-mtp | 4.660B lógicos (7,375 bits/peso) | no disponible | safetensors (MLX) | no disponible | Cuantización mixta con MTP y visión |
| Qwen/Qwen3.5-4B (base) | ~4B | no disponible | safetensors | no disponible | Modelo original sin cuantizar; referencia de calidad |
| Cuantizaciones uniformes 4-bit del base | ~4B | no disponible | GGUF/MLX según autor | no disponible | Menor tamaño, mayor pérdida de precisión esperada; no se dispone de comparativa medida |

No se dispone de datos de rendimiento comparado entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- La cuantización mixta introduce pérdida de precisión frente al modelo base; no se publican evaluaciones que cuantifiquen esa degradación.
- Licencia no disponible en el repositorio: no puede asumirse uso comercial sin verificar la licencia del modelo base Qwen/Qwen3.5-4B.
- Idiomas soportados no documentados en esta ficha; dependen del modelo base.
- Longitud de contexto no disponible; no debe asumirse la del modelo base sin verificar.
- Formato MLX: no es directamente portable a ecosistemas CUDA/vLLM/llama.cpp sin conversión.
- Riesgo de alucinación inherente a modelos de 4B; no hay datos de evaluación que lo acoten.
- El autor recomienda volver a descargar si se tenía una copia anterior a la recuantización del 2026-12-14.
- El recuento de parámetros figura como no verificado en los metadatos de Hugging Face.
- Repositorio con muy baja adopción (16 descargas, 0 likes en el momento de la consulta): no hay validación comunitaria de la calidad de la cuantización.

## Enlaces

- Hugging Face: https://huggingface.co/b2z/Qwen3.5-4B-oQ6h-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Herramienta de cuantización oQ (oMLX): https://github.com/jundot/omlx
