# dendriteholdings/Ingot-IV-35B-Q2

## Resumen

Ingot-IV-35B-Q2 es una cuantizacion GGUF de 2 bits del modelo Qwen/Qwen4-35B-A3B, un transformer de tipo mixture-of-experts con 55.518.065.792 parametros totales. El modelo no lo ha entrenado dendriteholdings desde cero: es el resultado de un certamen de cuantizacion celebrado en Ingot, una subred de Bittensor en la que los mineros compiten por producir la copia cuantizada que mas se aproxima al modelo profesor original en BF16. La ficha corresponde a la submission ganadora del minero con hotkey `5FZSeanfHKvfhS2XbnBUSSq3uFv6JxAWFpcSA5ZqmNdQVu7h` (uid 100), publicada como espejo publico.

La metrica de seleccion es la divergencia KL entre las distribuciones del siguiente token del profesor BF16 y las del candidato, agregada por dominio y ponderada por la proporcion de muestras de cada uno. El modelo ganador obtuvo una KL de 0,30865 frente a los 0,33206 del "king" al que desplazo, lo que lo situa como la cuantizacion mas fiel de su evaluacion. El resultado es un fichero de aproximadamente 18,1 GB que comprime un modelo de 55.500 millones de parametros en un espacio manejable para hardware de consumo, a costa de una perdida de fidelidad medible y de requerir un fork especifico de llama.cpp.

Su relevancia practica es doble: por un lado demuestra que las tecnicas de cuantizacion agresiva (2 bits con rotacion de Hadamard) pueden mantener una fidelidad razonable frente al profesor; por otro, ilustra un caso de uso de Bittensor orientado a la produccion de artefactos de inferencia verificables. No obstante, es un modelo de nicho: depende de un runtime no estandar y su calidad fuera del conjunto de evaluacion de Ingot no esta documentada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (hereda la de Qwen/Qwen4-35B-A3B) |
| Parametros totales | 55.518.065.792 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2 (2 bits), con rotacion de Hadamard; fichero `Ingot-IV-35B-PQ2_0.gguf` |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (layout, tokenizer y rotacion de Hadamard de Ingot-genesis-35B-Q2) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen4-35B-A3B, un transformer con arquitectura mixture-of-experts segun se deduce de la nomenclatura "A3B" (3.000 millones de parametros activos) y de los 55.518.065.792 parametros totales reportados en safetensors. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo original recibio RLHF o DPO; esos datos corresponden al modelo base y no se incluyen en la model card de esta cuantizacion.

La innovacion tecnica de esta ficha no esta en el entrenamiento sino en el proceso de cuantizacion. El minero aplico una cuantizacion de 2 bits con rotacion de Hadamard, una transformacion ortogonal que redistribuye la energia de los pesos para reducir el error de redondeo en regimenes de muy baja precision. El fichero resultante reutiliza el layout, el tokenizer y la rotacion de Hadamard del modelo dendriteholdings/Ingot-genesis-35B-Q2, pero con los pesos del minero. La evaluacion se realizo midiendo la divergencia KL por token de respuesta entre el profesor BF16 y el candidato, lo que constituye una metrica de fidelidad distribucional mas fina que una simple perplejidad.

## Capacidades

- Generacion de texto conversacional, segun el pipeline declarado (`text-generation`) y la etiqueta `conversational`.
- Razonamiento y codigo: heredados del modelo base Qwen4-35B-A3B, aunque no se documenta su rendimiento tras la cuantizacion a 2 bits.
- Soporte de tool calling y function calling: presumiblemente heredado del modelo base, no verificado en esta cuantizacion.
- Capacidades de agente y razonamiento multi-paso: no documentadas para esta version.
- Capacidades multilingues: no disponibles; la model card no especifica idiomas.
- Vision: el fichero principal es solo texto; la model card indica que se puede anadir la torre de vision de Ingot-genesis-35B-Q2 como proyector (`mmproj`), pero advierte que no fue creada para estos pesos y que la calidad de imagen no esta probada.
- Modo thinking: no documentado.

## Casos de uso

- Evaluacion de tecnicas de cuantizacion: el modelo sirve como referencia empirica de hasta donde llega la fidelidad de una cuantizacion a 2 bits con rotacion de Hadamard, util para investigadores que comparan metodos de compresion.
- Despliegue en hardware con VRAM limitada: con unos 18,1 GB de pesos, permite ejecutar un modelo de 55.500 millones de parametros en GPUs de consumo de gama alta (24 GB) o en configuraciones multi-GPU modestas, algo inviable con el modelo en BF16.
- Experimentacion con subredes Bittensor: sirve como artefacto de referencia para mineros y validadores que quieran reproducir la evaluacion de Ingot o comparar sus propias cuantizaciones contra esta.
- Prototipado de asistentes conversacionales en local: la etiqueta `conversational` y el soporte de llama-server permiten levantar un endpoint compatible con la API de OpenAI para pruebas de integracion sin depender de la nube.
- Investigacion sobre degradacion por cuantizacion: al conocer la KL exacta frente al profesor (0,30865), se puede estudiar como se traduce esa divergencia en tareas concretas de generacion.
- Reproducibilidad de pipelines de inferencia: el commit fijado del fork de llama.cpp (`40e2018`) permite reconstruir exactamente el entorno con el que se evaluo el modelo, util para auditorias.

