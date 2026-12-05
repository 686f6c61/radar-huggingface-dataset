# cyttic/exp42-crnn-real-f0k12p

## Resumen

exp42-crnn-real-f0k12p es un modelo de reconocimiento óptico de caracteres (OCR) para texto manuscrito histórico, desarrollado por el grupo cyttic en el contexto del proyecto Pinkas (run `crnn_f0k12p_real_s42`). Se trata de un lector basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC, entrenado desde cero (finetune from scratch) con semilla 42 sobre 428 líneas reales del dataset Pinkas correspondientes a 12 páginas adaptadas. El problema que aborda es la transcripción automática de manuscritos históricos, un dominio donde los OCR convencionales fallan por la variabilidad caligráfica y el estado del soporte.

El modelo es de tamano muy reducido (5.329.926 parámetros, aproximadamente 5,3 millones), lo que lo situa en la categoria de modelos ligeros desplegables en CPU o GPU de gama baja. No se dispone de informacion sobre la longitud de contexto, los idiomas soportados ni la composicion exacta del dataset de entrenamiento mas alla de las 428 lineas citadas. La licencia es MIT, lo que permite uso comercial y modificacion sin restricciones practicas.

Su relevancia actual radica en que ejemplifica un flujo de trabajo de investigacion reproducible para OCR historico: publica pesos en safetensors, predicciones de desarrollo en TSV y el log de entrenamiento, lo que facilita la auditoria y la comparacion con otros runs. No obstante, al tratarse de un piloto experimental con un conjunto de validacion muy pequeno (3 paginas, 108 lineas), sus resultados deben interpretarse como una prueba de concepto y no como un sistema listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con decodificacion CTC, el esquema clasico para reconocimiento de texto en linea e imagen: una pila convolucional extrae caracteristicas visuales de la linea de texto, una capa recurrente modela la secuencia y la salida se alinea con la transcripcion mediante Connectionist Temporal Classification, lo que evita la necesidad de segmentacion a nivel de caracter. El modelo se entreno desde cero (finetune from scratch) con semilla 42, sin aumento de datos en tiempo de entrenamiento (train-time augmentation: off), y con una particion de validacion cruzada A1 rotation fold 0.

El conjunto de entrenamiento consta de 428 lineas reales de 12 paginas adaptadas del dataset Pinkas. Las paginas retenidas para evaluacion son pinkas:Page 127_1, 122_2, 113_2, 121_1, 114_2 y 116_1. El conjunto de desarrollo empleado para medir el rendimiento consta de 3 paginas (108 lineas) con contraste estirado y decodificacion greedy. No se especifica el numero total de tokens de entrenamiento, la composicion del dataset mas alla de la fuente Pinkas, ni si se aplicaron tecnicas de RLHF o DPO (poco probables en un modelo OCR de este tamano).

## Capacidades

- Reconocimiento de texto manuscrito historico: transcribe lineas de manuscritos del dataset Pinkas.
- Decodificacion CTC: alineamiento secuencia a secuencia sin segmentacion previa de caracteres.
- Entrenamiento desde cero sobre un subconjunto pequeno y especifico, lo que lo hace adecuado como baseline experimental.
- Salida de predicciones en formato TSV (dev_predictions.tsv) para auditoria.
- No se documentan capacidades de tool calling, agentes, vision general, audio ni modo de razonamiento extendido.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Baseline de investigacion en OCR historico: sirve como punto de partida reproducible (semilla 42, log de entrenamiento publicado) para comparar variantes de arquitectura CRNN o de aumento de datos en el corpus Pinkas.
- Transcripcion asistida de manuscritos judios historicos: el modelo puede generar transcripciones preliminares de lineas de texto que un paleografo revisa y corrige, reduciendo el tiempo de transcripcion manual en documentos del dominio Pinkas.
- Evaluacion de pipelines de preprocesado: al publicar predicciones de desarrollo, permite medir el impacto de tecnicas de contraste estirado u otras transformaciones sobre la tasa de error.
- Prototipado en entornos con recursos limitados: con 5,3 millones de parametros, puede ejecutarse en CPU o en GPU de gama baja para experimentos rapidos de OCR.
- Docencia y formacion: ejemplo didactico completo de un pipeline CRNN+CTC con particiones de validacion y metricas CER/WER.
- Investigacion en preservacion digital: integracion en flujos de digitalizacion de archivos para generar capas de texto buscables sobre imagenes de manuscritos.
- Comparacion de estrategias de particion (A1 rotation fold 0): util para estudiar la variabilidad de resultados segun la division de paginas.

## Benchmarks y rendimiento

Los unicos datos publicados corresponden al conjunto de desarrollo (3 paginas, 108 lineas, contraste estirado, decodificacion greedy):

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0.1688 |
| WER (Word Error Rate) | 0.5270 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, lo cual es esperable dado que se trata de un modelo OCR y no de un modelo de lenguaje general.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (5,3 millones de parametros, aproximadamente 21 MB en fp32), por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) o incluso CPU; no requiere A100 ni H100.
- Cabe en GPU consumer: si, en todas las gamas actuales, y tambien en CPU.
- Opciones de despliegue: al ser un modelo CRNN con pesos safetensors, requiere un runtime compatible con la arquitectura (PyTorch, ONNX Runtime tras conversion). No se documenta soporte nativo en vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos transformer de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Se puede senalar que, por categoria, los lectores CRNN+CTC para OCR historico suelen compararse con arquitecturas transformer especificas para OCR (por ejemplo, TrOCR) o con modelos de reconocimiento de texto en escena, pero no hay datos de rendimiento de este modelo frente a ellos en la informacion disponible.

| Modelo | Parametros | Contexto | CER (dev) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-real-f0k12p | 5,3 M | no disponible | 0.1688 | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Conjunto de validacion muy reducido (3 paginas, 108 lineas): las metricas CER/WER tienen alta varianza y no son representativas de un uso general.
- Entrenado sobre un unico corpus (Pinkas) y un subconjunto pequeno (428 lineas): probable sobreajuste y baja generalizacion a otros manuscritos o dominios.
- Sin aumento de datos en entrenamiento, lo que puede limitar la robustez frente a variaciones de iluminacion, rotacion o ruido.
- WER elevado (0.5270) en desarrollo: aproximadamente la mitad de las palabras presentan errores, lo que exige revision humana en cualquier uso real.
- Idiomas soportados no documentados; no se puede asumir cobertura multilingue.
- Riesgo de alucinacion en el sentido de sustituciones y omisiones de caracteres propias del decodificado CTC, no de generacion libre.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene verificar la licencia del dataset Pinkas (CC-BY-4.0) para atribucion.
- No apto para produccion sin validacion adicional en el dominio objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-f0k12p
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): referencia citada en la model card; no se proporciona URL directa en la informacion disponible.
- Repositorio o paper del proyecto cyttic: no disponible en la informacion proporcionada.
