# ChitrankDixit/indian-raga-intelligence

## Resumen

Indian Raga Intelligence es un conjunto de checkpoints de clasificacion de audio entrenados para reconocer 10 ragas de la musica clasica indostani (Bageshree, Bhairav, Bhairavi, Bhoopali, DarbariKanada, Deshkar, Kafi, Malkauns, Todi y Yaman) y para analizar similitud melodica entre generos. Lo desarrolla ChitrankDixit y se publica en Hugging Face bajo licencia MIT, con la libreria PyTorch y dependencias de scikit-learn y joblib.

El paquete no contiene un unico modelo grande, sino seis checkpoints de entre 0,14 MB y 2,23 MB que cubren enfoques complementarios: un SVM sobre caracteristicas musicales tonicorelativas, una cabeza MLP sobre embeddings congelados de MERT-v1-95M, un clasificador hibrido de fusion tardia, y dos clasificadores de secuencia (BiLSTM y Transformer) sobre tokens de swara. El objetivo es resolver un problema de music information retrieval poco cubierto por modelos generalistas: distinguir ragas que comparten escala pero difieren en fraseo melodic o (pakad) y en el centro tonal (Sa).

Es relevante ahora porque demuestra una via de bajo coste computacional para tareas de analisis musical especializado: el checkpoint mas ligero corre en CPU con unos 400 MB de RAM y sin descargar el backbone MERT, mientras que las variantes hibridas incorporan invariancia al tono mediante normalizacion relativa al Shadja.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto heterogeneo: SVM RBF, MLP sobre MERT-v1-95M congelado, MLP de fusion tardia, BiLSTM y Transformer de secuencia |
| Parametros totales | No disponible (size de checkpoints: 0,14 MB SVM, 2,23 MB BiLSTM, 0,85 MB fusion tardia, 1,65 MB cabeza MERT, 2,09 MB Transformer; el backbone MERT-v1-95M es de 95M y se usa congelado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (MERT procesa segmentos de 10 s a 24 kHz) |
| Tipos de cuantizacion | No disponible (no se publican pesos cuantizados; los `.pt` son checkpoints PyTorch en precision estandar y el SVM se serializa en joblib) |
| Idiomas soportados | No disponible para texto; el modelo opera sobre audio musical y su etiquetado esta en ingles |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`) y joblib (`.joblib`) |

## Arquitectura y entrenamiento

El sistema integra cinco enfoques. El modo baseline extrae un vector de 35 caracteristicas normalizadas respecto al tono (12 dimensiones de distribucion de clase de altura, 12 de chroma CQT, 7 de espectro y dinamica y 4 de saliencia melodica y proporcion de voz sonora), escala con StandardScaler y clasifica con un SVC de kernel RBF. La variante MERT usa el backbone `m-a-p/MERT-v1-95M` congelado y un pooling temporal `mean_max_concat` de 1536 dimensiones, seguido de una cabeza `LayerNorm -> Linear(1536, 128) -> GELU -> Dropout(0.2) -> Linear(128, 10)`. La fusion tardia combina las 35 caracteristicas musicales con los 1536 embeddings MERT mediante una MLP de 192 a 96 a 10 neuronas. Los dos clasificadores de secuencia (BiLSTM y Transformer) se entrenan sobre tokens de swara y contornos de altura relativa al tono para modelar el phrasing y las transiciones melodicas.

El entrenamiento se evalua sobre el dataset `neerajaabhyankar/hindustani-raag-small` con una particion de 360 clips de entrenamiento y 30 de test, separando por grupo de grabacion o fuente. No se documentan en la informacion disponible el numero de tokens de audio ni si hubo tecnicas de RLHF o DPO; al ser un modelo de clasificacion, estas no aplican. Entre las innovaciones destacables estan la normalizacion tonal explicita respecto al Shadja y la estimacion de tono concertado por consenso multiparte (`estimate_audio_tonic`), que reporta `tonic_source` y `tonic_is_ground_truth` para distinguir tono proporcionado, consensuado o de pase unico.

## Capacidades

- Clasificacion de audio en 10 clases de raga indostani.
- Analisis de similitud melodica entre generos mediante afinidad de Bhattacharyya frente a centroides empiricos de raga.
- Abstencion calibrada en audio sin tono o atonal (flatitud espectral > 0,15, proporcion de voz sonora < 0,15, puntuacion maxima < 0,40).
- Desambiguacion de ragas con la misma escala (por ejemplo, Bhoopali frente a Deshkar) combinando contornos continuos de f0, transiciones de swara de 12x12 y emparejamiento DTW de pakad.
- Seguimiento de tala y laya (ciclo theka) y exportacion a MIDI o notacion cuando se ejecuta dentro de la aplicacion completa con FastAPI.
- Modos de inferencia seleccionables segun coste computacional: CPU rapida sin MERT, transferencia con MERT congelado o fusion tardia de maximo rendimiento declarado.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible (no es un modelo de lenguaje).

## Casos de uso

- Clasificacion rapida de grabaciones de raga en servidores sin GPU: el checkpoint `baseline_svm.joblib` funciona en CPU con unos 400 MB de RAM y sin descargar MERT, por lo que encaja en un microservicio ligero de la app FastAPI.
- Anotacion y etiquetado asistido de corpus musicales: el modo de fusion tardia puede preetiquetar clips de un archivo de radio publica o de colecciones universitarias para revisarlas despues manualmente, reduciendo la carga de expertos en musicologia.
- Desambiguacion de ragas homoescalares en herramientas educativas: usando el modo de analisis de pakad y transiciones de swara, un dashboard puede distinguir Bhoopali de Deshkar mostrando el razonamiento sobre el contorno de f0.
- Automatizacion de busqueda y recomendacion musical: comparando el centroide de raga del query con los del catalogo mediante afinidad de Bhattacharyya, un sistema de streaming puede recuperar piezas tonalmente proximas incluso de otros generos.
- Filtrado de audio no musical o atonal en pipelines de ingestion: la abstencion calibrada por flatitud espectral y proporcion de voz evita clasificar erroneamente silencios, percusion o ruido.
- Herramienta de transcripcion para practica: el seguimiento de tala y la exportacion a MIDI o notacion dentro de la aplicacion completa sirven de apoyo a estudiantes de musica clasica indostani que quieran revisar el ciclo theka de una grabacion.
- Investigacion en MIR comparada: el conjunto de cinco enfoques permite reproducir experimentos de ablacion entre caracteristicas artesanales y embeddings autosupervisados en el mismo corpus y particion.

## Benchmarks y rendimiento

Evaluacion canonica multi-semilla (semillas 42, 123 y 999) sobre un corpus de 390 clips, con 360 de entrenamiento y 30 de test:

| Modelo | Macro-F1 (media ± SD) | Accuracy (media ± SD) | Notas |
|---|---|---|---|
| Regresion logistica | 0,5400 ± 0,0000 | 0,5333 ± 0,0000 | 35 caracteristicas artesanales |
| Hibrido pitch + MERT | 0,4902 ± 0,0469 | 0,4889 ± 0,0567 | 35 musicales + 1536 MERT, 25 epocas |
| SVM artesanal | 0,4086 ± 0,0000 | 0,4333 ± 0,0000 | RBF SVC, C=10 |
| Random Forest | 0,3540 ± 0,0168 | 0,3556 ± 0,0157 | 100 arboles, profundidad maxima 12 |
| Cabeza MERT congelada | 0,2671 ± 0,0328 | 0,3667 ± 0,0272 | MERT-v1-95M, 25 epocas |

Benchmark con aislamiento de interprete sobre Saraga 1.5 Hindustani (licencia CC BY-NC-SA 4.0, validacion 9-Fold LOAO, 19 ragas, 49 pistas, 9 artistas no vistos, ventanas interiores de 6 x 30 s):

| Modo de tono | Error mediano / medio (cents) | Dentro de ±25 cents | Concert Soft Macro-F1 | Accuracy | Clip Top-3 |
|---|---|---|---|---|---|
| auto_tonic (por ventana) | 4,88 / 107,38 | 70,1 % | 0,1195 | 0,2449 | no disponible |
| consensus_tonic (multiventana) | 2,15 / 57,94 | 83,7 % | 0,2148 | 0,3061 | 0,4626 |
| oracle_ctonic | no disponible | no disponible | 0,2905 | 0,3878 | 0,5102 |

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para cualquiera de los checkpoints publicados; en CPU el modo SVM requiere unos 400 MB de RAM.
- La cabeza MERT y los modos con fusion tardia necesitan cargar el backbone MERT-v1-95M congelado (95 millones de parametros), lo que anade aproximadamente 0,4 a 0,8 GB en fp16 o fp32.
- GPU recomendadas: cualquiera con al menos 2 GB de VRAM basta, incluidas GTX 1650, RTX 3050 o integradas de portatiles con memoria compartida; para produccion con procesamiento por lotes, T4 o L4 son opciones sobradas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna, y el modo baseline ni siquiera la necesita.
- Opciones de despliegue: inferencia directa con PyTorch (`torch.load`) y joblib para el SVM; la aplicacion completa expone un dashboard FastAPI con los modulos DSP y de secuencia. No se mencionan integraciones con vLLM, TGI, llama.cpp ni Ollama, que no aplican a este tipo de modelo.
- Latencia y throughput: no se publican cifras medidas; la model card solo indica que el modo baseline es de CPU rapida y que MERT procesa segmentos de 10 s a 24 kHz.

## Comparativa con modelos similares

| Modelo | Enfoque | Clases | Contexto / entrada | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Indian Raga Intelligence | Conjunto SVM, MLP, BiLSTM, Transformer y fusion con MERT | 10 ragas indostani | Segmentos de 10 s a 24 kHz | Macro-F1 0,49 a 0,54 en el corpus propio; 0,21 a 0,29 en Saraga | MIT | Hugging Face (0 descargas, 0 likes) |
| MERT-v1-95M | Backbone autosupervisado de audio musical | Generico | Segmentos de audio de 24 kHz | No aplica por si solo a clasificacion de raga | No disponible en la informacion | Hugging Face (`m-a-p/MERT-v1-95M`) |
| Otros sistemas de reconocimiento de raga | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No consta en la informacion proporcionada ningun modelo publicado comparable especificamente en reconocimiento de raga indostani de 10 clases, por lo que la comparativa se limita al backbone subyacente y a la advertencia de que los resultados del autor no son trasladables a otros conjuntos sin reentrenamiento.

## Limitaciones y advertencias

- Los resultados multi-semilla son modestos: el mejor modelo alcanza Macro-F1 de 0,5400 en un conjunto de test de 30 clips, lo que indica alta varianza estadistica.
- En el benchmark independiente con artistas no vistos (Saraga 1.5), el mejor modo obtiene Concert Soft Macro-F1 de 0,2148 y accuracy de 0,3061; el rendimiento cae drasticamente al cambiar de interprete y de condiciones de grabacion.
- El dataset fuente carece de metadatos de interprete, por lo que el aislamiento a nivel de artista esta marcado como `not_verifiable`; parte del rendimiento reportado puede reflejar memoria de sesion de grabacion o de interprete.
- Los valores historicos de una sola semilla (seed=42: hibrido 0,7400 F1, SVM 0,6067 F1, MERT 0,3440 F1) no son comparables con la evaluacion multi-semilla y no deben citarse como rendimiento esperado.
- MERT por si solo no esta normalizado respecto al tono; ragas identicas cantadas o tocadas en distintos Sa se agrupan por separado, por lo que la cabeza MERT congelada rinde peor que caracteristicas artesanales.
- El error de estimacion de tono en modo automatico por ventana es alto (media de 107,38 cents), lo que degrada la clasificacion; el consenso multiventana reduce el error medio a 57,94 cents, pero sigue lejos de un tono de referencia.
- El ruido, la percusion y el audio atonal pueden provocar abstención o clasificacion erratica segun los umbrales configurados de flatitud espectral y proporcion de voz.
- La licencia MIT del repositorio no cubre el dataset Saraga 1.5 (CC BY-NC-SA 4.0); cualquier uso derivado de esas evaluaciones con fines comerciales debe revisarse.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia comunitaria de produccion, y la documentacion de instalacion esta truncada en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/ChitrankDixit/indian-raga-intelligence
- Repositorio del dataset: https://huggingface.co/datasets/neerajaabhyankar/hindustani-raag-small
- Backbone MERT-v1-95M: https://huggingface.co/m-a-p/MERT-v1-95M
