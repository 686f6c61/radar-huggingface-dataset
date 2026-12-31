# ashwmurt/vit_base_patch16_224

## Resumen

`ashwmurt/vit_base_patch16_224` es una receta empaquetada del Vision Transformer ViT-Base (parches de 16x16, entrada de 224x224) preentrenado en ImageNet-21k y ajustado en ImageNet-1k, lista para compilarse, perfilares y ejecutarse en dispositivos Snapdragon mediante Qualcomm AI Hub Models y Qualcomm AI Hub Workbench. El modelo clasifica imagenes en las 1000 clases de ImageNet-1k y puede utilizarse como backbone de vision de proposito general.

El repositorio no aporta pesos nuevos: reproduce la implementacion de `google/vit-base-patch16-224` y anade artefactos ya compilados (ONNX, QNN_DLC y TFLITE) junto con metricas de precision y rendimiento medidas en NPU de plataformas moviles concretas. Su relevancia actual reside en que cubre el tramo final del pipeline de despliegue en borde (compilacion por runtime, cuantizacion w8a16 y evaluacion en chip), un paso que habitualmente no esta cubierto en las tarjetas de los modelos originales.

La arquitectura es un transformer puro de vision con 86 millones de parametros aproximadamente y ventana de atencion sobre 196 tokens de parche. La licencia Apache 2.0 y la disponibilidad de binarios cuantizados a 76-296 MB lo hacen util para prototipado rapido de clasificacion de imagenes en Android y otras plataformas embebidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-Base), parches de 16x16, resolucion 224x224 |
| Parametros totales | no disponible en la informacion proporcionada (ViT-Base estandar: ~86 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica como contexto textual; 196 tokens de parche (14x14) mas token de clase |
| Tipos de cuantizacion | float, w8a16 (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | no disponibles (modelo de vision; etiquetas de ImageNet en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (libreria pytorch), ONNX, QNN_DLC, TFLITE; repo de 1,4 GB |

## Arquitectura y entrenamiento

ViT-Base-Patch16-224 es un transformer de vision que divide la imagen de 224x224 en 196 parches de 16x16, los proyecta linealmente y los procesa con auto-atencion completa, anadiendo un token de clase para la prediccion final. No emplea operaciones convolucionales ni atencion lineal o SSM: es atencion cuadratica sobre 196 tokens, lo que resulta viable por el bajo numero de tokens.

Segun la model card, el modelo esta preentrenado en ImageNet-21k y afinado en ImageNet-1k, siguiendo el paper "An Image is Worth 16x16 Words: Transformers for Image Recognition at Scale" (arXiv:2010.11929). La tarjeta no detalla el numero de tokens, la composicion del dataset ni si se aplico RLHF o DPO; esos datos deben consultarse en la implementacion de referencia `google/vit-base-patch16-224`. La innovacion de este repositorio no es arquitectonica sino de despliegue: receta compatible con `qai-hub-models` y artefactos compilados con QAIRT 2.51, ONNX Runtime 1.30.0 y LiteRT 1.4.2.

## Capacidades

- Clasificacion de imagenes en 1000 clases de ImageNet-1k con una unica etiqueta por imagen.
- Uso como backbone de proposito general: la salida de caracteristicas puede alimentar cabezales de deteccion, segmentacion o recuperacion, aunque el repositorio no incluye esos cabezales.
- Extraccion de embeddings de imagen mediante la representacion del token de clase o de los tokens de parche.
- Ejecucion en aceleradores NPU de Qualcomm a traves de los runtimes ONNX, QNN_DLC y TFLITE.
- No incluye tool calling, function calling, modo de razonamiento, capacidades de agente, audio ni generacion de texto.
- Capacidades multilingues: no disponibles; el etiquetado es el de ImageNet en ingles.

## Casos de uso

- Clasificacion de imagenes en aplicaciones Android: exportar el modelo a QNN_DLC o TFLITE y ejecutarlo en la NPU con latencias de 2,66 a 4 ms por inferencia en Snapdragon 8 Elite, adecuado para previsualizacion en camara o filtrado en tiempo real.
- Moderacion de contenido en el dispositivo: clasificar fotos subidas por el usuario en categorias de ImageNet antes de enviarlas a un servidor, reduciendo ancho de banda y exposicion de datos personales.
- Triaje de imagenes en entornos sin conectividad: usar la version w8a16 (76 MB en QNN_DLC) en equipos de campo para etiquetar capturas de inventario, fauna o cultivos.
- Backbone para fine-tuning: congelar el encoder y entrenar un cabezal ligero para tareas de dominio especifico (defectos de fabricacion, especies locales), aprovechando que la receta expone el modelo en PyTorch.
- Recuperacion de imagenes por similitud: extraer embeddings de 768 dimensiones y construir un indice vectorial para busqueda visual en catalogos pequenos o medianos.
- Validacion rapida de pipelines de cuantizacion: servir como referencia para comparar precision float frente a w8a16 (80,4 % frente a 80,2-80,3 % de Top-1) antes de cuantizar modelos propios en el mismo flujo de Qualcomm AI Hub.
- Demo de extremo a extremo en CI: `qai-hub-models demo vit_base_patch16_224` permite comprobar el pipeline completo en PyTorch o en dispositivo remoto como paso de verificacion.

## Benchmarks y rendimiento

Top-1 accuracy (%) en ImageNet, evaluado sobre 1000 muestras del split de validacion:

| Runtime | Precision | Top-1 (%) | Delta frente a PyTorch |
|---|---|---|---|
| Referencia PyTorch | float | 80,4 | 0 |
| ONNX | float | 80,4 | 0 |
| ONNX | w8a16 | 80,3 | -0,1 |
| QNN_DLC | float | 80,4 | 0 |
| QNN_DLC | w8a16 | 80,2 | -0,2 |
| TFLITE | float | 80,4 | 0 |

La model card indica ademas un valor publicado de referencia de 81,1 %, superior al 80,4 % obtenido en esta evaluacion de 1000 muestras.

Rendimiento en Samsung Galaxy S25 (Snapdragon 8 Elite for Galaxy) y en Dragonwing Q-8750, ambos sobre NPU:

| Runtime | Precision | Tiempo de inferencia (ms) | Memoria pico (MB) | Unidad de computo |
|---|---|---|---|---|
| ONNX | float | 3,87 | 0-159 | NPU |
| ONNX | w8a16 | 2,66 | 0-187 | NPU |
| QNN_DLC | float | 4 | 0-155 | NPU |
| QNN_DLC | w8a16 | 3,15 | 0-178 | NPU |
| TFLITE | float | 3,91 | 0-148 | NPU |

Los datos de Dragonwing Q-8750 coinciden con los de Galaxy S25. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra explicita; el repositorio ocupa 1,4 GB y los artefactos compilados pesan entre 76 MB (QNN_DLC w8a16) y 307 MB (float en ONNX, QNN_DLC y TFLITE).
- Memoria pico en dispositivo movil: 148-187 MB segun runtime y precision, medido en NPU.
- GPU recomendadas: no se documentan GPU de escritorio; el objetivo son NPU de Qualcomm Snapdragon 8 Elite y Dragonwing Q-8750.
- Cabe en GPU de consumo: si, para ejecucion en PyTorch o ONNX en cualquier GPU con al menos ~1 GB de VRAM libre; no hay cifras oficiales publicadas.
- Opciones de despliegue: `qai-hub-models` (CLI con registro e instalacion de la receta), ONNX Runtime 1.30.0, Qualcomm AI Engine Direct (QNN_DLC, QAIRT 2.51), LiteRT 1.4.2 y PyTorch local.
- Latencia: 2,66-4 ms por inferencia en NPU movil; throughput no disponible.
- Requisitos de entorno: Python 3.10 <= version < 3.14, token de API de Qualcomm AI Hub Workbench para ejecucion en dispositivo remoto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ashwmurt/vit_base_patch16_224 | no disponible (~86 M) | 196 tokens de parche, 224x224 | Top-1 80,4 % (evaluacion local, 1000 muestras) | Apache 2.0 | PyTorch, ONNX, QNN_DLC, TFLITE |
| google/vit-base-patch16-224 | ~86 M (no confirmado en la informacion) | 196 tokens de parche, 224x224 | no disponible en la informacion | Apache 2.0 | Pesos PyTorch/HF |
| Otros modelos de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa sustentada por los datos es con la implementacion de referencia de Google, de la que este repositorio hereda arquitectura y licencia y a la que anade artefactos compilados y mediciones en NPU. No se dispone de informacion sobre alternativas comparables dentro del material proporcionado.

## Limitaciones y advertencias

- Evaluacion limitada: la precision se mide sobre 1000 muestras de validacion, no sobre el conjunto completo de ImageNet-1k.
- Riesgo de alucinacion y errores de etiqueta: al ser un clasificador cerrado de 1000 clases, forzara una de ellas aunque la imagen no pertenezca a ninguna; no hay mecanismo de rechazo.
- Sesgos: hereda los sesgos de ImageNet-1k y ImageNet-21k en la seleccion de clases y su distribucion; no se documentan analisis de sesgo.
- Idioma: el modelo no procesa texto; las etiquetas estan en ingles y no hay soporte multilingue indicado.
- Contexto: no es un modelo de lenguaje; no admite prompts, tool calling ni conversacion multi-turno.
- Licencia: Apache 2.0 permite uso comercial, pero el usuario debe verificar las condiciones de los artefactos generados con Qualcomm AI Hub Workbench y de las herramientas de compilacion empleadas.
- Dependencia de infraestructura: la ejecucion en dispositivo real requiere cuenta de Qualcomm ID y token de API; los binarios compilados tienen versiones de runtime fijas (QAIRT 2.51, ONNX Runtime 1.30.0, LiteRT 1.4.2).
- El repositorio no aporta pesos nuevos ni mejoras de entrenamiento: es una receta de despliegue y reproduccion, con 0 descargas y 0 likes en el momento de la consulta.
- La cuantizacion w8a16 reduce la precision entre 0,1 y 0,2 puntos porcentuales en la evaluacion publicada; conviene validarla en el dominio concreto antes de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/ashwmurt/vit_base_patch16_224
- Implementacion original: https://huggingface.co/google/vit-base-patch16-224
- Paper: https://arxiv.org/abs/2010.11929
- Qualcomm AI Hub Models: https://github.com/quic/ai-hub-models
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Documentacion de Workbench: https://workbench.aihub.qualcomm.com/docs/
- Registro y token de API: https://myaccount.qualcomm.com/signup
- Comunidad AI Hub Slack: https://aihub.qualcomm.com/community/slack
- Dataset ImageNet: https://www.image-net.org/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
