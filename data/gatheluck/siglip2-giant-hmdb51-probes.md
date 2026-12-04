# gatheluck/siglip2-giant-hmdb51-probes

## Resumen

`gatheluck/siglip2-giant-hmdb51-probes` es un conjunto de cabezales de clasificación (probes) entrenados sobre el codificador visual congelado SigLIP 2 Giant (`google/siglip2-giant-opt-patch16-384`) para la tarea de reconocimiento de acciones en vídeo sobre el conjunto de datos HMDB51. Lo desarrolla el equipo Vision Model Baselines, dentro de un estudio de comparación de arquitecturas de sondeo (probing) sobre codificadores congelados. No es un modelo generativo ni un codificador autónomo: son tensores específicos de tarea que deben combinarse con el codificador oficial para funcionar.

El interés del artefacto es metodológico: publica dos variantes de probe (lineal y atencional) con resultados reproducibles sobre el primer split oficial de HMDB51, y documenta que los tensores exportados coinciden byte a byte con los checkpoints originales. Sirve como referencia para investigadores que evalúan la calidad de las representaciones de SigLIP 2 en vídeo sin reentrenar el codificador.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, tamaño de 0.0 GB (solo pesos de los cabezales) y licencia CC-BY-4.0. La relevancia es acotada: es una pieza de un benchmark de investigación, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador visual SigLIP 2 Giant (ViT, patch 16, 384 px) congelado + probe de clasificación (lineal o atencional) |
| Parametros totales | No disponible (el repo solo contiene los tensores de los probes; los del codificador no se incluyen) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión/vídeo; 16 fotogramas por clip) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (tarea de clasificación de acciones, sin salida de texto) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El sistema se compone de un codificador SigLIP 2 Giant congelado (variante `opt-patch16-384`, es decir, ViT con parches de 16×16 y entrada de 384 píxeles) y un cabezal entrenable específico de tarea. Se publican dos cabezales: un probe lineal (LP) que lee características de fotograma agrupadas temporalmente y aplica un clasificador entrenado, y un probe atencional (AP) que usa un lector de 32 consultas sobre tokens de fotograma ordenados temporalmente y promediados espacialmente, clasificando el vector resultante. Cada clip consume 16 fotogramas.

El entrenamiento se realizó con el codificador congelado y una única semilla (seed 0), reportando el checkpoint final de una sola ejecución. El split 1 oficial de HMDB51 contiene 3.570 clips de entrenamiento y 1.530 de evaluación en 51 clases de acción. No se documentan en la información disponible el número de tokens de entrenamiento del codificador, la composición del dataset de preentrenamiento de SigLIP 2 ni si hubo RLHF/DPO (no aplica a un clasificador). La innovación destacable es la verificación de integridad: los tensores exportados coinciden byte a byte con los checkpoints archivados y, tras recargarlos con el codificador oficial fijo, los 51 logits de clase coinciden exactamente en tres clips de evaluación reales por probe.

## Capacidades

- Clasificación de acciones en vídeo en 51 clases de HMDB51 (top-1 y top-5 a nivel de clip).
- Dos modos de sondeo: lineal (LP) y atencional con lector de 32 consultas (AP).
- Procesamiento de clips de 16 fotogramas con el codificador SigLIP 2 Giant.
- Reproducibilidad verificada de los tensores exportados frente a los checkpoints originales.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No incluye visión-lenguaje, audio ni modo de pensamiento.

## Casos de uso

