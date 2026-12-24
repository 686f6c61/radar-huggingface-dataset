# cyttic/exp42-ctc-b1-pinkasreal-k12p-seed43

## Resumen

`exp42-ctc-b1-pinkasreal-k12p-seed43` es un modelo de reconocimiento de texto manuscrito historico basado en la arquitectura ViT con decodificacion CTC, desarrollado por el usuario `cyttic` como parte de una linea experimental ("Pinkas pilot", experimento 42). El modelo se ha entrenado desde cero (no es un finetune de un checkpoint previo) sobre 326 lineas reales procedentes de 12 paginas del corpus Pinkas, un conjunto de manuscritos hebreos historicos publicado por Rabaev, Kurar Barakat y El-Sana en Zenodo (2019, licencia CC-BY-4.0).

El objetivo concreto es la lectura automatica de lineas manuscritas del corpus Pinkas mediante un lector CTC, un problema de transcripcion de texto en imagen (HTR) con alfabeto y escritura historica. El modelo ocupa 0,3 GB en el repositorio del Hub y declara 87.279.756 parametros en los metadatos de pesos, lo que lo sitúa en la gama de lectores HTR ligeros entrenables desde cero en un solo experimento.

Su relevancia es limitada fuera del ambito de investigacion: se trata de un run experimental con semilla fija (43), sin pipeline declarado en el Hub, sin descargas ni likes, y con metricas de desarrollo todavia altas en error (CER 0,4160, WER 0,9334). Resulta util como referencia reproducible de un baseline CTC-ViT sobre Pinkas mas que como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT (Vision Transformer) con decodificacion CTC ("vit CTC reader") |
| Parametros totales | 87.279.756 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision por linea, no secuencial de texto) |
| Tipos de cuantizacion | no disponible (solo safetensors en el repo; no se publican GGUF ni cuantizaciones) |
| Idiomas soportados | no disponibles (entrenado sobre lineas manuscritas del corpus Pinkas, escritura hebrea historica) |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors (`model.safetensors`) |

## Arquitectura y entrenamiento

Se trata de un lector HTR (Handwritten Text Recognition) de tipo ViT + CTC. La imagen de una linea manuscrita se procesa con un Vision Transformer y la salida se decodifica con Connectionist Temporal Classification, de modo que el modelo aprende la alineacion entre la secuencia visual y la transcripcion sin necesidad de anotaciones a nivel de caracter. El checkpoint corresponde al run `b1_k12_s43`, entrenado "from scratch" (sin inicializar desde un backbone preentrenado) con semilla 43 y sobre 326 lineas reales extraidas de 12 paginas del corpus Pinkas.

Los datos de entrenamiento provienen del *Pinkas Dataset* (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0). No se documentan en la model card el numero de tokens, la composicion detallada del dataset, ni el uso de tecnicas de RLHF o DPO (no aplicables en un problema de transcripcion supervisada). El repositorio incluye `results.json`, `dev_predictions.tsv` y un log de entrenamiento (`train log`), que permiten reconstruir la curva de entrenamiento y las predicciones de desarrollo.

## Capacidades

- Transcripcion de lineas manuscritas (HTR) mediante decodificacion CTC greedy.
- Lectura de manuscritos del corpus Pinkas en escritura hebrea historica, segun el dominio de entrenamiento.
- Procesamiento de imagenes de linea con normalizacion por contraste: las paginas de desarrollo se evaluaron con "contrast-stretched".
- Salida de secuencia de caracteres alineada con la imagen de entrada.
- No dispone de generacion de texto libre, razonamiento, codigo, matematicas ni vision generalista: su unica tarea es la transcripcion.
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento.
- Capacidades multilingues: no disponibles; el entrenamiento se limita a las lineas del corpus Pinkas.

## Casos de uso

- Digitalizacion de manuscritos historicos del corpus Pinkas: el modelo transcribe lineas individuales de paginas escaneadas, lo que permite generar indices de texto para archivos y bibliotecas con fondos hebreos historicos.
- Baseline reproducible para investigacion en HTR: al publicarse el run completo (semilla, log de entrenamiento, predicciones de desarrollo y `results.json`), sirve como punto de partida para comparar arquitecturas ViT + CTC sobre el mismo split.
- Prototipado de pipelines de preprocesado: el modelo permite medir el impacto de tecnicas como el "contrast-stretched" sobre el CER antes de invertir en un entrenamiento a mayor escala.
- Anotacion asistida: dado su CER de desarrollo (0,4160), puede usarse como preanotador para que un paleografo corrija transcripciones, reduciendo el coste frente a la transcripcion manual completa.
- Analisis de errores por linea: el archivo `dev_predictions.tsv` permite identificar lineas problematicas y estudiar patrones de confusion del modelo en escritura historica.
- Experimentacion docente: un lector CTC de 87 M de parametros y 0,3 GB es viable para demostrar el flujo completo de entrenamiento de un modelo HTR en un entorno academico con recursos modestos.
- Filtrado y busqueda aproximada en colecciones: con las transcripciones generadas se pueden construir indices de busqueda por palabras clave sobre fondos manuscritos, aceptando el ruido de transcripcion como compromiso.

