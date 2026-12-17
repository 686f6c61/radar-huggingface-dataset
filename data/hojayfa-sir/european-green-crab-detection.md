# hojayfa-sir/european-green-crab-detection

## Resumen

El modelo `hojayfa-sir/european-green-crab-detection` es un detector de objetos basado en RF-DETR Medium, afinado por Abu Hojayfa para identificar tres especies de cangrejo: cangrejo verde europeo (*Carcinus maenas*, especie invasora), cangrejo de roca y cangrejo Jonah. El modelo parte del checkpoint preentrenado `Roboflow/rf-detr-medium` con backbone `dinov2_windowed_small` y se entrenó sobre un conjunto de datos propio que agrega cinco fuentes abiertas en formato COCO, publicado como `hojayfa-sir/European_Green_Crab`.

La relevancia del modelo radica en su aplicación a la monitorización de especies invasoras en entornos marinos: el cangrejo verde europeo es una de las especies invasoras más problemáticas a nivel global, y disponer de un detector afinado y ligero (133,8 MB por checkpoint) facilita su despliegue en sistemas de vigilancia costera, cámaras trampa o plataformas de bajo consumo. El modelo reporta métricas muy altas en validación (mAP@50 de 99,20 y mAP@50-95 de 85,90), aunque el autor advierte que estas cifras provienen de su propio registro de entrenamiento y no están verificadas de forma independiente.