- Evaluación de representaciones de SigLIP 2 en vídeo: usar los probes como referencia para medir cuánta información temporal captura el codificador congelado frente a otros codificadores, comparando LP y AP sobre el mismo split.
- Reproducción de resultados de investigación: cargar los tensores con el codificador oficial fijado en el commit indicado y verificar los 65,42 % (LP) y 67,91 % (AP) de top-1 del split 1.
- Línea base en estudios de probing: emplear LP como baseline barato y AP como baseline con atención temporal para justificar arquitecturas más complejas.
- Validación de pipelines de clasificación de vídeo: integrar el codificador más el probe en un pipeline de inferencia para comprobar el preprocesado de 16 fotogramas y el etiquetado de 51 clases.
- Auditoría de integridad de pesos: usar el script de carga del README para comprobar que los tensores exportados coinciden con el modelo esperado antes de desplegar.
- Docencia y experimentación: demostrar la diferencia entre sondeo lineal y atencional sobre características congeladas sin coste de entrenamiento del codificador.

## Benchmarks y rendimiento

Resultados publicados en la model card para el split 1 oficial de HMDB51 (top-1 y top-5 a nivel de clip, 16 fotogramas por clip, seed 0):

| Probe | Top-1 (%) | Top-5 (%) |
|---|---:|---:|
| Linear (LP) | 65,42 | 92,42 |
| Attentive (AP) | 67,91 | 93,46 |

No se han publicado en la información disponible comparaciones con otros modelos en la misma tabla.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del codificador SigLIP 2 Giant (no incluido en el repo) y del probe.
- GPU recomendadas: no disponible.
- ¿Cabe en GPU de consumo? No disponible.
- Opciones de despliegue: carga manual con `safetensors.torch.load_file` y la arquitectura de tarea de SigLIP 2 del proyecto `gatheluck/VisionModelBaselines`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de este tipo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gatheluck/siglip2-giant-hmdb51-probes (LP) | No disponible (solo probes) | 16 fotogramas, 384 px | 65,42 % top-1 / 92,42 % top-5 (split 1 HMDB51) | CC-BY-4.0 | Hugging Face |
| gatheluck/siglip2-giant-hmdb51-probes (AP) | No disponible (solo probes) | 16 fotogramas, 384 px | 67,91 % top-1 / 93,46 % top-5 (split 1 HMDB51) | CC-BY-4.0 | Hugging Face |
| google/siglip2-giant-opt-patch16-384 | No disponible en la información | Imagen/vídeo, patch 16, 384 px | No disponible | No disponible en la información | Hugging Face |

No se dispone de otros modelos comparables con datos verificables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: los tensores son adiciones específicas de tarea y requieren el codificador oficial `google/siglip2-giant-opt-patch16-384` en el commit indicado.
- Resultados de una sola semilla (seed 0) y de un único split; no hay estimación de varianza entre semillas.
- Solo cubre 51 clases de HMDB51; no generaliza a otras taxonomías de acciones sin reentrenar el probe.
- Sin datos sobre sesgos del codificador ni del dataset HMDB51 en la información disponible.
- Riesgo de alucinación no aplica (no genera texto), pero sí de clasificaciones erróneas en clases ambiguas.
- Licencia CC-BY-4.0: permite uso comercial con atribución; deben respetarse los términos de `LICENSE` y `NOTICE` (atribución del dataset y del codificador).
- El repositorio está vacío en tamaño reportado (0.0 GB) y sin descargas; verificar la disponibilidad real de los ficheros de pesos antes de integrarlo.
- No se documentan requisitos de hardware ni latencias, lo que dificulta planificar un despliegue en producción.

## Enlaces

- Hugging Face: https://huggingface.co/gatheluck/siglip2-giant-hmdb51-probes
- Codificador base: https://huggingface.co/google/siglip2-giant-opt-patch16-384/tree/1c8015dd461630ba471a9e1a382c80dbb8d3a0a0
- Proyecto VisionModelBaselines: https://github.com/gatheluck/VisionModelBaselines
- Comparación extendida (figura cinco): https://gatheluck.github.io/VisionModelBaselines/#figure-five
- Pesos lineal seed 0: weights/linear-seed-0.safetensors (dentro del repo)
- Pesos atencional seed 0: weights/attentive-seed-0.safetensors (dentro del repo)
- Configuración de tarea: task_config.json (dentro del repo)
