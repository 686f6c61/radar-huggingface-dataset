# delvek/versalit-snn-pistas

## Resumen

Versalit SNN-Pistas es un clasificador binario de imagenes de satelite desarrollado por Delvek de Sousa (ingeniero de IA y investigador de la UFPA) bajo el sello Versalit. El modelo responde a una pregunta concreta: si un recorte de 128x128 pixeles de Sentinel-2 a 10 m contiene o no una pista de aterrizaje. Su proposito es servir como etapa de triaje de bajo consumo para localizar pistas de aterrizaje no registradas en la Amazonia Legal, cruzando despues los candidatos con el registro de aerodromos de la ANAC.

Tecnicamente es una red neuronal de pulsos (SNN) convolucional implementada en snnTorch, con neuronas LIF (leaky integrate-and-fire) cuyo vazamiento y umbral son parametros aprendidos, y un bucle temporal de T=4 pasos. Con 1.173.777 parametros y una topologia convolucional clasica de cuatro bloques, se posiciona como una alternativa de bajo coste energetico estimado (840 microjulios por recorte en CMOS de 45 nm) frente a CNN convencionales de la misma forma.

Su relevancia actual es doble: por un lado, demuestra que las SNN pueden alcanzar ROC-AUC competitivos (0,923) en teledeteccion con datos publicos; por otro, su enfoque de particion espacial por bloques de 1x1 grado evita la fuga de informacion geografica, un problema habitual en benchmarks de vision por satelite.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN de pulsos (SNN) con neuronas LIF de vazamiento y umbral aprendidos, snnTorch, T=4 pasos temporales |
| Parametros totales | 1.173.777 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificacion de imagen; entrada fija de 128x128 px, 4 bandas) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | pt, en (documentacion y etiquetas; la tarea es visual) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, PyTorch |

## Arquitectura y entrenamiento

La red recibe un tensor de 4x128x128 (bandas B02, B03, B04 y B08 de Sentinel-2 L2A, con reflectancia normalizada como (DN-1000)/10000) y lo presenta cuatro veces consecutivas. La primera capa procesa reflectancia continua; a partir de ahi, todas las capas intercambian pulsos binarios. La topologia consta de cuatro bloques, cada uno con dos convoluciones 3x3 seguidas de batch normalization y neurona LIF, mas max pooling: 32, 64, 128 y 256 canales respectivamente. La salida pasa por un promedio espacial, una capa fully connected de una unidad, el promedio de los logits en los cuatro pasos y una sigmoide final.

La innovacion clave es que cada neurona LIF aprende su propio factor de vazamiento (beta) y su propio umbral, con gradiente sustituto arctan. Segun la model card, esto elevo el ROC-AUC de test de 0,875 (LIF fijo, entrenamiento en bf16) a 0,914, y el entrenamiento en fp32 lo llevo hasta 0,923, reduciendo ademas la tasa de disparo y la energia estimada de 988 a 840 microjulios. Los datos de entrenamiento combinan el mapeo de pistas de MapBiomas v2.1, puntos de pistas ilegales de 2021 de NYT/The Intercept via Earth Genome, el registro de aerodromos de la ANAC y imagenes Sentinel-2 L2A de la estacion seca de 2024. Los negativos son puntos aleatorios a mas de 2 km de cualquier pista, mas negativos vecinos a 3-8 km. La particion train/val/test se hace por bloques de 1x1 grado sin solapamiento; el recorte de entrenamiento mas cercano a uno de test esta a 2,6 km. No se redistribuyen ni rotulos ni imagenes, solo los dos recortes de demo.

## Capacidades

- Clasificacion binaria de recortes Sentinel-2: presencia o ausencia de pista de aterrizaje.
- Procesamiento de imagenes multiespectrales de cuatro bandas (visible e infrarrojo cercano) a 10 m de resolucion.
- Inferencia con bajo coste energetico estimado gracias al regimen de pulsos dispersos.
- Deteccion de pistas tanto registradas como no registradas en el catalogo de la ANAC.
- Funcionamiento como etapa de triaje en pipelines de teledeteccion a gran escala.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de capacidades de generacion de texto, codigo, matematicas, vision general, audio ni modo de pensamiento.
- Capacidades multilingues limitadas a documentacion en portugues e ingles; la tarea no es linguistica.

## Casos de uso

- Triaje de pistas no registradas en la Amazonia: el modelo actua como primer filtro sobre mosaicos Sentinel-2 para priorizar recortes candidatos antes de la revision humana y el cruce con el registro de la ANAC. Es adecuado porque su coste computacional y energetico estimado permite procesar grandes volumenes de teselas.
- Monitorizacion medioambiental y de cumplimiento: organizaciones de fiscalizacion pueden integrar el clasificador en pipelines periodicos que comparen la estacion seca de distintos anos y detecten nuevas pistas.
- Investigacion en teledeteccion: sirve como linea base reproducible para comparar arquitecturas SNN frente a CNN convencionales en tareas de deteccion de infraestructuras.
- Despliegue en entornos con recursos limitados: su tamano de 1,17 M de parametros y su regimen de pulsos lo hacen apto para hardware neuromorfico o plataformas de borde, donde una CNN equivalente consumiria mas energia estimada.
- Educacion y divulgacion sobre SNN: el repositorio incluye codigo de descarga de datos y recortes de demo, lo que facilita reproducir el entrenamiento y la evaluacion en cursos o talleres.
- Auditoria de datasets de teledeteccion: la particion espacial por bloques de 1x1 grado puede reutilizarse como metodologia para detectar fuga de informacion en otros benchmarks de vision por satelite.
- Analisis de riesgo en seguros o planificacion territorial: identificar infraestructura aerea no declarada en zonas remotas como senal de actividad economica informal.

