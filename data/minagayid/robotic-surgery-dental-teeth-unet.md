# minagayid/robotic-surgery-dental-teeth-unet

## Resumen

`robotic-surgery-dental-teeth-unet` es una red U-Net pequena (535.810 parametros) desarrollada por el usuario de Hugging Face `minagayid` para segmentar dientes en radiografias dentales. El modelo toma imagenes de 160x160 pixeles y produce una mascara binaria con dos clases: fondo y diente. Se publica como checkpoint en precision float de PyTorch (`dental_unet_small.pt`), entrenado en el kernel `minagayid/robotic-surgery-real-training-v1` como parte del brazo dental de un experimento de entrenamiento orientado a cirugia robotica.

Su relevancia es limitada pero honesta: el autor publica las metricas reales y advierte explicitamente de que no es una herramienta clinica ni diagnostica. El rendimiento en la clase diente (IoU de 0,5068) es debil frente al fondo (IoU de 0,8399), lo que refleja las limitaciones de un modelo muy pequeno entrenado sobre un unico conjunto de 598 radiografias publicas. Es util como referencia reproducible de segmentacion dental basica, no como componente de produccion sanitaria.

No es un modelo de lenguaje ni multimodal: es un modelo de vision por computador especializado en segmentacion semantica binaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net (red convolucional encoder-decoder para segmentacion) |
| Parametros totales | 535.810 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de 160x160 pixeles) |
| Tipos de cuantizacion | no disponible (solo checkpoint float; el autor indica que no hay exportacion int8) |
| Idiomas soportados | no aplica (modelo de vision, no linguistico) |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento CC0 1.0 |
| Formato de pesos | PyTorch (`.pt`), 2.155.867 bytes, sha256 `66d3c50aa109c94cd0c6e9dd8fa0a9f3693109154ebc01ce28a28593a03aeeaf` |

## Arquitectura y entrenamiento

El modelo es una U-Net pequena definida en `unet_small.py`, copiada literalmente del kernel de entrenamiento. Procesa entradas de 160x160 pixeles y genera una segmentacion binaria (fondo y diente). Con 535.810 parametros, se trata de una red muy compacta, adecuada para experimentacion y para entornos con recursos muy limitados.

El entrenamiento se realizo sobre el conjunto "Teeth segmentation on dental radiographs" de Kaggle (`humansintheloop/teeth-segmentation-on-dental-x-ray-images`), con 598 pares imagen/etiqueta. El autor detalla que el split 80/10/10 se genero con `np.random.RandomState(0).permutation`, dejando 60 radiografias para test. La mascara se obtiene como nivel de gris por encima de cero. El cargador selecciona el directorio de mascaras por fraccion de primer plano: usa `masks_machine` (fraccion 0,125) y descarta `masks_human` (0,9867), que seria una etiqueta degenerada casi toda a primer plano. No se documenta uso de RLHF, DPO ni tecnicas de aumento o regularizacion especificas.

## Capacidades

- Segmentacion semantica binaria de dientes en radiografias dentales (clases: fondo y diente).
- Entrada de imagenes de 160x160 pixeles; salida de mascara binaria a la misma resolucion.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no es un modelo de lenguaje).
- No incluye modo de razonamiento, vision general, audio ni otras modalidades.
- No realiza numeracion dental, deteccion de caries ni clasificacion de patologia: solo contorno del diente.

## Casos de uso

- Prototipado academico de segmentacion dental: sirve como linea base reproducible para comparar arquitecturas U-Net mas grandes o con mas datos en tareas de segmentacion de radiografias.
- Docencia y formacion en vision por computador medico: su tamano reducido (535.810 parametros) y su script de verificacion (`verify_dental.py`) permiten reproducir el pipeline completo en un portatil sin GPU dedicada.
- Pruebas de integracion de pipelines de imagen medica: puede integrarse en un flujo de preprocesado para validar carga de datos, resolucion 160x160 y formato de mascaras antes de sustituirlo por un modelo mayor.
- Investigacion sobre seleccion de mascaras: el criterio de elegir `masks_machine` frente a `masks_human` por fraccion de primer plano es un ejemplo documentado de control de calidad de etiquetas que puede reutilizarse en otros conjuntos.
- Benchmark interno de modelos de segmentacion: al publicar el autor el split exacto y la semilla, es util como referencia fija para medir mejoras de modelos propios sobre el mismo test de 60 radiografias.
- Experimentos de cirugia robotica simulada: el autor lo enmarca como el brazo dental de un entrenamiento de cirugia robotica, por lo que puede emplearse en entornos de simulacion no clinicos para probar segmentacion de dientes en imagenes de baja resolucion.

