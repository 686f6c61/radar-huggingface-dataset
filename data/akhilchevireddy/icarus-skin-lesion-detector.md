# akhilchevireddy/Icarus-Skin-Lesion-Detector

## Resumen

Icarus Skin Lesion Detector es un modelo de clasificacion de imagenes dermatologicas desarrollado por Akhil Chevireddy y publicado en Hugging Face. Su tarea es identificar, a partir de una fotografia de una lesion cutanea, cual de seis diagnosticos es el mas probable (melanoma, carcinoma basocelular, carcinoma escamoso, nevus, queratosis seborreica o queratosis actinica), ademas de estimar la probabilidad de malignidad y asignar un nivel de riesgo entre cuatro categorias.

El modelo no es un transformer ni un LLM: es un ensemble de redes convolucionales (CNN) de torchvision, con un extractor de caracteristicas y un clasificador tipo random forest, empaquetados en un unico archivo de pesos PyTorch de 2,2 GB. Se entreno sobre 28.342 imagenes procedentes de cinco conjuntos dermatologicos publicos (HAM10000, PAD-UFES-20, ISIC Archive, Fitzpatrick17k y MED-NODE) y se valido sobre 6.883 imagenes.

Es relevante ahora porque aborda un caso de uso medico sensible con una estrategia conservadora: el modelo esta calibrado para no emitir la etiqueta "no peligroso" cuando existe cualquier duda de cancer, lo que reduce el riesgo de falsa tranquilidad. Su licencia CC BY-NC-SA 4.0 restringe el uso comercial, por lo que su aplicacion practica se limita a investigacion, prototipado y evaluacion academica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de CNN (torchvision) + extractor de caracteristicas + random forest |
| Parametros totales | no disponible (pesos de 2,2 GB en `model/model.pt`) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (etiqueta `en` en la model card) |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | PyTorch (`model/model.pt`, bundle con estado de detectores, embedder, forest y checkers) |

## Arquitectura y entrenamiento

El modelo es un ensemble de clasificadores de imagen. El bundle de pesos contiene varios "detectores" (redes torchvision con la ultima capa sustituida por una lineal de `n+1` salidas, donde `n` es el numero de diagnosticos), un "embedder" sin capa de clasificacion y un random forest. En inferencia se combinan las opiniones de los detectores y del forest mediante un meta-clasificador (`checkers`) que produce la distribucion final de diagnostico y la probabilidad de malignidad. La prediccion aplica test-time augmentation con cuatro vistas (original y volteos horizontal, vertical y ambos) y promedia las salidas de las redes.

El entrenamiento uso 28.342 imagenes de entrenamiento y 6.883 de validacion, con optimizador AdamW, funcion de perdida de entropia cruzada, batch size 32 y learning rate 0,0001 con decaimiento. Se planificaron 20 epocas con parada temprana tras 6 epocas sin mejora. El aumento de datos incluye volteos, rotacion, recorte y zoom aleatorios, pequenos cambios de color y desenfoque leve. La normalizacion emplea la media y desviacion estandar de ImageNet. No se documenta el numero de tokens (no aplica) ni el uso de RLHF/DPO (no aplica a un clasificador de vision).

## Capacidades

- Clasificacion de imagenes dermatologicas en seis diagnosticos: MEL, BCC, SCC, NEV, SEK y ACK.
- Estimacion de la probabilidad de que la lesion sea cancerosa.
- Asignacion de un nivel de riesgo en cuatro categorias: "Not dangerous", "Unlikely it is dangerous, but get it checked by a doctor", "Likely dangerous, get it checked by a doctor" y "Highly likely cancer, see a doctor soon".
- Calibracion conservadora: cualquier duda de cancer impide la etiqueta "Not dangerous".
- Procesamiento de imagenes RGB con preprocesado especifico (redimensionado, recorte central, normalizacion ImageNet).
- Inferencia con test-time augmentation (cuatro vistas).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues; es un modelo puramente de vision.

## Casos de uso

