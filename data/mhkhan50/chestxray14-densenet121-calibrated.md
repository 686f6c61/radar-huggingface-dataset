# MHkhan50/chestxray14-densenet121-calibrated

## Resumen

El modelo `chestxray14-densenet121-calibrated` es un clasificador de imagen medica desarrollado por Muzammal Hussain (MHKhan50) que asigna una probabilidad calibrada a cada uno de los 14 hallazgos del dataset NIH ChestX-ray14 sobre una radiografia de torax frontal. Se construye sobre una DenseNet121 preentrenada en ImageNet y afinada con el split oficial patient-wise de ChestX-ray14 (77.719 imagenes de entrenamiento, 8.805 de validacion y 25.596 de test). El checkpoint publicado corresponde a la semilla 2 de tres entrenadas, seleccionada por el mayor AUROC medio de validacion (0,831).

La aportacion principal no es la arquitectura, sino la calibracion. El autor aplica una calibracion de Platt por clase, ajustada sobre el conjunto de validacion, que transforma las sigmoides crudas en probabilidades con significado frecuentista. El paper asociado, *Class Weights Miscalibrate Chest X-ray Classifiers by a Predictable Amount*, sostiene que el uso de pesos de clase en la funcion de perdida descalibra los clasificadores de forma predecible, y este modelo demuestra la correccion: el ECE medio baja de 0,261 a 0,011 y el Brier score de 0,174 a 0,058 sobre el test oficial.

El modelo se distribuye unicamente en formato ONNX, con dos salidas (`probs` y `cams`), y esta etiquetado explicitamente como research-only. No es un dispositivo medico y sus salidas no constituyen diagnosticos. Es relevante para investigadores que trabajan en clasificacion multi-etiqueta de radiografias de torax, en calibracion de modelos medicos o en la reproducibilidad de pipelines de imagen medica con pesos ligeros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DenseNet121 (CNN con conexiones densas), preentrenada en ImageNet y afinada |
| Parametros totales | no disponible (DenseNet121 estandar, aproximadamente 8 M; el autor no lo declara) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada fija de 224 x 224 pixeles) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX float32; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (clasificacion de imagen; etiquetas en ingles) |
| Licencia | MIT |
| Formato de pesos | ONNX (`chest_xray_densenet121.onnx`) mas `platt_params.json` con los parametros de calibracion |

## Arquitectura y entrenamiento

La red es una DenseNet121 estandar con entrada de 224 x 224 en tres canales: la radiografia en escala de grises se replica en los tres canales, se redimensiona con interpolacion bilineal, se escala a 0-1 y se normaliza con media y desviacion tipica de ImageNet. La cabeza produce 14 salidas sigmoides independientes (clasificacion multi-etiqueta) y el modelo exporta ademas mapas de activacion de clase (`cams`) para localizacion debil.

El entrenamiento usa el split oficial patient-wise de NIH ChestX-ray14, sin que ningun paciente aparezca en dos particiones. Se aplican volteos horizontales como unica aumentacion documentada, optimizador AdamW con tasa de aprendizaje 1e-4, tamano de lote 128, entropia cruzada binaria con pesos de clase y parada temprana sobre el AUROC medio de validacion. El entrenamiento se ejecuto en una GPU T4 de Kaggle. La innovacion tecnica destacable es la calibracion de Platt por clase ajustada sobre las 8.805 imagenes de validacion, con la transformacion `p_cal = sigmoid(a * logit(p_raw) + b)`; los coeficientes `a` y `b` se publican en `platt_params.json`.

## Capacidades

- Clasificacion multi-etiqueta de 14 hallazgos en radiografia de torax frontal: atelectasia, cardiomegalia, derrame, infiltracion, masa, nodulo, neumonia, neumotorax, consolidacion, edema, enfisema, fibrosis, engrosamiento pleural y hernia.
- Salida de probabilidades calibradas por clase, con ECE medio de 0,011 en el test oficial.
- Generacion de mapas de activacion de clase (CAM) para localizacion debil de hallazgos, exportados como segunda salida del grafo ONNX.
- Inferencia en navegador mediante ONNX Runtime Web, con diferencias inferiores a 0,2 puntos porcentuales respecto al modelo PyTorch en las tres imagenes de ejemplo.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto: es exclusivamente un clasificador de imagen.
- No tiene capacidades multilingues ni modo de razonamiento explicito.

## Casos de uso

