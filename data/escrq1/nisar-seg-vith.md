# EscRq1/nisar-seg-vith

## Resumen

NISAR SAR Change Detector es un modelo de deteccion de cambios bi-temporal en imagenes de radar de apertura sintetica (SAR), desarrollado por el usuario EscRq1 y publicado en Hugging Face. El modelo compara dos adquisiciones del satelite NISAR (T0 y T1) sobre una misma zona geografica y genera un mapa denso de cambios en la retrodispersion radar. Su proposito es localizar donde se ha producido un cambio, no identificar su causa fisica ni asignar clases de cobertura del suelo.

Arquitectonicamente combina un codificador Vision Transformer Huge (ViT-H/14) con pesos compartidos (esquema siames) y una cabeza convolucional de deteccion de cambios. El encoder fue adaptado al dominio SAR mediante preentrenamiento auto-supervisado con masked autoencoder (MAE) sobre datos NISAR. La inferencia se realiza por teselas solapadas de 224 x 224 pixeles que se fusionan para reconstruir un mapa continuo de puntuaciones de cambio.

El modelo es relevante para la comunidad de teledeteccion porque aborda una tarea especifica (deteccion de cambios SAR) con un backbone de gran tamano adaptado al dominio, y porque se distribuye con un demo local funcional. No obstante, se trata de una publicacion con cero descargas y cero likes, sin licencia declarada y con validacion limitada a etiquetas generadas automaticamente, lo que condiciona su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer Huge (ViT-H/14) siames con cabeza convolucional de deteccion de cambios |
| Parametros totales | no disponible (repo de 2.5 GB, coherente con un ViT-H; cifra exacta no publicada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada por teselas de 224 x 224 pixeles) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen, no linguistico) |
| Licencia | no disponible |
| Formato de pesos | safetensors (detector.safetensors) |

## Arquitectura y entrenamiento

El modelo sigue un diseno bi-temporal con tres componentes. Primero, un codificador ViT-H/14 compartido entre ambas fechas (T0 y T1), que procesa teselas de 14 x 14 pixeles; una entrada de 224 x 224 genera una rejilla de 16 x 16 parches. Compartir pesos garantiza que ambas fechas se proyecten en el mismo espacio de representacion. Segundo, una rama de comparacion directa a nivel de pixel. Tercero, una cabeza convolucional que fusiona ambas ramas y produce un mapa de puntuaciones de cambio por pixel.

El entrenamiento se realizo en dos fases. En la primera, el backbone ViT-H/14 se inicializo desde un checkpoint MAE y se preentreno adicionalmente sobre teselas NISAR Level-2 GCOV mono-fecha con doble polarizacion (HH y HV). Durante este preentrenamiento el encoder solo ve parches visibles y un decodificador de reconstruccion predice el contenido oculto, con la perdida calculada sobre pixeles validos; este decodificador se descarta despues. En la segunda fase, con el encoder congelado, se entreno la cabeza convolucional durante cinco epocas con AdamW y una tasa de aprendizaje maxima de 1e-4. Los objetivos binarios de cambio se generaron a partir de diferencias de retrodispersion en ambas polarizaciones y dos escalas de suavizado, ignorando pixeles ambiguos o invalidos en la perdida de entropia cruzada binaria.

## Capacidades

- Deteccion bi-temporal de cambios en imagenes SAR: compara dos adquisiciones NISAR y localiza variaciones de retrodispersion radar.
- Entrada multimodal por polarizacion: procesa HH y HV de ambas fechas.
- Generacion de mapas continuos de puntuacion de cambio y mascaras binarias mediante umbral configurable.
- Inferencia por teselas solapadas de 224 x 224 con fusion de solapamientos para reconstruir mapas continuos a nivel de region.
- Demo local en navegador que carga productos NISAR L-SAR Level-2 GCOV en HDF5 y ejecuta el detector sobre una region seleccionada.
- Soporte de ejecucion en GPU (CUDA) y CPU.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, texto, audio ni vision general fuera del dominio SAR.
- No realiza clasificacion de cobertura del suelo ni atribucion causal del cambio.

## Casos de uso