- Triaje preliminar en investigacion dermatologica: el modelo puede clasificar fotografias de lesiones y asignar un nivel de riesgo, sirviendo como primera capa de cribado en estudios academicos con supervision medica.
- Evaluacion comparativa de modelos de vision medica: al estar entrenado sobre cinco datasets publicos, permite reproducir y comparar resultados frente a otros clasificadores dermatologicos en entornos de investigacion.
- Prototipado de aplicaciones de salud digital: integrable en pipelines PyTorch para demostrar flujos de clasificacion de lesiones en entornos no comerciales, respetando la licencia CC BY-NC-SA.
- Educacion y formacion: util para ilustrar tecnicas de ensemble, test-time augmentation y calibracion conservadora en cursos de machine learning aplicado a imagen medica.
- Analisis de sesgo por dataset: sus resultados por conjunto (Fitzpatrick17k, PAD-UFES-20, HAM10000, etc.) permiten estudiar el rendimiento diferencial entre tipos de imagen (clinica frente a dermatoscopica).
- Generacion de alertas en herramientas de investigacion: el nivel de riesgo puede alimentar sistemas de notificacion en estudios piloto, siempre con revision humana obligatoria.

## Benchmarks y rendimiento

Resultados de exactitud para distinguir cancer de no cancer, sobre conjuntos de test separados (segun la model card):

| Conjunto de test | Exactitud |
|---|---|
| Fitzpatrick17k | 98,3 % |
| PAD-UFES-20 | 85,2 % |
| HAM10000 | 83,1 % |
| MED-NODE | 82,4 % |
| ISIC clinical photos | 82,0 % |
| ISIC dermatoscope photos | 80,9 % |

La model card indica una exactitud media del 82,0 % y que menos de 1 de cada 200 canceres fueron etiquetados como "Not dangerous" en cualquier conjunto de test. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, al no ser aplicables a un modelo de vision.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el bundle de pesos ocupa 2,2 GB, por lo que se requiere al menos esa cantidad de memoria, mas el overhead de las redes cargadas en GPU.
- GPU recomendadas: no especificadas por el autor; al ser un ensemble de CNN de torchvision, es compatible con GPU NVIDIA con CUDA y con CPU.
- Cabe en GPU consumer: si, siempre que disponga de memoria suficiente para el bundle de 2,2 GB y las redes asociadas; no se detalla el modelo minimo.
- Opciones de despliegue: PyTorch nativo (el codigo de la model card carga el bundle con `torch.load` y ejecuta inferencia con `torch.no_grad`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia cualitativa, existirian otros clasificadores dermatologicos entrenados sobre HAM10000 o ISIC, pero no se dispone de sus especificaciones ni resultados en esta ficha para establecer una comparacion rigurosa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Icarus Skin Lesion Detector | no disponible (2,2 GB de pesos) | no aplica | 80,9-98,3 % segun dataset | CC BY-NC-SA 4.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohibido el uso comercial y obligacion de compartir bajo la misma licencia; no apto para productos comerciales sin permiso.
- Modelo de investigacion, no dispositivo medico: no debe usarse como diagnostico clinico ni sustituir la evaluacion de un profesional sanitario.
- Riesgo de alucinacion/clasificacion erronea: aunque la calibracion reduce los falsos negativos de cancer, la exactitud media es del 82,0 % y baja hasta el 80,9 % en imagenes dermatoscopicas.
- Dependencia del preprocesado: el rendimiento depende de aplicar exactamente el pipeline de redimensionado, recorte y normalizacion descrito; desviaciones pueden degradar los resultados.
- Sesgos conocidos: no se documentan analisis de sesgo por tono de piel, edad o sexo, pese a incluir Fitzpatrick17k; el rendimiento por subgrupo no esta publicado.
- Idioma: la model card esta en ingles y las etiquetas de salida tambien; no hay soporte multilingue.
- Caveat de produccion: el bundle usa `weights_only=False` en `torch.load`, lo que implica riesgos de seguridad al cargar archivos no confiables; conviene auditar el archivo antes de desplegarlo.
- No se documentan requisitos minimos de hardware ni latencias, lo que dificulta planificar despliegues en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/akhilchevireddy/Icarus-Skin-Lesion-Detector
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