- Investigacion en calibracion de modelos medicos: sirve como referencia reproducible para estudiar el efecto de los pesos de clase sobre la calibracion, comparando las probabilidades crudas con las calibradas mediante `platt_params.json`.
- Docencia y formacion en imagen medica: el space de demostracion permite subir una radiografia y observar las 14 probabilidades y los mapas de activacion, util para explicar clasificacion multi-etiqueta y localizacion debil.
- Desarrollo de pipelines de preprocesado: el grafo ONNX con entradas y salidas fijas facilita integrar el modelo como etapa de un pipeline mayor en Python, C++ o JavaScript sin dependencia de PyTorch.
- Evaluacion de tecnicas de calibracion post-hoc: al publicar los parametros de Platt y las metricas ECE y Brier antes y despues, permite comparar con temperature scaling, isotonic regression u otros metodos sobre el mismo split.
- Benchmarking de clasificadores de torax: sus AUROC por hallazgo (de 0,692 en infiltracion a 0,918 en enfisema) constituyen una linea base documentada para experimentos con arquitecturas alternativas.
- Prototipado de interfaces de triaje asistido: con las advertencias oportunas, el modelo puede alimentar demos de priorizacion de estudios en entornos de investigacion, aprovechando la calibracion para umbrales con significado probabilistico.

## Benchmarks y rendimiento

Resultados sobre el test oficial de ChestX-ray14 (25.596 imagenes, split patient-wise):

| Metrica | Valor |
|---|---|
| AUROC medio (14 hallazgos) | 0,803 (intervalo bootstrap al 95 %: 0,797-0,808) |
| ECE medio, crudo → calibrado | 0,261 → 0,011 |
| Brier score medio, crudo → calibrado | 0,174 → 0,058 |
| AUROC de validacion (criterio de seleccion) | 0,831 |

AUROC por hallazgo:

| Hallazgo | AUROC |
|---|---|
| Atelectasis | 0,759 |
| Cardiomegaly | 0,874 |
| Effusion | 0,822 |
| Infiltration | 0,692 |
| Mass | 0,807 |
| Nodule | 0,745 |
| Pneumonia | 0,703 |
| Pneumothorax | 0,857 |
| Consolidation | 0,733 |
| Edema | 0,835 |
| Emphysema | 0,918 |
| Fibrosis | 0,812 |
| Pleural thickening | 0,771 |
| Hernia | 0,911 |

No se han publicado en la informacion disponible comparaciones directas con otros modelos sobre el mismo split.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float32 para una DenseNet121 con entrada de 224 x 224; el repositorio ocupa 0,0 GB.
- GPU recomendadas: cualquier GPU moderna es suficiente; el autor entreno en una NVIDIA T4 de Kaggle, por lo que tarjetas de gama media como GTX 1660, RTX 3060 o superiores cubren de sobra la inferencia.
- Cabe en GPU de consumo y tambien en CPU: al ser un modelo pequeno y exportado a ONNX, la inferencia en CPU es viable para lotes pequenos.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), ONNX Runtime Web para navegador, o conversion a otros runtimes compatibles con ONNX. No se documentan pesos en formato GGUF, safetensors ni integraciones con vLLM, llama.cpp u Ollama, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto/entrada | AUROC medio en ChestX-ray14 | Licencia | Formato |
|---|---|---|---|---|---|---|
| chestxray14-densenet121-calibrated | DenseNet121 | no disponible | 224 x 224 | 0,803 (test oficial) | MIT | ONNX |
| CheXpert / CheXNet (referencia historica) | DenseNet121 | no disponible | 224 x 224 | no disponible en esta ficha | no disponible | no disponible |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos verificables de otros modelos sobre el mismo split para establecer una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- Uso exclusivamente de investigacion: no es un dispositivo medico y sus salidas no son diagnosticos; no debe emplearse en atencion al paciente.
- Las etiquetas de ChestX-ray14 se extrajeron del texto de informes radiologicos mediante NLP y contienen errores.
- Procede de un unico dataset y un unico sistema hospitalario, sin validacion externa; cualquier otro centro requeriria recalibrar sobre sus propios pacientes.
- El conjunto de test es mas grave que el de validacion (62 % frente a 43 % de imagenes con algun hallazgo), lo que provoca que el neumotorax quede subpredicho tras la calibracion (media 0,065 frente a una prevalencia de 0,104).
- Hallazgos mas debiles: infiltracion (AUROC 0,692) y neumonia (0,703).
- La calibracion de Platt se ajusto sobre validacion; su traslado a otras poblaciones sin recalibrar puede degradar el ECE.
- Licencia MIT: permite uso comercial segun los terminos de la licencia, pero la etiqueta research-only de la model card y la ausencia de validacion clinica desaconsejan cualquier aplicacion medica real.
- No se documentan sesgos demograficos por sexo, edad o etnia; la ausencia de esta informacion es en si misma un riesgo para evaluaciones de equidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MHkhan50/chestxray14-densenet121-calibrated
- Demo en el navegador: https://huggingface.co/spaces/MHkhan50/chest-xray-14-findings
- Paper (Zenodo): https://doi.org/10.5281/zenodo.23840865
- Software, codigo y notebooks (Zenodo): https://doi.org/10.5281/zenodo.23065563
- Repositorio GitHub: https://github.com/MHKhan50/lung-disease-classification
- Dataset original ChestX-ray14 (Wang et al., 2017, CVPR): referencia citada en la model card, sin URL en la informacion disponible
- ORCID del autor: 0009-0001-2570-5686
