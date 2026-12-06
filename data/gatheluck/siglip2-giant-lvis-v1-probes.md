# gatheluck/siglip2-giant-lvis-v1-probes

## Resumen

SigLIP 2 Giant probes for LVIS v1 es un conjunto de cabezas de segmentacion de instancias (probes) entrenadas sobre el codificador de vision congelado SigLIP 2 Giant de Google, en su variante `google/siglip2-giant-opt-patch16-384`. Lo desarrolla el equipo Vision Model Baselines (usuario `gatheluck`) como parte de una comparacion extendida de arquitecturas de sondeo sobre caracteristicas congeladas, publicada en su proyecto VisionModelBaselines. No es un modelo autonomo: son pesos de tarea que deben combinarse con el encoder oficial para funcionar.

El repositorio contiene dos variantes de probe, Linear (LP) y Attentive (AP), evaluadas sobre el split de validacion completo de LVIS v1 (19.809 imagenes) con la API de evaluacion de LVIS y maxDets=300. El interes practico esta en que documenta el rendimiento alcanzable con un encoder de vision de gran tamano totalmente congelado en una tarea densa de segmentacion, lo que sirve como referencia para decidir si merece la pena entrenar cabezas ligeras en lugar de afinar el backbone completo.

El modelo base es un ViT de tipo SigLIP 2 en configuracion Giant con parches de 16x16 y resolucion de 384 pixeles. El repo ocupa 0,2 GB y solo incluye tensores entrenables y documentacion, no el encoder. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabezas de segmentacion de instancias (linear y attentive) sobre encoder ViT SigLIP 2 Giant congelado, patch 16, resolucion 384 |
| Parametros totales | No disponible (el repo solo contiene los tensores de los probes; el encoder se descarga aparte) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision; entrada de imagen a 384x384) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | No aplica (vision); el encoder base SigLIP 2 es multilingue en su variante de texto, pero estos probes no procesan texto |
| Licencia | MIT |
| Formato de pesos | safetensors (`weights/linear-seed-0.safetensors`, `weights/attentive-seed-0.safetensors`) |

## Arquitectura y entrenamiento

Los probes se entrenan sobre las caracteristicas de un encoder SigLIP 2 Giant congelado (`google/siglip2-giant-opt-patch16-384`). La variante Linear (LP) anade una cabeza lineal sobre las features; la variante Attentive (AP) incorpora un adaptador espacial entrenable ademas de la cabeza. Ambas incluyen los componentes de deteccion necesarios: piramide de caracteristicas, propuesta de regiones y cabezas de caja y mascara. Los tensores exportados corresponden exclusivamente a los parametros entrenables; el encoder no se incluye y debe obtenerse por separado desde el repositorio oficial de Google en el commit indicado.

El entrenamiento se realizo con una unica semilla (seed 0) y los resultados publicados corresponden al checkpoint final de esa ejecucion. La evaluacion usa el split de validacion completo de LVIS v1 (19.809 imagenes) con la API oficial de LVIS, manejo federado de categorias ausentes o no anotadas exhaustivamente y maxDets=300. El autor verifica que los tensores exportados coinciden byte a byte con los checkpoints archivados y que las predicciones (cajas, etiquetas, scores y mascaras) se reproducen exactamente tras recargar con el encoder oficial fijo.

## Capacidades

- Segmentacion de instancias sobre imagenes, con salida de cajas, etiquetas, scores y mascaras.
- Deteccion de objetos integrada en el pipeline de los probes (region proposal y cabezas de caja).
- Dos modos de sondeo: lineal (LP) y atencional con adaptador espacial (AP).
- Uso sobre caracteristicas congeladas: no requiere reentrenar el encoder.
- No soporta generacion de texto, razonamiento, codigo, tool calling ni agentes.
- No procesa audio ni texto de forma nativa en estos pesos.
- Capacidades multilingues: no aplica a la tarea de segmentacion.

## Casos de uso

