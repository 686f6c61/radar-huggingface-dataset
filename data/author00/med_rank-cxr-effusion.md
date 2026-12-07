# author00/med_rank-cxr-effusion

## Resumen

med_rank-cxr-effusion es un conjunto de pesos de clasificación binaria de imágenes de radiografía de tórax para la detección de derrame pleural (acumulación de líquido alrededor del pulmón). Lo publica el autor identificado como author00 como parte del proyecto med_rank, un trabajo de investigación que selecciona un modelo de radiografía de tórax mediante reglas duras, TOPSIS y SMAA (análisis de aceptabilidad multicriterio), en lugar de ordenar únicamente por AUROC. El repositorio contiene dos arquitecturas convolucionales: una ResNet-18 entrenada desde cero con una sola canal de entrada en escala de grises y una ResNet-50 preentrenada en ImageNet y ajustada por completo, cada una con tres semillas.

El modelo resuelve una tarea muy acotada: clasificación imagen a imagen con una etiqueta sí/no de derrame pleural, sobre recortes de 224 × 224 píxeles. No es un modelo multimodal ni generativo: no procesa texto, no admite instrucciones y no tiene ventana de contexto en el sentido de los modelos de lenguaje. Su relevancia es metodológica: ilustra cómo evaluar clasificadores médicos con intervalos de confianza bootstrap, análisis de subgrupos y criterios múltiples, y documenta explícitamente las limitaciones del etiquetado débil de NIH ChestX-ray14.

Los pesos se distribuyen como `state_dict` de PyTorch (formato `.pt`), con licencia MIT, y el autor advierte de forma explícita que no son aptos para uso clínico: en el conjunto de test oficial de NIH generan entre un 55 % y un 70 % de falsos positivos cuando detectan alrededor del 94 % de los pacientes enfermos. El tamaño total del repositorio es de 0,4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN: ResNet-18 (desde cero, 1 canal de entrada) y ResNet-50 (ImageNet IMAGENET1K_V2, ajuste completo) |
| Parametros totales | no disponible (no se indica el recuento en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de 224 × 224 píxeles) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos en punto flotante PyTorch; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (no procesa texto) |
| Licencia | MIT (los pesos y el código; las imágenes y etiquetas de NIH ChestX-ray14 tienen sus propios términos) |
| Formato de pesos | `state_dict` de PyTorch (`.pt`), un fichero por semilla: `resnet18_scratch_s{0,1,2}_best.pt` y `resnet50_ft_s{0,1,2}_best.pt` |

## Arquitectura y entrenamiento

Se trata de dos redes convolucionales residuales estándar. La ResNet-18 se entrena desde cero con un único canal de entrada en escala de grises; la ResNet-50 parte de pesos ImageNet (IMAGENET1K_V2) y se ajusta en todas sus capas. La normalización y la repetición de canal para la ResNet-50 ocurren dentro del modelo, de modo que la interfaz de entrada es idéntica: un tensor float en [0, 1] de forma `(N, 1, 224, 224)`, obtenido de un recorte central de 224 × 224 sobre una imagen en gris redimensionada a 256 × 256. La salida es un logit por imagen; para obtener probabilidad hay que aplicar sigmoid, idealmente tras temperature scaling y con un umbral ajustado sobre datos propios.

Los datos de entrenamiento son NIH ChestX-ray14 (Wang et al., CVPR 2017): 112 120 imágenes de 30 805 pacientes. El split es por paciente, con 80/10/10 para entrenamiento, validación y calibración a partir de la lista oficial train_val, y la lista oficial de test como conjunto de test. El entrenamiento usa AdamW con schedule coseno, early stopping sobre AUROC de validación y sin volteo horizontal. La tasa de aprendizaje es 3e-4 para ResNet-18 y 3e-4 para ResNet-50 (con la cabeza a 10×). Se guarda el `state_dict` de la época con mejor AUROC de validación, para tres semillas por modelo. No se documenta RLHF, DPO ni ninguna técnica de alineación, algo esperable en un clasificador de imagen. La innovación destacable no está en la arquitectura, sino en el protocolo de evaluación: intervalos bootstrap al 95 % con remuestreo de pacientes (1000 réplicas) y un ranking multicriterio (falsos positivos, calibración, sensibilidad en el peor subgrupo y velocidad) mediante TOPSIS y SMAA.

## Capacidades

- Clasificación binaria de derrame pleural en radiografías de tórax, con una salida logit por imagen.
- Procesamiento de imágenes en escala de grises de un solo canal, con preprocesado fijo (recorte central 224 × 224 sobre redimensionado a 256 × 256).
- Evaluación calibrable: la salida es un logit, apto para temperature scaling y ajuste de umbral sobre datos propios.
- Tres semillas por arquitectura, lo que permite medir varianza de entrenamiento y hacer ensembles simples.
- No soporta tool calling, function calling ni uso como agente.
- No soporta razonamiento multi-paso, modo thinking, visión general, audio ni texto.
- No tiene capacidades multilingües: no procesa lenguaje natural.
- No realiza localización ni segmentación: solo clasificación a nivel de imagen.

## Casos de uso

