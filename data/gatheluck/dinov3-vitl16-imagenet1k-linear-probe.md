# gatheluck/dinov3-vitl16-imagenet1k-linear-probe

## Resumen

DINOv3 ViT-L/16 frozen-feature probes for ImageNet-1K es un conjunto de cabezales de clasificacion lineal entrenados sobre las representaciones congeladas del encoder DINOv3 ViT-L/16 de Meta (facebook/dinov3-vitl16-pretrain-lvd1689m). Lo publica el usuario gatheluck como parte de los artefactos del trabajo *Revisiting Vision Model Baselines in the Deep Learning Era*, y su proposito es servir como referencia reproducible de clasificacion de imagenes sobre ImageNet-1K. No es un modelo generativo ni un encoder nuevo: es un readout lineal que se apoya en un backbone ViT-L/16 preentrenado con el objetivo de autosupervision DINOv3.

El modelo resuelve un problema acotado pero util: fijar una linea base (baseline) verificable para comparar encoders visuales en tareas de clasificacion, aislando el efecto del preentrenamiento del efecto del ajuste fino. Al mantener el encoder congelado y entrenar solo un clasificador lineal sobre la representacion CLS final normalizada, se obtiene una medida limpia de la calidad de las features. El resultado reportado es una top-1 accuracy de 85,65 ± 0,01 % en tres semillas, con pesos publicados para cada semilla en formato safetensors.

Es relevante ahora porque DINOv3 se ha consolidado como uno de los backbones visuales de referencia y porque la comunidad necesita baselines estandarizados y reproducibles. El repositorio es de tamano minimo (0,0 GB), ya que solo contiene los parametros de la tarea y la documentacion; el encoder debe descargarse por separado desde el repositorio de Meta en la revision indicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-L/16 (encoder DINOv3) con cabeza de clasificacion lineal sobre CLS normalizado |
| Parametros totales | no disponible (el repo solo contiene los parametros de la tarea; el encoder se obtiene aparte) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada de imagen, no texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | DINOv3 License (license: other, license_name: dinov3) |
| Formato de pesos | safetensors (tres ficheros, uno por semilla) |

## Arquitectura y entrenamiento

El componente entrenado es una sonda lineal (linear probe) que lee la representacion CLS final normalizada producida por el encoder DINOv3 ViT-L/16. El encoder permanece congelado durante todo el proceso: solo se optimizan los parametros de la cabeza de clasificacion. Esta configuracion es la habitual en la literatura de evaluacion de representaciones autosupervisadas, ya que mide directamente la separabilidad lineal de las features sin permitir que el backbone se adapte a la tarea supervisada.

Los detalles de entrenamiento (numero de epocas, optimizador, aumentos de datos, resolucion de entrada) no estan disponibles en la informacion proporcionada; la model card remite a la configuracion de la tarea en task_config.json para verificar claves y formas de los parametros. Se entrenaron tres semillas independientes, con top-1 de 85,65, 85,64 y 85,65 %, lo que da una variabilidad practicamente nula (85,65 ± 0,01 %). Los tres ficheros exportados reprodujeron las mismas salidas que sus checkpoints de origen sobre tres imagenes reales de evaluacion. El backbone se apoya en el preentrenamiento autosupervisado DINOv3 sobre el corpus LVD-1689M.

## Capacidades

- Clasificacion de imagenes en las 1000 clases de ImageNet-1K mediante una cabeza lineal.
- Extraccion de representaciones visuales de proposito general a traves del encoder DINOv3 subyacente (uso como backbone congelado).
- Evaluacion reproducible de la calidad de features: tres semillas con pesos publicados permiten replicar el resultado reportado.
- No soporta generacion de texto, razonamiento, codigo ni matematicas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de vision-lenguaje.
- No dispone de modo thinking, audio ni otras modalidades.

## Casos de uso

