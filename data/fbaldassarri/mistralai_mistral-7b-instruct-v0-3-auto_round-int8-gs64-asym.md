# fbaldassarri/mistralai_Mistral-7B-Instruct-v0.3-auto_round-int8-gs64-asym

## Resumen

Esta ficha describe una version cuantizada del modelo Mistral-7B-Instruct-v0.3, publicada por el usuario fbaldassarri en Hugging Face. Se trata de una cuantizacion de solo pesos (weight-only quantization, WoQ) en INT8 con tamano de grupo 64 y esquema asimetrico, generada con el algoritmo SignRound de Intel AutoRound en su version 0.16.1. El modelo resultante mantiene la arquitectura y el comportamiento del original, pero reduce el peso de los pesos para facilitar la inferencia en hardware Intel.

El modelo base, Mistral-7B-Instruct-v0.3, es un transformer causal de 7.000 millones de parametros desarrollado por Mistral AI, ajustado para instrucciones y conversacion, con una ventana de contexto de 32.768 tokens y licencia Apache 2.0. Esta version cuantizada conserva esa licencia y esta pensada explicitamente para ejecucion en CPU Intel, iGPU Arc mediante intel-extension-for-pytorch y NPU (AI Boost) de la serie Core Ultra mediante OpenVINO.

La relevancia de esta ficha es acotada: el artefacto tiene cero descargas y cero likes en el momento de la consulta, y su interes principal es documental, como ejemplo reproducible de un pipeline de cuantizacion AutoRound. El repositorio ocupa 8,4 GB y los safetensors declaran 2.149.847.040 parametros, un dato que no coincide con los 7.000 millones del modelo base y que conviene tratar con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (model_type: mistral) |
| Parametros totales | 2.149.847.040 segun safetensors del repo; el modelo base declara 7.000 millones (discrepancia no aclarada en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el modelo base Mistral-7B-Instruct-v0.3 soporta 32.768 tokens |
| Tipos de cuantizacion | INT8, group size 64, asimetrica, weight-only (WoQ), algoritmo SignRound de AutoRound |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato auto_round), cargable con transformers |

## Arquitectura y entrenamiento

El modelo es una cuantizacion de solo pesos del transformer causal Mistral-7B-Instruct-v0.3. No se reentrena el modelo: se parte de los pesos en bfloat16 y se aplica el algoritmo SignRound de Intel AutoRound, que optimiza los parametros de cuantizacion mediante SignSGD minimizando el error de reconstruccion por bloque. La configuracion registrada es de 8 bits, grupo de 64 y esquema asimetrico, con calibracion sobre 128 muestras, 200 iteraciones, longitud de secuencia 512 y batch de 4, todo en CPU y en bfloat16.

La model card reporta telemetria de calidad por bloque: 32 bloques, con una mejora media del factor de perdida de 1,58x y mediana de 1,29x frente al redondeo simple (round-to-nearest), y un mejor resultado en el bloque 31 con mejora de 1,14x. La duracion registrada de la cuantizacion fue de 24.246,9 segundos (unas 404 minutos). No se documentan datos de entrenamiento adicionales, RLHF ni DPO, ya que se heredan del modelo base. La model card incluye una receta de replicacion mediante el repositorio auto-round-pipeline y un script standalone con la API de AutoRound.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante la plantilla de chat integrada del modelo base.
- Razonamiento y respuesta a instrucciones, heredados de Mistral-7B-Instruct-v0.3.
- Generacion de codigo y matematicas, segun las capacidades del modelo original.
- Soporte de tool calling y function calling, heredado del modelo base (no verificado en esta cuantizacion).
- Capacidades multilingues limitadas: la model card declara solo ingles.
- Inferencia en CPU Intel, iGPU Arc (intel-extension-for-pytorch) y NPU AI Boost de Core Ultra (OpenVINO).
- No se documentan modos de pensamiento, vision ni audio.

## Casos de uso

- Despliegue en estaciones de trabajo sin GPU dedicada: la cuantizacion INT8 permite ejecutar el modelo en CPU Intel con transformers y device_map="auto", reduciendo el consumo de memoria frente a bfloat16.
- Inferencia en portatiles con iGPU Arc: mediante intel-extension-for-pytorch se puede acelerar la generacion en equipos Core Ultra sin tarjeta grafica discreta.
- Asistentes conversacionales locales: el modelo mantiene la plantilla de chat del original y puede gestionar dialogos multi-turno en ingles.
- Prototipado de pipelines de cuantizacion: sirve como artefacto de referencia para validar la receta de AutoRound y el runner de auto-round-pipeline antes de cuantizar otros modelos.
- Evaluacion de calidad de cuantizacion: los indicadores de perdida por bloque permiten comparar el impacto de distintas configuraciones (bits, group size, simetria) sobre el mismo modelo base.
- Generacion de codigo en entornos de desarrollo con CPU: para tareas de autocompletado o explicacion de fragmentos en ingles, siempre que se acepte la latencia de CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye telemetria interna de perdida de reconstruccion por bloque durante la cuantizacion (mejora media de 1,58x frente a round-to-nearest), no metricas de calidad como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; al ser INT8 con group size 64, el peso en memoria es aproximadamente la mitad que en bfloat16, aunque el repositorio ocupa 8,4 GB.
- GPU recomendadas: no se documentan; la model card esta orientada a CPU Intel, iGPU Arc y NPU.
- Cabe en GPU de consumo: previsiblemente si, en tarjetas con 8 GB o mas de VRAM, aunque no hay confirmacion en la informacion disponible.
- Opciones de despliegue: transformers con AutoModelForCausalLM, intel-extension-for-pytorch para CPU/iGPU, OpenVINO para NPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La cuantizacion se realizo en CPU y tardo 404 minutos, dato que no refleja el rendimiento de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Mistral-7B-Instruct-v0.3 INT8 AutoRound) | 7.000 millones (base) | 32.768 (base) | INT8 WoQ, gs64 asim | apache-2.0 | Hugging Face, 0 descargas |
| mistralai/Mistral-7B-Instruct-v0.3 | 7.000 millones | 32.768 | bfloat16 | apache-2.0 | Hugging Face, oficial |
| Otras cuantizaciones comunitarias de Mistral-7B-Instruct-v0.3 (GPTQ, AWQ, GGUF) | 7.000 millones | 32.768 | 4/8 bits | apache-2.0 | Hugging Face, no verificadas en esta busqueda |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La model card declara `inference: false`, lo que sugiere que el autor no garantiza el uso directo del artefacto para inferencia sin verificacion previa.
- Discrepancia entre los parametros declarados en safetensors (2.149.847.040) y los del modelo base (7.000 millones); conviene validar la integridad del checkpoint antes de usarlo en produccion.
- Solo soporta ingles segun la model card; el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion inherente al modelo base, no mitigado por la cuantizacion.
- La cuantizacion INT8 puede introducir degradacion adicional en tareas sensibles, aunque la telemetria reportada sugiere una mejora de reconstruccion frente a round-to-nearest.
- Repositorio con cero descargas y cero likes: no hay evidencia de uso comunitario ni validacion independiente.
- La receta de replicacion apunta a un repositorio externo (git.epicdynamic.com) no verificado en esta busqueda.
- Licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fbaldassarri/mistralai_Mistral-7B-Instruct-v0.3-auto_round-int8-gs64-asym
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- Intel AutoRound (GitHub): https://github.com/intel/auto-round
- Pipeline de replicacion: https://git.epicdynamic.com/auto-round-pipeline
- Licencia Apache 2.0: https://choosealicense.com/licenses/apache-2.0/
