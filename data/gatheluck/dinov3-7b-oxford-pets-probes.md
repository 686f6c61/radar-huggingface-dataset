# gatheluck/dinov3-7b-oxford-pets-probes

## Resumen

DINOv3-7B Oxford Pets Probes es un conjunto de cabezales lineales (probes) entrenados sobre el modelo base facebook/dinov3-vit7b16-pretrain-lvd1689m, un Vision Transformer de aproximadamente 7.000 millones de parametros desarrollado por Meta. El autor del artefacto es el usuario gatheluck y su funcion es servir como referencia (baseline) para tareas de clasificacion de imagenes sobre el dataset Oxford-IIIT Pet, que contiene 37 razas de perros y gatos.

El modelo no es un modelo generativo ni un LLM: es un artefacto de evaluacion que demuestra como de bien se pueden extraer representaciones del backbone DINOv3 congelado y resolver una tarea de clasificacion fine-grained mediante un cabezal lineal. Resulta relevante para investigadores que quieran medir la calidad de las features de DINOv3 sin reentrenar el backbone, y para quienes necesiten una referencia reproducible en image-classification.

El repositorio esta marcado como gated (requiere aceptar condiciones en Hugging Face), tiene 0 descargas y 0 likes en el momento de la consulta, y su tamano de repo figura como 0.0 GB, lo que sugiere que los pesos pueden no estar publicados o que el artefacto es esencialmente metadata y configuracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) DINOv3 con cabezales lineales de clasificacion (probes) |
| Parametros totales | Aproximadamente 7.000 millones (backbone ViT-7B); numero exacto de parametros de los probes no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision); resolucion de entrada no disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | DINOv3 (licencia propia de Meta, etiquetada como "other"); condiciones exactas no disponibles |
| Formato de pesos | No disponible (repo de 0.0 GB) |

## Arquitectura y entrenamiento

El backbone es facebook/dinov3-vit7b16-pretrain-lvd1689m, un ViT con patch size 16 y aproximadamente 7.000 millones de parametros, preentrenado por Meta con el metodo DINOv3 sobre el dataset LVD-1689M (1.689 millones de imagenes). DINOv3 es un metodo de aprendizaje autosupervisado que produce representaciones densas de alta calidad sin necesidad de etiquetas, y esta disenado para transferirse bien a tareas downstream con ajuste minimo.

Sobre ese backbone congelado, el autor entrena probes lineales para clasificar las 37 razas del dataset Oxford-IIIT Pet. No se dispone de informacion sobre hiperparametros de entrenamiento, numero de epochs, composicion exacta del dataset usado, ni si se aplico algun tipo de aumentacion de datos. Tampoco hay informacion sobre si se congelaron todas las capas del backbone o se hizo un fine-tuning parcial; la etiqueta base_model:finetune sugiere que al menos parte del modelo se ajusto, pero el detalle no esta disponible.

## Capacidades

- Clasificacion de imagenes de mascotas en 37 categorias de razas (perros y gatos) segun el dataset Oxford-IIIT Pet.
- Extraccion de representaciones visuales densas mediante el backbone DINOv3, utilizable para otras tareas de vision por transferencia.
- Evaluacion de la calidad de las features de DINOv3 en tareas fine-grained.
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes, capacidades multilingues, vision generativa, audio ni modo thinking.
- No es un modelo conversacional ni un LLM: su unico pipeline declarado es image-classification.

## Casos de uso

