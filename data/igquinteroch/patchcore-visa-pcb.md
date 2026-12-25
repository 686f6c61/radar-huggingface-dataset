# igquinteroch/patchcore-visa-pcb

## Resumen

Pack de cuatro modelos PatchCore publicados por `igquinteroch` para la deteccion de anomalias en placas de circuito impreso del dataset VisA (`pcb1`, `pcb2`, `pcb3` y `pcb4`). Cada modelo es una instancia independiente entrenada unicamente con imagenes de placas correctas (escenario one-class) y devuelve una puntuacion de anomalia y un mapa de calor a nivel de pixel, no una etiqueta binaria ni una descripcion textual. El pipeline declarado en Hugging Face es `image-segmentation` y la libreria asociada es `anomalib` 2.7.

Tecnicamente se trata de un metodo de memoria de caracteristicas (feature memory bank) basado en el backbone `wide_resnet50_2` con una tasa de coreset del 0.01. No es un modelo generativo ni un VLM: no procesa lenguaje, no tiene ventana de contexto textual y no soporta tool calling ni razonamiento multi-paso. Su relevancia es practica para equipos de inspeccion visual industrial que quieran reproducir un baseline de control de calidad con metricas publicadas por categoria y un protocolo de calibracion de umbral documentado.

El repositorio ocupa 3.3 GB, no tiene descargas ni likes registrados en el momento de la consulta, se creo el 22 de diciembre de 2026 y se actualizo el 24 de diciembre de 2026. La licencia es CC BY 4.0 y el propio autor advierte explicitamente de que los resultados no estan validados para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PatchCore (memory bank de caracteristicas) sobre backbone `wide_resnet50_2`, implementado en anomalib 2.7 |
| Parametros totales | No disponible (pesos de `wide_resnet50_2` mas el coreset de caracteristicas; el tamano se mide en 3.3 GB de repositorio para los cuatro modelos) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de vision, no aplica) |
| Tipos de cuantizacion | No disponible; pesos en `model.pt` (serializacion PyTorch), sin variantes GGUF ni ONNX publicadas |
| Idiomas soportados | No disponible (sin capacidades de texto o lenguaje) |
| Licencia | CC BY 4.0 |
| Formato de pesos | PyTorch `.pt` por categoria, cargado con `TorchInferencer` de anomalib (`TRUST_REMOTE_CODE=1` requerido) |

## Arquitectura y entrenamiento

PatchCore extrae mapas de caracteristicas locales con `wide_resnet50_2` y construye un banco de memoria comprimido mediante un coreset con tasa de retencion 0.01. En inferencia compara las caracteristicas de la imagen de entrada contra el coreset por distancia de vecino mas cercano y convierte esa distancia en una puntuacion de anomalia de imagen y en un mapa de calor por pixel. Existe un modelo separado por categoria de VisA, no un unico modelo compartido: `pcb1`, `pcb2`, `pcb3` y `pcb4`.

El entrenamiento es one-class: cada modelo se ajusta exclusivamente con imagenes de placas correctas, sin ejemplos defectuosos supervisados, lo que elimina la necesidad de recolectar y etiquetar cada tipo de defecto. No hay proceso deRLHF, DPO ni ajuste por refuerzo, ya que el metodo no es generativo. La evaluacion se realiza sobre la particion oficial completa de test one-class de VisA por categoria, y el umbral de decision y la normalizacion de puntuaciones se calibraron sobre el 30 % de las imagenes de test, estratificado por tipo de defecto con semilla 42, registrado en `<category>/calibration_split.json`.

## Capacidades

- Deteccion de anomalias one-class en imagenes de placas de circuito impreso.
- Segmentacion a nivel de pixel mediante mapa de calor de anomalia.
- Puntuacion escalar de anomalia por imagen para priorizacion o umbralizado.
- Inferencia por categoria: cuatro cabezales/modelos independientes para `pcb1` a `pcb4`.
- Integracion en flujos de inspeccion visual automatizada usando anomalib 2.7.
- Sin soporte de tool calling, function calling ni agentes.
- Sin capacidades multilingues ni de texto: no genera descripciones del defecto.
- Sin modo thinking ni capacidades de audio, video o razonamiento multi-paso.

## Casos de uso