El repositorio incluye el checkpoint principal (`checkpoint_best_total.pth`, seleccionado en la época 5), los pesos EMA finales (`last_ema.pth`), la lista de clases, la configuración completa de entrenamiento, el registro de métricas y los eventos de TensorBoard.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR Medium con backbone `dinov2_windowed_small` (detector DETR) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 576×576 píxeles) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin componente lingüístico) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.pth` (PyTorch); checkpoints de 133,8 MB cada uno |

## Arquitectura y entrenamiento

El modelo es un detector de objetos de la familia DETR (Detection Transformer), concretamente RF-DETR Medium, un detector en tiempo real desarrollado por Roboflow. La arquitectura combina un backbone de visión `dinov2_windowed_small` con un decoder Transformer para la predicción de cajas y clases. El modelo se afinó a partir del checkpoint preentrenado `Roboflow/rf-detr-medium` sobre un dataset propio en formato COCO que agrega cinco conjuntos de datos abiertos, con un total de 2.889 imágenes base y 6.630 objetos anotados (media de 2,3 anotaciones por imagen).

El entrenamiento se realizó en Kaggle con resolución de entrada de 576×576 píxeles, batch size 4 con 4 pasos de acumulación de gradiente (batch efectivo de 16) y optimizador AdamW (lr=1e-4, lr_encoder=1.5e-4, weight_decay=1e-4). Se aplicó una pipeline de aumento de datos 5× que incluye auto-orientación, redimensionado con relleno blanco a 576×576, rotaciones aleatorias entre -15° y +15°, distorsiones fotométricas de brillo y exposición (±15%), ruido de píxel de hasta el 2% y desenfoque de movimiento direccional de 20 px a 45°. El dataset aumentado resultante tiene 10.110 imágenes de entrenamiento, 578 de validación y 289 de test. El entrenamiento se configuró para 100 épocas con early stopping (paciencia 10), pero convergió rápidamente: el mejor checkpoint corresponde a la época 5 y el registro se detuvo en la época 15. Se usó EMA con decaimiento 0,993.

La distribución de clases en el split base es: cangrejo verde europeo (2.557 anotaciones totales), cangrejo de roca (2.204) y cangrejo Jonah (1.869). El orden de clases es `0=Jonah Crab, 1=Rock Crab, 2=European Green Crab`.

## Capacidades

- Detección de objetos en imágenes para tres clases de cangrejo: cangrejo Jonah, cangrejo de roca y cangrejo verde europeo.
- Localización con cajas delimitadoras (bounding boxes) y clasificación multi-clase en una sola pasada.
- Manejo de escenas con múltiples objetos (el dataset incluye 447 escenas multi-objeto y 120 imágenes con 2-5 objetos).
- Funcionamiento con imágenes de resolución media (mediana de 386×342 en el dataset base, redimensionadas a 576×576 para inferencia).
- No dispone de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes, capacidades multilingües ni modos especiales como thinking, audio o vídeo. Es exclusivamente un detector de objetos de visión por computador.

## Casos de uso

- Monitorización de especies invasoras en costas: el modelo permite detectar y contar cangrejos verdes europeos en imágenes capturadas por cámaras fijas o trampas, facilitando el seguimiento de la expansión de *Carcinus maenas* en ecosistemas donde es invasora. Su mAP@50-95 de 85,90 en validación lo hace adecuado para conteos automatizados con revisión humana.
- Cámaras trampa en marismas y estuarios: al ser un detector ligero (133,8 MB), puede desplegarse en dispositivos de borde o en estaciones de bajo consumo que procesan imágenes periódicamente y envían solo las detecciones relevantes.
- Clasificación de capturas en programas de pesca: el modelo distingue entre cangrejo verde europeo, cangrejo de roca y cangrejo Jonah, lo que permite a pescadores o gestores clasificar capturas mediante fotografía y separar especies objetivo de especies invasoras o protegidas.
- Investigación marina y ciencia ciudadana: investigadores y voluntarios pueden procesar lotes de fotografías de campo para obtener recuentos y mapas de distribución de las tres especies, reduciendo el trabajo manual de anotación.
- Integración en pipelines de visión con Roboflow: al estar basado en RF-DETR y usar el formato de pesos PyTorch, puede integrarse en flujos de despliegue de Roboflow o en aplicaciones PyTorch propias para inferencia por lotes o en tiempo real.
- Educación y divulgación ambiental: el modelo puede alimentar aplicaciones interactivas que identifiquen especies de cangrejo a partir de fotos tomadas por el público, apoyando campañas de concienciación sobre especies invasoras.
- Validación de datasets de biodiversidad: el detector puede usarse como preanotador para acelerar el etiquetado de nuevas imágenes en proyectos de monitorización marina, revisando después las detecciones con mAP@75 de 93,61 en validación.

## Benchmarks y rendimiento

Los resultados declarados por el autor en el model-index y en la model card son los siguientes. Todas las métricas de validación provienen de `metrics.csv` del repositorio; las de test son de una evaluación posterior del autor y están etiquetadas como tales. Ninguna está verificada de forma independiente (`verified: false`).

| Checkpoint | Split | mAP@50 | mAP@50-95 | mAP@75 |
|---|---|---|---|---|
| `checkpoint_best_total` (época 5) | Validación | 0,9920 | 0,8590 | 0,9361 |
| `checkpoint_best_total` | Test (evaluación del autor) | 0,9834 | 0,8147 | 0,8910 |
| `last_ema` | Validación | 0,9877 | 0,8558 | 0,9322 |
| `last_ema` | Test (evaluación del autor) | 0,9786 | 0,8178 | 0,8879 |

En el mejor checkpoint (época 5), el autor reporta además F1 de 0,9800, precisión de 0,9810 y recall de 0,9791 en el split de validación. No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint ocupa 133,8 MB en disco y la entrada es de 576×576 píxeles, por lo que la inferencia cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño del modelo y la resolución de entrada, es razonable esperar buen rendimiento en GPUs de consumo como RTX 3060, RTX 4070 o RTX 4090, así como en GPUs de datacenter (A100, H100) para procesamiento por lotes.
- Cabe en GPU de consumo: sí, por el tamaño reducido del checkpoint (133,8 MB) y la resolución moderada de entrada; no se especifican modelos concretos en la documentación.
- Opciones de despliegue: la librería indicada es `rfdetr` (PyTorch). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de objetos. El despliegue se realizaría con PyTorch o con el ecosistema Roboflow RF-DETR.
- Latencia y throughput estimados: no disponibles en la información proporcionada. El entrenamiento se realizó en Kaggle GPU, pero no se reportan tiempos de inferencia.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la información disponible. Como referencia estructural, el modelo se basa en `Roboflow/rf-detr-medium`, del que hereda arquitectura y backbone, pero no se dispone de datos comparativos de rendimiento frente a otros detectores (por ejemplo, YOLO u otras variantes de DETR) en la documentación proporcionada.

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `hojayfa-sir/european-green-crab-detection` | no disponible | 576×576 px | mAP@50 99,20 (val) | Apache-2.0 | Hugging Face |
| `Roboflow/rf-detr-medium` | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otros detectores comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Las métricas de validación (mAP@50 de 99,20, mAP@50-95 de 85,90) provienen del registro de entrenamiento del autor y no están verificadas de forma independiente; el propio model-index las marca como `verified: false`.
- El modelo se entrenó sobre un dataset agregado de cinco fuentes con imágenes de resolución media (mediana 386×342); su rendimiento puede degradarse en imágenes de muy alta resolución, condiciones de iluminación extremas o dominios visuales distintos a los del dataset.
- El mejor checkpoint corresponde a la época 5 y el entrenamiento se detuvo en la época 15 por early stopping, lo que sugiere un ajuste rápido sobre el modelo preentrenado; no se reportan estudios de robustez frente a cambios de dominio.
- No se dispone de información sobre sesgos del modelo ni sobre el equilibrio geográfico de las cinco fuentes del dataset; la distribución de clases es relativamente equilibrada (2.557, 2.204 y 1.869 anotaciones), pero no se detalla la procedencia por clase.
- No se reportan riesgos específicos de alucinación por ser un detector de objetos, pero sí existe el riesgo habitual de falsos positivos y falsos negativos en detección, especialmente en escenas con oclusiones o múltiples objetos.
- La licencia Apache-2.0 permite uso comercial con las condiciones habituales de atribución y aviso de cambios; no obstante, el modelo base `Roboflow/rf-detr-medium` tiene su propia licencia, que no se detalla en la información disponible y conviene verificar antes de un despliegue comercial.
- No se especifican requisitos de hardware, latencias ni throughput, por lo que las estimaciones de despliegue en producción deben validarse empíricamente.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hojayfa-sir/european-green-crab-detection
- Dataset en Hugging Face: https://huggingface.co/datasets/hojayfa-sir/European_Green_Crab
- Modelo base: https://huggingface.co/Roboflow/rf-detr-medium
