# cyttic/exp42-crnn-real-aug-fixed100-f2k12p

## Resumen

`exp42-crnn-real-aug-fixed100-f2k12p` es un modelo OCR basado en una red convolucional recurrente (CRNN) con decodificacion CTC, entrenado por el autor `cyttic` para la lectura de texto manuscrito historico en el dominio del dataset Pinkas. No es un modelo de lenguaje generativo: se trata de un lector de lineas de texto cuya salida es una transcripcion de caracteres, por lo que su evaluacion se realiza mediante CER (Character Error Rate) y WER (Word Error Rate) en lugar de tareas de razonamiento o generacion.

El run corresponde al experimento `exp42` y al identificador `crnn_f2k12p_real_aug_fixed100_s42`. Se ha entrenado desde cero (seed 42) con 326 lineas reales de Pinkas procedentes de 12 paginas del conjunto de adaptacion, aplicando aumento de datos en tiempo de entrenamiento (`exp42_pinkas/pinkas_augment.py`) y un esquema fijo de 100 epocas, sin seleccion de modelo basada en el conjunto de validacion. El checkpoint final registra un CER de 0.1615 y un WER de 0.5195 sobre 3 paginas de desarrollo (108 lineas), con preprocesado de contraste estirado y decodificacion greedy.

Su relevancia reside en que es una linea base reproducible y trazable para OCR de manuscritos historicos con recursos limitados: el repositorio publica no solo los pesos, sino tambien `results.json`, `dev_predictions.tsv` y el log de entrenamiento, lo que permite auditar el proceso completo sin reentrenar. El modelo tiene 5.329.926 parametros y se distribuye con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 (metadatos del Hub) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (entrada nativa: imagenes de linea de texto; sin ventana de contexto en tokens) |
| Tipos de cuantizacion | no disponible (el repositorio solo publica `model.safetensors` en precision completa) |
| Idiomas soportados | no disponible; el dominio de entrenamiento es manuscrito historico del dataset Pinkas |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN clasica para reconocimiento de texto en imagen: un extractor convolucional procesa la imagen de la linea y una capa recurrente modela la secuencia resultante, que se decodifica con CTC (Connectionist Temporal Classification), evitando la necesidad de alinear caracter a caracter durante el entrenamiento. El modelo es funcionalmente independiente del conjunto alfabetico salvo por la cabeza de salida CTC, cuya dimension depende del vocabulario definido en el pipeline de entrenamiento, no documentado en la model card.

El entrenamiento parte de cero (sin inicializacion desde un backbone preentrenado, segun la expresion "finetune from scratch") con 326 lineas reales extraidas de 12 paginas de adaptacion del corpus Pinkas y seed 42. Se aplica aumento de datos en entrenamiento mediante `exp42_pinkas/pinkas_augment.py`, con la variante "A1 rotation fold 2". Se reservan 6 paginas como held-out (`pinkas:Page 112_2`, `127_2`, `131_1`, `116_2`, `105_2` y `113_1`) y 3 paginas como desarrollo (108 lineas) con contraste estirado y decodificacion greedy. El esquema de entrenamiento es fijo a 100 epocas, con el modelo final como resultado; el autor indica explicitamente que las paginas de desarrollo no intervinieron en ninguna seleccion, lo que elimina el sesgo de seleccion por checkpoint pero tambien implica que no hay ajuste de hiperparametros ni early stopping supervisado sobre validacion.

Los datos provienen del *Pinkas Dataset* (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019), publicado bajo CC-BY-4.0, un corpus de manuscritos historicos escritos a mano. La combinacion de una licencia permisiva para los datos y una licencia MIT para los pesos facilita la reutilizacion del modelo en investigacion y en productos.

## Capacidades

- Reconocimiento de texto en imagen (OCR) a nivel de linea, en manuscrito historico del dominio Pinkas.
- Transcripcion con decodificacion CTC greedy, sin modelo de lenguaje externo en el pipeline descrito.
- Aumento de datos integrado para entrenamiento (rotaciones y transformaciones segun la variante A1 rotation fold 2).
- Entrada basada en imagenes con preprocesado de contraste estirado en el protocolo de evaluacion.
- Sin soporte de tool calling / function calling (no es un modelo de lenguaje conversacional).
- Sin soporte de agentes ni razonamiento multi-paso.
- Sin capacidades multilingues documentadas.
- Sin modo de razonamiento (thinking mode), vision general o audio: la unica modalidad es imagen a texto.
- Entrenamiento de bajo coste: 5,3 M de parametros, viable en CPU y en GPU de consumo.

## Casos de uso

