# Manraws/segformer-b4-defect-pseudo3

## Resumen

SegFormer-B4 adaptado para la segmentación de defectos superficiales en acero. El modelo parte del encoder `nvidia/mit-b4` (SegFormer-B4) y anade un decodificador all-MLP con cabeza de segmentacion por clase y una cabeza auxiliar de presencia a nivel de imagen. Detecta cuatro clases de defecto (`defect_a`, `defect_b`, `defect_c`, `defect_d`) sobre imagenes de escala de grises de 128x800 pixeles, generando una mascara binaria independiente por clase, ya que una misma imagen puede contener varias.

Lo desarrolla el usuario Manraws y se enmarca en un pipeline de aprendizaje semisupervisado (self-training) por rondas: esta es la tercera iteracion, en la que el estudiante se entrena con pseudo-etiquetas generadas por un blend de tres modelos sobre las 3000 imagenes de test, partiendo del estudiante de la ronda 2. Con 61,37 millones de parametros y un repo de 0,2 GB, es un modelo compacto orientado a inspeccion industrial, no a uso general.

Su relevancia es acotada: se trata de un artefacto de competicion con validacion en un unico fold y sin licencia declarada, por lo que su interes practico esta en el enfoque (pseudo-etiquetado iterativo, post-procesado por umbrales por clase, TTA) mas que en su uso directo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer jerarquico SegFormer (encoder `nvidia/mit-b4` + decodificador all-MLP, hidden size 256) |
| Parametros totales | 61.374.152 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (vision; entrada 128x800 en gris, reescalada a 256x1600) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF/ONNX publicadas) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | no disponible |
| Formato de pesos | safetensors (`model.safetensors`), mas `config.json`, `postproc.json` y `segformer_defect.py` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura SegFormer: un encoder jerarquico tipo transformer (MiT-B4) que extrae caracteristicas multiescala y un decodificador ligero all-MLP que fusiona las cuatro escalas para producir logits de mascara a 128x800. Sobre la ultima etapa del encoder se anade una cabeza extra de clasificacion a nivel de imagen (mean + max pooling seguido de una capa lineal) que estima la probabilidad de presencia de cada clase. La entrada no es la imagen cruda: se compone un tensor de seis canales con `[gray, CLAHE(gray), |gray - fondo desenfocado| x 4]`, normalizado con estadisticas de ImageNet y reescalado 2x a 256x1600.

El entrenamiento usa las folds 1-4 de un split de 5 folds (semilla 42) como datos etiquetados y reserva la fold 0 para validacion y ajuste. Las pseudo-etiquetas proceden de un blend de tres modelos aplicado a las 3000 imagenes de test, con peso 0,5 por imagen pseudo-etiquetada, y el modelo se inicializa desde el estudiante de la ronda 2. La funcion de perdida combina Dice suave para `defect_c`/`defect_d` y focal-Tversky para `defect_a`/`defect_b` (mezclada 50/50 con Lovasz hinge en la fase final), mas BCE de presencia bidireccional sobre los 64 logits de pixel mas altos, BCE a nivel de imagen y BCE focal por pixel, con pesos 0,7/0,2/0,1/0,4. Optimizador AdamW con schedule coseno, EMA de pesos y aumentacion de flips, transformaciones afines, brillo, gamma y desenfoque. El post-procesado aplica umbral por clase, un `gate` de probabilidad de presencia y un area minima de mascara, todo ajustado sobre la fold 0.

## Capacidades

- Segmentacion semantica multi-etiqueta de cuatro clases de defecto superficial en imagenes de acero en escala de grises.
- Salida por clase: mapa de probabilidad a resolucion de entrada y probabilidad de presencia a nivel de imagen.
- Post-procesado integrado con umbrales, gate de presencia y area minima por clase, configurables via `postproc.json`.
- Test-time augmentation (TTA) configurable (por ejemplo `tta=4`) en la funcion de prediccion incluida.
- Preprocesado especifico de dominio (CLAHE y filtro de fondo) empaquetado en el codigo de carga.
- No soporta tool calling, agentes, razonamiento multi-paso, texto, vision general ni audio: es exclusivamente un segmentador de imagenes industriales.

