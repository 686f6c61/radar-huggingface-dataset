# AEUPH/jinxai-omni-human-motion-1.3gb-nc5-ue-pro

## Resumen

JINXAI Omni Human-Motion & One-Shot Replication Flagship es un modelo de investigación publicado por AEUPH bajo licencia Apache 2.0, orientado a identificación de movimiento humano, consistencia de identidad de personaje y replicación de movimiento en un solo disparo (one-shot). Segun la model card, se trata de un transformer de 36 bloques con dimensión 4096 y rango 1024, con 604 millones de parámetros y un tamaño de repositorio de 1,2 GB en pesos FP16 `.safetensors`.

El entrenamiento se realizó sobre 99 vídeos MP4 decodificados en RGB (84 de entrenamiento y 15 de validación retenidos), con T=32 fotogramas repetidos por clip, durante 12 épocas y 1200 pasos sobre una NVIDIA A16 en Vultr. La model card reporta una pérdida de validación de 0,004848 (sin mejora respecto al inicio, mejor época la 5) y un coseno semántico de identidad de personaje de 0,99898.

Es relevante únicamente como artefacto experimental: el repositorio tiene 0 descargas y 0 likes, no declara pipeline, no declara idiomas y la propia model card muestra métricas de validación planas, lo que sugiere un ajuste muy limitado o sobreajuste a un conjunto de datos muy pequeño. No debe considerarse un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 36 bloques, `dim=4096`, `Rank-1024` (familia declarada: wan2.2 / ltx-2.5) |
| Parametros totales | 604M |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en FP16 `.safetensors`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.safetensors` (FP16) |

## Arquitectura y entrenamiento

La model card describe un transformer de 36 bloques con dimensión de modelo 4096 y rango 1024, con 604M de parámetros, etiquetado bajo las familias `wan2.2` y `ltx-2.5` y con la librería declarada `wan2.2`. No se detalla si incorpora atención lineal, decodificación especulativa, mecanismos de difusión o componentes de vídeo específicos; la información disponible no permite confirmar la arquitectura interna más allá de los hiperparámetros citados.

El entrenamiento se realizó sobre 99 vídeos MP4 reales decodificados en RGB desde una ruta local `F:/`, divididos en 84 clips de entrenamiento y 15 de validación retenidos, con T=32 fotogramas repetidos por clip, durante 12 épocas y 1200 pasos en una NVIDIA A16 de Vultr. La model card no menciona RLHF, DPO ni datos sintéticos. Las métricas reportadas son pérdida de validación de 0,004848 (variación del 0,0 %, mejor época la 5) y coseno semántico de identidad de personaje de 0,99898. No se especifica el número de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Identificación de movimiento humano a partir de vídeo RGB.
- Replicación de movimiento en un solo disparo (one-shot motion replication).
- Consistencia de identidad de personaje (character-ID consistency) medida con coseno semántico.
- Procesamiento de secuencias de vídeo con T=32 fotogramas por clip.
- No se documenta soporte de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes, multilingüismo, modo de pensamiento ni audio.
- No se documenta ningún pipeline de Hugging Face asociado al repositorio.

## Casos de uso

- Investigación en transferencia de movimiento: el modelo puede emplearse como referencia experimental para replicar el movimiento de un clip de origen sobre un personaje objetivo, dado que su entrenamiento se centró en one-shot motion replication.
- Prototipado de pipelines de animación de personajes: con 604M de parámetros y pesos FP16 de 1,2 GB, puede cargarse en una GPU de gama media para experimentar con consistencia de identidad entre fotogramas.
- Evaluación de métricas de consistencia de identidad: el coseno semántico reportado (0,99898) permite usar el modelo como baseline interno en pruebas de comparación de métodos de seguimiento de personaje.
- Extracción de representaciones de movimiento para tareas de análisis: el modelo puede servir para obtener embeddings de movimiento humano en clips cortos (T=32) en estudios de clasificación o agrupamiento.
- Banco de pruebas de sobreajuste: dado el tamaño reducido del dataset (99 vídeos) y la pérdida de validación plana, es útil como caso de estudio de generalización en modelos de vídeo pequeños.
- Integración en demos de estudio: la model card enlaza un Space de vídeo (`jinxai-wan-nc5-ue-pro-video-studio`) que puede utilizarse para inspeccionar cualitativamente el comportamiento del modelo antes de invertir en integración propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas internas de entrenamiento y validación:

| Metrica | Valor |
|---|---|
| Pérdida de validación (inicio -> fin) | 0,004848 -> 0,004848 (-0,0 %) |
| Mejor época | 5 |
| Coseno semántico de identidad de personaje (validación) | 0,99898 |
| Dataset | 99 vídeos MP4 (84 train / 15 val), T=32 |
| Entrenamiento | 12 épocas, 1200 pasos, NVIDIA A16 (Vultr) |

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 1,2 GB solo para pesos, más overhead de activaciones y del pipeline de vídeo (no cuantificado en la información disponible).
- GPU de entrenamiento declarada: NVIDIA A16 (Vultr).
- Cabe en GPU de consumo: sí, por tamaño de pesos (1,2 GB FP16); no se especifican requisitos de VRAM para el pipeline completo de vídeo.
- Opciones de despliegue: no se documentan servidores de inferencia compatibles (vLLM, llama.cpp, Ollama, TGI) ni pipeline de Hugging Face asociado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa fiable con alternativas de la misma categoría (modelos de replicación de movimiento o consistencia de identidad en vídeo). Los datos disponibles no incluyen benchmarks comparativos ni referencias a modelos equivalentes.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| JINXAI Omni Human-Motion (AEUPH) | 604M | no disponible | Apache 2.0 | Repositorio HF con 0 descargas |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado con solo 99 vídeos (84 de entrenamiento), lo que implica un riesgo alto de sobreajuste y baja generalización a dominios distintos.
- La pérdida de validación no mejora durante el entrenamiento (0,0 % de variación), lo que sugiere que el modelo no está aprendiendo una representación útil más allá del conjunto de entrenamiento.
- No se documentan sesgos conocidos, pero el dataset es pequeño y de origen local, sin descripción de su composición demográfica.
- Riesgo de alucinación no evaluado; no hay benchmarks de calidad perceptual ni de fidelidad de movimiento.
- No se declaran idiomas soportados ni contexto máximo; no es posible determinar su comportamiento multilingüe.
- Licencia Apache 2.0 permite uso comercial, pero el estado experimental del modelo y la ausencia de validación externa desaconsejan su uso en producción.
- No hay pipeline declarado ni instrucciones de inferencia en la model card; la integración requiere trabajo adicional.
- El repositorio tiene 0 descargas y 0 likes, sin evidencia de uso o validación por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AEUPH/jinxai-omni-human-motion-1.3gb-nc5-ue-pro
- Space de demostración: https://huggingface.co/spaces/AEUPH/jinxai-wan-nc5-ue-pro-video-studio
