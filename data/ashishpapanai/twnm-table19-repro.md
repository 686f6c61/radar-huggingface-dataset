# ashishpapanai/twnm-table19-repro

## Resumen

`ashishpapanai/twnm-table19-repro` no es un modelo de aprendizaje automatico en el sentido convencional, sino un artefacto de reproduccion cientifica publicado en Hugging Face. Contiene el material, los scripts y los resultados de un intento de replicar la Tabla 19 del articulo "The World is Not Mono" (arXiv:2601.02954v4), centrado en modelos de audio y lenguaje con percepcion espacial (spatial audio) evaluados sobre el benchmark ASA de 1.000 preguntas.

El autor del repositorio, `ashishpapanai`, documenta un veredicto de "INCONCLUSIVE / NOT FALSIFIED": las cifras reportadas en el articulo (62,0 frente a 49,3 frente a 28,2 frente a 70,8 por ciento de exactitud) son internamente coherentes y reproducibles estadisticamente a partir de los conteos de discordancia reportados, pero la reproduccion completa no es ejecutable porque los archivos de predicciones por muestra, la clave de respuestas doradas y los checkpoints de entrenamiento no estan publicados.

El repositorio incluye ademas una sonda ejecutable del baseline "question-only" usando `Qwen/Qwen2.5-7B-Instruct` en bf16 sobre las 1.000 preguntas publicas del benchmark, con predicciones archivadas en formato JSONL. Es relevante ahora porque ejemplifica las practicas de reproducibilidad en IA open source y expone las barreras concretas (datos privados, evaluadores que solo devuelven agregados) que impiden verificar afirmaciones cientificas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: repositorio de reproduccion, no modelo entrenado. La sonda usa Qwen2.5-7B-Instruct (transformer decoder-only) |
| Parametros totales | No disponible para el artefacto; la sonda emplea un modelo de 7B parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; la sonda se ejecuto en bf16 |
| Idiomas soportados | No disponible |
| Licencia | other |
| Formato de pesos | No aplica; el repositorio contiene scripts Python y archivos JSONL de predicciones |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo. Su nucleo es un conjunto de comprobaciones estadisticas (`cpu_checks.py`, dependencias `huggingface_hub` y `gradio_client`, ~14 segundos en 2 nucleos de CPU) que recalculan los estadisticos de la Tabla 19 a partir de los conteos de discordancia publicados: prueba exacta de McNemar, intervalos de confianza bootstrap pareados e intervalos de Wilson. Los resultados coinciden con el articulo hasta 3-4 cifras significativas (por ejemplo, p = 1,6995e-12 recalculado frente a 1,70e-12 reportado; IC bootstrap [9,3, 16,1] frente a [9,2, 16,1]).

Como sonda adicional, el autor ejecuto el baseline question-only (LLM de texto sin audio) con Qwen2.5-7B-Instruct en bf16, decodificacion greedy, batch 16, 96 tokens nuevos maximos y versiones fijadas (`transformers==5.24.1`, `torch==2.15.0`, `accelerate==1.16.0`), sobre un trabajo `a10g-small` de 8 minutos 47 segundos, con un pico de 15,64 GiB de memoria. Se obtuvieron 980 predicciones parseables (distribucion A=304, B=262, C=209, D=205) y 20 no parseables (2,0 por ciento), contabilizadas como incorrectas segun el protocolo del articulo.

## Capacidades

- Recalculo independiente de estadisticos de comparacion de clasificadores: McNemar exacto bilateral, bootstrap pareado a nivel de item e intervalos de Wilson.
- Verificacion de coherencia interna de tablas de resultados cientificos a partir de conteos de discordancia.
- Ejecucion de un baseline de texto (question-only) sobre el benchmark publico TWNM-FOA con Qwen2.5-7B-Instruct.
- Archivado de predicciones en JSONL para puntuacion posterior sin coste de GPU (`score_submissions.py`).
- Validacion de parser sobre el split de desarrollo etiquetado de 18 items (18/18 en cuatro estilos de salida).
- No soporta tool calling, agentes, vision ni audio: es un artefacto de evaluacion, no un modelo desplegable.

## Casos de uso

- Auditoria de reproducibilidad de articulos: recalcular p-valores e intervalos de confianza de una tabla publicada a partir de los conteos de discordancia, como se hace aqui con la Tabla 19 en ~14 segundos de CPU.
- Verificacion de coherencia estadistica antes de citar resultados: comprobar que exactitudes, conteos de discordancia y p-valores son mutuamente consistentes bajo las convenciones declaradas.
- Puntuacion diferida de envios: archivar predicciones JSONL y puntuarlas mas tarde con `score_submissions.py` cuando el evaluador oficial no esta disponible o devuelve solo agregados.
- Desarrollo y validacion de parsers de salida para benchmarks de opcion multiple, usando el split de desarrollo de 18 items como conjunto de prueba.
- Reproduccion de baselines de texto sobre benchmarks multimodales: ejecutar un LLM sin audio para establecer una cota inferior de rendimiento (aqui, 6/18 en el split de desarrollo).
- Documentacion de barreras de acceso a datos en ciencia abierta: el repositorio sirve como plantilla para registrar que activos son publicos, privados o inexistentes y que desviaciones se introducen.
- Formacion en metodologia de evaluacion: ejemplo practico de por que un evaluador que solo devuelve exactitud agregada impide pruebas pareadas por item.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de un modelo propio en la informacion disponible. Los datos verificables son los estadisticos recalculados de la Tabla 19 del articulo:

| Comprobacion | Reportado en el articulo | Recalculado | Resultado |
|---|---|---|---|
| Exactitudes (denominador completo) | 28,2 / 49,3 / 62,0 / 70,8 % | 282 / 493 / 620 / 708 de 1.000 | Coherente |
| McNemar exacto, SFT frente a W-only | p = 1,70e-12 | p = 1,6995e-12 (bilateral); 8,50e-13 unilateral | Coherente (0,03 %) |
| Discordantes SAPO frente a SFT | p = 2,40e-7 | b=188, c=100, unico ajuste valido, p = 2,4002e-7 | Coherente |
| IC bootstrap pareado, SFT frente a W-only | [9,2, 16,1] | [9,3, 16,1] (10.000 remuestreos, semilla 20260106) | Coherente |
| IC bootstrap pareado, SAPO frente a SFT | [5,6, 12,1] | [5,4, 12,1] | Coherente |
| Semiancho IC Wilson al 95 % en 708/1000 | ~2,8 pp | 2,81 pp | Coherente |

Sonda question-only con Qwen2.5-7B-Instruct: 6/18 de exactitud en el split de desarrollo; puntuacion agregada oficial no disponible porque el Space evaluador devolvio RUNTIME_ERROR en 6 intentos a lo largo de dos trabajos (~15 minutos).

## Requisitos de hardware

- El recalculo estadistico (`cpu_checks.py`) se ejecuta en 2 nucleos de CPU en ~14 segundos, sin GPU.
- La sonda de inferencia se ejecuto en una GPU `a10g-small` (24 GiB), con un pico de 15,64 GiB en bf16 para Qwen2.5-7B-Instruct.
- Para replicar la sonda en GPU de consumo, un modelo de 7B en bf16 requiere aproximadamente 15-16 GiB de VRAM; en cuantizacion de 8 bits cabria en GPUs de 12-16 GiB, y en 4 bits en GPUs de 8 GiB, aunque estas cuantizaciones no se probaron en el repositorio.
- Despliegue: no aplica como modelo; la sonda usa `transformers` con `accelerate`. Los scripts de puntuacion no requieren GPU.
- Rendimiento medido: 3,14 items/s en la prueba inicial, 1.000 items en 8 minutos 47 segundos.

## Comparativa con modelos similares

No disponible. No existen repositorios de reproduccion directamente comparables en la informacion proporcionada. Como referencia de la sonda empleada, Qwen2.5-7B-Instruct es un transformer decoder-only de 7B parametros con licencia Apache 2.0, mientras que este repositorio se distribuye bajo licencia "other".

## Limitaciones y advertencias

- El veredicto es INCONCLUSIVE: la reproduccion prescrita no es ejecutable con artefactos publicos. La clave de respuestas doradas del test de 1.000 items es privada y los archivos de predicciones por muestra no estan publicados.
- Los corpus de entrenamiento, checkpoints y codigo de entrenamiento no estan liberados; reconstruir el pipeline probaria un benchmark distinto.
- El evaluador oficial solo devuelve exactitud agregada, lo que hace imposibles el bootstrap pareado y McNemar exacto a traves de el.
- La coherencia estadistica verificada no demuestra que las predicciones subyacentes ni las exactitudes sean las declaradas.
- La sonda question-only no usa el decoder del articulo (base Qwen2.5 congelada con entrenamiento TWNM); el prompt de evaluacion es una construccion propia a partir de metadatos publicos.
- El 2,0 por ciento de salidas no parseables se contabilizo como incorrectas; en el envio al Space se mapearon a una letra uniforme con semilla, lo que introduce una desviacion declarada.
- La puntuacion agregada oficial de la sonda no esta disponible por fallos del Space evaluador.
- Licencia "other": revisar los terminos antes de cualquier reutilizacion, especialmente comercial.
- No es un modelo para produccion: no genera respuestas, no soporta tool calling ni agentes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ashishpapanai/twnm-table19-repro
- Articulo: "The World is Not Mono" (arXiv:2601.02954v4), https://arxiv.org/abs/2601.02954
- Dataset del benchmark: https://huggingface.co/datasets/KonoyoBC/TWNM-FOA-Benchmark
- Clave de respuestas (privada): https://huggingface.co/datasets/KonoyoBC/TWNM-FOA-Benchmark-AnswerKey
- Evaluador oficial: https://huggingface.co/spaces/KonoyoBC/TWNM-FOA-Evaluator
- Modelo usado en la sonda: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
