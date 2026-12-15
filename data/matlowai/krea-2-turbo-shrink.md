# MATLOWAI/krea-2-turbo-shrink

## Resumen
`MATLOWAI/krea-2-turbo-shrink` es un repositorio de adaptadores LoRA y "deltas" de pesos destilados para Krea 2, un modelo de generación de imágenes texto-a-imagen de 13.000 millones de parámetros desarrollado por Krea. El autor, MATLOWAI, extrae deltas de pesos completos mediante SVD de la diferencia entre un checkpoint Turbo ya fusionado (26,28 GB) y el modelo base `krea-2-raw`, obteniendo LoRAs de rango 1 (9,10 MB) y rango 4 (31,03 MB) que aplican el efecto Turbo sin necesidad de almacenar un segundo checkpoint completo de 26,3 GB.

El repositorio incluye además "Zero-Hook DeTangle Basins" de 529 KB, adaptadores de rango 2 en FP32 que actúan como ajustes de diversidad sin hooks explícitos, y una rejilla experimental 2D "Coastline-Mirror" que disocia el control de geometría global (bloques 06-14) del control de iluminación y props (bloques 17-23). Todo el material está orientado a ComfyUI y a la investigación reproducible sobre destilación de modelos de difusión.

La relevancia actual del proyecto es metodológica: demuestra que es posible comprimir un modelo Turbo fusionado en adaptadores de pocos megabytes aplicables sobre el modelo base, reduciendo el espacio en disco y facilitando la experimentación con combinaciones de LoRAs de distintos rangos y factores de escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión texto-a-imagen (base Krea 2); los artefactos del repo son LoRAs y deltas de pesos extraídos por SVD |
| Parametros totales | 13B (modelo base Krea 2); los LoRAs incluidos van de 529 KB a 31,03 MB |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (LoRAs de rango 1 y 4), FP32 (Zero-Hook DeTangle Basins); el checkpoint Turbo fusionado de referencia se ejecuta en int8 |
| Idiomas soportados | no disponible |
| Licencia | other (`inherits-upstream-base-and-adapter-license`: hereda la licencia del modelo base Krea 2 y del adaptador upstream) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo base Krea 2 es un generador texto-a-imagen de 13.000 millones de parámetros. El repositorio no contiene el modelo base, sino adaptadores derivados de él. La técnica principal es la extracción de deltas de pesos completos: dado un checkpoint Turbo ya fusionado (26,28 GB) que nunca se distribuyó como LoRA, el autor resta el modelo base `krea-2-raw` y aplica una SVD exacta sobre la diferencia, obteniendo LoRAs de rango 1 (9,10 MB en BF16) y rango 4 (31,03 MB en BF16). Estos adaptadores se aplican sobre `krea-2-raw` con 4 pasos de muestreo y CFG 1,0.

Los "Zero-Hook DeTangle Basins" son LoRAs de rango 2 en FP32 (529 KB cada uno) que modifican la diversidad de salida sin requerir hooks de atención explícitos; según la model card, el basin 1 presenta un SNR de 31,1× y una atenuación de 17,2×. La rejilla 2D "Coastline-Mirror" (experimentos 15 y 16B) muestra una doble disociación en profundidad: los bloques tempranos-medios (06, 10, 14) controlan la geometría global del paisaje (por ejemplo, espejar la costa del Pacífico y el muelle izquierda-derecha), mientras que los bloques tardíos (17, 20, 23) controlan de forma independiente la iluminación de estudio y los props (de "ivory soleado" a "claroscuro melancólico"). No se dispone de datos sobre el dataset de entrenamiento del modelo base ni sobre el proceso de RLHF/DPO.

## Capacidades
- Generación de imágenes texto-a-imagen mediante el modelo base Krea 2 con los LoRAs aplicados.
- Aceleración Turbo: los deltas de rango 1 y rango 4 reproducen el comportamiento del checkpoint Turbo fusionado en 4 pasos con CFG 1,0.
- Aumento de diversidad OOD (out-of-distribution): la combinación de R1 (9,10 MB) con tres Zero-Hook DeTangle Basins (529 KB cada uno) más que duplica el DINO OOD (20,93 frente a 10,08) según la model card.
- Control espacial disociado: la rejilla 2D permite ajustar por separado geometría global (bloques tempranos) e iluminación/props (bloques tardíos).
- Recuperación de nitidez: el LoRA de rango 4 con factor de escala M=0,25 recupera la nitidez (lap 18,21 frente a 18,54 del modelo completo) manteniendo +70% de DINO y +40% de LumD.
- Integración con ComfyUI mediante nodos `MAIDialTurboUnclamp` o `LoraLoaderModelOnly`.
- Soporte de tool calling, agentes, visión, audio o razonamiento multi-paso: no disponible (el modelo es exclusivamente texto-a-imagen).

