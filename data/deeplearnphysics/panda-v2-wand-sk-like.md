# DeepLearnPhysics/panda-v2.wand-sk-like

## Resumen

panda-v2.wand-sk-like es un codificador (encoder) de representaciones para nubes de puntos tridimensionales procedentes de simulaciones de detectores Cherenkov de agua, desarrollado por el grupo DeepLearnPhysics. No es un modelo de lenguaje: se trata de un backbone auto-supervisado, parte de la familia Panda V2, entrenado especificamente para aprender representaciones a nivel de sensor en fisica de altas energias y fisica nuclear. El modelo se publica como pesos del profesor EMA tras un preentrenamiento por autodestilacion sobre 1 millon de eventos simulados en un detector tipo Super-Kamiokande (WAND SK-like).

El interes practico reside en que proporciona un extractor de caracteristicas reutilizable para tareas posteriores (clasificacion de eventos, reconstruccion, separacion de senal y fondo) sin necesidad de entrenar desde cero sobre datos etiquetados, que en este dominio son escasos. Cada punto de entrada se describe con 29 caracteristicas y el codificador produce 1170 canales por punto, lo que lo convierte en una pieza intermedia dentro de pipelines de imagen de particulas.

Con 53,58 millones de parametros, el modelo es ligero en comparacion con backbones de vision generalistas, pero su repo ocupa 8,8 GB, lo que sugiere que la mayor parte del peso corresponde a estados de optimizador, checkpoints intermedios o artefactos auxiliares mas que a los pesos finales. La libreria de referencia es `pimm`, del propio grupo, y el checkpoint se ofrece con snapshots intermedios cada 5.208 pasos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de nubes de puntos (point-cloud encoder) de la familia Panda V2, preentrenado por autodestilacion con profesor EMA; detalles internos de capas no disponibles |
| Parametros totales | 53.584.542 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; opera sobre conjuntos de puntos, no sobre secuencias de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Entrada | 29 caracteristicas por punto |
| Salida | 1170 canales por punto en la etapa mas gruesa |
| Libreria | pimm |
| Dataset de preentrenamiento | DeepLearnPhysics/wand-sk-like (1M eventos simulados) |
| Duracion del preentrenamiento | 20 epocas, 208.334 pasos, batch 96 |
| Snapshots | main + tags 01-of-40 a 40-of-40 (cada 5.208 pasos) |

## Arquitectura y entrenamiento

El modelo es el codificador de un esquema de autodestilacion (self-distillation) tipo profesor-estudiante, donde los pesos publicados corresponden al profesor EMA. La arquitectura subyacente pertenece a Panda V2, un diseno para procesar nubes de puntos con una jerarquia de etapas y operaciones de pooling; el checkpoint expone la etapa mas gruesa junto con su cadena de pooling, y la API permite recuperar la caracteristica por punto mediante `point.upcast().feat`. El codificador incorpora atencion con backend configurable: por defecto se asume FlashAttention y, en GPUs sin soporte, debe indicarse `attention_backend="torch"`.

El preentrenamiento se realizo sobre 1 millon de eventos de WAND SK-like, un conjunto simulado en un detector Cherenkov de agua con geometria tipo Super-Kamiokande, durante 20 epocas (208.334 pasos con batch de 96). No se especifica en la informacion disponible el numero total de tokens ni la composicion detallada del dataset, ni si hubo fases de ajuste supervisado o preferencias. La innovacion principal es el propio esquema auto-supervisado aplicado a nivel de sensor en fisica de particulas, que permite obtener representaciones transferibles sin etiquetas.

## Capacidades

- Extraccion de caracteristicas por punto para nubes de puntos de detectores Cherenkov de agua.
- Generacion de embeddings de 1170 canales por punto de entrada, utilizables como entrada a cabezas de clasificacion o reconstruccion.
- Aprendizaje de representaciones auto-supervisado, pensado para transferencia a tareas posteriores con pocas etiquetas.
- Soporte de la etapa mas gruesa del codificador con su cadena de pooling, lo que permite agregar informacion a nivel de evento.
- Seleccion de snapshots intermedios mediante el parametro `revision` para estudiar la evolucion del preentrenamiento.
- Compatibilidad con backend de atencion alternativo (`torch`) en GPUs sin FlashAttention.
- No soporta generacion de texto, tool calling, agentes, vision general, audio ni capacidades multilingues; no es un modelo de lenguaje.

## Casos de uso

