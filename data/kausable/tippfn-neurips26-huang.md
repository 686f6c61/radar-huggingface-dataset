# kausable/tippfn-neurips26-huang

## Resumen

Huang et al. rate-induced tipping CNN, TipPFN baseline checkpoint es un modelo convolucional 2-D univariante disenado para clasificar series temporales segun la presencia de tipping inducido por tasa (rate-induced tipping, R-tipping), un fenomeno por el cual un sistema dinamico cruza un umbral critico no por cambiar sus parametros de forma estatica, sino por hacerlo a una velocidad superior a la que el sistema puede seguir. Los autores originales del metodo son Yu Huang, Sebastian Bathiany, Peter Ashwin y Niklas Boers, que lo publicaron en *Nature Machine Intelligence* en 2024; el checkpoint concreto alojado en Hugging Face fue entrenado por Juan Nathaniel como linea base del articulo de NeurIPS 2026 *In-context learning to predict critical transitions in dynamical systems* (arXiv 2605.12308).

El modelo recibe una serie univariante de 680 pasos, sin detrending ni escalado, y devuelve la probabilidad de que la serie corresponda a un evento de R-tipping frente a la clase nula. Su arquitectura es deliberadamente pequena: dos capas convolucionales 2-D con 128 filtros, kernel 3 x 1, activacion tanh y max pooling 3 x 1, seguidas de dropout 0.4 y una capa lineal de dos clases. No es un modelo de lenguaje ni un transformer generativo: es un clasificador binario de senales.

Es relevante ahora porque el articulo de NeurIPS 2026 propone TipPFN, un enfoque de in-context learning para predecir transiciones criticas, y necesita lineas base reproducibles. Los autores originales publicaron codigo y datos (Zenodo 13939234) pero no pesos entrenados; este checkpoint cubre ese hueco y permite reproducir la columna de Huang et al. en la Tabla 1 del articulo. Su utilidad practica esta en la deteccion temprana de senales de alerta en sistemas climaticos, ecologicos y epidemiologicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN 2-D univariante: dos convoluciones (128 filtros, kernel 3 x 1, tanh, max pooling 3 x 1), dropout 0.4, capa lineal a 2 clases |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de 680 pasos temporales (series mas largas se recortan a los ultimos 680; series mas cortas se remuestrean linealmente a 680) |
| Tipos de cuantizacion | no disponible; checkpoint PyTorch en precision de entrenamiento |
| Idiomas soportados | no aplica (modelo numerico sobre series temporales) |
| Licencia | CC BY 4.0 |
| Formato de pesos | PyTorch (`best_model.pt` con `model_state_dict`, `config`, `history`, etiquetas y fuente de datos; checksums en `SHA256SUMS`) |

## Arquitectura y entrenamiento

La red es una CNN pequena que trata la serie de 680 pasos como una senal 2-D (probablemente 1 x 680 o similar segun la implementacion del port). Las dos capas convolucionales con 128 filtros y kernel 3 x 1 actuan como extractores de patrones locales de la dinamica temporal, el max pooling reduce la resolucion, el dropout 0.4 regulariza y la capa lineal final proyecta a dos logits: clase 0 = rate-induced tipping, clase 1 = null. La puntuacion usada en el articulo es `prob_tip`, la probabilidad softmax de la clase 0.

El entrenamiento se realizo con un port a PyTorch del notebook original de Keras (`DLmodel_for_Saddle_Node_System.ipynb`) sobre el fichero `largesample_case1data.mat` del registro Zenodo, correspondiente al sistema saddle-node de Huang et al. El split sigue el notebook con semillas de shuffle 20 y 10: 97.200 series de entrenamiento, 10.800 de validacion y 12.000 de test, todas de 680 pasos. Se uso SGD con batch 128 y learning rate 0.01, hasta 500 epocas con early stopping sobre la perdida de validacion (paciencia 10); el entrenamiento se detuvo en la epoca 110 y se conservaron los pesos de la epoca 99, la de menor perdida de validacion. La precision de estos pesos en el split de test retenido es 0.851.

