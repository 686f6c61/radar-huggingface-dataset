# ElytronSystems/Nemotron-3.5-Decision-pulsar-k4

## Resumen

Nemotron-3.5-Decision-pulsar-k4 es un contenedor de inferencia listo para servir del modelo NVIDIA-Nemotron-3.5-Decision-8B-BF16, cuantizado a EXL3 con 4,0 bits por peso (bpw) y empaquetado en el formato del motor pulsar. Lo publica ElytronSystems, un tercero no afiliado a NVIDIA, y esta pensado para ejecutarse exclusivamente en el motor pulsar (a partir de la version v0.5.9-beta.10). El modelo base es un modelo de decision: lee un estado (texto, documentacion, llamadas a herramientas) y responde preguntas de si/no, de eleccion entre varias opciones o de puntuacion en una escala ordenada, devolviendo en cada caso la probabilidad asociada.

La relevancia practica del contenedor reside en el ahorro de memoria y en la compatibilidad con GPU antiguas: el repositorio ocupa 9,6 GB, el contenedor pesa 4,8 GB en disco y se ejecuta en una Quadro RTX 6000 (Turing, sm_75) en un solo proceso junto a los contenedores Embed-8B, Rerank-8B y Parse, consumiendo unos 18 GiB de los 24 disponibles. Los pesos cuantizados (decoder linears) suman aproximadamente 4.251.537.664 parametros segun los metadatos del Hub.

La version actual, actualizada el 30 de diciembre de 2026, recuantiza el modelo con calibracion bidireccional (el modelo lee la entrada en ambos sentidos) y reduce el error medio de probabilidad un 28 % respecto a la version anterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Ministral3/Nemotron-3.5-Decision); linears de decoder cuantizados, embeddings, normas y cabeza de salida en BF16 |
| Parametros totales | 4.251.537.664 en pesos (metadatos Hub); el modelo base es de 8B |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | Hasta 131.072 tokens por lectura de estado (16.384 antes de pulsar v0.5.9-beta.14) |
| Tipos de cuantizacion | EXL3 4,0 bpw (codebook `mul1`, exllamav3 1.7.6); pesos de atencion y MLP en EXL3, embeddings, normas y cabeza de salida en BF16 |
| Idiomas soportados | No disponibles |
| Licencia | OpenMDW-1.1 (heredada del modelo de NVIDIA) |
| Formato de pesos | safetensors dentro del contenedor pulsar (libreria `pulsar`, con codigo personalizado) |

## Arquitectura y entrenamiento

El modelo es un modelo de decision derivado de NVIDIA-Nemotron-3.5-Decision-8B-BF16, que a su vez se apoya en la familia Ministral3 (segun las etiquetas del repositorio). No se han publicado datos sobre la arquitectura interna detallada ni sobre el proceso de entrenamiento del modelo base en la informacion disponible. Lo que si detalla la model card es el proceso de cuantizacion: los linears del decoder (atencion q/k/v/o y MLP gate/up/down) se cuantizaron con exllamav3 1.7.6, codebook `mul1`, a 4,0 bpw, y se reempaquetaron byte a byte en el contenedor de pulsar. Los embeddings de tokens y las normas se conservan tal como los distribuye NVIDIA en BF16, y la cabeza de salida conserva las 256 filas con las que el modelo responde, tambien en BF16, omitiendo el resto.

La innovacion tecnica principal es la calibracion bidireccional: el modelo lee la entrada en ambos sentidos, por lo que las estadisticas de calibracion se recogieron de esa forma, ejecutando el codigo de NVIDIA sobre peticiones de decision reales. La version del 30 de diciembre de 2026 sustituye la calibracion anterior, que era solo de izquierda a derecha. El repositorio incluye un fichero `SHA256SUMS` que cubre todos los ficheros salvo el propio fichero y `.gitattributes`.

## Capacidades

