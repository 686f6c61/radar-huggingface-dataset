# lhallee/Llama-many-generator-detector-ModernBERT-base

## Resumen

Llama-many-generator-detector-ModernBERT-base es un detector de texto generado por modelos, desarrollado por el usuario lhallee. No es un modelo generativo: es un clasificador binario de texto que distingue prosa escrita por personas de prosa escrita por modelos de lenguaje. Su peculiaridad tecnica es que no entrena el codificador: congela un ModernBERT-base y aprende unicamente una cabeza de perceptron multicapa de 26,8 millones de parametros que opera sobre embeddings agregados (media y varianza de los estados del ultimo token), produciendo un vector de 1.536 valores por pasaje.

El modelo puntua cada pasaje comparandolo contra dos bancos de referencia guardados (32.768 pasajes generados por modelos y 32.768 escritos por personas), mediante una funcion de alineamiento tipo Atlas que estima la probabilidad de que dos textos compartan origen. El resultado es una puntuacion entre -1 y 1. Se entreno sobre el corpus many-generator-detection-corpus: 5,17 millones de pasajes de entre 50 y 2.048 palabras, la mitad humanos anteriores a 2022 y la mitad generados por 620 generadores nombrados.

Es relevante en el contexto de la deteccion de contenido sintetico porque su model card documenta explicitamente un objetivo de investigacion critica: el proyecto buscaba textos humanos anteriores a 2020 que Pangram etiqueta como generados por IA, y el modelo se disena para medir hasta que punto los detectores comerciales difieren de una senal aprendida de forma independiente. No es un detector de produccion, sino un artefacto de investigacion con limitaciones declaradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT-base congelado (encoder) + cabeza MLP de pares (estilo alineamiento Atlas) |
| Parametros totales | 26,8 millones en la cabeza; el encoder ModernBERT-base subyacente no se entrena |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | maximo 4.096 tokens de lectura; entrenado con pasajes de 50 a 2.048 palabras |
| Tipos de cuantizacion | no disponible (inferencia documentada en float32; entrenamiento en bfloat16) |
| Idiomas soportados | ingles (en) |
| Licencia | research-artifact-mixed-sources (other) |
| Formato de pesos | safetensors (repo de 0,6 GB; requiere torch, transformers, safetensors, numpy) |

## Arquitectura y entrenamiento

La arquitectura es un encoder transformer ModernBERT-base congelado que embebe cada pasaje una sola vez, agregando los estados del ultimo token en media y varianza (1.536 valores). Sobre ese vector actua un perceptron multicapa con anchos 1.024 y 8.192, normalizacion de capa y GELU, y una capa lineal final a 2.048 valores que se divide en una query y una key unitarias de 1.024 dimensiones cada una. Dos pasajes se puntuan con la formula `scale * (q_a · k_b + q_b · k_a) / 2 + bias`, interpretada como el logit de que ambos compartan origen. Como detector, la puntuacion de un pasaje es la diferencia entre su probabilidad media de mismo origen frente al banco de pasajes de modelo y frente al banco de pasajes humanos.

El entrenamiento usa dos lotes equilibrados por clase de 1.024 pasajes por paso y puntua las 1.048.576 parejas con entropia cruzada binaria (pareja del mismo origen positiva, mixta negativa). Optimizador AdamW, learning rate 3e-4 tras 500 pasos de calentamiento, weight decay 0,01 y dropout 0,2. Se valida la perdida de pares cada 500 pasos y se detiene tras 10 lecturas sin mejora; el checkpoint final es el paso 13.000 de 18.000, con umbral 0,0245. Un entrenamiento completo tarda unos 135 segundos en una GH200. El codigo embebe en float32 para que la puntuacion no dependa del lote ni del dispositivo; los embeddings de entrenamiento se generaron en bfloat16, lo que introduce variacion (0,004 de media, 0,1 o mas en pasajes cortos).

## Capacidades

- Clasificacion binaria de origen de texto: distingue prosa escrita por personas de prosa escrita por modelos en ingles.
- Puntuacion continua entre -1 y 1 por pasaje, con umbral de decision calibrado (0,0245) y probabilidad de mismo origen frente a bancos de referencia.
- Deteccion multigenerador: entrenado contra 620 generadores nombrados, con recall alto en generadores recientes (0,916) y bajo en generadores de 2023 o anteriores (0,692).
- Extraccion de prosa corriente previa al embebido: descarta listas, encabezados, codigo y apartes de chat; los textos sin prosa corriente devuelven `None`.
- Procesamiento por lotes de pasajes mediante la API `PairDetector.scores([...])`.
- No soporta generacion de texto, tool calling, agentes, vision, audio ni capacidades multilingues.

## Casos de uso

- Auditoria de detectores comerciales: comparar las puntuaciones de este modelo con las de sistemas como Pangram, Desklib o EditLens sobre el mismo corpus para medir divergencias; el proyecto original lo uso para identificar textos humanos anteriores a 2020 que Pangram marcaba como IA.
- Investigacion sobre falsos positivos: analizar la tasa de falsos positivos por dominio (0,5 % en Reddit, 0,6 % en resumenes de arXiv, 8,2 % en paginas web educativas) para estudiar sesgos de deteccion en corpus academicos y web.
- Filtrado de corpus de entrenamiento: marcar pasajes sospechosos de ser generados por modelos recientes (recall 0,916 en generadores posteriores a 2023) antes de incluirlos en datasets de preentrenamiento o evaluacion.
- Estudios de procedencia de contenido: construir rankings de "texto mas parecido a modelo" sobre archivos web y revisar manualmente los candidatos con un segundo detector humano o comercial.
- Evaluacion de robustez de detectores: usar el modelo como linea base reproducible (con semillas y metricas documentadas) en experimentos de evasion, parafraseo o edicion de texto.
- Docencia y divulgacion sobre deteccion de IA: demostrar con un modelo abierto y ligero (0,6 GB) como funciona la deteccion basada en embeddings congelados frente a clasificadores entrenados de extremo a extremo.

