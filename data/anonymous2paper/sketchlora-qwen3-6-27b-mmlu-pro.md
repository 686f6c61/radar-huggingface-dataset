# anonymous2paper/SketchLoRA-Qwen3.6-27B-MMLU-Pro

## Resumen

SketchLoRA-Qwen3.6-27B-MMLU-Pro es un conjunto de pesos anonimos publicados para una submission al congreso ICML 2027, bajo revision doble ciego. Se trata de la posterior de SketchLoRA, un metodo de aprendizaje profundo bayesiano aplicado como adaptador LoRA de rango 40 sobre el modelo base Qwen/Qwen3.6-27B, afinado sobre MMLU-Pro (preguntas de opcion multiple).

El interes del artefacto no radica en una mejora de capacidad bruta, sino en la estimacion de incertidumbre y calibracion: cada muestra de la posterior es un adaptador LoRA estandar que puede servirse en un motor de inferencia sin modificaciones, como vLLM. De este modo, es posible ejecutar inferencia bayesiana por muestreo de pesos (weight sampling) sobre un modelo de 27.000 millones de parametros con infraestructura convencional.

El repositorio ocupa 0,2 GB e incluye tres posteriores, una por semilla de entrenamiento (semillas 1, 2 y 3), con ficheros `posterior.safetensors` de 55,6 MB cada uno, seleccionados en el checkpoint de menor NLL de validacion. El modelo base Qwen3.6-27B no se distribuye en este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA bayesianos (rango 40) sobre Qwen/Qwen3.6-27B (arquitectura del modelo base: no disponible) |
| Parametros totales | No disponible (adaptador: rango 40; fichero de 55,6 MB por posterior) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (depende del modelo base Qwen3.6-27B) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Safetensors (`seedN/posterior.safetensors`), exportable a adaptadores LoRA servibles en vLLM |
| Modelo base | Qwen/Qwen3.6-27B |
| Metodo | SketchLoRA (posterior bayesiana con inducing inputs) |
| Tamano del repositorio | 0,2 GB |
| Seeds incluidos | 3 (pasos 720, 540 y 720 respectivamente) |

## Arquitectura y entrenamiento

SketchLoRA es un metodo de inferencia bayesiana aproximada que representa la posterior de los pesos del adaptador mediante un conjunto de inducing inputs. Cada fichero `posterior.safetensors` contiene cinco tensores por capa adaptada: los inducing inputs (`z_col`), sus escalas (`_d_col`), la media y la desviacion tipica de las variables inducidas (`inducing_mean`, `_inducing_sd`) y la escala de ruido (`_lambda`). A partir de esta representacion se pueden muestrear adaptadores LoRA de rango 40, cada uno equivalente a un adaptador estandar.

El entrenamiento se realizo sobre MMLU-Pro, una tarea de respuesta a preguntas de opcion multiple, partiendo del modelo base Qwen/Qwen3.6-27B. Se entrenaron tres semillas independientes y se conservo el checkpoint con el menor NLL de validacion (paso 720 para las semillas 1 y 3, paso 540 para la semilla 2). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto en el dominio de MMLU-Pro: respuesta a preguntas de opcion multiple.
- Estimacion de incertidumbre mediante muestreo de la posterior de pesos (16 muestras por pregunta en los scripts de evaluacion).
- Calibracion de confianza: el proposito declarado del metodo es la calibracion bayesiana.
- Exportacion a adaptadores LoRA estandar compatibles con vLLM sin modificaciones del motor.
- Capacidades del modelo base Qwen3.6-27B (razonamiento, codigo, tool calling, multilingue): no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion de calibracion en benchmarks academicos: muestrear 16 adaptadores de la posterior y agregar las predicciones por pregunta para medir NLL, Brier score o ECE en MMLU-Pro.
- Investigacion en aprendizaje profundo bayesiano: comparar la posterior SketchLoRA con otras tecnicas de estimacion de incertidumbre (ensembles, MC dropout, Laplace) sobre un backbone de 27B.
- Deteccion de abstención en sistemas de respuesta a preguntas: usar la varianza entre muestras de la posterior para decidir cuando el modelo debe rechazar responder por baja confianza.
- Seleccion de datos activa (active learning): priorizar por incertidumbre las preguntas de opcion multiple que se etiquetan manualmente en un pipeline de curacion de datos.
- Reproducibilidad de resultados: disponer de tres semillas entrenadas permite analizar la variabilidad entre ejecuciones y robustecer conclusiones de un articulo.
- Integracion en pipelines de evaluacion existentes: como los adaptadores son LoRA estandar, se pueden servir en vLLM junto al modelo base sin cambios en el servidor de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador ocupa 55,6 MB por posterior; el requisito dominante es el modelo base Qwen3.6-27B, cuyos requisitos de VRAM no se detallan en la informacion disponible.
- Estimacion no oficial: un modelo denso de 27B en bf16 requiere del orden de 54 GB de VRAM, por lo que no cabe en GPU de consumo como la RTX 4090 (24 GB) sin cuantizacion; para obtener cifras exactas seria necesario consultar la model card de Qwen3.6-27B.
- GPU recomendadas (estimacion no oficial segun el tamano del backbone): A100 80GB, H100 80GB o configuraciones multi-GPU. Disponibilidad en consumer GPU depende de cuantizacion, no disponible en la informacion.
- Servido: vLLM (soportado explicitamente por los scripts `serve_vllm.py` y `export_adapters.py`). Compatibilidad con llama.cpp, Ollama o TGI no disponible.
- Latencia y throughput: no disponibles; el muestreo de 16 adaptadores multiplica el coste de inferencia por muestra.

