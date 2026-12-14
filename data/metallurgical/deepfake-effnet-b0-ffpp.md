# metallurgical/deepfake-effnet-b0-ffpp

## Resumen

El modelo `metallurgical/deepfake-effnet-b0-ffpp` es un clasificador binario de imagenes que distingue entre rostros reales y rostros manipulados (deepfakes). Lo desarrolla el usuario de Hugging Face `metallurgical` y esta construido sobre el backbone `efficientnet_b0.ra_in1k` de la libreria `timm`, con 4.050.845 parametros en total. El modelo se ha ajustado (fine-tuning) sobre el conjunto de datos FaceForensics++ en su version de compresion c23.

La entrada del modelo es un recorte cuadrado de un rostro, detectado previamente con OpenCV YuNet y preprocesado de una forma muy concreta: recorte cuadrado ampliado x1.3, redimensionado a 256 px, recorte central de 224 px y normalizacion de ImageNet. La salida es un unico logit, donde `sigmoid(logit)` representa la probabilidad de que el rostro este manipulado, con un umbral de decision calibrado en 0.6519 (Youden's J sobre el split de validacion de FF++ a nivel de frame).

Su relevancia es practica: se trata de un detector ligero (4 M de parametros) que puede ejecutarse en CPU o en GPU de consumo, pensado para integrarse en pipelines de verificacion de identidad o moderacion de contenido. Sin embargo, los propios resultados del autor muestran una caida muy pronunciada del rendimiento ante metodos de manipulacion no vistos durante el entrenamiento y ante otros conjuntos de datos, por lo que debe usarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNet-B0 (`efficientnet_b0.ra_in1k` de `timm`) |
| Parametros totales | 4.050.845 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (modelo de clasificacion de imagen) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria `timm`) |

## Arquitectura y entrenamiento

El modelo emplea como backbone `efficientnet_b0.ra_in1k`, una red convolucional EfficientNet-B0 preentrenada en ImageNet-1k con el esquema de entrenamiento "RandAugment" (sufijo `ra`). Sobre ese backbone se ha realizado un ajuste fino para la tarea de clasificacion binaria real/fake de recortes faciales, sustituyendo la cabeza original por una de una sola salida (un logit).

El entrenamiento se realizo sobre FaceForensics++ en compresion c23, con datos aumentados. El mejor checkpoint corresponde a la epoca 6 de 9, con una precision de entrenamiento de 0.944 (a umbral 0.5) y una precision de validacion a nivel de frame de 0.942, con un AUC de video en validacion de 0.989. El umbral de decision final (0.6519) se obtiene mediante el estadistico Youden's J sobre el split de validacion de FF++ a nivel de frame. No se documenta el numero de tokens ni datos de RLHF/DPO, ya que no aplica a un modelo de vision. Tampoco se detalla la composicion exacta del dataset de entrenamiento mas alla de FaceForensics++ c23.

## Capacidades

- Clasificacion binaria de recortes faciales: devuelve un logit cuya sigmoide es la probabilidad de que el rostro este manipulado.
- Deteccion de deepfakes generados por metodos vistos en entrenamiento (Deepfakes, Face2Face, FaceSwap, NeuralTextures) con AUC de video entre 0.969 y 0.995.
- Inferencia ligera: 4 M de parametros, apta para ejecucion en CPU o GPU de consumo.
- Entrada de imagen fija de 224x224 px tras un preprocesado muy especifico (deteccion con YuNet, recorte cuadrado x1.3, resize a 256, center crop 224, normalizacion ImageNet).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues; es un clasificador de imagen puro.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Moderacion de contenido en plataformas: el modelo puede clasificar recortes faciales extraidos de imagenes o frames de video para marcar posibles manipulaciones antes de una revision humana, dado su bajo coste computacional (4 M de parametros) y su AUC de 0.978 a nivel de frame en FF++ c23 test.
- Verificacion de identidad en onboarding: como primera capa de filtrado en un pipeline de KYC, donde se detecta el rostro con YuNet y se pasa el recorte al clasificador; su precision de 0.950 a nivel de frame en FF++ c23 permite reducir falsos positivos en metodos vistos.
- Analisis forense de video: agregando las predicciones por frame (AUC de video 0.988 en FF++ c23 test) se obtiene una senal a nivel de video con recall de 0.916, util para priorizar clips sospechosos.
- Filtrado en redes sociales y mensajeria: integrado en un servicio de subida de imagenes, el modelo puede etiquetar caras manipuladas en tiempo real gracias a su tamano reducido y a la ausencia de dependencias pesadas (solo `timm` y OpenCV para la deteccion facial).
- Investigacion academica en deteccion de deepfakes: sirve como linea base reproducible (licencia MIT, pesos safetensors, umbral documentado) para comparar con detectores mas grandes o con metodos de generalizacion cross-dataset.
- Control de calidad en generacion de contenido sintetico: en pipelines que generan caras sinteticas (por ejemplo, para aumentacion de datos), el modelo puede auditar los resultados y descartar muestras que no superen el umbral de realismo esperado.
- Deteccion de manipulaciones en campanas de desinformacion: analizando frames extraidos de videos virales, el modelo aporta una senal cuantitativa (probabilidad por frame) que ayuda a triagear que material requiere analisis forense profundo.

## Benchmarks y rendimiento

Resultados de evaluacion publicados por el autor (umbral de decision 0.652, datos held-out):

