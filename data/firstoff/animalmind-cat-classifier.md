# firstoff/animalmind-cat-classifier

## Resumen

AnimalMind cat classifier es un modelo de clasificacion de imagenes basado en Vision Transformer (ViT) desarrollado por el usuario firstoff, afinado para identificar razas de gato dentro del ecosistema PeloNaRoupa. Se publica en Hugging Face con el identificador `firstoff/animalmind-cat-classifier` y la libreria `transformers`, y resuelve una tarea acotada: clasificar imagenes de gatos entre las 12 razas presentes en el dataset Oxford-IIIT Pet.

El modelo cuenta con unos 85,8 millones de parametros, un tamano de repositorio de 8,6 GB y una licencia MIT permisiva. Su relevancia es limitada pero clara para proyectos de vision aplicada de nicho: ofrece un punto de partida ligero y reutilizable para tareas de clasificacion de razas felinas, con soporte directo mediante `pipeline("image-classification")`.

La model card advierte de que los pesos publicados corresponden a la version v1.0 de junio de 2026, entrenada sobre 12 razas de gato, y matiza las metricas publicadas anteriormente, que contenian errores de documentacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) |
| Parametros totales | 85.807.884 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | pt (etiqueta de idioma declarada; la tarea es de vision) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers, PyTorch) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Vision Transformer (ViT) orientada a clasificacion de imagenes, con 85.807.884 parametros totales. Se ha afinado (fine-tuning) sobre el dataset Oxford-IIIT Pet, un conjunto publico de imagenes de mascotas con anotaciones de raza, restringido a 12 clases de gato.

La model card no detalla el numero de tokens o imagenes de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de aumento de datos o regularizacion. Tampoco se documenta el uso de RLHF/DPO, algo esperable en un modelo de vision. Las metricas declaradas en la card son accuracy y ECE (expected calibration error), lo que indica que el autor presta atencion a la calibracion de las probabilidades, aunque los valores de ECE no se proporcionan.

Un punto destacable es la transparencia del autor sobre la trazabilidad de los pesos: la card aclara que los valores de 17,08% y 95,00% publicados en versiones anteriores no correspondian a los pesos finalmente publicados, y que la metrica de validacion de referencia es 94,17% (junio de 2026). Un test en vivo con 10 imagenes publicas dio 7/10 aciertos, muestra demasiado pequena para extraer conclusiones.

## Capacidades

- Clasificacion de imagenes de gatos en 12 razas del dataset Oxford-IIIT Pet.
- Salida de probabilidades por clase mediante el pipeline de `image-classification` de `transformers`.
- Integracion directa con PyTorch y safetensors.
- Uso como componente dentro de aplicaciones mayores (por ejemplo, el ecosistema PeloNaRoupa).
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multimodales de texto.
- No dispone de modo de razonamiento (thinking mode) ni de capacidades de audio.

## Casos de uso

- Clasificacion de razas en una app de mascotas: el modelo puede recibir la foto subida por el usuario y devolver la raza probable entre las 12 clases entrenadas, integrándose en el flujo de una aplicacion como PeloNaRoupa.
- Etiquetado automatico de imagenes en un catalogo o base de datos: permite preclasificar fotos de gatos para organizar contenido antes de una revision humana.
- Filtrado y moderacion de contenido: combinado con un detector previo de "es un gato", puede enrutar imagenes a la categoria correcta dentro de un pipeline de vision.
- Prototipado rapido de modelos de vision: al cargarse con una linea de `pipeline`, sirve como linea base para comparar con otros clasificadores antes de invertir en entrenamiento propio.
- Investigacion educativa en fine-tuning de ViT: su tamano moderado (85,8 M de parametros) y licencia MIT lo hacen util como ejemplo reproducible de ajuste sobre Oxford-IIIT Pet.
- Componente de un sistema de recomendacion de productos para gatos: la raza estimada puede alimentar reglas de negocio (por ejemplo, recomendaciones de alimentacion o cuidado) con la advertencia de que no sustituye evaluacion veterinaria.
- Analisis de imagenes en estudios de biologia o bienestar animal a pequena escala, siempre que se limite a las 12 razas cubiertas y se trate como estimacion, no como diagnostico.

