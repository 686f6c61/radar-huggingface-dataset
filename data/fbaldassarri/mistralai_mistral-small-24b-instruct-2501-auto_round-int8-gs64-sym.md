# fbaldassarri/mistralai_Mistral-Small-24B-Instruct-2501-auto_round-int8-gs64-sym

## Resumen

Este repositorio contiene una version cuantizada a INT8 del modelo Mistral Small 24B Instruct 2501, publicado originalmente por Mistral AI. La cuantizacion la ha realizado el usuario fbaldassarri mediante Intel AutoRound v0.17.0, aplicando cuantizacion solo de pesos (weight-only quantization) con 8 bits, tamano de grupo 64 y cuantizacion simetrica. El objetivo es reducir la huella en memoria del modelo original en bfloat16 para facilitar su despliegue en hardware Intel: CPU, iGPU Arc mediante intel-extension-for-pytorch y NPU de las series Core Ultra a traves de OpenVINO.

El modelo base Mistral Small 24B Instruct 2501 es un modelo causal de generacion de texto de tipo instruct/chat, orientado a conversacion, razonamiento y generacion de codigo, con un amplio margen de contexto. Esta version INT8 mantiene la misma interfaz de chat (chat template integrada) y se distribuye en formato safetensors para su carga con la libreria transformers.

La relevancia de este artefacto es practica: documenta de forma reproducible el proceso exacto de cuantizacion (version de auto-round, hiperparametros, tiempo de ejecucion y telemetria de perdida por bloque), lo que permite auditar la calidad de la compresion y replicar el resultado. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral causal LM (transformer decoder-only, model_type: mistral) |
| Parametros totales | 24B en el modelo base; pesos presentes en el repo: 7.334.220.800 (cuantizados a INT8) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Mistral Small 24B Instruct 2501) |
| Tipos de cuantizacion | INT8, group size 64, simetrica, weight-only (WoQ, algoritmo SignRound/SignSGD de AutoRound) |
| Idiomas soportados | en (segun metadatos del Hub) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato auto_round, carga con transformers) |

## Arquitectura y entrenamiento

El modelo subyacente es Mistral Small 24B Instruct 2501, un transformer causal decoder-only de la familia Mistral, ajustado para instrucciones y conversacion. Sobre esos pesos, este repositorio aplica una cuantizacion solo de pesos (woq) a 8 bits con tamano de grupo 64 y esquema simetrico, ejecutada con Intel AutoRound v0.17.0 mediante el algoritmo SignRound (optimizacion SignSGD de los parametros de redondeo).

La calibracion se realizo en CPU con 64 muestras, 256 tokens de longitud de secuencia, batch size 2 y 200 iteraciones, partiendo de pesos en bfloat16. El proceso se ejecuto con transformers 4.55.3 y torch 2.15.0+cpu, y tardo 59.209,3 segundos (986,8 minutos). La telemetria por bloque (40 bloques) reporta una perdida final media de 0,00001, maxima de 0,00007 en el bloque 39, con un factor de mejora medio de 1,74x y mediano de 1,24x; la iteracion optima media fue 191,7 (maxima 199). El bloque 39 es el mas degradado (0,00007 frente a mediana de 0,00000, aproximadamente 36x peor), con una mejora de 1,23x.

## Capacidades

- Generacion de texto conversacional (modelo instruct/chat; requiere usar su chat template integrada).
- Razonamiento y generacion de codigo heredados del modelo base Mistral Small 24B Instruct 2501.
- Soporte multilingue limitado segun metadatos del Hub: solo ingles (en).
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling ni modo de razonamiento explicito.
- Ejecucion en hardware Intel: CPU, iGPU Arc (via intel-extension-for-pytorch) y NPU Core Ultra (via OpenVINO).

## Casos de uso