## Benchmarks y rendimiento

Los datos proceden de la model card; el conjunto de test tiene 3.504 recortes (686 con pista) en bloques geograficos nunca vistos en entrenamiento. El checkpoint publicado (epoca 43) y el umbral 0,32 se eligieron sin consultar el test.

| Modelo | Parametros | ROC-AUC | PR-AUC | F1 | Energia estimada |
|---|---|---|---|---|---|
| Esta SNN (T=4) | 1,17 M | 0,923 | 0,796 | 0,721 | 840 microjulios |
| CNN de misma topologia | 1,17 M | 0,948 | 0,869 | no disponible en el extracto | no disponible |
| MobileNetV3-Small | no disponible | 0,945 | no disponible | no disponible | no disponible |

En el umbral 0,32, la SNN obtiene precision 0,723 y recall 0,719. La model card advierte que las cifras de energia son estimaciones analiticas basadas en el coste de Horowitz (ISSCC 2014) para CMOS de 45 nm (4,6 pJ por multiplicacion-acumulacion y 0,9 pJ por acumulacion), no mediciones reales.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 dado el tamano del modelo (1,17 M de parametros, unos 4,7 MB de pesos); el cuello de botella es el lote de imagenes, no los pesos.
- GPU recomendadas: cualquier GPU moderna con al menos 4 GB de VRAM; una RTX 3060 o superior es suficiente. Para procesamiento masivo, A100 o H100 permiten lotes grandes y mayor throughput.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer desde una GTX 1650 en adelante, e incluso en CPU para inferencia puntual (la model card indica que en CPU las probabilidades cambian en la tercera cifra decimal).
- Opciones de despliegue: PyTorch nativo y snnTorch son los soportes principales; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que estan orientados a modelos de lenguaje. Para servir el modelo conviene un servicio HTTP propio con TorchServe o FastAPI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; la energia estimada por recorte es de 840 microjulios en CMOS de 45 nm.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | ROC-AUC | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Versalit SNN-Pistas | 1,17 M | 128x128 px, 4 bandas | 0,923 | Apache-2.0 | Hugging Face |
| CNN de misma topologia (referencia del autor) | 1,17 M | 128x128 px, 4 bandas | 0,948 | no disponible | no disponible como modelo publicado |
| MobileNetV3-Small (referencia del autor) | no disponible | 128x128 px, 4 bandas | 0,945 | no disponible | no disponible como checkpoint especifico |

La SNN es menos precisa que sus dos referencias (0,923 frente a 0,948 y 0,945) pero ofrece un coste energetico estimado menor. No se dispone de informacion sobre otros modelos publicos especificos de deteccion de pistas de aterrizaje con los que comparar directamente.

## Limitaciones y advertencias

- Precision inferior a las alternativas CNN y MobileNetV3-Small del propio autor; el ROC-AUC de 0,923 es el mejor de la SNN, no del conjunto de modelos evaluados.
- Las cifras de energia son estimaciones analiticas, no mediciones en hardware neuromorfico real; no deben citarse como consumo verificado.
- El modelo es una ayuda de triaje, no evidencia de ilegalidad: la model card lo advierte explicitamente. Cualquier conclusion sobre pistas no registradas requiere verificacion humana y cruce con registros oficiales.
- Entrenado solo con datos de la Amazonia Legal y la estacion seca de 2024; el rendimiento fuera de esa region, estacion o ano no esta documentado y probablemente se degrade.
- Dependencia de la resolucion de 10 m y de las cuatro bandas de Sentinel-2; no funciona con otras fuentes de imagen sin reentrenamiento.
- Posible sesgo derivado de las fuentes de rotulos: MapBiomas y el conjunto de NYT/The Intercept pueden infrarrepresentar ciertos tipos de pista o regiones.
- Riesgo de falsos positivos en elementos lineales artificiales (carreteras, cortafuegos, canales) que compartan morfologia con una pista.
- Licencia Apache-2.0 permite uso comercial, pero las imagenes Sentinel-2 requieren atribucion a Copernicus y los datos de MapBiomas estan bajo CC BY-SA, lo que puede afectar a obras derivadas del dataset.
- El repositorio no redistribuye imagenes ni rotulos; reproducir el entrenamiento exige descargar las fuentes originales.
- No se han publicado resultados de benchmarks estandar de vision (ImageNet, etc.) en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/delvek/versalit-snn-pistas
- Pagina del modelo en Versalit: https://versalit.ia.br/modelos/snn-pistas.html
- MapBiomas: https://brasil.mapbiomas.org
- Earth Genome: https://www.earthgenome.org
- ANAC (registro de aerodromos): https://www.gov.br/anac
- Copernicus Sentinel-2: no disponible en la informacion proporcionada