No hay innovaciones arquitectonicas respecto al trabajo original: la contribucion del checkpoint es la reimplementacion en PyTorch y el entrenamiento efectivo de unos pesos que el repositorio upstream no publica. El modelo se entreno exclusivamente sobre el sistema saddle-node de Huang et al.; cualquier evaluacion sobre otros sistemas es transferencia.

## Capacidades

- Clasificacion binaria de series temporales univariantes en dos clases: rate-induced tipping (clase 0) y null (clase 1).
- Deteccion de senales de alerta temprana asociadas a transiciones criticas inducidas por tasa.
- Salida calibrada como probabilidad (`prob_tip`) mediante softmax, apta para umbralizar o rankear.
- Manejo de series de longitud arbitraria mediante remuestreo lineal a 680 pasos o recorte a los ultimos 680.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues: no procesa texto.
- No dispone de modo thinking, vision ni audio.
- No es un modelo generativo: no produce texto ni secuencias, solo una probabilidad por serie.

## Casos de uso

- Monitorizacion climatica: aplicar el modelo a series de temperatura oceanica o circulacion (por ejemplo, indices relacionados con AMOC) para obtener una probabilidad de transicion abrupta inducida por tasa y activar alertas cuando `prob_tip` supere un umbral. El modelo esta pensado para series de 680 pasos, adecuado para ventanas de observacion de escala estacional o anual.
- Ecologia y dinamica de poblaciones: clasificar series de abundancia (por ejemplo, de *Daphnia* o de poblaciones explotadas) para detectar colapsos inducidos por cambios rapidos de presion ambiental; el modelo admite series crudas sin detrending ni escalado.
- Epidemiologia: analizar series de incidencia o de parametros de modelos compartimentales (tipo SEIR) para identificar regimenes donde una intervencion rapida empuja al sistema mas alla de un punto de no retorno.
- Investigacion en sistemas dinamicos: usar el checkpoint como linea base reproducible en experimentos de prediccion de transiciones criticas, comparando contra metodos de in-context learning como TipPFN con el mismo protocolo de evaluacion del repositorio.
- Deteccion temprana en series industriales o de sensores: clasificar lecturas de sensores univariantes (temperatura, presion, vibracion) en busca de patrones de R-tipping y disparar mantenimiento preventivo antes de un fallo catastrofico.
- Validacion y benchmark de nuevos metodos: al estar integrado en `scripts/evaluate.py --baselines huang`, sirve para anadir automaticamente la puntuacion de Huang et al. a cualquier ejecucion de evaluacion del proyecto TipPFN.
- Docencia y replicacion: permite reproducir la Tabla 1 del articulo de NeurIPS 2026 sin reentrenar la linea base, con un unico fichero de pesos y checksum verificado.

## Benchmarks y rendimiento

Resultados de la columna Huang et al. de la Tabla 1 del articulo (AUROC medio balanceado por clase sobre lead times, ventana 64; en *Daphnia* se usa la mejor ventana por lead time). La linea base ignora los episodios de contexto.

| Dataset | AUROC |
|---|---|
| B-Fold | 0.462 |
| B-Hopf | 0.496 |
| B-Trans. | 0.453 |
| B-Harv. | 0.873 |
| B-RM TC | 0.604 |
| B-RM Hopf | 0.484 |
| B-SEIRx | 0.507 |
| B-AMOC | 0.509 |
| R-Bautin | 0.538 |
| R-SN | 0.273 |
| R-Compost | 0.678 |
| R-AMOC | 0.712 |
| TAC | 0.522 |
| DaphExt | 0.404 |