- Despliegue en servidores con CPU Intel sin GPU: la cuantizacion INT8 reduce el ancho de banda de memoria y permite inferencia en CPU con intel-extension-for-pytorch, adecuada para entornos on-premise sin acelerador dedicado.
- Inferencia en portatiles Core Ultra con NPU: el artefacto esta preparado para ejecutarse en la NPU via OpenVINO, lo que permite asistentes conversacionales locales con bajo consumo.
- Aceleracion con iGPU Arc: en equipos con grafica integrada Intel Arc (por ejemplo Core Ultra 185H) se puede explotar la aceleracion XPU para chat local.
- Reproduccion y auditoria de cuantizacion: el repositorio incluye la receta completa (pipeline y llamada directa a AutoRound) para replicar el proceso y verificar la telemetria de perdida por bloque en investigacion sobre compresion de modelos.
- Prototipado de asistentes conversacionales: con la chat template integrada, es adecuado para experimentar con dialogos multi-turno en ingles.
- Evaluacion comparativa de calidad INT8 frente a bfloat16: permite medir el impacto de la cuantizacion en tareas de generacion de codigo o razonamiento antes de pasar a produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: con pesos INT8 de aproximadamente 7.334.220.800 parametros, el modelo ocupa del orden de 7,3 GB solo en pesos, mas overhead de activaciones y KV cache (no disponible cifra exacta en la informacion proporcionada).
- GPU recomendadas: no se especifican; el artefacto esta orientado a CPU Intel, iGPU Arc y NPU Core Ultra.
- Cabe en consumer GPU: no confirmado en la informacion proporcionada; por tamano de pesos seria posible en GPUs con 8-12 GB o mas, pero no hay validacion documentada.
- Opciones de despliegue: transformers (libreria declarada), intel-extension-for-pytorch, OpenVINO; el tag del Hub incluye text-generation-inference, aunque la model card marca inference: false.
- Latencia y throughput: no disponibles. Como referencia del coste de cuantizacion, el proceso de AutoRound tardo 986,8 minutos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repo (Mistral Small 24B Instruct 2501 INT8, AutoRound) | 24B base (7,33B pesos en repo) | no disponible | INT8 gs64 simetrica WoQ | Apache 2.0 | Hugging Face (fbaldassarri) |
| mistralai/Mistral-Small-24B-Instruct-2501 | 24B | no disponible en la informacion | bfloat16 original | Apache 2.0 | Hugging Face (oficial) |
| Otras cuantizaciones del mismo base (GGUF, AWQ, GPTQ) | 24B base | no disponible | variable | Apache 2.0 | no disponible en la informacion |

## Limitaciones y advertencias

- La cuantizacion introduce perdida de reconstruccion; el bloque 39 esta aproximadamente 36x mas degradado que la mediana, lo que conviene vigilar en tareas sensibles.
- No se han publicado benchmarks que cuantifiquen la caida de calidad frente al modelo en bfloat16.
- El modelo solo declara soporte de ingles en los metadatos; el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion inherente al modelo base; no hay evaluaciones especificas para esta version cuantizada.
- Aunque la licencia es Apache 2.0, el uso comercial debe verificar tambien las condiciones del modelo base oficial.
- La model card marca inference: false en los metadatos YAML, lo que puede indicar que no se ha validado el pipeline de inferencia en el Hub; conviene probar la carga con transformers antes de produccion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de uso ni validacion independiente.
- El proceso de cuantizacion se ejecuto en CPU y tardo casi 17 horas; reproducirlo requiere recursos y tiempo considerables.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fbaldassarri/mistralai_Mistral-Small-24B-Instruct-2501-auto_round-int8-gs64-sym
- Modelo base: https://huggingface.co/mistralai/Mistral-Small-24B-Instruct-2501
- Intel AutoRound (GitHub): https://github.com/intel/auto-round
- Pipeline de cuantizacion: https://git.epicdynamic.com/auto-round-pipeline
- Licencia Apache 2.0: https://choosealicense.com/licenses/apache-2.0/
