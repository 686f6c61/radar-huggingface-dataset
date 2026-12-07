# khadija1ab/pneumonia-x-densenet121

## Resumen

Pneumonia-X es un clasificador binario de imagenes de radiografia de torax que distingue entre pulmones normales y pulmones con signos de neumonia. Lo desarrolla la usuaria de Hugging Face khadija1ab y se apoya en una DenseNet121 preentrenada en ImageNet (variante `densenet121.tv_in1k` de la libreria timm), afinada para producir una unica logit de salida. El modelo es deliberadamente pequeno: 7.038.529 parametros y un repositorio de unos 0,1 GB, lo que permite inferencia en CPU y despliegues ligeros.

El problema que aborda es el triaje automatico de radiografias de torax, un caso clasico de vision artificial aplicada a imagen medica. Su relevancia practica esta en que incluye un umbral de operacion calibrado (0,6094) para alcanzar una sensibilidad superior al 98 % en poblacion pediatrica, ademas de exportaciones en safetensors y ONNX, y mapas de activacion de clase que coinciden con Grad-CAM para esta arquitectura.

Es importante subrayar que el propio autor lo etiqueta como modelo educativo y no como dispositivo medico. Entrenado sobre el dataset pediatrico de Kermany (un solo hospital, ninos de 1 a 5 anos), su generalizacion a adultos degrada la especificidad, y el modelo tiende a marcar como anormales radiografias con otras patologias, por lo que detecta "anormalidad" mas que neumonia especifica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DenseNet121 (timm `densenet121.tv_in1k`), CNN con conexiones densas, 1 logit de salida |
| Parametros totales | 7.038.529 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos en safetensors y ONNX en precision original) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`) y ONNX (`model.onnx`) |

## Arquitectura y entrenamiento

La arquitectura es una red convolucional DenseNet121, en la que cada bloque concatena las salidas de todas las capas anteriores en lugar de sumarlas, lo que favorece la reutilizacion de caracteristicas y reduce el numero de parametros para una capacidad dada. El modelo parte de pesos preentrenados en ImageNet-1k (`densenet121.tv_in1k`) y se afina con una cabeza de una sola unidad para clasificacion binaria. La exportacion ONNX devuelve simultaneamente la probabilidad y el mapa de activacion de clase de 7x7, que en esta arquitectura equivale al Grad-CAM sin necesidad de calcular gradientes en tiempo de inferencia.

El entrenamiento se realizo sobre el dataset pediatrico de radiografias de torax de Kermany (ninos de 1 a 5 anos, un unico hospital), con una particion train/val/test a nivel de paciente para evitar fuga de informacion entre conjuntos. El umbral de decision se fijo en 0,6094, seleccionado en validacion para garantizar una sensibilidad igual o superior al 98 % en poblacion pediatrica. La model card no detalla el numero de epochs, la composicion exacta del dataset ni si hubo aumentacion de datos o tecnicas de regularizacion adicionales; esa informacion figura en el repositorio de GitHub del autor, no en la ficha del modelo.

## Capacidades

- Clasificacion binaria de radiografias de torax en las clases normal y neumonia, con una probabilidad de salida.
- Generacion de mapas de activacion de clase (7x7) equivalentes a Grad-CAM a partir de la salida ONNX, utiles para interpretabilidad visual.
- Inferencia en CPU gracias al tamano reducido del modelo y a la exportacion ONNX.
- Integracion con la libreria timm para carga directa de los pesos safetensors.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un clasificador de imagen puro.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking, vision general, audio ni otras modalidades.

## Casos de uso

- Triaje de radiografias pediatricas en entornos de investigacion: el modelo aplica el umbral 0,6094 calibrado para sensibilidad superior al 98 % en ninos de 1 a 5 anos, de modo que sirve como filtro preliminar que deriva casos sospechosos a revision radiologica.
- Docencia y formacion en imagen medica: al incluir mapas de activacion equivalentes a Grad-CAM, permite mostrar a estudiantes que regiones de la radiografia activan la prediccion y discutir falsos positivos.
- Prototipado de pipelines de vision medica: la exportacion ONNX con salida de probabilidad y mapa de activacion facilita integrar el modelo en servicios de inferencia ligeros sin dependencias de PyTorch.
- Auditoria de sesgo y generalizacion: sus metricas separadas en test pediatrico (AUROC 0,9964) y en adultos RSNA (AUROC 0,9565) lo convierten en un caso de estudio para medir la caida de especificidad al cambiar de poblacion.
- Filtrado previo en estudios retrospectivos: sobre grandes volumenes de radiografias ya etiquetadas, el modelo puede priorizar imagenes candidatas para revision manual antes de un analisis estadistico.
- Demostracion de tecnicas de explicabilidad en CNN: el mapa 7x7 permite comparar Grad-CAM calculado por gradientes con la activacion directa de la arquitectura, como ejercicio de validacion metodologica.
- Benchmark de referencia para modelos mas grandes: por su tamano (7 millones de parametros) y su licencia MIT, sirve como linea base reproducible frente a arquitecturas mayores en tareas de clasificacion de torax.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| AUROC test interno | 0,9964 | Test pediatrico (Kermany, particion por paciente) |
| AUROC adultos | 0,9565 | RSNA |
| Sensibilidad en umbral 0,6094 | 0,9481 | RSNA (adultos) |
| Especificidad en umbral 0,6094 | 0,7796 | RSNA (adultos) |
| Sensibilidad en validacion | >= 98 % | Validacion pediatrica |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K, que no aplican a un clasificador de imagen. Tampoco se proporcionan comparaciones con otras arquitecturas en los mismos conjuntos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision FP32, dado que el modelo tiene 7 millones de parametros; en la practica cabe en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria, incluidas GTX 1050, RTX 3050, RTX 4090, A100 o H100; el modelo no aprovecha la capacidad de GPU de gama alta.
- Cabe en GPU consumer: si, en todas las generaciones recientes; tambien funciona en CPU.
- Opciones de despliegue: timm con PyTorch para los pesos safetensors, ONNX Runtime para el archivo `model.onnx` (con soporte de CPU), y servidores de inferencia compatibles con ONNX. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: la model card indica que el `config.json` incluye la latencia en CPU del modelo ONNX, pero el valor concreto no se reproduce en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pneumonia-X DenseNet121 | 7,0 M | Imagen de torax | AUROC 0,9964 (pediatrico), 0,9565 (adultos) | MIT | Hugging Face, safetensors y ONNX |
| DenseNet121 ImageNet (base) | 7,0 M | Imagen general | No entrenado para neumonia | BSD-3 (torchvision/timm) | Ampliamente disponible |
| Alternativas de clasificacion de torax | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de comparaciones con otros modelos especificos de neumonia en radiografia de torax, por lo que la comparativa se limita a la arquitectura base y a la ausencia de datos de terceros.

## Limitaciones y advertencias

- Modelo educativo, no dispositivo medico: no debe usarse para diagnostico clinico ni para decisiones de tratamiento sin validacion regulatoria y supervision profesional.
- Sesgo de poblacion: entrenado con ninos de 1 a 5 anos de un unico hospital; la especificidad cae en adultos (0,7796 en RSNA con el umbral pediatrico).
- Deteccion inespecifica: el modelo marca como anormales la mayoria de radiografias con otras patologias, por lo que detecta "anormalidad" mas que neumonia concreta.
- Riesgo de falsos positivos elevado en poblaciones fuera de la distribucion de entrenamiento, derivado del umbral calibrado para alta sensibilidad.
- No se documentan sesgos por sexo, etnia ni equipo radiologico; la ausencia de esa informacion es en si una limitacion para uso en produccion.
- Licencia MIT: permite uso comercial, pero la licencia no sustituye las obligaciones regulatorias de un producto sanitario.
- No procesa texto ni otras modalidades; no es adecuado para tareas de generacion, razonamiento o agentes.
- La fecha de creacion y actualizacion del repositorio (2026) y el bajo numero de descargas (60) sugieren escasa validacion externa por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/khadija1ab/pneumonia-x-densenet121
- Codigo, auditoria de datos y evaluacion: https://github.com/khadijafair/pneumonia
