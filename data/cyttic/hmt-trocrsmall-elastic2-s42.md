# cyttic/hmt-trocrsmall-elastic2-s42

## Resumen

`cyttic/hmt-trocrsmall-elastic2-s42` es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) publicado en Hugging Face por el usuario `cyttic` dentro de un estudio de aumento de datos denominado `htr-metrics-transfer`. El modelo combina una arquitectura `trocrsmall` con decodificacion CTC y fue entrenado con una configuracion de aumento de datos `elastic2` y semilla 42. El repositorio ocupa aproximadamente 0,1 GB y contiene 22.421.004 parametros en formato safetensors.

El problema que aborda es la transcripcion automatica de texto manuscrito en hebreo (`he`), una tarea con escasez de corpus anotados y alta variabilidad grafica. El modelo se presenta como una pieza de un barrido experimental: en la model card se reporta un CER de 0,1511 y un WER de 0,5794 sobre el conjunto de test `HHD Option-B`, con decodificacion greedy (sin modelo de lenguaje) y entrenamiento sobre `cyttic/hhd-optionb-split` excluyendo los escritores del split de desarrollo.

Su relevancia es sobretodo metodologica: permite comparar el efecto de distintas estrategias de aumento (en este caso, deformaciones elasticas) sobre la misma arquitectura y semilla, y sirve como punto de partida o baseline reproducible para investigacion en HTR en hebreo. No es un modelo conversacional ni multilingue; es un reconocedor especializado con licencia no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `trocrsmall` (reconocedor HTR con cabecera CTC; detalles internos no disponibles) |
| Parametros totales | 22.421.004 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision/OCR por imagen, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Hebreo (`he`) |
| Licencia | CC-BY-NC-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura declarada es `trocrsmall`, un modelo disenado para reconocimiento de texto manuscrito en linea de investigacion HTR. El etiquetado `ctc` indica que la funcion de perdida y decodificacion emplean *Connectionist Temporal Classification*, lo habitual en reconocedores secuencia-a-secuencia que mapean una imagen de linea de texto a una secuencia de caracteres sin alineamiento previo. No se proporcionan detalles sobre numero de capas, dimensiones ocultas, tipo de backbone visual ni mecanismo de atencion en la informacion disponible.

El entrenamiento se realizo sobre el dataset `cyttic/hhd-optionb-split`, excluyendo los escritores del split de desarrollo para evitar fuga de informacion, con aumento de datos de tipo `elastic2` (deformaciones elasticas) y semilla aleatoria 42. No se indica en la model card el numero de tokens, el numero de epochs, el optimizador ni si se aplico refinamiento posterior. La evaluacion reportada se hizo con decodificacion greedy y sin modelo de lenguaje, lo que proporciona una linea base limpia para medir la contribucion del aumento de datos.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) en hebreo a nivel de linea de texto.
- Transcripcion mediante decodificacion CTC (greedy en los resultados publicados).
- Salida a nivel de caracteres, con metricas CER y WER para evaluacion.
- Modelo entrenado especificamente para servir como punto de comparacion en estudios de transferencia de metricas y aumento de datos.
- No dispone de soporte de tool calling ni function calling.
- No dispone de modo de razonamiento (`thinking`), agentes ni razonamiento multi-paso.
- No dispone de capacidades de vision general, audio ni generacion de texto libre.
- Capacidad multilingue: limitada al hebreo (`he`).

## Casos de uso

- Evaluacion comparativa de aumentos de datos: el modelo sirve como baseline reproducible (`elastic2`, semilla 42) que puede contrastarse frente a otras variantes del estudio `htr-metrics-transfer` con la misma arquitectura `trocrsmall`.
- Digitalizacion de manuscritos en hebreo: transcripcion de lineas escaneadas de archivos, cartas o documentos historicos como entrada a un pipeline posterior de indexado.
- Investigacion en HTR de bajos recursos: permite medir el efecto de deformaciones elasticas en un corpus con escritores disjuntos entre train y dev.
- Generacion de pseudo-etiquetas para preentrenamiento: sus salidas pueden usarse como etiquetas ruidosas para entrenar modelos mas grandes en un esquema de destilacion.
- Pruebas de integracion en pipelines de OCR/Hugging Face: al estar en formato safetensors y con un repositorio ligero (0,1 GB), es facil de cargar en experimentos de investigacion.
- Estudio de sensibilidad a hiperparametros: al fijar semilla 42 y estrategia de aumento, permite aislar la variabilidad experimental frente a otras configuraciones.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre el conjunto `HHD Option-B test`, con decodificacion greedy y sin modelo de lenguaje:

| Metrica | Valor |
|---|---|
| CER | 0,1511 |
| WER | 0,5794 |

No se han publicado resultados de benchmarks adicionales (por ejemplo MMLU, HumanEval o GSM8K, que no aplican a esta tarea) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 22,4 millones de parametros en safetensors y aproximadamente 0,1 GB de peso en disco, la huella en memoria es del orden de cientos de MB; no se publica una cifra oficial.
- GPU recomendadas: no disponible en la model card. Por tamano, el modelo es compatible con GPUs consumer de gama media y con ejecucion en CPU para inferencia por lotes pequenos.
- Cabe en GPU consumer: si, es previsible que quepa en tarjetas de 4-8 GB de VRAM; no se especifica una lista concreta.
- Opciones de despliegue: no se documentan (no hay configuracion de vLLM, llama.cpp, Ollama ni TGI; es un modelo de vision HTR, no un LLM con decodificacion token a token).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cyttic/hmt-trocrsmall-elastic2-s42` | 22.421.004 | No aplica (HTR) | CER 0,1511 / WER 0,5794 (HHD Option-B test) | CC-BY-NC-SA 4.0 | Hugging Face |
| Otras variantes del estudio `htr-metrics-transfer` | No disponible | No aplica | No disponible | No disponible | Posiblemente en el mismo espacio `cyttic` |
| Modelos HTR en hebreo de terceros | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han encontrado en la informacion proporcionada modelos comparables concretos con los que contrastar parametros, contexto o rendimiento. La comparativa natural es con las otras configuraciones del propio estudio de aumento de datos.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos especificos, pero un modelo entrenado sobre un conjunto concreto de escritores y un unico corpus puede degradarse frente a estilos caligraficos no vistos.
- Riesgo de alucinacion: como reconocedor CTC, puede producir sustituciones o inserciones a nivel de caracteres cuando la imagen es ambigua; el WER reportado (0,5794) indica un margen alto de error a nivel de palabra.
- Limitacion de idioma: solo hebreo (`he`), sin cobertura multilingue.
- Limitacion de contexto: no aplica contexto textual; la longitud de entrada estara limitada por el preprocesado de imagenes de linea del pipeline, que no se documenta.
- Restriccion de licencia: CC-BY-NC-SA 4.0 prohibe el uso comercial y obliga a compartir derivados bajo la misma licencia, con atribucion. No apto para productos comerciales sin autorizacion del titular.
- Caveat para produccion: el modelo es una pieza de investigacion sin documentacion de despliegue, sin cuantizaciones publicadas y sin garantias de robustez en entornos productivos.
- Los resultados publicados proceden de un unico split y de una unica semilla, sin intervalos de confianza.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/hmt-trocrsmall-elastic2-s42
- Dataset de entrenamiento: https://huggingface.co/datasets/cyttic/hhd-optionb-split
- Perfil del autor: https://huggingface.co/cyttic