## Benchmarks y rendimiento

Metricas publicadas en la model card sobre el conjunto de desarrollo (3 paginas, 108 lineas, con estirado de contraste y decodificacion greedy):

| Metrica | Valor | Conjunto | Modo de decodificacion |
|---|---|---|---|
| CER | 0,4160 | Desarrollo (3 paginas, 108 lineas) | Greedy |
| WER | 0,9334 | Desarrollo (3 paginas, 108 lineas) | Greedy |

No se han publicado resultados de benchmarks en la informacion disponible para comparar con otros modelos en MMLU, HumanEval, GSM8K u otros estandares, que no aplican a esta tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 87,3 M de parametros en precision de 32 bits el peso ronda los 0,35 GB, y en 16 bits aproximadamente 0,17 GB, a lo que hay que sumar la activacion del ViT y los mapas de atencion sobre la imagen de linea.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente en la practica; se puede ejecutar en GPUs de consumo como GTX 1660, RTX 3060, RTX 4060 o superiores. No requiere A100 ni H100.
- Cabe en GPU de consumo: si, dado el tamano del checkpoint (0,3 GB en el repositorio).
- Opciones de despliegue: no se documentan; al ser un checkpoint safetensors de una arquitectura ViT + CTC propia, el despliegue habitual seria mediante un script de PyTorch con `transformers` o codigo de inferencia propio. No hay conversion a GGUF, Ollama ni vLLM publicada.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No hay datos de benchmarks ni de contexto para establecer una comparativa cuantitativa con alternativas de HTR (por ejemplo, modelos tipo CRNN, TrOCR o Kraken) sobre el mismo split del corpus Pinkas. Esta ficha se limita a lo publicado.

| Modelo | Parametros | Contexto | Rendimiento en Pinkas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/exp42-ctc-b1-pinkasreal-k12p-seed43 | 87.279.756 | no disponible | CER 0,4160 / WER 0,9334 en dev (greedy) | CC-BY-NC-SA-4.0 | Hugging Face, 0 descargas |
| Alternativas HTR (CRNN, TrOCR, Kraken) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento limitado: el CER de desarrollo de 0,4160 y el WER de 0,9334 indican que el modelo comete errores frecuentes a nivel de caracter y de palabra; no es apto para transcripcion sin revision humana.
- Entrenamiento desde cero sobre solo 326 lineas: la cantidad de datos es muy reducida, lo que favorece sobreajuste y una generalizacion pobre a paginas, manos o estilos fuera de las 12 paginas del experimento.
- Dominio restringido: el modelo esta especializado en lineas manuscritas del corpus Pinkas y no ofrece garantias sobre otros manuscritos historicos ni sobre texto impreso.
- Licencia no comercial: CC-BY-NC-SA-4.0 prohibe el uso comercial y exige compartir igual cualquier obra derivada, ademas de atribucion; esto limita su adopcion en productos o servicios.
- Sin pipeline declarado en el Hub ni documentacion de inferencia: habra que inspeccionar `results.json`, `dev_predictions.tsv` y el log de entrenamiento para reproducir el flujo de evaluacion.
- Riesgo de sesgo y alucinacion: al ser un modelo CTC, los errores se manifiestan como sustituciones, inserciones y deleciones de caracteres; no hay mecanismo explicito de calibracion o rechazo de predicciones de baja confianza documentado.
- Idiomas no declarados en los metadatos del Hub: la model card no especifica el conjunto exacto de idiomas o alfabetos mas alla del dominio Pinkas, por lo que el comportamiento multilingue no esta verificado.
- Ausencia de cuantizaciones publicadas: no se ofrecen pesos GGUF ni versiones reducidas, lo que puede complicar el despliegue en entornos no PyTorch.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-ctc-b1-pinkasreal-k12p-seed43
- Corpus de origen: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0); no se proporciona URL directa en la informacion disponible.
- Articulos o repositorios adicionales: no disponibles en la informacion proporcionada.