- Baseline de investigacion en clasificacion fine-grained: sirve como referencia para comparar metodos de adaptacion (linear probing, LoRA, fine-tuning completo) sobre el mismo backbone DINOv3 en Oxford-IIIT Pet.
- Evaluacion de representaciones DINOv3: permite medir de forma aislada la calidad de las features del ViT-7B congelado, separando el efecto del backbone del de la cabeza de clasificacion.
- Prototipado rapido de clasificadores de razas de mascotas: un desarrollador puede partir de este artefacto para construir un clasificador de razas con un coste de entrenamiento minimo.
- Reproducibilidad de experimentos: al fijar backbone y dataset, facilita la comparacion entre laboratorios que trabajen con DINOv3.
- Docencia y formacion: ejemplo didactico de como se evalua un modelo fundacional de vision mediante probes lineales en un dataset publico y bien conocido.
- Seleccion de backbone para pipelines de vision: los resultados en Oxford-IIIT Pet ayudan a decidir si DINOv3-7B merece la pena frente a variantes mas pequenas en tareas de clasificacion fine-grained.
- Filtrado o etiquetado automatico en catalogos de imagenes de animales: con el probe entrenado se puede preetiquetar un corpus de fotos de mascotas antes de una revision humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; un ViT de aproximadamente 7.000 millones de parametros en fp16 requiere del orden de 14 GB solo para pesos, mas activaciones y memoria del cabezal, por lo que en la practica se necesitan GPUs con 24 GB o mas.
- GPU recomendadas: A100 (40/80 GB), H100, L40S; en consumer, RTX 4090 (24 GB) podria ser justa en fp16 y requeriria cuantizacion o precision reducida.
- Cabe en consumer GPU: probablemente solo en GPUs de gama alta con 24 GB o mas y con cuantizacion; no confirmado por el autor.
- Opciones de despliegue: al ser un modelo de vision con pipeline image-classification, es desplegable con Transformers y, potencialmente, con ONNX Runtime o TensorRT; no se ha confirmado soporte en vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a LLMs).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gatheluck/dinov3-7b-oxford-pets-probes | Aprox. 7.000 M (backbone) | No disponible | Clasificacion Oxford-IIIT Pet | DINOv3 (other) | Gated en HF |
| facebook/dinov3-vit7b16-pretrain-lvd1689m | Aprox. 7.000 M | No disponible | Backbone visual general | DINOv3 (other) | Publico en HF |
| Variantes DINOv3 ViT-S/B/L | Menores que 7B | No disponible | Backbone visual general | DINOv3 (other) | Publico en HF |
| CLIP ViT-L/14 | Aprox. 428 M | No disponible | Vision-lenguaje | MIT (segun variante) | Publico en HF |

La comparativa se limita a la familia DINOv3 y a CLIP como referencia de backbone visual; no se dispone de datos de rendimiento de este artefacto frente a alternativas en Oxford-IIIT Pet.

## Limitaciones y advertencias

- El repositorio esta gated: es necesario aceptar condiciones en Hugging Face antes de descargarlo.
- El tamano del repo figura como 0.0 GB, lo que sugiere que los pesos pueden no estar disponibles o que el artefacto es incompleto.
- No hay informacion sobre sesgos del modelo; al entrenarse sobre Oxford-IIIT Pet, hereda los sesgos de ese dataset (razas sobrerrepresentadas, imagenes de estudio, posible desequilibrio de clases).
- Riesgo de alucinacion no aplica en sentido estricto (no genera texto), pero si puede producir clasificaciones erroneas con alta confianza en razas visualmente similares.
- Limitacion de dominio: solo clasifica las 37 razas de Oxford-IIIT Pet; fuera de ese conjunto las predicciones no son validas.
- Sin capacidades multilingues ni de texto: no debe usarse como sustituto de un LLM.
- Restricciones de licencia: la licencia DINOv3 es propia de Meta y puede imponer condiciones al uso comercial; es necesario revisar los terminos antes de desplegarlo en produccion.
- El uso de un backbone de 7B para una tarea de clasificacion de 37 clases es desproporcionado en coste computacional frente a alternativas mas pequenas; conviene justificar la eleccion.
- No hay resultados de benchmarks publicados que respalden su rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/gatheluck/dinov3-7b-oxford-pets-probes
- Modelo base: https://huggingface.co/facebook/dinov3-vit7b16-pretrain-lvd1689m
- Dataset Oxford-IIIT Pet: https://www.robots.ox.ac.uk/~vgg/data/pets/
- Paper DINOv3: no disponible en la informacion proporcionada
- Repositorio de codigo: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