## Benchmarks y rendimiento

Resultados publicados en la model card. Validacion y test son clusters completos del espacio de embeddings no vistos en entrenamiento, equilibrados por clase; MCC es el MCC balanceado.

| Modelo | Split | Pasajes | PR AUC | ROC AUC | MCC |
|---|---|---|---|---|---|
| Pair head | validacion | 10.000 | 0,990 | 0,989 | 0,898 |
| Pair head | test | 9.995 | 0,979 | 0,976 | 0,829 |
| Regresion logistica | validacion | 10.000 | 0,903 | 0,888 | 0,663 |
| Regresion logistica | test | 9.995 | 0,896 | 0,887 | 0,558 |

Dos semillas adicionales de la misma receta dieron en test 0,978/0,975/0,838 y 0,975/0,971/0,818 (PR AUC/ROC AUC/MCC). En test, con el umbral de validacion:

| Pasajes de test | Cantidad | PR AUC | ROC AUC | MCC | Recall | Tasa de falsos positivos |
|---|---|---|---|---|---|---|
| 50 a 199 palabras | 7.525 | 0,976 | 0,972 | 0,810 | 0,830 | 0,027 |
| 200 a 749 palabras | 2.415 | 0,989 | 0,987 | 0,884 | 0,891 | 0,013 |
| 750 palabras o mas | 55 | 0,998 | 0,996 | 0,962 | 0,971 | 0,000 |

Recall por generador: generadores recientes (3.408 pasajes) 0,916 (GPT-5 chat 0,94; Claude Sonnet 4.6 0,98; DeepSeek R1 0,96; Qwen3 0,92); generadores de 2023 o anteriores (1.590 pasajes) 0,692 (GPT-2 0,41; Davinci 0,38; Cohere 0,39; Dolly 0,15). Texto humano (4.997 pasajes): 2,4 % leido como generado por modelo. La fila de 750 palabras o mas se apoya en 55 pasajes y no constituye una medicion de texto largo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo pesa 0,6 GB, por lo que el encoder ModernBERT-base y la cabeza caben holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con suficiente memoria para ModernBERT-base en float32; el entrenamiento documentado usa una GH200 (unos 135 segundos por ejecucion).
- Cabe en GPU de consumo: si, dado el tamano del repositorio y del encoder base; no se publican cifras de VRAM exactas.
- Opciones de despliegue: el codigo oficial del repositorio `lhallee/ai-vs-human-checker` con `PairDetector`; requiere torch, transformers, safetensors y numpy. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de este tipo.
- Latencia y throughput: no disponibles; el modelo embebe en float32 para que la puntuacion no dependa del lote ni del dispositivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-many-generator-detector-ModernBERT-base | 26,8 M (cabeza) + ModernBERT-base congelado | 4.096 tokens | Embeddings congelados + cabeza de pares | research-artifact-mixed-sources | Hugging Face |
| Desklib (detector de IA) | no disponible | no disponible | Detector supervisado | no disponible | Comercial |
| EditLens | no disponible | no disponible | Detector supervisado | no disponible | no disponible |
| Pangram 4.1 | no disponible | no disponible | Detector comercial | propietaria | Comercial |

En la comparacion documentada por el autor sobre 297 pasajes humanos anteriores a 2020 que Pangram 4.1 etiqueta como humanos, este modelo obtiene un area bajo la curva ROC de 0,75 (tres semillas: 0,754, 0,749, 0,759), frente a 0,72 de Desklib y 0,71 de EditLens; un modelo que juzgara como Pangram leeria 0,5. No se dispone de mas datos comparativos de parametros, contexto ni rendimiento para los modelos alternativos.

## Limitaciones y advertencias

- No es un modelo de produccion: es un artefacto de investigacion disenado para cuestionar los juicios de detectores comerciales, no para sustituirlos.
- Falsos positivos propios: el 2,4 % del texto humano se lee como generado por modelo, con variacion por dominio (hasta 8,2 % en paginas web educativas).
- Rendimiento pobre en generadores de 2023 o anteriores (recall 0,692; GPT-2 0,41, Davinci 0,38, Dolly 0,15), porque el entrenamiento limito esos generadores.
- No probado con texto editado, parafraseado o escrito deliberadamente para evadir detectores.
- Solo ingles; no soporta otros idiomas.
- La fila de rendimiento para textos de 750 palabras o mas se basa en 55 pasajes y no mide texto largo de forma fiable.
- Sensibilidad al lote en bfloat16: las puntuaciones pueden variar 0,004 de media y 0,1 o mas en pasajes cortos; usar float32 para resultados estables.
- Licencia `research-artifact-mixed-sources` (other): restricciones de uso comercial no detalladas; verificar antes de cualquier despliegue en produccion.
- Los textos sin prosa corriente (solo listas, codigo o encabezados) devuelven `None` y no se clasifican.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lhallee/Llama-many-generator-detector-ModernBERT-base
- Dataset de entrenamiento: https://huggingface.co/datasets/lhallee/many-generator-detection-corpus
- Repositorio de codigo del detector: https://huggingface.co/lhallee/ai-vs-human-checker
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