- Digitalizacion de registros manuscritos historicos: aplicar el modelo linea a linea sobre recortes de pagina para generar transcripciones que alimenten un buscador o un repositorio documental. Es adecuado porque el entrenamiento se ha realizado sobre el mismo dominio (Pinkas) y el checkpoint es de 5,3 M de parametros, lo que permite procesar lotes grandes de paginas en hardware modesto.
- Linea base reproducible para investigacion en OCR historico: usar el par CER 0.1615 / WER 0.5195 sobre las 3 paginas de desarrollo documentadas como referencia para comparar nuevas tecnicas de aumento o arquitecturas. El repo incluye `results.json` y `dev_predictions.tsv`, por lo que la comparacion puede hacerse error a error.
- Reentrenamiento y adaptacion a nuevos fondos documentales: con 5,3 M de parametros y entrenamiento "from scratch" documentado, es viable reentrenar el modelo sobre un corpus reducido (del orden de centenares de lineas) en un plazo corto, sirviendo como plantilla del pipeline.
- Auditoria y estudio de metodologia: el log de entrenamiento y el esquema de 100 epocas con seleccion nula sobre desarrollo permiten analizar el efecto del aumento de datos y del contraste estirado sin factores de confusion de seleccion de checkpoint.
- Integracion en pipelines OCR hibridos: combinar la salida del CRNN con un corrector lexico o un modelo de lenguaje para reducir el WER (0.5195 es alto) en transcripciones finales, manteniendo el coste computacional del componente de imagen muy bajo.
- Extraccion de metadatos en archivos eclesiasticos y registros notariales: predecir lineas de tablas y anotaciones para poblar bases de datos de nombres, fechas y lugares, usando el modelo como primer paso antes de un postprocesado estructurado.
- Despliegue en entornos con restricciones de hardware: la huella de 5,3 M de parametros permite ejecutar inferencia en CPU o en GPU de consumo integrada en aplicaciones de escritorio para archivos locales, sin depender de servicios en la nube.

## Benchmarks y rendimiento

Las unicas metricas publicadas en la informacion disponible son las del conjunto de desarrollo del autor (3 paginas, 108 lineas, contraste estirado, decodificacion greedy):

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0.1615 | Dev, 3 paginas / 108 lineas |
| WER | 0.5195 | Dev, 3 paginas / 108 lineas |

No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K u otros) ni evaluaciones sobre los 6 conjuntos held-out en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 0,1 GB para los pesos en precision completa (5.329.926 parametros en FP32 ≈ 21 MB); con activaciones y buffers de inferencia, el consumo cabe con holgura por debajo de 1 GB.
- GPU recomendadas: cualquiera con soporte CUDA funciona; no hay indicacion de que se requiera una GPU de datacenter. GTX/RTX de gama media o baja son suficientes y el cuello de botella sera la lectura y el preprocesado de imagenes, no el modelo.
- GPU de consumo: si, cabe en cualquier GPU de consumo, incluso en iGPU recientes; tambien es ejecutable en CPU.
- Opciones de despliegue: no disponibles en la informacion proporcionada, ya que el repositorio solo publica `model.safetensors` y no incluye pesos en GGUF ni configuracion de servidores de inferencia. El despliegue requerira cargar el safetensors con la arquitectura CRNN del pipeline de entrenamiento y, previsiblemente, exportar a ONNX o TorchScript para produccion.
- Latencia y throughput estimados: no disponibles; dependen del harness de inferencia y del preprocesado de imagen no publicado.

## Comparativa con modelos similares

No hay informacion en la model card sobre modelos de referencia comparables ni resultados de terceros que permitan una comparativa cuantitativa.

| Modelo | Parametros | Contexto | CER dev | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-real-aug-fixed100-f2k12p | 5.329.926 | no dispon. | 0.1615 | MIT | repositorio publico, 0 descargas |
| Alternativas de OCR historico de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Conjunto de entrenamiento muy reducido: 326 lineas reales de 12 paginas; la generalizacion a otras manos, fondos o formatos no esta documentada.
- WER de 0.5195 sobre desarrollo: aproximadamente la mitad de las palabras contienen al menos un error, por lo que la salida bruta no es apta como transcripcion final sin postprocesado o revision humana.
- Sin seleccion de checkpoint por validacion ("fixed schedule", "the dev pages chose nothing"): el modelo final no es necesariamente el optimo del run; el CER 0.1615 corresponde al checkpoint fijo de la epoca 100.
- Entrenamiento "from scratch" sin backbone preentrenado: el rendimiento con tan pocas lineas puede ser inferior al de un modelo preentrenado y refinado, aunque el autor no aporta esa comparacion.
- Idiomas no declarados: la model card no indica el alfabeto ni el idioma del manuscrito; la salida CTC depende de un vocabulario no publicado, por lo que no se puede asumir cobertura de caracteres fuera del corpus de entrenamiento.
- Licencia de datos con atribucion: los pesos son MIT, pero el dataset Pinkas fuente es CC-BY-4.0 y exige reconocimiento (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019) en trabajos derivados.
- Riesgo de alucinacion: al ser un transcritor CTC, no hay generacion de texto libre, pero si puede producir caracteres espurios en regiones de ruido o eliminar signos diacriticos; no hay mecanismo de confianza documentado.
- Riesgo de sobreajuste a las paginas del corpus Pinkas y a la variante de aumento "A1 rotation fold 2"; el preprocesado de contraste estirado que afecta al CER de desarrollo debe replicarse en produccion.
- Paquete de inferencia ausente: el repositorio no incluye codigo de carga, tokenizador ni vocabulary; su uso requiere reimplementar el pipeline.
- Metadatos incompletos en el Hub: 0 descargas, 0 likes y tamano de repo reportado de 0.0 GB, lo que sugiere un artefacto de muy reciente publicacion sin validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-aug-fixed100-f2k12p
- Dataset Pinkas: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0); URL concreta no disponible en la informacion proporcionada.
- Paper asociado: no disponible.
- Repositorio de codigo del proyecto (`exp42_pinkas/pinkas_augment.py`): referenciado en la model card, URL no disponible.
- Demo: no disponible.