## Casos de uso

- Inspeccion visual automatizada en linea de produccion de acero: el modelo recibe imagenes de 128x800 en gris y devuelve mascaras por clase de defecto, adecuado para integrarse en un sistema de vision con camara lineal.
- Clasificacion y localizacion de defectos multiples en una misma pieza: al generar una mascara binaria independiente por clase, permite inventariar varios tipos de defecto simultaneamente en la misma imagen.
- Pre-filtrado en control de calidad: la cabeza de presencia a nivel de imagen sirve como criba rapida (gate) antes de inspeccion manual, reduciendo el volumen de revision.
- Generacion de pseudo-etiquetas para otros modelos: el propio flujo de self-training del autor demuestra su uso como anotador debil dentro de pipelines semisupervisados.
- Prototipado de sistemas de deteccion de defectos: con 61 M de parametros y 0,2 GB, se puede desplegar en una GPU de gama media para experimentacion y comparacion de estrategias de post-procesado.
- Investigacion en aprendizaje semisupervisado aplicado a vision industrial: sirve como referencia reproducible de entrenamiento por rondas con blend de modelos y perdidas combinadas.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Score de validacion fold 0 (proxy 0,7 x Dice + 0,2 x FP score + 0,1 x empty accuracy) | 0,7824 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) ni comparaciones con modelos de segmentacion en la informacion disponible. El unico dato de rendimiento es el score compuesto sobre la fold 0 con post-procesado ajustado, que no es directamente comparable con metricas publicas de otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 61,37 M de parametros en fp32 los pesos ocupan aproximadamente 0,25 GB, y el consumo real dependera de la resolucion de trabajo (256x1600 tras el reescalado 2x) y del numero de TTA.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; una RTX 3060/4060 o superior es suficiente para inferencia interactiva.
- Cabe en GPU de consumo: si, practicamente cualquier GPU consumer moderna, dado el tamano del modelo.
- Opciones de despliegue: el repo proporciona codigo PyTorch propio (`segformer_defect.py`) con `hf_hub_download`; no se documentan exportaciones a ONNX, TensorRT, vLLM ni llama.cpp (no aplica a vision).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Manraws/segformer-b4-defect-pseudo3 | 61,37 M | 128x800 gris (reescalado 256x1600) | Segmentacion de 4 defectos en acero | no disponible | Hugging Face, 0 descargas |
| nvidia/mit-b4 (encoder base) | ~62 M | Entrada de imagen variable | Backbone de segmentacion generico | no disponible en la informacion | Hugging Face (referencia del encoder) |
| SegFormer-B4 original (nvidia/segformer-b4-finetuned-ade-512-512) | ~64 M | 512x512 RGB | Segmentacion semantica general (ADE20K) | no disponible en la informacion | Hugging Face |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada; la comparacion se limita a tamano, entrada y tarea.

## Limitaciones y advertencias

- Entrenado sobre un unico dataset de imagenes de acero de 128x800; otras resoluciones se reescalan y otras superficies quedan fuera de distribucion.
- Las metricas de validacion provienen de una sola fold retenida y de un proxy de la metrica de competicion, no de la metrica oficial.
- Licencia no declarada: no hay garantia de uso comercial; el autor recomienda consultar las reglas de la competicion de origen antes de redistribuir el modelo.
- Riesgo de sobreajuste a las pseudo-etiquetas del blend de tres modelos, con posible propagacion de errores del profesor al estudiante.
- El post-procesado esta ajustado a la fold 0 y puede no generalizar a otros dominios o camaras.
- No procesa texto ni dispone de capacidades linguisticas; los sesgos relevantes serian de dominio (tipos de defecto, iluminacion, material), no disponibles en detalle.
- El codigo de inferencia depende de archivos auxiliares del repo (`segformer_defect.py`, `postproc.json`); no es un pipeline estandar de `transformers`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Manraws/segformer-b4-defect-pseudo3
- Encoder base: https://huggingface.co/nvidia/mit-b4
- Paper de SegFormer (referencia de la arquitectura): https://arxiv.org/abs/2105.15203
- Repositorio oficial de SegFormer: https://github.com/NVlabs/SegFormer