## Benchmarks y rendimiento

Metricas reportadas por el autor en el split de test de 60 radiografias (resolucion 160):

| Metrica | Valor |
|---|---|
| mIoU (test) | 0,6733 |
| Precision por pixel | 0,8625 |
| IoU clase fondo | 0,8399 |
| IoU clase diente | 0,5068 |
| Dice clase diente | 0,6727 |

El autor advierte de que el IoU de diente (0,5068) es la cifra honesta para evaluar la calidad de los contornos, ya que la precision por pixel (0,8625) esta dominada por la clase fondo. No se han publicado comparativas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en float32, dado el tamano del checkpoint (2,1 MB) y la resolucion de entrada (160x160). Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU consumer (GTX 1050, RTX 3060, RTX 4090) es mas que suficiente.
- Cabe en consumer GPU y en CPU sin problemas.
- Opciones de despliegue: PyTorch nativo (el checkpoint es `.pt` y la definicion esta en `unet_small.py`). No se documentan exportaciones a ONNX, TorchScript, GGUF ni integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a un modelo de vision de este tipo).
- Latencia y throughput estimados: no disponibles. Por el tamano del modelo y la resolucion, se espera inferencia en milisegundos en CPU y sub-milisegundo en GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No se dispone de comparativas publicadas en la informacion proporcionada. Como referencia estructural, se trata de una U-Net de 535.810 parametros y 160x160 de entrada, muy por debajo de las U-Net medicas habituales (millones de parametros, entradas de 256x256 o 512x512), pero no se aportan datos de rendimiento de alternativas.

| Modelo | Parametros | Entrada | Contexto / tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| robotic-surgery-dental-teeth-unet | 535.810 | 160x160 | Segmentacion binaria de dientes | Apache-2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es una herramienta clinica ni diagnostica: ningun clinico ha revisado sus salidas y carece de aprobacion regulatoria.
- No realiza numeracion dental, deteccion de caries ni clasificacion de patologia; solo segmenta el contorno del diente.
- No validado fuera del conjunto de entrenamiento: 598 radiografias de una unica coleccion publica, a 160 px y sin conjunto de test externo.
- El IoU de la clase diente (0,5068) es bajo; la precision por pixel (0,8625) engana porque la arrastra el fondo.
- Sesgos conocidos: no documentados, pero el entrenamiento con una unica fuente y a baja resolucion limita la generalizacion a otras maquinas, proyecciones o poblaciones.
- Riesgo de alucinacion en el sentido de falsos positivos y negativos en la mascara: al ser un modelo de segmentacion, los errores se manifiestan como contornos imprecisos o pixeles mal clasificados, no como texto inventado.
- Restricciones de licencia: codigo y pesos Apache-2.0, lo que permite uso comercial; los datos de entrenamiento son CC0 1.0. Aun asi, la ausencia de validacion clinica desaconseja cualquier uso en atencion sanitaria.
- Caveat de produccion: el autor indica explicitamente que no sustituye la lectura de un dentista ni debe usarse para informar decisiones de tratamiento. Tampoco hay exportacion int8, por lo que no se ha evaluado el impacto de cuantizacion en la calidad de la mascara.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/minagayid/robotic-surgery-dental-teeth-unet
- Kernel de entrenamiento citado: `minagayid/robotic-surgery-real-training-v1` (no se proporciona URL directa en la informacion disponible)
- Conjunto de datos: "Teeth segmentation on dental radiographs" (Kaggle, `humansintheloop/teeth-segmentation-on-dental-x-ray-images`), https://www.kaggle.com/datasets/humansintheloop/teeth-segmentation-on-dental-x-ray-images
- Archivos en el repositorio: `dental_unet_small.pt`, `unet_small.py`, `verify_dental.py`, `dental_verify_result.json`
