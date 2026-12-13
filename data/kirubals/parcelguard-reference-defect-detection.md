# KirubaLS/parcelguard-reference-defect-detection

## Resumen

ParcelGuard es un sistema experimental de deteccion de anomalias visuales guiado por referencias, orientado a la inspeccion de productos y paquetes. Lo desarrolla el usuario de Hugging Face KirubaLS y se publica como un artefacto de clasificacion de imagenes dentro del pipeline `image-classification`. A diferencia de un modelo generativo, no se trata de una red neuronal entrenada de extremo a extremo, sino de un pipeline que reutiliza un backbone ResNet18 preentrenado para extraer caracteristicas espaciales y comparar la imagen de consulta con una o varias imagenes de referencia.

El enfoque es de tipo *few-shot* o *reference-guided*: en lugar de aprender una frontera de decision sobre miles de ejemplos de defectos, el sistema mide distancias de coseno entre los mapas de caracteristicas de la consulta y los de las referencias, toma la distancia minima por localizacion y calcula un score de anomalia basado en el percentil 95. Ese score se compara con un umbral exploratorio de 0,70 para emitir una decision provisional (defectuoso o normal) junto con un mapa de calor de anomalias.

La relevancia actual es limitada y de caracter exploratorio: el repositorio ocupa 0,0 GB, no tiene descargas y el autor reconoce explicitamente que el sistema no esta validado en produccion ni sobre un conjunto de test independiente. Los resultados reportados (balanced accuracy ~0,594 y ROC-AUC ~0,607 con un clasificador de dos caracteristicas; ROC-AUC ~0,684 con el score P95) proceden de una muestra de 100 imagenes y no permiten recomendar su uso fuera de experimentacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de comparacion de caracteristicas sobre backbone ResNet18 (extraccion en `layer2`), con distancia de coseno y umbral sobre percentil 95 |
| Parametros totales | No disponible (se reutiliza un ResNet18 preentrenado; no se especifica el numero de parametros del artefacto) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de vision, sin ventana de contexto textual) |
| Tipos de cuantizacion | No disponible (artefactos en `.pt` y `.joblib`; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible (no procesa texto) |
| Licencia | `other` (el autor indica que la licencia de redistribucion no se ha establecido de forma independiente; el dataset Amazon Kaputt es CC BY-NC-ND 4.0) |
| Formato de pesos | Artefacto PyTorch `parcelguard_resnet18_layer2.pt` y clasificador `joblib`; no se publican safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura no es un transformer ni un modelo entrenado de nuevo: es un pipeline de vision por comparacion. Se carga una imagen de consulta y una o varias imagenes de referencia, se redimensionan y normalizan segun los requisitos de ResNet18, y se extraen caracteristicas espaciales intermedias de la capa `layer2`. Despues se compara la consulta contra cada referencia en las localizaciones correspondientes, se toma la distancia minima entre referencias por localizacion, se calcula el percentil 95 del mapa de distancias como score de anomalia y se contrasta con un umbral exploratorio de 0,70. La salida incluye una etiqueta predicha y un mapa de calor superpuesto.

No se documenta un entrenamiento supervisado con numero de tokens, composicion de dataset ni fases de RLHF o DPO, ya que no aplica. El unico componente con ajuste es un clasificador de dos caracteristicas retenido para experimentos basados en caracteristicas, mientras que el predictor de imagen cruda actual usa directamente el score P95. El dataset de desarrollo es Amazon Kaputt, con licencia CC BY-NC-ND 4.0, y las imagenes originales no se incluyen en el repositorio. No se describe ninguna innovacion tecnica como decodificacion especulativa o atencion lineal, por tratarse de un pipeline de vision clasico.

## Capacidades

- Deteccion de anomalias visuales por comparacion con imagenes de referencia, devolviendo una etiqueta provisional y un mapa de calor.
- Extraccion de caracteristicas espaciales con ResNet18 en la capa `layer2`.
- Comparacion multi-referencia mediante distancia de coseno y agregacion por minimo.
- Calculo de score de anomalia por percentil 95 y aplicacion de un umbral fijo de 0,70.
- Generacion de superposicion visual (heatmap) para inspeccion humana.
- Clasificacion binaria provisional (defectuoso o normal) a partir del score.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No dispone de modo *thinking*, vision generativa, audio ni generacion de texto.

## Casos de uso

- Inspeccion de paquetes en linea de envasado: comparar cada unidad contra una referencia de producto correcto y generar un heatmap para que un operario revise las desviaciones. Es adecuado solo como cribado exploratorio, dado el umbral no validado.
- Control de calidad en almacen: usar varias imagenes de referencia del mismo SKU para tolerar variaciones de iluminacion y orientacion, aprovechando la agregacion por distancia minima entre referencias.
- Preetiquetado asistido para anotacion: el mapa de calor puede servir de pista inicial para que anotadores humanos marquen posibles defectos, aunque el autor advierte que no son mascaras de segmentacion verificadas.
- Prototipado rapido de un sistema de vision: al reutilizar ResNet18 y no requerir entrenamiento, permite montar una demo de deteccion por referencia en pocas horas.
- Investigacion academica sobre deteccion de anomalias few-shot: util como linea base reproducible con los artefactos JSON/CSV incluidos.
- Deteccion de diferencias de packaging o etiquetado: comparar la consulta con la referencia para detectar cambios de texto, color o disposicion, siempre con revision humana.
- Filtrado previo en pipelines de datos: descartar imagenes claramente normales antes de un modelo mas costoso, aceptando el riesgo de falsos negativos documentado.

## Benchmarks y rendimiento

Los unicos datos publicados por el autor son exploratorios, sobre una muestra de 100 imagenes de consulta:

| Metrica | Resultado | Condiciones |
|---|---|---|
| Balanced accuracy | ~0,594 | Clasificador de dos caracteristicas, validacion cruzada estratificada de 5 pliegues |
| ROC-AUC (clasificador) | ~0,607 | Clasificador de dos caracteristicas, validacion cruzada estratificada de 5 pliegues |
| ROC-AUC (score P95) | ~0,684 | Comparacion exploratoria |
| Umbral de decision | 0,70 | Seleccionado en diagnosticos exploratorios, sin validacion en conjunto held-out |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparaciones con otros sistemas de deteccion de anomalias.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; al tratarse de un ResNet18 en inferencia, la huella es reducida y cabe en GPUs de consumo, pero no se documentan cifras.
- GPU recomendadas: no disponible; cualquier GPU con soporte CUDA suficiente para ResNet18 deberia servir, aunque no se especifica.
- Cabe en GPU de consumo: previsiblemente si (ResNet18 es un modelo ligero), pero no confirmado por el autor.
- Opciones de despliegue: el autor remite a `src/predict.py` con el artefacto `parcelguard_resnet18_layer2.pt`; no se documenta integracion con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de pipeline).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros sistemas de deteccion de anomalias por referencia (por ejemplo, PatchCore, PaDiM o SPADE), ni datos que permitan establecer una comparativa rigurosa de parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Muestra de datos pequena (100 imagenes) con posible sesgo de seleccion; los resultados no son concluyentes.
- Una muestra defectuosa demostrada fue clasificada como NORMAL con el umbral 0,70, lo que evidencia falsos negativos.
- Los heatmaps pueden resaltar embalaje, reflejos, textura y diferencias de alineacion, no solo defectos reales.
- Los heatmaps son estimaciones de anomalia, no mascaras de segmentacion de defectos verificadas.
- La comparacion espacial no maneja de forma robusta distintas vistas del producto.
- No se reclama ningun resultado sobre un conjunto de test independiente.
- Proyecto experimental, no validado en produccion.
- Licencia `other`: la licencia de redistribucion no esta establecida de forma independiente; el autor no ofrece una conclusion legal.
- El dataset Amazon Kaputt es CC BY-NC-ND 4.0, lo que restringe el uso comercial y la redistribucion; revisar obligaciones antes de cualquier uso comercial.
- No se incluyen las imagenes originales del dataset en el repositorio.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de falsos positivos y falsos negativos en la clasificacion.

## Enlaces

- Hugging Face: https://huggingface.co/KirubaLS/parcelguard-reference-defect-detection
- Dataset Amazon Kaputt (referenciado por el autor, no enlazado en la model card): no disponible
- Paper, blog, repositorio de codigo o demo: no disponibles en la informacion proporcionada
