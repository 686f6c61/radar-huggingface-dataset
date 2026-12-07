# DeepLearnPhysics/panda-v2-semseg.tpcpp-10m

## Resumen

panda-v2-semseg.tpcpp-10m es un modelo de segmentacion semantica de nubes de puntos para fisica de particulas, desarrollado por el grupo DeepLearnPhysics. Concretamente, segmenta punto a punto los eventos registrados en camaras de proyeccion temporal (TPC) del experimento sPHENIX, asignando a cada punto de la nube una clase semantica. El modelo se construye sobre el encoder panda-v2.tpcpp-10m, preentrenado en el corpus TPCpp-10M, al que se anade una cabeza MLP de segmentacion (arquitectura DefaultSegmentorV2) y se afina con LoRA de rango 16 sobre los 70 000 eventos etiquetados del conjunto.

La relevancia del modelo reside en su enfoque de "fundacion" para imagen de particulas: un mismo encoder preentrenado a nivel de sensor que se adapta a tareas concretas con bajo coste de ajuste fino (LoRA). Esto reduce la necesidad de reentrenar desde cero para cada tarea de reconstruccion y abre la puerta a reutilizar representaciones entre experimentos de fisica de altas energias y nuclear. Los pesos publicados corresponden al mejor checkpoint de validacion del run panda-v2-sphenix-semseg-mlp-lora-n70k y son los evaluados en el split de test del articulo asociado.

El modelo es compacto (56,3 millones de parametros, repo de 0,2 GB) y esta pensado para inferencia sobre GPU, con soporte de FlashAttention y alternativa en backend torch. No obstante, la informacion publica disponible es limitada: no se declaran licencia, idiomas ni resultados de benchmarks en la model card, por lo que varios apartados de esta ficha quedan marcados como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder panda-v2 (representacion a nivel de sensor) con cabeza MLP de segmentacion semantica (DefaultSegmentorV2) y adaptadores LoRA de rango 16 |
| Parametros totales | 56.282.263 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (opera sobre nubes de puntos de eventos TPC; el numero maximo de puntos por evento no se detalla) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (modelo no linguistico; procesa datos de sensores) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | pimm |
| Dataset de ajuste fino | DeepLearnPhysics/tpcpp-10m (70 000 eventos etiquetados) |
| Tamano del repo | 0,2 GB |
| Backend de atencion | FlashAttention por defecto; `attention_backend="torch"` en GPUs sin FlashAttention |

## Arquitectura y entrenamiento

El modelo sigue un esquema de dos etapas. Primero se parte del encoder panda-v2.tpcpp-10m, preentrenado de forma auto-supervisada sobre el corpus TPCpp-10M con el objetivo de aprender representaciones a nivel de sensor (punto a punto) en camaras de proyeccion temporal. Sobre ese encoder se acopla una cabeza MLP de segmentacion semantica segun la clase DefaultSegmentorV2 de la libreria pimm, que produce scores de clase por cada punto de la nube. La adaptacion se realiza con LoRA de rango 16, lo que mantiene congelados la mayor parte de los pesos del encoder y entrena solo los adaptadores de bajo rango junto con la cabeza.

El ajuste fino utiliza la totalidad de los 70 000 eventos etiquetados de TPCpp-10M y corresponde al run panda-v2-sphenix-semseg-mlp-lora-n70k; los pesos publicados son el mejor checkpoint de validacion de ese run y son los que se evaluan en el split de test del articulo. No se detalla en la informacion disponible el numero exacto de tokens o puntos vistos durante el preentrenamiento, la composicion del dataset mas alla de su origen en sPHENIX, ni si se emplearon tecnicas de RLHF o DPO (no aplicables de forma convencional a una tarea de segmentacion). La innovacion principal es el uso de LoRA sobre un encoder de fundacion preentrenado para transferir a una tarea supervisada con un coste de computo reducido.

## Capacidades

- Segmentacion semantica punto a punto de nubes de puntos procedentes de eventos en camaras de proyeccion temporal (TPC) del experimento sPHENIX.
- Produccion de scores de clase por punto, utilizables directamente para asignar etiquetas semanticas a cada deposito de energia o hit del detector.
- Reutilizacion del encoder preentrenado panda-v2 como base para otras tareas de imagen de particulas mediante ajuste fino con LoRA.
- Inferencia sobre GPU con backend de atencion seleccionable (FlashAttention o torch).
- Integracion con la libreria pimm para carga, preprocesado y ejecucion del modelo.
- No soporta generacion de texto, razonamiento linguistico, codigo, matematicas, vision natural, tool calling ni agentes: es un modelo especializado en datos de fisica de particulas.
- Capacidades multilingues: no aplica.
- No se documentan modos especiales como thinking, vision o audio.