- Investigación en evaluación de clasificadores médicos: el par de modelos y sus semillas permiten reproducir el análisis multicriterio del proyecto med_rank y comparar TOPSIS/SMAA frente a selección por AUROC.
- Estudio de calibración y umbrales: al devolver logits, sirve para experimentar con temperature scaling y curvas de coste sensible al desbalanceo, dado el alto ratio de falsos positivos documentado.
- Análisis de subgrupos y equidad: el modelo permite reproducir el hallazgo de que el peor subgrupo son mujeres menores de 40 años (sensibilidad 0,89–0,92 en test) y estudiar estrategias de mitigación.
- Docencia y formación en imagen médica: pipeline pequeño (0,4 GB) y código abierto que cabe en un portátil, útil para enseñar preprocesado, splits por paciente y evaluación con intervalos bootstrap.
- Baseline para comparativas académicas: la ResNet-18 desde cero con un canal es un punto de partida barato (2,1 ms por imagen en batch 32 sobre Apple M4) frente a modelos más grandes en tareas de tórax.
- Detección de atajos (shortcut learning): el aviso sobre el texto quemado "AP / PORTABLE" en imágenes AP permite diseñar experimentos de atribución y robustez frente a artefactos.
- Prototipado de triaje no clínico: en entornos de investigación, como filtro preliminar para priorizar revisión humana, siempre con validación local y sin uso diagnóstico.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test oficial de NIH, media sobre semillas con intervalos bootstrap al 95 % (remuestreo de pacientes, 1000 réplicas):

| Modelo | AUROC test | AUROC validación (3 semillas) | ms por imagen (batch 32, Apple M4) |
|---|---|---|---|
| ResNet-18 desde cero | 0,808 [0,796; 0,819] | 0,888; 0,890; 0,889 | 2,1 |
| ResNet-50 ajustada | 0,816 [0,805; 0,826] | 0,895; 0,897; 0,897 | 6,5 |

En el ranking multicriterio del proyecto (falsos positivos, calibración, sensibilidad en el peor subgrupo y velocidad), la ResNet-18 con un umbral global quedó primera en aproximadamente el 86 % de las ejecuciones SMAA. La ResNet-50 tiene el mejor AUROC y gana cuando la regla de sensibilidad en el peor subgrupo se fija en 0,90. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K) en la información disponible, ya que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; por el tamaño de los pesos (repositorio de 0,4 GB para seis ficheros), la inferencia cabe holgadamente en GPUs de consumo con 4–8 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB, incluidas RTX 3060, RTX 4060 y RTX 4090; también A100 y H100 para lotes grandes.
- Cabe en GPU de consumo: sí, con margen amplio; el autor reporta 2,1 ms/imagen (ResNet-18) y 6,5 ms/imagen (ResNet-50) en batch 32 sobre Apple M4, es decir, es viable incluso en CPU/Apple Silicon para inferencia por lotes.
- Opciones de despliegue: PyTorch nativo (carga de `state_dict` con el helper `build` del repositorio de GitHub); exportación a TorchScript u ONNX no documentada; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: los únicos datos publicados son los milisegundos por imagen en batch 32 sobre Apple M4; no hay cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | AUROC test (derrame pleural) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| med_rank ResNet-18 (este) | no disponible | 224 × 224, 1 canal | 0,808 | MIT | Hugging Face, 3 semillas |
| med_rank ResNet-50 (este) | no disponible | 224 × 224, 1 canal | 0,816 | MIT | Hugging Face, 3 semillas |
| Sonda lineal sobre ResNet-50 congelada (mismo proyecto) | no disponible | 224 × 224 | el más débil del proyecto (sin cifra publicada) | MIT (código) | No incluida en el repositorio (scikit-learn) |
| Otros clasificadores de tórax públicos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de terceros en la información proporcionada para establecer una comparación cuantitativa con alternativas externas.

## Limitaciones y advertencias

- No apto para uso clínico: el propio autor lo declara modelo de investigación; en test genera entre un 55 % y un 70 % de falsos positivos al detectar cerca del 94 % de los enfermos.
- Etiquetas ruidosas: las etiquetas de NIH ChestX-ray14 se extraen por minería de texto de informes radiológicos y son parcialmente erróneas (Oakden-Rayner 2020).
- Brecha validación-test: el AUROC cae unas 0,08 en test respecto a validación, tanto en proyección PA como AP, y la causa no está establecida.
- Atajos potenciales: las imágenes AP contienen texto quemado "AP / PORTABLE" que el modelo podría usar como atajo.
- Sesgo de subgrupo: el peor grupo son mujeres menores de 40 años (sensibilidad 0,89–0,92 en test); los mayores de 80 son demasiado pocos para analizarlos por separado.
- Sin verificación con etiquetas limpias: no se realizó una comprobación sobre imágenes etiquetadas por expertos.
- Licencia: los pesos y el código son MIT, pero las imágenes y etiquetas de NIH ChestX-ray14 no están cubiertas por esa licencia y tienen sus propios términos.
- Sin datos de cuantización ni de exportación a formatos de despliegue ligero; el uso en producción requeriría trabajo adicional de empaquetado.
- El modelo solo clasifica derrame pleural; no detecta otras patologías torácicas ni proporciona localización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/author00/med_rank-cxr-effusion
- Código, informe completo y tablas de resultados: https://github.com/Sejuty/med_rank
- Descarga del dataset NIH ChestX-ray14: https://nihcc.app.box.com/v/ChestXray-NIHCC
- Artículo del dataset (Wang et al., CVPR 2017): ChestX-ray8: Hospital-scale Chest X-ray Database and Benchmarks on Weakly-Supervised Classification and Localization of Common Thorax Diseases
