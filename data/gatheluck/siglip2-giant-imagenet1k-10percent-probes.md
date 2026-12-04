# gatheluck/siglip2-giant-imagenet1k-10percent-probes

## Resumen

SigLIP 2 Giant probes trained on 10% of ImageNet-1K es un conjunto de dos clasificadores de imagen (sondas) entrenados sobre el codificador visual congelado de google/siglip2-giant-opt-patch16-384. Lo desarrolla el equipo Vision Model Baselines (cuenta gatheluck) como material reproducible para comparar estrategias de adaptación (linear probing frente a attentive probing) sobre un subconjunto reducido de ImageNet-1K. No es un modelo generativo ni un clasificador de propósito general: son pesos de sonda que se cargan sobre el encoder oficial fijado en un commit concreto.

El interés práctico es metodológico. Con solo 128.116 imágenes de entrenamiento (el 10% del split de ImageNet-1K) y 100 épocas, las sondas alcanzan un 81,36% (linear) y un 82,11% (attentive) de top-1 sobre las 50.000 imágenes de validación ILSVRC2012. Sirven como referencia para decidir qué cabeza de clasificación conviene cuando el encoder ya está preentrenado a gran escala y solo se dispone de datos anotados limitados.

El repositorio es pequeño (0,0 GB según Hugging Face, aunque contiene dos ficheros safetensors con los tensores entrenables) y se publica bajo licencia MIT. La relevancia es acotada: útil para investigación en transferencia visual, evaluación de encoders y reproducción de la Figura 5 del proyecto Vision Model Baselines, no para despliegues de producto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sondas sobre encoder ViT congelado (SigLIP 2 Giant, patch 16, 384 px nativo); linear probe y attentive probe con cross-attention |
| Parametros totales | No disponible (solo se publican los tensores entrenables de cada sonda; el encoder se obtiene por separado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, entrada de imagen 224 × 224) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | No disponible (clasificación de imágenes en 1.000 clases de ImageNet-1K) |
| Licencia | MIT |
| Formato de pesos | safetensors (weights/linear-seed-0.safetensors y weights/attentive-seed-0.safetensors) |

## Arquitectura y entrenamiento

El encoder base es SigLIP 2 Giant en su variante opt-patch16-384 de Google, congelado durante todo el entrenamiento. Sobre él se entrenan dos cabezas independientes con semilla 0: una sonda lineal (LP) que aplica una capa lineal a la característica MAP pooled de 1.536 dimensiones tras normalización L2, y una sonda atencional (AP) que proyecta los últimos tokens de parche a anchura 512, aplica un bloque cross-attention/MLP con pre-layer normalization, 32 queries aprendidas y 8 cabezas, promedia las salidas de las queries y pasa el resultado por un clasificador entrenado.

El entrenamiento usa 128.116 imágenes del subconjunto del 10% de ImageNet-1K y evalúa sobre el split completo de validación ILSVRC2012 (50.000 imágenes). Se ejecutan 100 épocas y se reportan las métricas de la última época. La entrada es de 224 × 224 con la normalización original de SigLIP (media y desviación típica de 0,5 por canal RGB). El export se verificó comparando byte a byte cada tensor con el checkpoint de entrenamiento y comprobando logits idénticos en las 1.000 clases sobre tres imágenes de validación de clases distintas.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet-1K mediante la sonda lineal o la atencional.
- Extracción de características visuales a través del encoder SigLIP 2 Giant subyacente (no incluido en el repositorio).
- Evaluación comparativa de estrategias de adaptación (linear frente a attentive probing) sobre un encoder congelado.
- Reproducción del experimento de la Figura 5 del proyecto Vision Model Baselines.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso, visión-lenguaje, audio ni capacidades multilingües.

## Casos de uso

