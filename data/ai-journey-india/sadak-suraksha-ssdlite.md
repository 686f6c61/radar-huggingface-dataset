# ai-journey-india/sadak-suraksha-ssdlite

## Resumen

Sadak Suraksha SSDLite es un detector de objetos ligeros entrenado para localizar daños en el firme de la carretera: baches y tres tipos de grietas (longitudinal, transversal y "cocodrilo"). Lo desarrollan Raj Patil y Bhavesh Patil dentro del proyecto ai-journey-india, y constituye la línea base del proyecto Sadak Suraksha, además del modelo rápido de su demostración pública en Hugging Face Spaces.

Técnicamente es un SSDLite con backbone MobileNetV3-Large tomado de torchvision, reentrenado sobre el conjunto de datos RDD2022 con anclas rediseñadas (más pequeñas y planas) y con ejemplos de carreteras sin daños en el 20 % del entrenamiento. El modelo es diminuto: 2.248.100 parámetros y un archivo de pesos de 9,2 MB en safetensors, con una versión ONNX de 4,6 MB en 16 bits pensada para ejecutarse en el navegador. Recibe una foto RGB reescalada a 320 × 320 y devuelve cajas, puntuaciones y cuatro clases de daño.

Su relevancia no es el rendimiento, sino la accesibilidad y la transparencia metodológica: se entrenó en 33 minutos con una única GPU de portátil (RTX 3050 Ti de 4 GB) y el autor documenta sin adornos sus métricas bajas (mAP@0.5 de 0,208 en India), su sesgo geográfico y sus limitaciones, algo poco habitual en modelos publicados en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SSDLite320 con backbone MobileNetV3-Large (torchvision), anclas propias más pequeñas y planas |
| Parametros totales | 2.248.100 (según model card; 2.281.044 según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | fp16 en entrenamiento; ONNX exportado con pesos en 16 bits; no se documentan otras cuantizaciones |
| Idiomas soportados | en, hi (etiquetas de la model card; el modelo procesa imágenes, no texto) |
| Licencia | cc-by-sa-4.0 (pesos); el código es MIT |
| Formato de pesos | safetensors (PyTorch), ONNX |

## Arquitectura y entrenamiento

El modelo es un SSDLite de la familia MobileNetV3-Large disponible en torchvision, con los pesos iniciales `SSDLite320_MobileNet_V3_Large_Weights.COCO_V1` preentrenados en COCO. Los autores modificaron las anclas para que fueran más pequeñas y planas, adaptándolas a daños de firme que suelen aparecer como manchas o grietas estrechas en la parte baja de la imagen. La entrada es una única foto RGB estirada a 320 × 320 con valores normalizados entre 0 y 1, y la salida son cajas, puntuaciones y cuatro clases: grieta longitudinal, grieta transversal, grieta cocodrilo y bache.

El entrenamiento usó el conjunto RDD2022 (21.455 fotos de entrenamiento, 3.713 de validación y 5.757 de prueba, con 1.533 imágenes casi duplicadas eliminadas), tomando las etiquetas del archivo original de los autores y no de la copia `dronefreak/RDD2022` del Hub. El 80 % de las fotos de entrenamiento contenían daños y el 20 % eran carreteras limpias, de modo que el modelo aprende también del fondo. Se entrenó durante 12 épocas en fp16, con lotes de 32, optimizador AdamW y un ciclo de aprendizaje único con pico en 1e-3, en una sola RTX 3050 Ti de portátil (4 GB) durante 33 minutos. La aumentación incluyó ventanas aleatorias, espejo horizontal y cambios de iluminación. Se conservó la época con mejor mAP@0.5 sobre validación.

## Capacidades

- Detección de objetos en imágenes de carretera con cuatro clases: bache, grieta longitudinal, grieta transversal y grieta cocodrilo (alligator).
- Salida con cajas delimitadoras, puntuaciones de confianza y clase por caja; en la versión ONNX se obtienen 3.234 cajas en coordenadas relativas y cuatro puntuaciones por caja, que requieren supresión de no máximos con IoU de 0,5.
- Inferencia en CPU a bajo coste: 35 ms por foto en p95 con el modelo ONNX (frente a 176 ms del RT-DETRv2 del mismo proyecto).
- Ejecución en navegador mediante el archivo ONNX de 4,6 MB.
- No dispone de tool calling, razonamiento multi-paso, capacidades de agente, modo de razonamiento extendido, visión generativa ni procesamiento de audio o de texto.
- No es un modelo multilingüe en sentido estricto: los idiomas en/hi de las etiquetas describen el contexto del dataset, no funcionalidad lingüística.

## Casos de uso

- Docencia en visión por computador: sirve como ejemplo completo y reproducible de un pipeline de detección de objetos (dataset, entrenamiento, evaluación con intervalos de confianza y exportación a ONNX) que puede reproducirse en una GPU de gama básica en menos de una hora.
- Demostración interactiva en navegador: el ONNX de 4,6 MB y los 35 ms de inferencia en CPU permiten incrustar el modelo en una página web para que un usuario suba una foto de su calle y vea las detecciones al instante, como ya hace el Space del proyecto.
- Estudio del sesgo geográfico en modelos de visión: comparar el mAP@0.5 en India (0,208) frente al de otros cinco países (0,297) es un caso práctico para explicar cómo la distribución del dataset de entrenamiento condiciona el rendimiento.
- Etiquetado asistido y filtrado de candidatos: dado su bajo coste, puede usarse como primer filtro sobre grandes volúmenes de fotos para proponer regiones candidatas que después revise un humano o un modelo mayor.
- Prototipado en dispositivos empotrados o móviles: con 2,2 millones de parámetros y 9,2 MB de pesos, cabe en aplicaciones de bajo presupuesto de cómputo para experimentar con captura desde vehículo o dron.
- Línea base para investigación comparativa: sus métricas publicadas, con intervalos de confianza, sirven como referencia para medir mejoras de modelos mayores (como el RT-DETRv2 del mismo proyecto) sobre el mismo conjunto de prueba.
- Análisis de robustez ante dominios: útil para experimentos de adaptación de dominio (por ejemplo, reentrenar con carreteras mojadas, ya que nunca las vio) o de clasificación de falsos positivos como sombras, manchas de humedad y líneas de carril desgastadas.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados). Test con 1.155 fotos de India y 4.602 de los otros cinco países:

| Metrica | Sadak Suraksha SSDLite | Sadak Suraksha RT-DETRv2 |
|---|---|---|
| India, mAP@0.5 | 0,208 (intervalo 95 %: 0,175 a 0,260) | 0,179 (0,162 a 0,204) |
| India, mAP@0.5:0.95 | 0,076 | 0,073 |
| India, AP@0.5 baches | 0,175 | 0,230 |
| India, AP@0.5 grieta cocodrilo | 0,488 | 0,353 |
| India, AP@0.5 grieta longitudinal | 0,089 | 0,119 |
| Otros países, mAP@0.5 | 0,297 (0,279 a 0,313) | 0,427 (0,409 a 0,446) |
| Otros países, mAP@0.5:0.95 | 0,120 | 0,211 |
| Tiempo CPU por foto con ONNX, p95 | 35 ms | 176 ms |

El autor indica además que, con un umbral de confianza del 25 %, el modelo detecta el 22 % del daño total en India y el 14 % de los baches, y que el 55 % de sus cajas son correctas. El conjunto de prueba indio contiene solo 13 grietas transversales, por lo que esa clase no es evaluable con significación estadística.

## Requisitos de hardware

- VRAM: el entrenamiento se completó en una GPU de 4 GB (RTX 3050 Ti de portátil) con fp16 y lotes de 32; la inferencia requiere un consumo mínimo (el modelo pesa 9,2 MB en safetensors y 4,6 MB en ONNX).
- Cabe holgadamente en cualquier GPU de consumo, incluidas tarjetas integradas, y funciona en CPU a 35 ms por foto (p95) con la versión ONNX.
- GPU recomendadas: cualquiera con más de 4 GB para reentrenar; para inferencia, no se necesita GPU.
- Despliegue: PyTorch para el archivo safetensors y ONNX Runtime para el archivo ONNX (usado en el Space de demostración en navegador). No se documenta soporte con vLLM, llama.cpp, Ollama ni TGI, irrelevantes para este tipo de modelo.
- Latencia: 35 ms por imagen en CPU (p95) con ONNX; no se publican cifras de throughput ni de latencia en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | India mAP@0.5 | Otros países mAP@0.5 | Tiempo CPU (p95) | Licencia |
|---|---|---|---|---|---|---|
| Sadak Suraksha SSDLite | 2,25 M | 320 × 320 | 0,208 | 0,297 | 35 ms | CC BY-SA 4.0 |
| Sadak Suraksha RT-DETRv2 | no disponible | no disponible | 0,179 | 0,427 | 176 ms | no disponible |
| SSDLite320 MobileNetV3-Large (torchvision, COCO) | no disponible | 320 × 320 | no disponible | no disponible | no disponible | BSD-3-Clause |
| Otros detectores específicos de daños en firme sobre RDD2022 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