- Clasificacion y decision sobre un estado: preguntas de si/no (`noul`), eleccion entre dos o mas opciones (`choice`) y seleccion de un nivel en una escala ordenada (`score`).
- Devuelve probabilidades calibradas para cada respuesta, lo que permite fijar umbrales de actuacion.
- Lectura de estados de hasta 131.072 tokens, con rechazo de entradas mas largas (nunca truncado).
- Multiples preguntas nombradas sobre el mismo estado en una sola peticion (`POST /v1/systemone`).
- Optimizacion con varias preguntas sobre estados largos mediante `decision_attention_layout: state_sees_no_questions`, que lee el estado una sola vez (con probabilidades ligeramente distintas al modo por defecto).
- Ejecucion en GPU Turing (sm_75) en un unico proceso pulsar junto a Embed-8B, Rerank-8B y Parse.
- No dispone de generacion de texto libre, tool calling ni modo pensamiento segun la informacion disponible; su salida es siempre una respuesta con probabilidad.

## Casos de uso

- Triaje de tickets de soporte: con un estado que contiene el ticket, el modelo responde a preguntas como si el caso es urgente (`noul`) y a que equipo asignarlo (`choice` con criterios billing/support), devolviendo probabilidades para enrutar automaticamente con umbrales.
- Automatizacion de back office con documentacion larga: gracias a sus 131.072 tokens de contexto, puede evaluar un contrato o expediente completo y responder varias preguntas de cumplimiento o puntuacion (`score`) en una sola ejecucion.
- Moderacion y clasificacion de contenido: plasmar politicas en preguntas de si/no o escalas ordenadas y usar las probabilidades para decidir entre revision automatica y revision humana.
- Enrutado de llamadas a herramientas: con el estado formado por el historial y las herramientas disponibles, decidir si hay que invocar una herramienta (`noul`) y cual (`choice`).
- Evaluacion de calidad en pipelines de datos: puntuar muestras en escalas ordenadas para filtrar o priorizar conjuntos de entrenamiento.
- Sistemas de recuperacion en dos fases: combinado en el mismo proceso pulsar con Embed-8B y Rerank-8B, decidir sobre los resultados recuperados si son relevantes para la consulta del usuario.
- Despliegue en hardware legado: su ejecucion en Quadro RTX 6000/RTX 5000 (Turing) permite incorporar decisiones basadas en modelos de 8B a infraestructura que no admite kernels modernos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card si publica una evaluacion de calidad de la cuantizacion frente al modelo sin cuantizar, con 580 preguntas no vistas durante la calibracion (texto, documentacion y llamadas a herramientas), decodificando los pesos EXL3 y ejecutandolos en el codigo de NVIDIA en float16:

| Pesos | Misma respuesta | KL media | KL peor | Diferencia media de probabilidad | Peor diferencia |
|---|---|---|---|---|---|
| Version actual | 566 / 580 | 0,0036 | 0,13 | 0,021 | 0,23 |
| Version anterior (antes del 2026-12-30) | 561 / 580 | 0,0050 | 0,10 | 0,025 | 0,20 |

El error medio es aproximadamente un 28 % menor que el de la version anterior (rango del 95 %: 9 % a 43 %); la diferencia en coincidencia de respuestas es demasiado pequena para ser concluyente. Las probabilidades cambian respecto a la version anterior, por lo que los umbrales de actuacion deben recalibrarse con el nuevo contenedor.

En cuanto a velocidad, en una Quadro RTX 6000 el modelo tarda unos 115 ms en una peticion corta con una pregunta y alcanza entre 1.700 y 1.900 tokens/s con entradas largas. Una lectura de 131.072 tokens tarda unos 15 minutos en una Quadro RTX 5000.

## Requisitos de hardware

