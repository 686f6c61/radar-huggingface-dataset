# butwhyy/adipocyte-segmentation-dapi-bone-marrow

## Resumen

Adipocyte segmentation (DAPI IF) es un modelo de segmentación de instancias diseñado específicamente para detectar adipocitos en imágenes de inmunofluorescencia DAPI de médula ósea. Lo desarrolla el usuario butwhyy y se publica bajo licencia MIT en Hugging Face. A diferencia de los modelos de lenguaje, no procesa texto: es una red convolucional de visión que recibe tiles de una sola canal de 512×512 píxeles y devuelve una máscara de segmentación más un mapa de distancia al contorno que permite separar instancias individuales.

La arquitectura es una U-Net con dilatación en el cuello de botella (dilatación 4) y dos cabezas de salida: una para logits de máscara y otra para predicción de distancia al borde, pasada por sigmoide para producir valores en [0,1]. El checkpoint publicado, identificado como `zuxh1coo`, se seleccionó en la época 114 con un IoU de validación de 0,8118, lo que indica un ajuste fino sobre un dominio muy concreto de histología.

Su relevancia es acotada pero práctica: automatiza la cuantificación de adipocitos en muestras de médula ósea, una tarea que hasta ahora se hace manualmente o con pipelines genéricos de segmentación celular que no están optimizados para células adiposas (grandes, con bordes poco definidos y morfología variable). Es un modelo de nicho, de un solo autor y con cero descargas en el momento de la consulta, por lo que debe tratarse como un artefacto de investigación más que como una herramienta de producción consolidada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net con dilatación en el cuello de botella (dilatación 4) y dos cabezas de salida |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 512×512 píxeles) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y ONNX) |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX (`best_zuxh1coo.onnx`) |

## Arquitectura y entrenamiento

La red es una U-Net con una modificación concreta: dilatación de 4 en el cuello de botella, lo que amplía el campo receptivo sin incrementar el número de parámetros ni reducir la resolución espacial. La salida se divide en dos cabezas: `mask_logits`, que produce logits de máscara binaria con forma `(1,1,H,W)`, y `dist`, que predice la distancia al contorno y se pasa por sigmoide para quedar en el rango [0,1]. Esta segunda cabeza es la que permite separar instancias mediante watershed controlado por marcadores, en lugar de depender únicamente de la máscara binaria.

El entrenamiento se realizó con tejido de médula ósea en inmunofluorescencia procedente de tres plataformas: CODEX, Visium HD y Xenium. Los datos de entrenamiento no se distribuyen con el modelo. El preprocesado es explícito: cada imagen de diapositiva completa se normaliza mapeando el percentil 1 a 0 y el percentil 99,5 a 255, se divide por 255 y se aplica `(x - 0,5) / 0,2`. El checkpoint publicado corresponde a la época 114 y se eligió por su IoU de validación de 0,8118. No se documentan en la model card el número de tokens, la composición exacta del dataset ni si hubo aumento de datos o validación cruzada.

## Capacidades

- Segmentación de instancias de adipocitos en imágenes DAPI de médula ósea.
- Generación de máscaras binarias a partir de logits (`mask_logits`).
- Predicción de mapas de distancia al contorno (`dist`) para separar instancias solapadas o contiguas.
- Procesamiento por tiles de 512×512 píxeles, lo que permite cubrir diapositivas completas por mosaico.
- Exportación a ONNX para despliegue en entornos sin PyTorch.
- Carga directa vía `UNetTwoHead.from_pretrained` con `model_hub_mixin` y `pytorch_model_hub_mixin`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual y de una sola tarea.

## Casos de uso

