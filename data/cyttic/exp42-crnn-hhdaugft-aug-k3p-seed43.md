# cyttic/exp42-crnn-hhdaugft-aug-k3p-seed43

## Resumen

cyttic/exp42-crnn-hhdaugft-aug-k3p-seed43 es un modelo de reconocimiento optico de escritura manuscrita (OCR/HWR) basado en una red neuronal convolucional recurrente (CRNN) con decodificacion CTC, entrenado por el usuario cyttic. Se trata de un ajuste fino (finetune) del modelo `cyttic/optionb-crnn-hhdonly-aug-s42` con semilla 43, realizado sobre 83 lineas reales del corpus Pinkas procedentes de 3 paginas adaptadas, con aumentacion de datos activada en tiempo de entrenamiento.

El modelo resuelve la transcripcion de texto manuscrito historico a nivel de linea: recibe una imagen de linea de texto y produce la secuencia de caracteres correspondiente mediante CTC. Los datos de entrenamiento provienen del Pinkas Dataset (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019, licencia CC-BY-4.0), por lo que el dominio de aplicacion queda restringido a escritura manuscrita historica similar a la del corpus.

Con 5.329.926 parametros y un repo de 0,0 GB, es un modelo pequeno orientado a investigacion experimental (campo "exp42" y "pinkas pilot"). No tiene descargas ni likes en el Hub, pipeline declarado ni idiomas documentados. Su relevancia es limitada a experimentos de reconocimiento de escritura historica, no a uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (CNN + RNN) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision por linea, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura CRNN: una pila de capas convolucionales extrae caracteristicas visuales de la imagen de la linea de texto y una red recurrente modela la secuencia resultante, que se decodifica mediante Connectionist Temporal Classification (CTC) en modo greedy. Segun la model card, es un finetune de `cyttic/optionb-crnn-hhdonly-aug-s42`, con semilla 43, entrenado sobre 83 lineas reales del corpus Pinkas correspondientes a 3 paginas adaptadas.

Durante el entrenamiento se activo aumentacion de datos mediante el script `exp42_pinkas/pinkas_augment.py`. No se documentan el numero de tokens, la composicion completa del dataset ni el uso de RLHF o DPO, practicas no habituales en modelos de reconocimiento tipico. La evaluacion en desarrollo se realizo sobre 3 paginas (108 lineas), con contraste estirado y decodificacion greedy.

## Capacidades

- Reconocimiento optico de escritura manuscrita a nivel de linea sobre imagenes del dominio Pinkas.
- Decodificacion secuencial de caracteres mediante CTC con estrategia greedy.
- Aumentacion de datos integrada en el flujo de entrenamiento (script `pinkas_augment.py`).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles; el dominio se limita al corpus Pinkas.
- No se documentan modos especiales (thinking, vision generativa, audio).

## Casos de uso

- Transcripcion de lineas manuscritas del corpus Pinkas: el modelo recibe recortes de linea y devuelve la secuencia de caracteres, util para digitalizar registros historicos ya segmentados.
- Investigacion en reconocimiento de escritura historica: sirve como linea base experimental para comparar configuraciones de arquitectura CRNN, aumentacion y semillas.
- Evaluacion de tecnicas de aumentacion de datos: al haberse entrenado con `pinkas_augment.py`, permite medir el efecto de la aumentacion sobre CER y WER en desarrollo.
- Reproduccion de experimentos: la semilla 43 y los artefactos incluidos (`results.json`, `dev_predictions.tsv`, log de entrenamiento) permiten reproducir y auditar la ejecucion.
- Punto de partida para finetunes: puede reutilizarse como checkpoint inicial para adaptar el lector CTC a otros subconjuntos o paginas del mismo corpus.
- Analisis comparativo de decodificacion greedy: con `dev_predictions.tsv` se puede estudiar donde falla la decodificacion greedy y disenar postprocesado o decodificacion con modelo de lenguaje.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0.1981 | Dev (3 paginas, 108 lineas, contraste estirado, greedy) |
| WER | 0.5848 | Dev (3 paginas, 108 lineas, contraste estirado, greedy) |

No se han publicado resultados comparativos adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 5,3 M de parametros el peso en FP32 ronda los 21 MB, por lo que cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: no disponible; no se documentan requisitos especificos.
- Cabe en consumer GPU: si, por tamano de pesos; no se detalla modelo concreto.
- Opciones de despliegue: no disponibles; solo se menciona el formato safetensors.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER dev | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/exp42-crnn-hhdaugft-aug-k3p-seed43 | 5.329.926 | no aplica | 0.1981 | cc-by-nc-sa-4.0 | Hub (0 descargas, 0 likes) |
| cyttic/optionb-crnn-hhdonly-aug-s42 (modelo base del finetune) | no disponible | no aplica | no disponible | no disponible | Hub (referenciado en la model card) |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; el entrenamiento se limita a 83 lineas de 3 paginas del corpus Pinkas, lo que implica un dominio muy estrecho.
- Riesgo de alucinacion: propio de la decodificacion CTC sobre imagenes; con CER 0.1981 y WER 0.5848 en desarrollo, la tasa de error por palabra es elevada.
- Limitaciones de contexto o idioma: no se documentan idiomas soportados; el modelo esta especializado en escritura manuscrita historica del dominio Pinkas.
- Restricciones de licencia: cc-by-nc-sa-4.0 prohibe el uso comercial y exige compartir igual; ademas impone atribucion.
- Caveat de produccion: el repo ocupa 0,0 GB y no declara pipeline; el modelo es experimental y no cuenta con documentacion de despliegue.
- La evaluacion se realizo con contraste estirado y decodificacion greedy; el rendimiento con otras condiciones de imagen no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-hhdaugft-aug-k3p-seed43
- Modelo base referenciado: https://huggingface.co/cyttic/optionb-crnn-hhdonly-aug-s42
- Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): no se proporciona URL directa en la informacion disponible.