- VRAM: el contenedor pesa 4,8 GB en disco; junto a Embed-8B, Rerank-8B y Parse ocupa unos 18 GiB de una GPU de 24 GiB. No se indica la VRAM aislada del contenedor de Decision.
- Memoria de trabajo adicional por longitud de lectura: unos 1,1 GB a 16.384 tokens, 1,8 GB a 32.768 tokens y 6,1 GB a 131.072 tokens.
- GPU probadas por el autor: Quadro RTX 6000 (Turing, sm_75) para el conjunto completo y Quadro RTX 5000 para la medicion de 131.072 tokens. No se mencionan A100, H100 ni RTX 4090.
- Encaje en GPU consumer: no disponible; la unica referencia es Turing profesional (Quadro RTX).
- Despliegue: exclusivamente con el motor pulsar (`pulsar-server -m /path/to/this/repo --host 127.0.0.1 --port 8400`), version v0.5.9-beta.10 o posterior. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: unos 115 ms por peticion corta con una pregunta y 1.700-1.900 tokens/s en entradas largas sobre Quadro RTX 6000; lectura completa de 131.072 tokens en unos 15 minutos sobre Quadro RTX 5000.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Motor | Notas |
|---|---|---|---|---|---|
| ElytronSystems/Nemotron-3.5-Decision-pulsar-k4 | 4,25B en pesos (base 8B) | 131.072 tokens | OpenMDW-1.1 | pulsar | EXL3 4,0 bpw; calibracion bidireccional; 4,8 GB en disco |
| ElytronSystems/Nemotron-3.5-Decision-pulsar-bf16 | No disponible | 131.072 tokens | OpenMDW-1.1 | pulsar | Mismos pesos sin cuantizar, segun la model card |
| nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16 | 8B | No disponible | OpenMDW-1.1 | Codigo de NVIDIA | Modelo base oficial; referencia de calidad |

El repositorio hermano Nemotron-3.5-Decision-pulsar-k4 se distingue del bf16 por la cuantizacion EXL3 (menos memoria y ejecucion en Turing) y de la version oficial de NVIDIA por su empaquetado para pulsar. No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Es una compilacion no oficial, no afiliada ni respaldada por NVIDIA; la model card de NVIDIA (`NVIDIA_MODEL_CARD.md`, incluida en el repositorio) sigue siendo aplicable en cuanto a uso previsto, limitaciones y seguridad.
- Solo carga en el motor pulsar (v0.5.9-beta.10 o superior); no hay soporte para otros runtimes.
- Las probabilidades de la version actual difieren de las de la version anterior: cualquier umbral de decision debe revisarse con datos propios.
- El modo `state_sees_no_questions` produce probabilidades algo distintas al modo por defecto; conviene comparar ambos antes de usarlo en produccion.
- El tercer layout de atencion de NVIDIA (`state_sees_all_questions`) no esta soportado.
- Las entradas de mas de 131.072 tokens se rechazan, nunca se recortan; las lecturas muy largas exigen mucha mas memoria (6,1 GB a 131.072 tokens) y tiempo (unos 15 minutos en Quadro RTX 5000).
- El modelo no genera texto: solo devuelve respuestas con probabilidad, por lo que no sirve para tareas generativas.
- No hay informacion publicada sobre sesgos, idiomas soportados ni riesgo de alucinacion especifico de este contenedor.
- Licencia OpenMDW-1.1: consultar sus terminos antes de uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ElytronSystems/Nemotron-3.5-Decision-pulsar-k4
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16
- Version sin cuantizar del contenedor: https://huggingface.co/ElytronSystems/Nemotron-3.5-Decision-pulsar-bf16
- Contenedor hermano Embed-8B: https://huggingface.co/ElytronSystems/Nemotron-3.5-Embed-pulsar-k4
- Contenedor hermano Rerank-8B: https://huggingface.co/ElytronSystems/Nemotron-3.5-Rerank-pulsar-k4
- Contenedor hermano Parse: https://huggingface.co/ElytronSystems/Nemotron-3.5-Parse-pulsar-f16
- Motor pulsar: https://github.com/tylerwagler/pulsar
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