## Casos de uso

- Reconstruccion de eventos en sPHENIX: el modelo asigna una clase semantica a cada punto del evento TPC, lo que permite separar contribuciones de distintas particulas o tipos de deposito antes de la reconstruccion de trazas. Es adecuado porque esta ajustado especificamente sobre eventos etiquetados de ese experimento.
- Etiquetado asistido de datos experimentales: dado que produce scores por punto, puede usarse para preetiquetar grandes volumenes de eventos no anotados y reducir el esfuerzo de anotacion manual, revisando despues solo los casos de baja confianza.
- Control de calidad y deteccion de anomalias: comparar la segmentacion predicha con la esperada en simulacion permite identificar eventos o regiones del detector con comportamiento anomalo.
- Transferencia a otras tareas de imagen de particulas: el encoder panda-v2 subyacente puede reutilizarse como inicializacion para tareas como clasificacion de eventos o regresion de energia, anadiendo cabezas especificas y ajustando con LoRA.
- Investigacion en representaciones de fundacion para fisica: sirve como linea base reproducible para estudiar hasta que punto las representaciones auto-supervisadas a nivel de sensor transfieren a tareas supervisadas.
- Prototipado rapido en analisis de datos: al ser un modelo de 56 millones de parametros y 0,2 GB, puede cargarse en una GPU de consumo para iterar sobre pipelines de analisis sin depender de grandes clusters.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que estos pesos son los evaluados en el split de test del articulo Panda Diplomacy (arXiv:2609.00611), pero no incluye las metricas numericas en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 56,3 millones de parametros en precision de 16 bits los pesos ocupan aproximadamente 0,11 GB, por lo que la VRAM necesaria vendra dominada por el tamano del lote de puntos y las activaciones intermedias.
- GPU recomendadas: cualquier GPU con soporte de CUDA y FlashAttention; en GPUs sin FlashAttention debe pasarse `attention_backend="torch"` a `pimm.from_pretrained`.
- Cabida en GPU de consumo: si, el modelo es lo bastante pequeno para ejecutarse en GPUs de consumo, aunque el requisito real dependera del numero de puntos por evento y del tamano de lote.
- Opciones de despliegue: libreria pimm (carga con `pimm.from_pretrained`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni referencias a modelos comparables de segmentacion semantica de nubes de puntos en fisica de particulas que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Especificidad de dominio: el modelo esta ajustado sobre eventos TPC de sPHENIX y su generalizacion a otros detectores, condiciones de ruido o regimenes de energia no esta documentada.
- Licencia no declarada: al no especificarse licencia en la model card, no puede asumirse permiso para uso comercial; debe consultarse con los autores antes de cualquier despliegue productivo.
- Dependencia de la libreria pimm: la carga y el preprocesado requieren pimm y las transformaciones de evaluacion del fichero de configuracion `configs/panda/v2/tpcpp-10m/semseg-panda-v2m1-0a-lora.py`; un preprocesado distinto puede degradar los resultados.
- Riesgo de error en puntos ambiguos: como cualquier segmentador punto a punto, puede confundir clases en regiones de solapamiento o baja senal; se recomienda umbral de confianza y revision en analisis criticos.
- Sesgos: no se documentan sesgos especificos, pero el modelo hereda los del conjunto TPCpp-10M, cuya composicion detallada no se describe en la informacion disponible.
- Sin garantias de calibracion: no se publican metricas de calibracion de los scores por punto.
- Advertencia de uso: los pesos corresponden a un checkpoint de validacion concreto; reproducir exactamente los resultados del articulo exige usar el mismo split de test y las mismas transformaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DeepLearnPhysics/panda-v2-semseg.tpcpp-10m
- Encoder base: https://huggingface.co/DeepLearnPhysics/panda-v2.tpcpp-10m
- Dataset: https://huggingface.co/datasets/DeepLearnPhysics/tpcpp-10m
- Repositorio pimm: https://github.com/DeepLearnPhysics/particle-imaging-models
- Articulo (arXiv): https://arxiv.org/abs/2609.00611