- Inspeccion visual en linea de produccion: cargar `<category>/model.pt` con `TorchInferencer` y puntuar cada placa para decidir si pasa a revision humana, usando la puntuacion de anomalia como criterio de priorizacion.
- Localizacion de defectos en revision manual asistida: el mapa de calor por pixel senala la region sospechosa y acelera la verificacion del operario, que sigue siendo obligatoria segun el autor.
- Baseline reproducible de investigacion: las metricas AUROC por categoria permiten comparar nuevos metodos de deteccion de anomalias sobre las mismas categorias de VisA con protocolo y particion declarados.
- Monitorizacion de deriva de proceso: ejecutar el modelo sobre lotes de placas correctas y observar la distribucion de puntuaciones para detectar cambios de iluminacion, enfoque o camara antes de que generen falsos rechazos.
- Etiquetado asistido para construir un dataset supervisado: usar los mapas de calor como propuesta inicial de mascaras de defecto que luego se corrigen manualmente.
- Prototipado rapido de una celda de control de calidad: el despliegue no requiere entrenamiento adicional para las cuatro categorias cubiertas, solo calibracion del umbral con imagenes locales.
- Filtrado previo de imagenes en archivos historicos: procesar lotes en diferido para detectar placas candidatas a defectuosas y reducir el volumen que revisa el personal.

## Benchmarks y rendimiento

AUROC sobre la particion oficial completa de test one-class de VisA para cada categoria, segun la model card:

| Categoria | Image AUROC | Pixel AUROC |
|---|---|---|
| pcb1 | 0.9486 | 0.9950 |
| pcb2 | 0.9299 | 0.9792 |
| pcb3 | 0.9489 | 0.9799 |
| pcb4 | 0.9873 | 0.9808 |

Advertencia del autor: el umbral y la normalizacion se fijaron sobre el 30 % de las imagenes de test (`<category>/calibration_split.json`), por lo que esas imagenes deben excluirse al reportar metricas basadas en umbral como recall o precision. No se han publicado en la informacion disponible resultados de MMLU, HumanEval o GSM8K, que no aplican a un modelo de vision.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia de orden de magnitud, el backbone `wide_resnet50_2` en precision FP32 ronda los cientos de MB de pesos, mas el coreset de caracteristicas escalado a la resolucion de entrada; el repositorio completo ocupa 3.3 GB para los cuatro modelos.
- GPU recomendadas: no disponible. El metodo no requiere GPUs de datacenter y es ejecutable en GPU de consumo, aunque el autor no publica mediciones.
- Cabe en GPU de consumo: si, al tratarse de una CNN de backbone ResNet-50 y un coreset; no se especifican modelos concretos ni consumo medido.
- Opciones de despliegue: anomalib 2.7 con `TorchInferencer` es la ruta documentada, con `TRUST_REMOTE_CODE=1` obligatorio porque la carga deserializa el `.pt` con pickle. No se documentan exportaciones a ONNX, TensorRT, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye resultados de otros metodos de deteccion de anomalias (por ejemplo, Padim, FastFlow, Reverse Distillation o EfficientAD de anomalib) sobre las mismas categorias de VisA, ni comparativas con modelos de segmentacion generica.

## Limitaciones y advertencias

- No validado para produccion: el autor indica que una persona debe revisar los resultados antes de aceptar o rechazar una placa.
- Entrenado con fotos limpias y bien iluminadas de cuatro tipos de placa; el rendimiento puede degradarse con cambios de iluminacion, angulo, resolucion o con otros modelos de PCB distintos de `pcb1` a `pcb4`.
- Riesgo de falsos positivos y falsos negativos no cuantificado para metricas basadas en umbral: el umbral se calibro sobre el 30 % de las imagenes de test, que deben excluirse al reportar recall o precision.
- Riesgo de seguridad en la carga: `model.pt` se deserializa con pickle y puede ejecutar codigo arbitrario; anomalib exige `TRUST_REMOTE_CODE=1`. Solo debe cargarse de fuentes de confianza.
- No genera texto ni explicaciones del defecto: solo devuelve puntuaciones y mapas de calor, por lo que no sustituye a un sistema de inspeccion con clasificacion de tipo de defecto.
- Licencia CC BY 4.0: permite uso comercial con atribucion; exige citar a Zou et al. (2022), SPot-the-Difference, ECCV 2022, y al dataset VisA de Amazon.
- El dataset VisA no se incluye en el repositorio; los modelos son derivados de sus imagenes.
- Sesgos conocidos: no disponibles; al ser un metodo one-class basado en memoria de caracteristicas, hereda los sesgos de la distribucion de imagenes de entrenamiento de VisA.
- Sin metricas de robustez, latencia ni consumo de memoria publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/igquinteroch/patchcore-visa-pcb
- Dataset VisA (SPot-the-Difference, Amazon Science): https://github.com/amazon-science/spot-diff
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Referencia bibliografica citada: Zou, Y., Jeong, J., Pemula, L., Zhang, D., & Dabeer, O. (2022). SPot-the-Difference Self-supervised Pre-training for Anomaly Detection and Segmentation. ECCV 2022.