El único comparable con datos directos es el RT-DETRv2 del mismo proyecto: rinde mejor fuera de India y en baches, pero es cinco veces más lento en CPU. Los pesos de partida de torchvision existen para el mismo backbone, pero no se han publicado métricas suyas sobre RDD2022 en esta información.

## Limitaciones y advertencias

- Rendimiento muy bajo: con el mejor umbral (confianza del 25 %) detecta el 22 % del daño en India y solo el 14 % de los baches, con una precisión de cajas del 55 %. Un resultado vacío no implica que la carretera esté en buen estado.
- Los baches pequeños son el punto más débil: del quinto más pequeño (menos del 6 % del ancho de la foto) solo encuentra el 7 %.
- Confunde sombras, zonas húmedas, líneas de carril desgastadas y regueros de aceite con daños.
- Nunca vio carreteras mojadas: casi todas las fotos indias del conjunto se tomaron en días secos y soleados.
- Sesgo geográfico marcado: "India" significa Delhi, Gurugram y Haryana vistos desde un coche; faltan zonas de montaña, costa y carreteras rurales.
- Etiquetas imperfectas: hay daños evidentes sin etiquetar y zonas agrietadas con varias cajas, lo que penaliza el entrenamiento y hace las métricas algo más estrictas de lo real.
- Posibles duplicados de una misma carretera entre particiones: se eliminaron casi duplicados, pero no todos.
- Licencia share-alike: los pesos son CC BY-SA 4.0 porque el dataset de origen lo es; cualquier trabajo derivado debe mantener la misma licencia y atribuir el dataset. El código es MIT, pero los pesos iniciales vienen de torchvision (BSD-3-Clause) entrenados con COCO.
- Uso previsto únicamente educativo y de demostración: el autor prohíbe explícitamente su uso para inventarios oficiales de carreteras, planes de reparación, pagos a contratistas, seguros o avisos a conductores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ai-journey-india/sadak-suraksha-ssdlite
- Modelo RT-DETRv2 del mismo proyecto: https://huggingface.co/ai-journey-india/sadak-suraksha-rtdetr
- Demostración en Hugging Face Spaces: https://huggingface.co/spaces/ai-journey-india/sadak-suraksha
- Repositorio del proyecto (Sadak Suraksha): https://github.com/bhaveshvinodpatil20/ai-journey/tree/main/04-sadak-suraksha
- Cuaderno de evaluación: https://github.com/bhaveshvinodpatil20/ai-journey/blob/main/04-sadak-suraksha/notebooks/03_evaluation.ipynb
- Dataset RDD2022 (Figshare): https://doi.org/10.6084/m9.figshare.21431547
- Artículo de RDD2022: https://arxiv.org/abs/2209.08538