Precision en el split de test del sistema saddle-node de entrenamiento: 0.851. El resto de filas corresponden a transferencia a sistemas no vistos durante el entrenamiento, con AUROC cercano al azar (0.5) en la mayoria de casos y por debajo del azar en R-SN (0.273) y DaphExt (0.404).

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; una CNN de dos capas convolucionales con 128 filtros cabe holgadamente en menos de 1 GB de VRAM, aunque el tamano exacto de parametros no esta disponible en la informacion proporcionada.
- GPU recomendadas: cualquier GPU moderna es suficiente; no se requiere A100 ni H100. Una RTX 4090, RTX 3090 o incluso una GPU de portatil son mas que suficientes.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer con al menos 1-2 GB de VRAM; tambien puede ejecutarse en CPU para inferencia por lotes.
- Opciones de despliegue: PyTorch nativo (carga directa con `torch.load(path, weights_only=True)["model_state_dict"]` en `tippfn.baselines.huang.build_model()`), o mediante el paquete `tippfn` y la variable de entorno `TIPPFN_HUANG_CHECKPOINT`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano de la red se espera un throughput alto en GPU y aceptable en CPU por lotes.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Huang et al. (este checkpoint) | CNN 2-D supervisada | no disponible | 680 pasos | AUROC 0.851 de precision en test saddle-node; AUROC variable en transferencia (0.273-0.873) | CC BY 4.0 | Pesos en Hugging Face |
| TipPFN (Sevinchan et al., 2026) | Prior-fitted network con in-context learning | no disponible | episodios de contexto | Columna TipPFN de la Tabla 1 del articulo (no reproducida aqui) | no disponible | Pesos en Hugging Face (`kausable/tippfn-neurips26`) |
| Huang et al. original (Keras) | CNN 2-D supervisada | no disponible | 680 pasos | Mismo diseno; sin pesos publicados por los autores | CC BY 4.0 (codigo y datos) | Solo codigo y datos en Zenodo 13939234 |

La comparativa se limita a estos tres porque no se dispone de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente sobre el sistema saddle-node de Huang et al.; el rendimiento en otros sistemas es transferencia y cae cerca del azar en la mayoria de datasets (AUROC 0.453-0.604 en varios B-* y R-*), con casos peores que el azar (R-SN 0.273, DaphExt 0.404).
- La linea base ignora los episodios de contexto, por lo que no aprovecha informacion historica mas alla de la ventana de 680 pasos.
- La ventana de entrada es fija: series mas largas se recortan a los ultimos 680 pasos y series mas cortas se remuestrean linealmente, lo que puede distorsionar la dinamica original.
- No se documentan sesgos conocidos ni riesgos de alucinacion en el sentido de modelos generativos, pero al ser un clasificador binario puede producir falsos positivos y falsos negativos con impacto directo en alertas tempranas.
- La licencia CC BY 4.0 permite uso comercial con atribucion, pero exige creditar a Huang et al. (modelo y datos) y a Juan Nathaniel (entrenamiento del checkpoint).
- El checkpoint no lo publican los autores originales; es una reimplementacion en PyTorch (el original usa Keras), por lo que pequenas diferencias numericas respecto al notebook son posibles.
- No apto para produccion como sistema de alerta unico sin validacion especifica en el dominio de interes y sin umbral calibrado sobre datos locales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso comunitario ni de validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kausable/tippfn-neurips26-huang
- Paper del checkpoint (NeurIPS 2026): https://arxiv.org/abs/2605.12308
- Repositorio de codigo: https://github.com/kausable/tippfn-neurips26
- Model card de TipPFN: https://huggingface.co/kausable/tippfn-neurips26
- Dataset de evaluacion: https://huggingface.co/datasets/kausable/tippfn-neurips26-eval
- Paper original de Huang et al. (2024), Nature Machine Intelligence: https://doi.org/10.1038/s42256-024-00937-0
- Codigo y datos originales (Zenodo): https://doi.org/10.5281/zenodo.13939234
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