- Monitorizacion de cambios en superficie tras eventos naturales: el modelo compara adquisiciones NISAR antes y despues de una inundacion o deslizamiento para localizar las zonas con alteracion de retrodispersion, aprovechando su encoder adaptado al dominio SAR.
- Deteccion de deforestacion o cambios de vegetacion: con pares de imagenes L-band, el mapa de cambios permite priorizar areas para revision por analistas, aunque la causa debe confirmarse con otras fuentes.
- Seguimiento de expansion urbana o construccion: la comparacion bi-temporal sobre teselas de 224 x 224 permite generar mascaras de cambio sobre regiones de interes para auditoria de infraestructura.
- Apoyo a sistemas de alerta temprana: integrado en un pipeline que descargue productos GCOV y ejecute el detector por lotes, puede generar candidatos de cambio que un operador humano revise posteriormente.
- Investigacion en teledeteccion SAR: sirve como punto de partida para experimentar con backbones ViT-H preentrenados con MAE sobre datos NISAR y para estudiar estrategias de fusion siamesa.
- Analisis de cambios en areas agricolas: la doble polarizacion HH/HV permite detectar variaciones estacionales o anomalias en parcelas, siempre con revision experta de los resultados.
- Prototipado y docencia: el demo local incluido facilita la experimentacion sin infraestructura cloud, cargando productos HDF5 propios y visualizando mascara y overlay sobre T0.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| F1 | 0.9727 | Umbral de score 0.5, pixeles validos, objetivos automaticos |
| IoU | 0.9469 | Umbral de score 0.5, pixeles validos, objetivos automaticos |

Estos resultados miden la concordancia con la heuristica de etiquetado usada para generar los objetivos, no con mascaras de cambio revisadas de forma independiente. No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; un ViT-H/14 en precision completa requiere del orden de decenas de GB, aunque no se ha publicado la cifra oficial.
- GPU recomendadas: no disponible. Por tamano del backbone, cabria esperar A100 o H100 para precision completa; no confirmado por el autor.
- Cabe en GPU de consumo: no confirmado. Un ViT-H completo probablemente no quepa en GPUs de 24 GB sin cuantizacion o tecnicas de ahorro de memoria; no hay datos publicados.
- Opciones de despliegue: el autor proporciona un demo propio en Python (con `detector.safetensors`) que selecciona CUDA si esta disponible y, en caso contrario, CPU. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. El autor no incluye comparaciones con otras arquitecturas de deteccion de cambios SAR (por ejemplo, variantes siamesas CNN o transformers especificos del dominio), por lo que no es posible establecer una comparativa rigurosa con datos verificables.

## Limitaciones y advertencias

- Validacion limitada: las metricas F1 e IoU se calcularon contra objetivos generados automaticamente por una heuristica, no contra mascaras revisadas por expertos; el rendimiento real en cambios sutiles o de pequena escala no esta establecido.
- Las puntuaciones de cambio no son probabilidades calibradas y no identifican la causa del cambio (inundacion, deforestacion, construccion, etc.).
- Requiere que ambas adquisiciones esten alineadas en una rejilla espacial comun con la misma proyeccion y espaciado de pixel nativo; el demo alinea desplazamientos de pixel entero pero no reproyecta ni registra las imagenes.
- Diferencias por datos faltantes o desalineacion pueden interpretarse erroneamente como cambio fisico.
- Solo procesa productos NISAR L-SAR Level-2 GCOV con polarizaciones HH y HV; no es un modelo generico de vision ni acepta otras fuentes SAR sin adaptacion.
- Licencia no declarada: no hay autorizacion explicita para uso comercial; debe contactarse con el autor antes de cualquier despliegue productivo.
- Modelo con cero descargas y cero likes en Hugging Face, sin pipeline declarado ni idiomas; madurez y soporte de la comunidad no verificables.
- No se han publicado datos sobre sesgos, robustez frente a distintas condiciones atmosfericas o estacionales, ni sobre calibracion del umbral.
- El repositorio ocupa 2.5 GB y requiere Git LFS para su clonacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EscRq1/nisar-seg-vith
- Demo local: directorio `optional_demo/` dentro del repositorio del modelo (http://127.0.0.1:8000 tras el arranque)
- Diagrama de arquitectura: `nisar-change-detection-architecture.png` en el repositorio del modelo
