# gatheluck/siglip2-giant-bdd100k-probes

## Resumen

SigLIP 2 Giant probes for BDD100K es un conjunto de cabezas de segmentación semántica entrenadas sobre el codificador de visión congelado de google/siglip2-giant-opt-patch16-384. Lo desarrolla el equipo Vision Model Baselines de gatheluck como parte de un estudio comparativo de modelos de visión de referencia (figure-five de su proyecto). No es un modelo autónomo: los pesos publicados son únicamente los tensores entrenables de las cabezas (probe lineal y probe atencional), que requieren el codificador oficial congelado para funcionar.

El problema que aborda es la evaluación de la calidad de las representaciones de un codificador visual de gran tamaño en una tarea densa (segmentación semántica de 19 clases) mediante entrenamiento de sondas ligeras, técnica habitual para medir la transferibilidad de features congeladas sin reentrenar el backbone. La relevancia es acotada: sirve como referencia reproducible de rendimiento de SigLIP 2 Giant en conducción autónoma (BDD100K), no como modelo de producción general.

La arquitectura subyacente es un transformer de visión (ViT) de tipo SigLIP 2 en variante Giant con parches de 16x16 y resolución de 384, sobre el que se añaden cabezas de 1x1 convolución (LP) o un adaptador espacial seguido de convolución (AP). El repo es de 0.0 GB porque solo contiene las cabezas; el codificador debe descargarse por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT SigLIP 2 (Giant, patch 16, resolución 384) con cabezas de segmentación semántica (probe lineal y probe atencional) |
| Parametros totales | no disponible (solo se publican los tensores de las cabezas; el codificador Giant se obtiene aparte) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen a 384x384) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (modelo de visión; sin capacidades lingüísticas) |
| Licencia | bdd100k-research (license_name: bdd100k-research; license_link: https://doc.bdd100k.com/license.html) |
| Formato de pesos | safetensors (linear-seed-0.safetensors, attentive-seed-0.safetensors) |

## Arquitectura y entrenamiento

El codificador base es SigLIP 2 Giant opt patch16-384, un transformer de visión entrenado con objetivo sigmoide de contraste imagen-texto. Sobre sus features espaciales congeladas se entrenan dos cabezas de segmentación: una probe lineal (LP) implementada como convolución 1x1 que lee las features espaciales congeladas y produce 19 logits por píxel, y una probe atencional (AP) que inserta un adaptador espacial entrenable antes de la convolución. En ambos casos el backbone permanece congelado y solo se optimizan los tensores de la cabeza.

El entrenamiento se realizó con una única ejecución por probe, semilla 0, y los resultados publicados corresponden al checkpoint final. La evaluación se hizo sobre el split oficial de validación de segmentación semántica de BDD100K (1.000 imágenes, 43.319.659 píxeles válidos a la resolución de evaluación), con métrica mIoU promediada sobre las clases semánticas. El autor verificó que los tensores exportados coinciden byte a byte con los checkpoints archivados y que, en tres imágenes reales de evaluación por probe, los 19 logits por píxel coinciden exactamente tras recargar con el codificador oficial fijo. No se documentan datos sobre composición del dataset de entrenamiento más allá de BDD100K, ni uso de RLHF/DPO (no aplica a esta tarea).

## Capacidades

- Segmentación semántica densa de 19 clases sobre imágenes de conducción (BDD100K), con salida de 19 logits por píxel.
- Extracción de features visuales congeladas mediante el codificador SigLIP 2 Giant (requiere descarga separada del encoder oficial).
- Dos variantes de cabeza: lineal (LP) y atencional con adaptador espacial (AP).
- Reproducibilidad verificada: los tensores exportados coinciden byte a byte con los checkpoints originales.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-step ni capacidades multilingües.
- No incluye modo thinking, visión generativa, audio ni otras capacidades multimodales más allá de la lectura de imágenes.

## Casos de uso

- Evaluación de representaciones de SigLIP 2 Giant: usar las probes como sonda ligera para medir la calidad de las features congeladas del codificador en una tarea densa, sin reentrenar el backbone.
- Baseline reproducible en investigación de conducción autónoma: comparar nuevas cabezas o codificadores contra los mIoU publicados (38,55 LP y 43,64 AP) sobre el split oficial de validación de BDD100K.
- Segmentación semántica de escenas viarias en prototipos: cargar el codificador oficial y las cabezas para obtener máscaras de 19 clases en imágenes de calle, útil para experimentos de percepción.
- Estudio de transferibilidad de features: analizar la diferencia entre probe lineal y probe atencional para cuantificar cuánto aporta un adaptador espacial entrenable sobre features congeladas.
- Pipeline de anotación asistida: generar máscaras preliminares sobre imágenes de conducción para revisión humana, siempre dentro de los términos de la licencia bdd100k-research.
- Reproducción de resultados académicos: replicar la comparativa del proyecto Vision Model Baselines con la semilla 0 y el codificador fijado en el commit indicado.

## Benchmarks y rendimiento

| Probe | mIoU 19 clases (%) | Checkpoint |
|---|---:|---|
| Linear (LP) | 38,55 | weights/linear-seed-0.safetensors |
| Attentive (AP) | 43,64 | weights/attentive-seed-0.safetensors |

Evaluación sobre el split oficial de validación de segmentación semántica de BDD100K (1.000 imágenes, 43.319.659 píxeles válidos). No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; depende del codificador SigLIP 2 Giant (parámetros totales no publicados) más las cabezas ligeras. El codificador Giant a resolución 384 requiere previsiblemente GPUs de gama alta, pero no se aportan cifras concretas.
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño del backbone (Giant) se espera necesitar A100/H100 o GPUs con VRAM amplia, sin confirmación del autor.
- ¿Cabe en GPU de consumo? no disponible; no se documenta.
- Opciones de despliegue: carga manual con safetensors y PyTorch siguiendo el snippet de la model card, construyendo la arquitectura nativa de tarea de SigLIP 2 con los parámetros del proyecto github.com/gatheluck/VisionModelBaselines y el task_config.json. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto/entrada | mIoU 19 clases | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| gatheluck/siglip2-giant-bdd100k-probes (LP) | Probe lineal sobre SigLIP 2 Giant | Cabezas ligeras + encoder Giant | Imagen 384x384 | 38,55 | bdd100k-research | Hugging Face |
| gatheluck/siglip2-giant-bdd100k-probes (AP) | Probe atencional sobre SigLIP 2 Giant | Cabezas ligeras + encoder Giant | Imagen 384x384 | 43,64 | bdd100k-research | Hugging Face |
| google/siglip2-giant-opt-patch16-384 | Codificador base (sin cabeza) | no disponible | Imagen 384x384 | no aplica | no disponible en esta ficha | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoría (probes de segmentación sobre BDD100K) en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: los tensores publicados son solo las cabezas; sin el codificador oficial congelado no producen salidas.
- Licencia bdd100k-research: restringe el uso; consultar https://doc.bdd100k.com/license.html antes de cualquier uso comercial.
- Entrenado y evaluado únicamente en BDD100K (conducción), por lo que la generalización a otros dominios no está documentada.
- Una sola ejecución por probe (semilla 0): no hay estimación de varianza entre semillas.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de errores de segmentación en clases poco representadas o condiciones adversas.
- No soporta texto, tool calling, agentes ni multilingüismo; no debe evaluarse con benchmarks de lenguaje.
- Sin datos publicados sobre sesgos demográficos o geográficos del dataset subyacente en esta ficha.
- El repo es de 0.0 GB: requiere descargar el encoder por separado y verificar nombres y formas contra task_config.json.

## Enlaces

- Hugging Face: https://huggingface.co/gatheluck/siglip2-giant-bdd100k-probes
- Codificador base: https://huggingface.co/google/siglip2-giant-opt-patch16-384/tree/1c8015dd461630ba471a9e1a382c80dbb8d3a0a0
- Proyecto Vision Model Baselines: https://gatheluck.github.io/VisionModelBaselines/#figure-five
- Repositorio GitHub: https://github.com/gatheluck/VisionModelBaselines
- Licencia BDD100K: https://doc.bdd100k.com/license.html