- Investigación en transferencia visual: comparar linear probing y attentive probing sobre el mismo encoder congelado y el mismo presupuesto de datos (10% de ImageNet-1K) para aislar el efecto de la cabeza de clasificación.
- Reproducción de resultados: cargar los safetensors sobre el encoder fijado en el commit indicado y verificar los porcentajes de top-1 publicados (81,36% y 82,11%) como control de integridad del pipeline.
- Selección de cabeza para datasets pequeños: usar las cifras como referencia antes de decidir si una sonda atencional justifica su coste frente a una lineal cuando solo hay ~128.000 imágenes anotadas.
- Benchmarking de encoders: emplear las sondas como línea base fija al evaluar variantes o ajustes del encoder SigLIP 2 Giant en tareas de clasificación cerrada.
- Docencia y formación: ejemplo mínimo y verificable de cómo se entrena y exporta una sonda sobre un ViT congelado, con configuración de tareas y checksums SHA-256 incluidos.
- Auditoría de artefactos: el task_config.json con nombres, formas, dtypes, tamaños en bytes y checksums permite validar la carga de pesos en entornos de producción o CI.

## Benchmarks y rendimiento

| Sonda | Datos de entrenamiento | Top-1 validación ILSVRC2012 | Checkpoint |
|---|---:|---:|---|
| Linear (LP) | 128.116 imágenes (10% de ImageNet-1K) | 81,36% | weights/linear-seed-0.safetensors |
| Attentive (AP) | 128.116 imágenes (10% de ImageNet-1K) | 82,11% | weights/attentive-seed-0.safetensors |

Métricas de la última época tras 100 épocas, semilla 0, encoder congelado. No se han publicado en la información disponible resultados comparativos con otros modelos ni desgloses por clase.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; depende del encoder SigLIP 2 Giant que se cargue por separado, no de las sondas, que son ligeras.
- GPU recomendadas: no disponible. El encoder Giant con entrada 224 × 224 requiere memoria considerable; se recomienda consultar la model card de google/siglip2-giant-opt-patch16-384.
- GPU de consumo: no disponible. La viabilidad en RTX 4090 u otras consumer depende del encoder, no de las sondas.
- Opciones de despliegue: carga manual con safetensors y PyTorch según el snippet de la model card; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de imagen).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Datos de entrenamiento | Top-1 (ImageNet-1K val) | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| Este modelo (LP) | Sonda lineal sobre SigLIP 2 Giant | 10% de ImageNet-1K | 81,36% | MIT | Hugging Face |
| Este modelo (AP) | Sonda atencional sobre SigLIP 2 Giant | 10% de ImageNet-1K | 82,11% | MIT | Hugging Face |
| Sondas sobre otros encoders SigLIP 2 | No disponible | No disponible | No disponible | No disponible | No disponible |
| Clasificadores ImageNet de referencia | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de resultados de modelos comparables bajo el mismo protocolo (10% de ImageNet-1K, encoder congelado, 100 épocas).

## Limitaciones y advertencias

- Ámbito restringido: solo clasifica las 1.000 clases de ImageNet-1K; no es un modelo de propósito general ni admite prompts en lenguaje natural.
- Dependencia del encoder: requiere descargar google/siglip2-giant-opt-patch16-384 en el commit fijado (1c8015dd461630ba471a9e1a382c80dbb8d3a0a0); otra revisión puede invalidar los pesos.
- Entrenamiento con el 10% de los datos: el rendimiento es inferior al de sondas entrenadas con el split completo; no debe extrapolarse a producción sin reentrenamiento.
- Una sola semilla (seed 0): no se reporta varianza entre ejecuciones, por lo que la diferencia de 0,75 puntos entre LP y AP no está caracterizada estadísticamente.
- Sesgos: no documentados en la información disponible; ImageNet-1K presenta desequilibrios conocidos de clase y geografía que pueden propagarse.
- Riesgo de alucinación: no aplica a un clasificador, pero sí puede producir confianzas altas en clases incorrectas fuera de la distribución de ImageNet.
- Licencia MIT para los tensores de las sondas; el encoder y el dataset se rigen por sus propias licencias y deben obtenerse de sus proveedores (el NOTICE identifica Google SigLIP 2 e ImageNet).
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria; la verificación reportada cubre solo tres imágenes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gatheluck/siglip2-giant-imagenet1k-10percent-probes
- Encoder base: https://huggingface.co/google/siglip2-giant-opt-patch16-384
- Commit fijado del encoder: https://huggingface.co/google/siglip2-giant-opt-patch16-384/tree/1c8015dd461630ba471a9e1a382c80dbb8d3a0a0
- Proyecto Vision Model Baselines (Figura 5): https://gatheluck.github.io/VisionModelBaselines/#figure-five