## Comparativa con modelos similares

| Modelo | Parametros del adaptador | Metodo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SketchLoRA-Qwen3.6-27B-MMLU-Pro | LoRA rango 40, 55,6 MB | Posterior bayesiana (inducing inputs) | No disponible | No disponible | Hugging Face, autor anonimo |
| SketchLoRA-Qwen3.5-9B-MMLU-Pro | LoRA rango 40 (no confirmado) | Posterior bayesiana (inducing inputs) | No disponible | No disponible | Hugging Face, autor anonimo |
| SketchLoRA-Gemma-4-31B-MMLU-Pro | LoRA rango 40 (no confirmado) | Posterior bayesiana (inducing inputs) | No disponible | No disponible | Hugging Face, autor anonimo |
| Otros metodos de incertidumbre (ensembles, MC dropout) | No disponible | No disponible | No disponible | No disponible | No disponible |

Los unicos artefactos comparables documented en la informacion proporcionada son las otras tres posteriores del mismo autor, publicadas en el mismo repositorio de cuenta.

## Limitaciones y advertencias

- Pesos anonimos en revision doble ciego: el articulo y la metodologia no estan disponibles publicamente, por lo que no se ha podido validar el metodo.
- Licencia no declarada: no queda claro el uso comercial permitido sobre el adaptador; habra que consultar la licencia del modelo base Qwen3.6-27B, que tampoco se especifica aqui.
- Rendimiento no publicado: no hay resultados de benchmarks que justifiquen las afirmaciones del metodo.
- El adaptador esta entrenado especificamente sobre MMLU-Pro; fuera de ese dominio su comportamiento no esta caracterizado.
- El muestreo de 16 adaptadores multiplica el coste computacional de la inferencia en comparacion con una pasada unica.
- Los enlaces apuntan a un repositorio de GitHub anonimo y a una cuenta de Hugging Face anonima, con riesgo de desaparicion tras la resolucion de la revision.
- No se dispone de informacion sobre sesgos, idiomas, alucinacion ni limitaciones de contexto del modelo base; deberan consultarse en la model card de Qwen/Qwen3.6-27B.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/anonymous2paper/SketchLoRA-Qwen3.6-27B-MMLU-Pro
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Codigo: https://github.com/anonymouspaper987/SketchLoRA
- SketchLoRA-Qwen3.5-9B-MMLU-Pro: https://huggingface.co/anonymous2paper/SketchLoRA-Qwen3.5-9B-MMLU-Pro
- SketchLoRA-Gemma-4-31B-MMLU-Pro: https://huggingface.co/anonymous2paper/SketchLoRA-Gemma-4-31B-MMLU-Pro
- SketchLoRA-Qwen3.5-9B-MATH: https://huggingface.co/anonymous2paper/SketchLoRA-Qwen3.5-9B-MATH
- SketchLoRA-Qwen3.5-9B-Open-Jev: https://huggingface.co/anonymous2paper/SketchLoRA-Qwen3.5-9B-Open-Jev