## Benchmarks y rendimiento

| Metrica | Valor | Fuente |
|---|---|---|
| Accuracy (validacion, junio 2026) | 94,17% | Model card |
| ECE | no disponible | Model card (metrica declarada, sin valor) |
| Test en vivo (10 imagenes publicas, 2026-12-11) | 7/10 | Model card |

No se han publicado resultados de benchmarks estandar (por ejemplo, ImageNet, MMLU o HumanEval) en la informacion disponible. Los valores de 17,08% y 95,00% que aparecieron en versiones previas de la card no corresponden a los pesos publicados, segun el propio autor.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 85,8 M de parametros en precision FP32 el modelo ronda los 340 MB de pesos, y en FP16 aproximadamente 170 MB, mas el overhead de activaciones y del pipeline.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente en la practica; modelos como RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo esta sobredimensionado para estas ultimas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (GTX 1060 6 GB en adelante) e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: `transformers` con `pipeline("image-classification")`, exportacion a ONNX o TorchScript para servir con FastAPI/Triton; no se documenta soporte especifico para vLLM, llama.cpp, Ollama o TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| firstoff/animalmind-cat-classifier | 85,8 M | no aplica (vision) | Clasificacion de 12 razas de gato | MIT | Hugging Face |
| ViT-base-patch16-224 (google) | ~86 M | no aplica (vision) | Clasificacion ImageNet (1000 clases) | Apache 2.0 | Hugging Face |
| ResNet-50 (torchvision) | ~25,6 M | no aplica (vision) | Clasificacion ImageNet | BSD-3 | torchvision |
| ConvNeXt-Tiny | ~28 M | no aplica (vision) | Clasificacion ImageNet | MIT | Hugging Face / torchvision |

La comparativa es aproximada: los modelos genericos de vision no estan afinados para razas de gato y no son intercambiables directamente. El valor diferencial de animalmind-cat-classifier es su especializacion en 12 razas felinas y su licencia MIT, frente a modelos genericos con mas clases pero sin ajuste especifico. No se dispone de datos de rendimiento comparativos directos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo reconoce las razas presentes en el dataset de entrenamiento (12 razas de gato de Oxford-IIIT Pet); cualquier otra raza o especie sera mal clasificada.
- No sustituye evaluacion veterinaria profesional; los resultados son estimaciones y no diagnosticos medicos.
- Riesgo de alucinacion en el sentido de asignar una clase con alta confianza a imagenes que no corresponden a ninguna de las 12 razas.
- La model card reconoce inconsistencias historicas en las metricas publicadas (17,08% y 95,00% no respaldados); conviene tratar el 94,17% como valor de validacion del Trainer y no como garantia en produccion.
- El test en vivo con 10 imagenes dio 7/10 aciertos, lo que sugiere que el rendimiento real puede ser inferior al de validacion; la muestra es demasiado pequena para concluir.
- La etiqueta de idioma `pt` es informativa y no implica capacidades de procesamiento de lenguaje.
- Licencia MIT: permite uso comercial, pero conviene revisar la procedencia del dataset Oxford-IIIT Pet y sus propios terminos.
- No se documentan sesgos demograficos ni de otro tipo; al ser un modelo de vision de nicho, el riesgo principal es la confusion entre razas visualmente similares.

## Enlaces

- Hugging Face: https://huggingface.co/firstoff/animalmind-cat-classifier
- Aplicacion PeloNaRoupa: https://pelonaroupa.app
- Dataset Oxford-IIIT Pet (referenciado en la card, sin enlace directo en la informacion disponible)