## Benchmarks y rendimiento

La unica metrica publicada es la divergencia KL frente al profesor BF16 en la evaluacion de Ingot:

| Modelo | KL (menor es mejor) |
|---|---|
| Ingot-IV-35B-Q2 (este modelo) | 0,30865 |
| King al que desplazo | 0,33206 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 18,1 GB solo para los pesos; con overhead de contexto y cache KV, se recomienda contar con 20-24 GB.
- GPU recomendadas: RTX 4090 (24 GB) para el modelo solo texto; A100 40 GB o H100 para mayor margen de contexto y throughput.
- Cabe en GPU de consumo: si, en RTX 4090 y previsiblemente en RTX 3090 (24 GB), con contexto limitado.
- Opciones de despliegue: exclusivamente el fork de Dendrite de llama.cpp de PrismML en el commit `40e2018`; llama.cpp estandar no ejecuta el fichero. El comando documentado es `llama-server -m Ingot-IV-35B-PQ2_0.gguf -ngl 99 -fa on --jinja --spec-type ngram-mod`.
- Latencia y throughput: no disponibles. La flag `--spec-type ngram-mod` sugiere decodificacion especulativa basada en n-gramas, que puede mejorar el throughput en cargas repetitivas, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ingot-IV-35B-Q2 | 55.518.065.792 | no disponible | no disponible | GGUF Q2 | Requiere fork de llama.cpp; KL 0,30865 |
| Qwen/Qwen4-35B-A3B (profesor) | 55.518.065.792 | no disponible | no disponible | safetensors BF16 | Modelo original sin cuantizar; referencia de calidad |
| Ingot-genesis-35B-Q2 | no disponible | no disponible | no disponible | GGUF Q2 | Mismo layout y rotacion; pesos distintos |

No se dispone de datos de rendimiento comparativo mas alla de la KL frente al profesor, por lo que la comparativa se limita a parametros, formato y disponibilidad.

## Limitaciones y advertencias

- La cuantizacion a 2 bits introduce una divergencia medible frente al profesor (KL 0,30865 por token de respuesta); la degradacion en tareas especificas no esta cuantificada.
- Requiere un fork no estandar de llama.cpp en un commit concreto; no funciona con llama.cpp, Ollama, vLLM ni TGI estandar, lo que complica el despliegue en produccion.
- La licencia no esta disponible, lo que impide confirmar si se permite uso comercial; hay que consultar la licencia del modelo base Qwen/Qwen4-35B-A3B antes de cualquier uso productivo.
- La calidad con imagenes es no probada: el proyector de vision pertenece a otro modelo y no fue entrenado para estos pesos.
- El modelo solo ha sido evaluado en el conjunto de Ingot; no hay benchmarks publicos de MMLU, HumanEval o GSM8K que permitan estimar su rendimiento real.
- Riesgo de alucinacion: no documentado, pero inherente a los modelos de lenguaje y potencialmente agravado por la cuantizacion agresiva.
- Sesgos: no documentados; se heredan los del modelo base, desconocidos en esta ficha.
- Idiomas soportados: no disponibles, lo que impide garantizar calidad multilingue.
- El modelo es un espejo de una submission de un minero; no hay garantia de mantenimiento ni soporte por parte de dendriteholdings.

## Enlaces

- Hugging Face: https://huggingface.co/dendriteholdings/Ingot-IV-35B-Q2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo de referencia de layout: https://huggingface.co/dendriteholdings/Ingot-genesis-35B-Q2
- Fork de llama.cpp: https://github.com/DendriteLabs/llama.cpp
- Commit de evaluacion: https://github.com/DendriteLabs/llama.cpp/commit/40e2018879d328e41cb0695ecaa862755172612c
- Proyector de vision Q8_0: https://huggingface.co/dendriteholdings/Ingot-genesis-35B-Q2/blob/a07ee8476d10a82f390a2714537cb53fa9f01c37/Ingot-genesis-35B-Q2-mmproj-Q8_0.gguf
- Proyector de vision BF16: https://huggingface.co/dendriteholdings/Ingot-genesis-35B-Q2/blob/a07ee8476d10a82f390a2714537cb53fa9f01c37/Ingot-genesis-35B-Q2-mmproj-BF16.gguf