- Linea base para comparar encoders visuales: usar la top-1 de 85,65 % como referencia fija al evaluar nuevos backbones o estrategias de preentrenamiento sobre ImageNet-1K, manteniendo el protocolo de sonda lineal congelada.
- Validacion de pipelines de evaluacion: cargar los pesos de cada semilla y comprobar que las salidas coinciden con las reportadas, como control de regresion al modificar codigo de evaluacion o de carga de pesos.
- Clasificacion rapida de imagenes en dominios cercanos a ImageNet: extraer features con el encoder DINOv3 y aplicar la cabeza lineal para etiquetar lotes de imagenes cuando las clases de interes se solapan con las de ImageNet-1K.
- Extraccion de embeddings para busqueda visual: emplear el encoder congelado para generar vectores CLS y construir indices de similitud, usando la sonda como verificacion cualitativa de que las features conservan informacion semantica.
- Estudio de robustez y sesgo: analizar como se distribuyen los errores de la sonda lineal entre clases y comparar con otras cabezas para detectar sesgos sistematicos del backbone.
- Docencia y experimentacion: ejemplo minimo y bien documentado de como evaluar un encoder autosupervisado con una sonda lineal, con pesos ligeros y sin necesidad de reentrenar el backbone.
- Seleccion de backbone en produccion: comparar el coste y la precision de ViT-L/16 frente a alternativas mas pequenas antes de comprometerse con un encoder para un sistema de vision.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Top-1 accuracy en ImageNet-1K (ILSVRC 2012 val), media de 3 semillas | 85,65 ± 0,01 % |
| Semilla 0 | 85,65 % |
| Semilla 1 | 85,64 % |
| Semilla 2 | 85,65 % |

No se han publicado en la informacion disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros) ni comparaciones numericas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. La sonda lineal anade un coste minimo; el grueso del consumo corresponde al encoder ViT-L/16, que debe cargarse por separado.
- GPU recomendadas: no disponible. Al tratarse de un ViT-L/16, se espera que requiera una GPU con memoria suficiente para el backbone, pero no se aportan cifras concretas.
- Compatibilidad con GPU de consumo: no disponible; depende del encoder y de la precision de inferencia elegida.
- Opciones de despliegue: carga directa de safetensors junto con el encoder DINOv3; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (herramientas orientadas a modelos de lenguaje).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DINOv3 ViT-L/16 linear probe (este modelo) | no disponible (solo cabeza de tarea) | no aplica | 85,65 ± 0,01 % top-1 en ImageNet-1K | DINOv3 License | Hugging Face (gatheluck) |
| Encoder base facebook/dinov3-vitl16-pretrain-lvd1689m | no disponible | no aplica | no disponible (es el backbone, no la sonda) | DINOv3 License | Hugging Face (Meta) |
| Otras sondas lineales de la misma familia DINOv3 | no disponible | no aplica | no disponible | DINOv3 License | no disponible |

No se dispone de datos suficientes para comparar con alternativas de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Solo contiene los parametros de la tarea y la documentacion; el encoder debe descargarse por separado desde el repositorio de Meta en la revision indicada, y sin el la sonda no es funcional.
- La evaluacion se limita a ImageNet-1K con imagenes de validacion ILSVRC 2012 adquiridas correctamente; el rendimiento fuera de esa distribucion no esta caracterizado.
- Al ser una sonda lineal sobre features congeladas, hereda los sesgos y los puntos ciegos del backbone DINOv3; no se documentan analisis de sesgo especificos.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de clasificaciones erroneas con alta confianza en clases visualmente ambiguas.
- La licencia DINOv3 (license: other) impone condiciones especificas; debe revisarse el fichero LICENSE y la atribucion en NOTICE antes de cualquier uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se han publicado revisiones independientes de los pesos.
- No se documentan detalles de entrenamiento (epocas, optimizador, aumentos), lo que limita la reproducibilidad completa del proceso mas alla de la carga de los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gatheluck/dinov3-vitl16-imagenet1k-linear-probe
- Encoder base: https://huggingface.co/facebook/dinov3-vitl16-pretrain-lvd1689m
- Revision concreta del encoder: https://huggingface.co/facebook/dinov3-vitl16-pretrain-lvd1689m/tree/ea8dc2863c51be0a264bab82070e3e8836b02d51
- Recursos del proyecto y del paper: https://gatheluck.github.io/VisionModelBaselines/
- ImageNet: https://www.image-net.org/