- Referencia para investigacion en transferencia con encoder congelado: permite comparar el rendimiento de cabezas ligeras frente a fine-tuning completo del backbone en segmentacion de instancias, usando las metricas AP publicadas sobre LVIS v1.
- Segmentacion de instancias en produccion con coste de entrenamiento bajo: al congelar el encoder, solo se entrena la cabeza, lo que reduce requisitos de computo y permite iterar rapidamente sobre nuevas categorias o dominios.
- Prototipado de pipelines de vision: sirve como baseline para validar un sistema de deteccion y segmentacion antes de invertir en un modelo afinado de extremo a extremo.
- Analisis de imagenes en entornos con recursos limitados de entrenamiento: el adaptador espacial de la variante AP mejora ligeramente el AP (14,15 frente a 13,85) con un coste de parametros entrenables moderado.
- Evaluacion comparativa de encoders de vision: el proyecto VisionModelBaselines permite situar SigLIP 2 Giant frente a otros encoders bajo el mismo protocolo de sondeo.
- Docencia y reproduccion de experimentos: los tensores exportados reproducen exactamente las predicciones originales, lo que facilita la verificacion de resultados en cursos o articulos.

## Benchmarks y rendimiento

| Probe | Instance mask AP (%) | Checkpoint |
|---|---:|---|
| Linear (LP) | 13,85 | `weights/linear-seed-0.safetensors` |
| Attentive (AP) | 14,15 | `weights/attentive-seed-0.safetensors` |

Resultados sobre el split de validacion completo de LVIS v1 (19.809 imagenes), API de LVIS, maxDets=300, seed 0. No se han publicado en la informacion disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros), ya que no aplican a esta tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del encoder SigLIP 2 Giant (de gran tamano) y de la resolucion de entrada a 384x384.
- GPU recomendadas: no disponibles de forma especifica; por el tamano del encoder Giant se recomienda hardware de datacenter (A100, H100) o GPUs consumer de gama alta con suficiente VRAM.
- Cabe en GPU consumer: no confirmado; el encoder Giant es exigente en memoria y el repo no documenta requisitos.
- Opciones de despliegue: carga mediante `safetensors.torch.load_file` combinada con la arquitectura nativa de SigLIP 2 del proyecto VisionModelBaselines; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a esta tarea de vision).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gatheluck/siglip2-giant-lvis-v1-probes | No disponible (probes sobre encoder Giant) | No aplica | Segmentacion de instancias (LVIS v1) | MIT | Hugging Face |
| google/siglip2-giant-opt-patch16-384 | No disponible | No aplica | Encoder vision-lenguaje | No disponible | Hugging Face |
| Otros probes del proyecto VisionModelBaselines | No disponible | No aplica | Segmentacion de instancias | No disponible | GitHub del proyecto |

No se dispone en la informacion proporcionada de resultados comparativos con otros modelos de segmentacion (por ejemplo, Mask R-CNN o DETR) bajo el mismo protocolo, por lo que la comparativa cuantitativa se limita a las dos variantes LP y AP.

## Limitaciones y advertencias

- No es un modelo autonomo: los tensores no forman un encoder independiente y requieren el encoder oficial SigLIP 2 Giant en el commit indicado.
- Entrenado con una sola semilla (seed 0); no se documenta variabilidad entre semillas.
- Rendimiento modesto en AP (13,85-14,15) para segmentacion de instancias, coherente con un protocolo de encoder congelado.
- Solo se evalua en LVIS v1; el comportamiento en otros dominios o datasets no esta documentado.
- No procesa texto ni audio; no es adecuado para tareas generativas o multimodales fuera de vision.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero pueden aparecer detecciones falsas o mascaras imprecisas en categorias poco representadas.
- Sesgos: no documentados; dependen del dataset LVIS y del encoder base.
- Licencia MIT para los tensores entrenados; el uso del encoder base se rige por los terminos de Google y el aviso NOTICE del repo.
- En produccion, verificar la coincidencia de nombres y formas de los parametros entrenables contra `task_config.json` antes de cargar los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/gatheluck/siglip2-giant-lvis-v1-probes
- Encoder base: https://huggingface.co/google/siglip2-giant-opt-patch16-384
- Proyecto VisionModelBaselines: https://gatheluck.github.io/VisionModelBaselines/
- Repositorio GitHub: https://github.com/gatheluck/VisionModelBaselines
- Configuracion de tarea: `task_config.json` (en el repo)
- Pesos: `weights/linear-seed-0.safetensors`, `weights/attentive-seed-0.safetensors`
