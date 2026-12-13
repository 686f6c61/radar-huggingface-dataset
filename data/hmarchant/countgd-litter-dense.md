# hmarchant/countgd-litter-dense

## Resumen

CountGD++ Litter — dense fine-tune es un ajuste fino del modelo de conteo de objetos de vocabulario abierto CountGD++ (niki-amini-naieni/CountGDPlusPlus), especializado en contar basura y residuos abandonados en fotografías, incluidos vertidos ilegales de densidad extrema. Lo publica el usuario hmarchant y resuelve un problema muy concreto: la cuantificación automática de residuos en imágenes para tareas de inspección, monitorización urbana y análisis medioambiental, donde los contadores genéricos fallan por la variabilidad visual de la basura.

El modelo mantiene el backbone y el codificador BERT congelados del CountGD++ original y solo ajusta la cabeza de detección sobre pseudo-etiquetas generadas por Meta SAM 3, usando un prompt textual fijo (`litter`). El repositorio ocupa 1,9 GB y contiene dos checkpoints en formato PyTorch (`.pth`), no safetensors ni GGUF: `countgd_litter_noleaf.pth` (recomendado) y `countgd_litter_dense.pth`.

Es relevante ahora porque demuestra un patrón de trabajo reproducible —destilación de un modelo fundacional de segmentación hacia un contador especializado con limpieza de etiquetas asistida por LLM— y porque publica métricas honestas de error (MAE de 10,8 sobre 200 imágenes de holdout) junto con sus limitaciones conocidas. No es un modelo de lenguaje ni un contador de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CountGD++ (detector de objetos con backbone visual y codificador BERT congelados; cabeza de detección ajustada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; el prompt textual es fijo: `litter`) |
| Tipos de cuantizacion | no disponible (checkpoints en punto flotante PyTorch; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (el prompt de inferencia es `litter`, en inglés) |
| Licencia | countgdplusplus-research (licencia de investigación; enlace en el repositorio de GitHub del proyecto) |
| Formato de pesos | `.pth` (state dict de PyTorch, cargado con `torch.load(..., weights_only=False)`) |

## Arquitectura y entrenamiento

El modelo parte de CountGD++, un contador de objetos de vocabulario abierto que combina un backbone visual y un codificador de texto tipo BERT para localizar y contar instancias descritas mediante un prompt. En este ajuste fino ambos componentes permanecen congelados y solo se entrena la cabeza de detección, con una función de pérdida que combina token focal loss con términos L1 y GIoU. El resultado es un checkpoint que conserva la arquitectura del modelo base y añade especialización en un dominio visual concreto.

El entrenamiento se apoya en pseudo-etiquetas generadas por Meta SAM 3 (`facebook/sam3`) como profesor, usando la unión de cuatro prompts (`litter`, `trash`, `garbage`, `discarded packaging`) e inferencia en mosaico 4×4 sobre las imágenes marcadas por humanos como de densidad extrema. El conjunto de entrenamiento son 954 imágenes triadas manualmente, de las cuales 194 son de densidad extrema. La limpieza de etiquetas se hizo con Claude Haiku 5.5, que revisó las 35.529 cajas del profesor y eliminó 3.158 (8,9 %) situadas sobre hojas, plantas, piedras o suelo, aplicando la regla de que una caja solo se descarta cuando dos revisiones independientes coinciden. Esa limpieza da lugar a la variante `noleaf`, que es la recomendada; `dense` es la misma receta sobre las etiquetas sin limpiar.

## Capacidades

- Conteo de basura y residuos en imágenes con un prompt textual fijo (`litter`), con confianza recomendada de 0,23.
- Localización de instancias además del conteo: el checkpoint devuelve cajas, no solo un número.
- Funcionamiento en escenas de densidad extrema, incluidos vertidos ilegales apilados, gracias al entrenamiento con imágenes de alta densidad y mosaico 4×4.
- Vocabulario abierto heredado de CountGD++: el prompt condiciona la detección, aunque el ajuste está orientado al término `litter`.
- Variante `noleaf` que reduce falsos positivos sobre hojas, plantas, piedras y suelo.
- No soporta tool calling, function calling, agentes, razonamiento multi-turno ni generación de texto: es un modelo visual de conteo.
- No se documentan capacidades multilingües ni otros prompts evaluados.

## Casos de uso

- Monitorización de vertidos ilegales: el modelo permite cuantificar el número de residuos en una fotografía de un punto crítico y comparar recuentos entre visitas para priorizar la limpieza; la variante `noleaf` es la adecuada en entornos con vegetación.
- Inspección municipal con imágenes de street view: con 119 imágenes de KartaView como referencia, el modelo produce detecciones que un revisor clasifica como basura en un 31 % de los casos con `noleaf`, lo que permite un triaje previo antes de la revisión humana.
- Auditoría de campañas de limpieza: comparar el recuento antes y después de una intervención sobre la misma escena para estimar la reducción de residuos, teniendo en cuenta el MAE de 10,8 del holdout.
- Investigación en visión por computador: servir de línea base reproducible para estudiar destilación desde SAM 3 y limpieza de pseudo-etiquetas con LLM en tareas de conteo.
- Análisis de imágenes de crowdsourcing o denuncia ciudadana: filtrar y ordenar fotografías enviadas por el público según la densidad estimada de residuos.
- Evaluación de la calidad de etiquetado: usar la diferencia entre `dense` y `noleaf` como señal de cuánto ruido introduce la vegetación en un conjunto de imágenes concreto.

## Benchmarks y rendimiento

| Metrica | `litter_dense` | `litter_noleaf` |
|---|---|---|
| MAE de conteo en holdout frente a etiquetas limpias (200 imágenes) | 11,7 | 10,8 |
| Predicciones en holdout sobre cajas de hojas eliminadas | 324 | 234 |
| Conjunto de comparación de 48 imágenes, conteo medio | 65,8 | 60,0 |
| Street view (119 imágenes de KartaView): detecciones juzgadas naturales por Haiku | 591 (43 %) | 334 (31 %) |
| Street view: detecciones juzgadas basura por Haiku | 324 | 377 |
| Plaza empedrada cubierta de hojas (Alemania) | 106 | 0 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio pesa 1,9 GB, lo que da una cota inferior orientativa del peso de los checkpoints, pero no se documenta el consumo en ejecución.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; no se indica si cabe en una RTX 4090 u otras tarjetas consumer.
- Opciones de despliegue: carga mediante `torch.load(path, map_location="cpu", weights_only=False)` y ejecución con `countgd_infer.py` del repositorio https://github.com/HugoMarchant/llitter-index. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Especialización | Prompt | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CountGD++ Litter — dense fine-tune | CountGD++ ajustado | Basura y residuos | `litter` | countgdplusplus-research | Hugging Face (hmarchant) |
| CountGD++ (niki-amini-naieni/CountGDPlusPlus) | CountGD++ base | Conteo de objetos de vocabulario abierto | Variable | no disponible | Hugging Face |
| Meta SAM 3 (facebook/sam3) | Segmentación fundacional | Segmentación guiada por prompt | Variable | no disponible | Hugging Face |

La comparación cuantitativa con CountGD++ base y con SAM 3 no está disponible en la información proporcionada: la model card solo aporta métricas internas del ajuste fino y no incluye resultados de los modelos de referencia sobre el mismo holdout.

## Limitaciones y advertencias

- Los recuentos heredan la calidad de las pseudo-etiquetas: SAM 3 sigue subcontando en los montones más densos, por lo que el modelo tiende a infravalorar en escenas extremas.
- Las hojas son la mayor clase de falsos positivos: un 31 % de las detecciones en street view se juzgaron naturales con la variante `noleaf` (43 % con `dense`).
- El conteo está limitado por el presupuesto de consultas de CountGD++ (unas 900 instancias).
- Está entrenado solo con escenas de basura; no es un contador de objetos de propósito general y su rendimiento fuera de ese dominio no está caracterizado.
- El prompt de inferencia es fijo (`litter`, en inglés); no se documenta comportamiento con otros idiomas ni con otros términos.
- Licencia `countgdplusplus-research`: restricciones para uso comercial no detalladas en la información disponible; conviene revisar el enlace de licencia del repositorio de GitHub antes de cualquier despliegue en producción.
- Riesgo de alucinación en el sentido de detecciones espurias sobre texturas naturales (hojas, piedras, suelo), mitigado pero no eliminado en la variante `noleaf`.
- El checkpoint se carga con `weights_only=False`, lo que implica ejecutar código Python arbitrario contenido en el fichero; debe tratarse como un artefacto no confiable y verificarse antes de cargarlo.
- No se documentan sesgos geográficos o demográficos del conjunto de entrenamiento más allá de la mención a una plaza empedrada en Alemania.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hmarchant/countgd-litter-dense
- Modelo base CountGD++: https://huggingface.co/niki-amini-naieni/CountGDPlusPlus
- Repositorio de código y script de inferencia: https://github.com/HugoMarchant/llitter-index
- Repositorio oficial de CountGD++ (licencia): https://github.com/niki-amini-naieni/CountGDPlusPlus
- Meta SAM 3: https://huggingface.co/facebook/sam3