- Clasificacion de eventos en detectores Cherenkov de agua: usar el codificador como extractor congelado y entrenar una cabeza ligera sobre los embeddings de 1170 canales para distinguir tipos de evento, aprovechando que las representaciones ya capturan estructura a nivel de sensor.
- Separacion de senal y fondo en analisis de fisica de neutrinos: alimentar los embeddings por punto a un clasificador o a un modelo de agregacion para discriminar interacciones de interes frente a fondos simulados.
- Reconstruccion de vertices y direcciones: emplear las caracteristicas por punto como entrada a modulos de regresion geometrica, ya que el codificador preserva informacion local de cada sensor.
- Estudio de transferencia entre detectores: evaluar los snapshots `01-of-40` a `40-of-40` para medir como evoluciona la calidad de las representaciones y elegir el punto de preentrenamiento optimo para un detector o tarea concreta.
- Preentrenamiento inicial para pipelines de imagen de particulas: servir de inicializacion de un backbone en proyectos que usen la libreria `pimm`, reduciendo el coste de entrenar desde cero sobre datos simulados.
- Analisis de sensibilidad a la simulacion: comparar representaciones obtenidas sobre distintas configuraciones de WAND SK-like para detectar sesgos o artefactos introducidos por el simulador antes de pasar a datos reales.
- Docencia e investigacion reproducible: el modelo y sus snapshots permiten reproducir experimentos de aprendizaje auto-supervisado en fisica de particulas con un checkpoint publico y ligero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 53,58 millones de parametros, los pesos en precision de 32 bits ocuparian aproximadamente 0,21 GB y en 16 bits unos 0,11 GB; el consumo real dependera del tamano del lote de puntos y de las activaciones intermedias.
- GPU recomendadas: no se especifican en la model card. Por el tamano del modelo, cualquier GPU con soporte CUDA deberia poder ejecutarlo; se recomienda FlashAttention cuando este disponible.
- GPU de consumo: previsiblemente cabe en GPUs de consumo actuales (por ejemplo, RTX 3090 o RTX 4090), aunque el requisito real vendra determinado por el numero de puntos por lote, no por los parametros.
- Opciones de despliegue: la via documentada es la libreria `pimm` mediante `pimm.from_pretrained`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.
- Nota: el repositorio ocupa 8,8 GB, muy por encima del tamano de los pesos, lo que apunta a artefactos adicionales (snapshots, estados de entrenamiento u otros ficheros) que conviene tener en cuenta al descargar.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de benchmarks ni referencias a modelos comparables de la misma categoria, por lo que no es posible establecer una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- Modelo de dominio especifico: entrenado exclusivamente sobre eventos simulados de WAND SK-like; su comportamiento fuera de ese detector o sobre datos reales no esta caracterizado.
- Dependencia del simulador: las representaciones pueden heredar sesgos o simplificaciones de la simulacion, con riesgo de degradacion al transferir a datos experimentales.
- Licencia no disponible: no se especifica licencia, por lo que el uso comercial no puede asumirse y requiere consulta previa con los autores.
- Idiomas no aplicables: no es un modelo de lenguaje y no procesa texto.
- Contexto no aplicable: opera sobre conjuntos de puntos, no sobre secuencias; no hay ventana de contexto en el sentido habitual.
- Requiere transformaciones de evaluacion concretas: la model card remite a `configs/panda/v2/wand-sk-like/instance-panda-v2m1-0a-lora.py` del repositorio `pimm`; un preprocesado distinto puede invalidar los resultados.
- Dependencia de la libreria `pimm`: la carga esta ligada a esa libreria y a su API, lo que anade una dependencia de mantenimiento.
- Backend de atencion: en GPUs sin FlashAttention debe configurarse `attention_backend="torch"`, con posible impacto en velocidad.
- Snapshots intermedios: los tags `NN-of-40` corresponden a pasos concretos; usar el snapshot equivocado puede dar representaciones menos maduras.
- Sin benchmarks publicados: no hay evidencia cuantitativa en la informacion disponible sobre su calidad frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DeepLearnPhysics/panda-v2.wand-sk-like
- Paper (arXiv 2609.00611): https://arxiv.org/abs/2609.00611
- Repositorio de la libreria pimm: https://github.com/DeepLearnPhysics/particle-imaging-models
- Dataset de preentrenamiento: https://huggingface.co/datasets/DeepLearnPhysics/wand-sk-like