## Casos de uso
- Generación de imágenes rápida en producción: aplicar el LoRA de rango 1 sobre `krea-2-raw` con 4 pasos y CFG 1,0 permite obtener resultados Turbo sin almacenar un segundo checkpoint de 26,3 GB, lo que reduce el espacio en disco y el tiempo de carga en pipelines de inferencia.
- Exploración de diversidad creativa: combinar el LoRA R1 con los Zero-Hook DeTangle Basins (529 KB cada uno) multiplica por más de dos la diversidad OOD medida por DINO, útil para generar variaciones de una misma escena sin cambiar el prompt.
- Control de iluminación y composición en flujos de diseño: usar la rejilla 2D Coastline-Mirror para ajustar la iluminación (bloques 17-23) de forma independiente a la geometría del paisaje (bloques 06-14), por ejemplo para pasar de una escena diurna a claroscuro manteniendo la composición.
- Investigación en destilación de modelos de difusión: el método de extracción de deltas por SVD sobre checkpoints fusionados sirve como referencia reproducible para comprimir modelos Turbo en LoRAs de pocos megabytes.
- Integración en ComfyUI para artistas técnicos: los nodos `MAIDialTurboUnclamp` y `LoraLoaderModelOnly` permiten aplicar los adaptadores con control fino de `mean_clamp` y `gate_steps` sin salir del entorno de nodos.
- Evaluación A/B interactiva: el Space asociado permite inspeccionar píxeles con sliders de comparación y vídeo HD antes de descargar los pesos, útil para validar la calidad subjetiva de cada combinación de LoRAs.
- Prototipado de pipelines de imagen con requisitos de almacenamiento reducidos: equipos con espacio limitado en disco pueden sustituir el checkpoint Turbo completo por el LoRA de 9,10 MB o 31,03 MB aplicado sobre el modelo base.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que el modelo es de generación de imágenes. La model card sí reporta métricas internas de evaluación visual:

| Metrica | Valor reportado | Contexto |
|---|---|---|
| DINO OOD (20 prompts) | 20,93 con R1 + 3× Zero-Hook; 10,08 sin ellos | Exp 39, 400 renders; más que duplica la diversidad OOD |
| Nitidez (lap) | 16,61 con R1; 18,21 con R4 M=0,25; 18,54 referencia completa | Trade-off de suavidad en R1 |
| CLIP | 29,72 con R1; 30,26 referencia completa | Ligeramente inferior en R1 |
| LumD | +40% con R4 M=0,25 | Mejora de luminancia percibida |
| Tiempo de inferencia | 3,16-3,45 s con hooks BF16 sin fusionar; 1,69 s con Turbo int8 fusionado | Los LoRAs BF16 son más lentos hasta fusionarse |
| SNR Zero-Hook Basin 1 | 31,1× (17,2× en modo quiet) | Exp 14 |

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base Krea 2 tiene 13B parámetros y el checkpoint Turbo fusionado pesa 26,28 GB, por lo que se requiere una GPU con al menos ~26-30 GB de VRAM para cargarlo en BF16, o menos si se cuantiza a int8.
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño del modelo base se infieren A100 40/80 GB, H100 o RTX 4090 (24 GB, ajustada) para el checkpoint completo; los LoRAs añaden entre 0,5 MB y 31 MB, despreciable frente al modelo base.
- Cabe en consumer GPU: el LoRA en sí (529 KB a 31 MB) cabe en cualquier GPU; el modelo base de 13B en BF16 no cabe en GPUs de 24 GB sin cuantización.
- Opciones de despliegue: ComfyUI (nodos `MAIDialTurboUnclamp` y `LoraLoaderModelOnly`), y presumiblemente cualquier runtime que cargue el modelo base Krea 2 y aplique LoRAs en formato safetensors; vLLM, llama.cpp, Ollama o TGI no están mencionados y no son aplicables a un modelo de difusión.
- Latencia y throughput estimados: 4 pasos con CFG 1,0 para el Turbo; 3,16-3,45 s por render con hooks BF16 sin fusionar y 1,69 s con Turbo int8 fusionado, según la model card.

## Comparativa con modelos similares
No disponible. La información proporcionada no incluye comparativas con modelos de generación de imágenes alternativos (por ejemplo, FLUX, SDXL o Ideogram). La model card sí menciona otros repositorios de la misma colección Turbo Shrink (Ideogram 4.6, MiniMax-H3, MOSS-Image, Z-Image, LTX-2.5, Qwen-Image 2.1, FLUX.2-Klein), pero no ofrece datos comparativos de rendimiento entre ellos más allá de las métricas propias de cada uno.

## Limitaciones y advertencias
- Licencia: `other` con herencia de la licencia del modelo base Krea 2 y del adaptador upstream; es necesario revisar las condiciones de Krea 2 antes de cualquier uso comercial.
- Los LoRAs BF16 sin fusionar son más lentos que el checkpoint Turbo int8 fusionado (3,16-3,45 s frente a 1,69 s por render) hasta que se fusionan en el modelo base.
- El LoRA de rango 1 produce imágenes ligeramente más suaves (lap 16,61 frente a 18,54) y con CLIP algo inferior (29,72 frente a 30,26); el rango 4 con M=0,25 mitiga esta pérdida.
- El repositorio no contiene el modelo base Krea 2; es imprescindible disponer de `krea-2-raw` para usar los adaptadores.
- No hay información sobre sesgos, idiomas soportados ni riesgos de alucinación del modelo base en la documentación proporcionada.
- Las métricas reportadas (DINO, CLIP, lap, LumD) son evaluaciones internas del autor sobre 20 prompts OOD y 400 renders; no son benchmarks estandarizados y no se han validado de forma independiente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado en la misma fecha (2026-12-14), por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/MATLOWAI/krea-2-turbo-shrink
- Space interactivo Turbo Shrink (A/B con sliders y vídeo): https://huggingface.co/spaces/MATLOWAI/turbo-shrink
- Metodología completa: https://huggingface.co/spaces/MATLOWAI/turbo-shrink#tab=t-method
- ComfyUI-Dials: https://github.com/matlowai/ComfyUI-Dials
- Código de investigación DeTangle: https://github.com/matlowai/DeTangle
- Repositorios hermanos de la colección: ideogram-4.6-turbo-shrink, minimax-h3-turbo-shrink, moss-image-turbo-shrink, z-image-turbo-shrink, ltx-2.5-turbo-shrink, qwen-image-2.1-turbo-shrink y flux2-klein-9b-turbo-shrink, todos bajo https://huggingface.co/MATLOWAI/