| Conjunto de evaluacion | Nivel | Real / Fake | Accuracy | Precision | Recall | F1 | ROC-AUC | FPR | FNR |
|---|---|---|---|---|---|---|---|---|---|
| FF++ c23 test (4 metodos vistos) | frame | 4480 / 4480 | 0.929 | 0.950 | 0.906 | 0.927 | 0.978 | 0.048 | 0.094 |
| FF++ c23 test (4 metodos vistos) | video | 140 / 560 | 0.929 | 0.994 | 0.916 | 0.954 | 0.988 | 0.021 | 0.084 |
| FaceShifter (metodo no visto) | frame | 4480 / 1120 | 0.783 | 0.360 | 0.107 | 0.165 | 0.701 | 0.048 | 0.893 |
| FaceShifter (metodo no visto) | video | 140 / 140 | 0.507 | 0.625 | 0.036 | 0.068 | 0.697 | 0.021 | 0.964 |
| DeepFakeDetection (cross-dataset) | frame | 4460 / 4797 | 0.731 | 0.794 | 0.650 | 0.715 | 0.829 | 0.181 | 0.350 |
| DeepFakeDetection (cross-dataset) | video | 300 / 300 | 0.770 | 0.865 | 0.640 | 0.736 | 0.857 | 0.100 | 0.360 |

Desglose por metodo de manipulacion en FF++ test (videos reales frente a cada metodo):

| Metodo | Videos (fake) | Frame AUC | Video AUC | Video recall |
|---|---|---|---|---|
| Deepfakes | 140 | 0.987 | 0.995 | 0.943 |
| Face2Face | 140 | 0.985 | 0.995 | 0.957 |
| FaceSwap | 140 | 0.987 | 0.992 | 0.971 |
| NeuralTextures | 140 | 0.953 | 0.969 | 0.793 |

Entrenamiento frente a validacion (no test): mejor epoca 6 de 9, precision de entrenamiento 0.944 (frames aumentados, umbral 0.5), precision de validacion a nivel de frame 0.942 y AUC de video en validacion 0.989.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (4 M de parametros, ~16 MB de pesos); en la practica, el cuello de botella es el detector facial YuNet y el pipeline de preprocesado, no el clasificador.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; funciona igualmente en CPU. No requiere A100, H100 ni RTX 4090.
- Cabe en cualquier GPU de consumo (GTX 1050, GTX 1650, RTX 3050, RTX 4090, etc.) y en CPU.
- Opciones de despliegue: inferencia directa con `timm` en PyTorch; exportacion a ONNX o TorchScript para servir con ONNX Runtime o TensorRT; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de imagen).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Dado el tamano (4 M de parametros, entrada 224x224), se espera una latencia muy baja por imagen en GPU de consumo, pero no se publican cifras.

## Comparativa con modelos similares

No se han publicado comparativas con otros detectores de deepfakes en la informacion disponible. Como referencia de categoria, el modelo se situa en la gama de detectores ligeros basados en backbones convolucionales (EfficientNet-B0, ResNet-18/34, Xception) ajustados sobre FaceForensics++; no obstante, no se dispone de datos numericos de esos modelos en la informacion proporcionada para establecer una comparacion cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `metallurgical/deepfake-effnet-b0-ffpp` | 4.050.845 | no aplica (imagen 224x224) | AUC video 0.988 en FF++ c23 test; AUC 0.697-0.857 en metodos/datasets no vistos | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado sobre un unico dataset de videos comprimidos de YouTube (FaceForensics++ c23); el rendimiento cae de forma acusada en metodos de manipulacion no vistos: en FaceShifter, recall a nivel de frame de 0.107 y F1 de 0.165, con AUC de 0.701.
- En evaluacion cross-dataset (DeepFakeDetection), el AUC baja a 0.829 a nivel de frame y el FPR sube a 0.181, con un FNR de 0.350.
- El propio autor advierte de que el modelo no es adecuado como unica evidencia en ninguna decision; debe combinarse con revision humana y otras senales.
- La entrada exige un preprocesado muy especifico (deteccion con OpenCV YuNet, recorte cuadrado x1.3, resize a 256, center crop 224, normalizacion ImageNet); desviarse de ese pipeline degrada el rendimiento.
- El umbral de decision (0.6519) esta calibrado sobre el split de validacion de FF++; en otros dominios puede requerir recalibracion.
- Riesgo de sesgo: al entrenarse con caras de FaceForensics++, el rendimiento puede variar segun demografia, iluminacion, calidad de video y compresion; no se documentan analisis de sesgo.
- Licencia MIT: permite uso comercial, pero sin garantias; el autor no ofrece soporte ni mantenimiento documentado (0 descargas y 0 likes en el momento de la consulta).
- No se documentan cuantizaciones ni formatos alternativos (GGUF, ONNX) en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/metallurgical/deepfake-effnet-b0-ffpp
- Matriz de confusion: https://huggingface.co/metallurgical/deepfake-effnet-b0-ffpp/resolve/main/confusion_matrix.png
- Curvas ROC: https://huggingface.co/metallurgical/deepfake-effnet-b0-ffpp/resolve/main/roc_curve.png
- Backbone `efficientnet_b0.ra_in1k` (timm): no disponible en la informacion proporcionada
- Paper de FaceForensics++: no disponible en la informacion proporcionada
- Detector facial OpenCV YuNet: no disponible en la informacion proporcionada
