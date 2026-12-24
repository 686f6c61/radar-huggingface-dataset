# cyttic/exp42-crnn-p3augft-aug-k1p-seed43

## Resumen

`exp42-crnn-p3augft-aug-k1p-seed43` es un modelo de reconocimiento de texto en linea (lector CTC) basado en redes neuronales recurrentes convolucionales (CRNN), desarrollado por el usuario `cyttic` dentro de su serie de experimentos "Pinkas pilot" (exp42). El modelo se obtiene mediante ajuste fino (finetune) del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k1p-llmgen-50k`, con semilla 43 y sobre un conjunto de 12 lineas reales del corpus Pinkas repartidas en una pagina de adaptacion.

El problema que aborda es el reconocimiento automatico de escritura manuscrita historica sobre documentos del corpus Pinkas (manuscritos de la comunidad judia de la Europa moderna), un dominio de documentos historicos con datos limitados y alta variabilidad grafemica. Su relevancia es acotada: se trata de un artefacto de investigacion reproducible con muy pocos datos de adaptacion (12 lineas), mas que un modelo de proposito general.

El modelo registra 5.329.926 parametros y se publica en formato `safetensors`. Su rendimiento en el conjunto de desarrollo citado por el autor es CER 0.4250 y WER 0.9460 (3 paginas, 108 lineas, decodificacion greedy), lo que indica una tasa de error elevada y un uso experimental o de comparacion baseline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con cabecera CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no procede (no es MoE) |
| Longitud de contexto | no disponible (modelo de lectura linea a linea, sin contexto definido) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (corpus: manuscritos historicos del Pinkas, transcripcion de lineas reales) |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un lector CRNN con decodificacion CTC: combina capas convolucionales para extraer caracteristicas de la imagen de la linea manuscrita y capas recurrentes para modelar la secuencia, entrenado con perdida Connectionist Temporal Classification y decodificacion greedy en evaluacion. Se parte de un checkpoint previo (`exp42-crnn-p3pre-aug-pinkasglyph-k1p-llmgen-50k`) y se aplica finetune con la semilla 43.

El entrenamiento utiliza 12 lineas reales del corpus Pinkas repartidas en una pagina de adaptacion, con aumento de datos activado en tiempo de entrenamiento (`exp42_pinkas/pinkas_augment.py`). No se informa del numero total de tokens ni de otras tecnicas de alineacion (RLHF, DPO), que no aplican a este tipo de modelo discriminativo secuencia a secuencia. El corpus de origen es *The Pinkas Dataset* (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019, CC-BY-4.0).

## Capacidades

- Reconocimiento de texto manuscrito en lineas aisladas mediante transcripcion caracter a caracter.
- Decodificacion CTC con estrategia greedy (puede ofrecer decodificacion con haz al variar la implementacion).
- Adaptacion a dominio: el finetune con 12 lineas reales esta orientado a desplazar las predicciones hacia el dominio Pinkas.
- No dispone de capacidades conversacionales, tool calling, razonamiento multietapa ni agentes.
- No soporta multilingue entendido como eliminacion de idioma: la salida depende del alfabeto y vocabulario del checkpoint.
- Registra predicciones de desarrollo (`dev_predictions.tsv`) y un `results.json` junto a los pesos para reproducibilidad.

## Casos de uso

- Evaluacion racial de checkpoints en investigacion: sirve como baseline reproducible (misma semilla, mismos datos) para comparar variantes del pipeline exp42 sobre el corpus Pinkas.
- Transcribacion preliminar de lineas en colecciones historicas: se puede pasar imagenes de lineas recortadas al modelo para obtener borradores que un transcriptor humano revisa despues, dado el CER de 0.4250.
- Pipeline de reconocimiento de manuscritos completo: integrado en un flujo previo de segmentacion de lineas y postproceso de normalizacion, permite probar la cadena completa en documentos del Pinkas.
- Investigacion en adaptacion de dominio con datos escasos: el experimento documenta como afecta el ajuste fino con una sola pagina de 12 lineas reales.
- Deteccion de errores de cocientes en archivos digitales: comparar la salida del modelo con transcripciones existentes puede usarse para localizar discrepancias y generar candidatos de rehabilitacion.
- Estudio de aumento de datos: al habilitar `pinkas_augment.py` en entrenamiento, es una pieza reutilizable en experimentos sobre efectos del aumento en reconocimiento historico.
- Docencia en OCR historico: modelo pequeno (5,3 M de parametros) y ejecutable en CPU que sirve para mostrar el ciclo finetune-anotacion-evaluacion CER/WER.

## Benchmarks y rendimiento

Resultados reportados por el autor en el conjunto de desarrollo (3 paginas, 108 lineas, contraste estirado, decodificacion greedy):

| Metrica | Valor |
|---|---|
| CER | 0.4250 |
| WER | 0.9460 |
| Paginas de desarrollo | 3 (108 lineas) |

No se han publicado resultados de benchmarks en la informacion disponible para comparar con MMLU, HumanEval, GSM8K u otros estandares.

## Requisitos de hardware

- VRAM estimada para inferencia: por debajo de 1 GB para un modelo de 5,3 M de parametros en precision completa (cifra no confirmada; no se indica dtype ni cuantizacion).
- Ejecucion en CPU: viable en portatiles y servidores sin GPU para inferencia de un modelo tan pequeno.
- GPU recomendados: cualquiera con capacidad para modelos pequenos (RTX 3050, RTX 4090, T4, A100, H100); no requiere VRAM alto.
- Opciones de despliegue: no se documentan en la model card; al estar en `safetensors`, es necesario un framework compatible (por ejemplo PyTorch) y conocer el codigo del pipeline exp42, que no se distribuye en el repositorio. `llama.cpp` y `Ollama` no son aplicables a CRNN/CTC sin conversion previa.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado datos comparativos en la informacion disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| cyttic/exp42-crnn-p3augft-aug-k1p-seed43 | 5.329.926 | no aplica | CC-BY-NC-SA-4.0 | Hugging Face |
| cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k1p-llmgen-50k (checkpoint base citado) | no disponible | no aplica | no disponible | citado en model card |
| LyCORIS / kraken u otros OCR historico | no disponible | no disponible | variable | no disponible |

## Limitaciones y advertencias

- Rendimiento bajo: CER 0.4250 y WER 0.9460 en desarrollo indican que cerca de la mitad de los caracteres y casi todas las palabras contienen errores; no es apto para uso productivo sin revision humana.
- Entrenamiento sobre datos muy limitados: solo 12 lineas reales en una pagina de adaptacion, por lo que el rendimiento puede degradarse fuera de ese dominio.
- Sesgo de dominio: entrenado sobre un corpus particular (Pinkas), su efectividad fuera de manuscritos de ese tipo no esta documentada.
- Licencia CC-BY-NC-SA-4.0: prohibido el uso comercial y requiere compartir igual cualquier obra derivada con atribucion.
- Riesgo de alucinacion a nivel de secuencia: CTC sin modelo de lenguaje externo puede producir transcripciones erroneas plausibles.
- El repositorio solo incluye pesos y artefactos de evaluacion; no incluye codigo de inferencia, tokenizador ni configuracion, lo que dificulta la reproduccion externa.
- No se informa del idioma o alfabeto exactos de las transcripciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-k1p-seed43
- Checkpoint base citado: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k1p-llmgen-50k
- Paper del dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019): no disponible como URL directa en la informacion proporcionada.