- Cuantificación de adipocitos en estudios de médula ósea: el modelo permite contar y medir células adiposas de forma automatizada sobre tiles DAPI, sustituyendo el recuento manual y reduciendo la variabilidad entre observadores. Es adecuado porque está entrenado específicamente con ese tejido y esa modalidad.
- Análisis de cohorts histológicas a gran escala: al procesar diapositivas completas por mosaicos de 512×512 con normalización por percentiles, se puede aplicar a lotes de muestras de CODEX, Visium HD o Xenium y agregar métricas de área y densidad adipocitaria.
- Control de calidad en pipelines de imagen: el mapa `dist` y el watershed permiten detectar instancias mal separadas o fusionadas, lo que sirve para marcar tiles que requieren revisión manual.
- Investigación en nichos de médula ósea: la segmentación de adipocitos es un paso previo para correlacionar su distribución espacial con otras poblaciones celulares marcadas en canales adicionales.
- Prototipado en entornos sin GPU dedicada: la versión ONNX permite ejecutar la inferencia en CPU o en aceleradores ligeros dentro de flujos de análisis ya existentes.
- Docencia y reproducibilidad metodológica: al estar bajo MIT y con código público, sirve como ejemplo reproducible de segmentación de instancias con doble cabeza y watershed para cursos de análisis de imagen biomédica.

## Benchmarks y rendimiento

El único dato de rendimiento publicado en la información disponible es el IoU de validación del checkpoint seleccionado: 0,8118 en la época 114. No se han publicado tablas comparativas con otros modelos ni resultados en conjuntos de test independientes en la información disponible.

| Metrica | Valor |
|---|---|
| IoU de validación (mejor checkpoint, época 114) | 0,8118 |
| MMLU / HumanEval / GSM8K | no aplica (modelo de visión) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser una U-Net de tamaño moderado y entradas de 512×512, es probable que quepa en GPUs de consumo, pero el número exacto de parámetros no se publica.
- GPU recomendadas: no disponibles en la información proporcionada; por la naturaleza del modelo, una GPU de consumo reciente (por ejemplo, RTX 3060 o superior) debería ser suficiente para inferencia por tiles, aunque no hay confirmación del autor.
- Cabe en GPU de consumo: probablemente sí, pero no confirmado.
- Opciones de despliegue: PyTorch con `UNetTwoHead.from_pretrained`, ONNX Runtime para la versión `best_zuxh1coo.onnx`, y el repositorio de código para el preprocesado y postprocesado con watershed.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones publicadas con otros modelos de segmentación de adipocitos en la información proporcionada. Como referencia cualitativa, existen pipelines genéricos de segmentación celular (Cellpose, StarDist) y modelos de segmentación de instancias generales, pero no se han encontrado comparaciones directas con este checkpoint en la información disponible.

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| butwhyy/adipocyte-segmentation-dapi-bone-marrow | no disponible | 512×512 px | IoU val 0,8118 | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de nicho: entrenado exclusivamente con médula ósea en inmunofluorescencia DAPI; su generalización a otros tejidos, modalidades o marcadores no está documentada.
- Sin datos de sesgo: no se publica información sobre la composición del dataset de entrenamiento ni sobre posibles sesgos por plataforma (CODEX, Visium HD, Xenium).
- Riesgo de alucinación no aplica en el sentido textual, pero sí existe riesgo de falsos positivos y negativos en la segmentación, especialmente en adipocitos con bordes débiles o solapados.
- Dependencia del preprocesado: la normalización por percentiles (1 y 99,5) es parte del contrato del modelo; usarlo con otra normalización degradará los resultados.
- Datos de entrenamiento no distribuidos: no se puede reproducir el entrenamiento ni auditar el dataset.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías ni soporte; al ser un modelo con cero descargas y un solo autor, conviene validarlo en el dominio propio antes de usarlo en producción.
- Sin información sobre latencia, throughput ni requisitos de VRAM, lo que dificulta planificar el despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/butwhyy/adipocyte-segmentation-dapi-bone-marrow
- Código: https://github.com/polly-code/adipocyte_segmentation_DAPI_bone_marrow
- DOI: https://doi.org/10.5281/zenodo.25055530
