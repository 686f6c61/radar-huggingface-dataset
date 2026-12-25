# cspenn/Qwen4-35B-A3B-Unbound-oQ4e-mtp

## Resumen

Qwen4-35B-A3B-Unbound-oQ4e-mtp es una cuantizacion mixta en formato MLX del checkpoint Qwen4-35B-A3B-Unbound, publicada por el usuario cspenn. El modelo base es un transformer de tipo MoE (mezcla de expertos) con 35.038B parametros logicos en el modelo de lenguaje y un total de 56.823B pesos logicos al incluir la tabla de embeddings N-gram, la torre de vision y una cabeza MTP.

La cuantizacion se ha realizado con oQ (oMLX v0.8.9), aplicando precision mixta por tensor: la mayor parte de los pesos usa 4 bits afines con grupo 64, mientras que una fraccion pequena se conserva en 6, 8 o BF16 bits. El resultado ocupa 32.797 GiB en disco (35.2 GB de repo) con una media efectiva de 4.958 bits por peso, lo que facilita ejecutar un modelo de mas de 35B en hardware Apple Silicon con memoria unificada. Incorpora una cabeza MTP (multi-token prediction) para decodificacion especulativa.

Es relevante porque demuestra una via practica de comprimir modelos MoE grandes manteniendo determinadas capas en mayor precision, y porque el checkpoint incluye vision y MTP, lo que habilita tareas multimodales y aceleracion de inferencia en el ecosistema MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con torre de vision y cabeza MTP (tipo qwen4_moe) |
| Parametros totales | 56.823B logicos en el checkpoint; 35.038B en el modelo de lenguaje |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | oQ mixta: 4/6/8 bits afines, BF16, embeddings N-gram 4-bit grupo 32 |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | MLX safetensors |

Distribucion de cuantizacion:

| Formato | Pesos logicos | Porcentaje | Almacenamiento | Bits/peso efectivos |
|---|---|---|---|---|
| Afin 4-bit, grupo 64 | 33.018B | 58.106% | 17.297 GiB | 4.50 |
| Afin 6-bit, grupo 64 | 0.509B | 0.895% | 0.385 GiB | 6.50 |
| Afin 8-bit, grupo 128 | 0.129B | 0.227% | 0.124 GiB | 8.25 |
| Afin 8-bit, grupo 64 | 2.218B | 3.903% | 2.195 GiB | 8.50 |
| BF16 | 0.470B | 0.827% | 0.875 GiB | 16.00 |
| I64 | 0.000B | 0.000% | 0.000 GiB | 64.00 |
| N-gram afin 4-bit, grupo 32 | 20.480B | 36.042% | 11.921 GiB | 5.00 |
| Total | 56.823B | 100% | 32.797 GiB | 4.958 |

Desglose por componente:

| Componente | Pesos logicos | Almacenamiento |
|---|---|---|
| Modelo de lenguaje | 35.038B | 21.012 GB / 19.569 GiB |
| Embedding N-gram | 20.480B | 12.800 GB / 11.921 GiB |
| Vision | 0.447B | 0.893 GB / 0.832 GiB |
| Cabeza MTP | 0.859B | 0.510 GB / 0.475 GiB |
| Total | 56.823B | 35.215 GB / 32.797 GiB |

## Arquitectura y entrenamiento

El checkpoint deriva de Qwen4-35B-A3B-Unbound, un modelo MoE: el modelo de lenguaje concentra 35.038B pesos logicos repartidos en expertos, de forma que solo una fraccion se activa por token ("A3B" sugiere del orden de 3B parametros activos, aunque el dato no se confirma en la informacion disponible). Incluye ademas una torre de vision de 0.447B, una tabla de embeddings N-gram de 20.480B y una cabeza MTP de 0.859B para prediccion multi-token.

El proceso de cuantizacion emplea oQ (oMLX v0.8.9), que asigna precision de manera diferenciada: los pesos del modelo de lenguaje se cuantizan mayoritariamente a 4 bits afines con grupo 64, se elevan a 6 u 8 bits ciertas capas mas sensibles y se mantienen 0.470B en BF16. La tabla N-gram usa 4 bits con grupo 32. No se dispone de datos sobre tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en el modelo de lenguaje MoE.
- Procesamiento de imagenes mediante la torre de vision de 0.447B incluida en el checkpoint.
- Prediccion multi-token mediante la cabeza MTP, orientada a decodificacion especulativa.
- Soporte de modelos MoE con enrutado por expertos.
- Capacidades multilingues: no disponible.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Agentes y razonamiento multi-paso: no disponible.
- Modo de razonamiento explicativo (etiquetas think): no disponible.

## Casos de uso

- Inferencia local en Apple Silicon: con 32.797 GiB en formato MLX, el modelo cabe en Macs de 64 GB o superiores y permite ejecutar un MoE de 35B sin GPU dedicada, usando el framework mlx.
- Asistencia multimodal en escritorio: la torre de vision integrada permite describir imagenes, extraer texto de capturas o responder preguntas sobre documentos escaneados en flujos locales.
- Prototipado de agentes con decodificacion acelerada: la cabeza MTP permite implementar decodificacion especulativa en MLX y reducir latencia por token en tareas iterativas.
- Investigacion sobre cuantizacion de MoE: la distribucion mixta de bits permite estudiar el impacto de mantener capas en 6 u 8 bits frente a la cuantizacion uniforme a 4 bits.
- Desarrollo y pruebas offline en portatiles: al no requerir conexion ni servicios externos, sirve para validar prompts y pipelines en entornos sin red.
- Generacion de codigo en entornos locales: el modelo base Qwen familia Qwen4 tiene vocacion de codigo, aunque la informacion disponible no detalla el rendimiento; puede integrarse en editores via MLX sin salida a la nube.
- Evaluacion comparativa de checkpoints cuantizados: util como referencia para medir perplejidad y calidad frente al checkpoint original de Qwen4-35B-A3B-Unbound.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: 32.797 GiB de pesos (35.215 GB de repo); la descarga completa requiere al menos 36 GB libres.
- Memoria para inferencia: no disponible de forma oficial; el checkpoint se cuantiza para memoria unificada de Apple Silicon, por lo que se recomienda al menos 36-48 GB para cargar los pesos y mantener KV cache.
- GPU compatibles: el formato es MLX, orientado a Apple Silicon (series M). No es ejecutable directamente en CUDA sin conversion de formato.
- Consumer GPU: no aplicable en su formato actual; en GPU NVIDIA requeriria convertir los pesos a otro formato, lo que no se documenta aqui.
- Opciones de despliegue: mlx y mlx-lm para Apple Silicon. vLLM, llama.cpp, Ollama y TGI no estan soportados para este formato MLX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-oQ4e-mtp | 56.823B logicos (35.038B LM) | No disponible | MLX safetensors (4.958 bits/peso) | No disponible | Hugging Face (0 descargas) |
| Modelo base Qwen4-35B-A3B-Unbound | No disponible (35.038B LM) | No disponible | No disponible en esta ficha | No disponible | Referencia del autor |
| Cuantizaciones oQ de otros modelos Qwen | Variable | No disponible | MLX safetensors | Segun modelo base | Repositorios oQ |

No se dispone de datos suficientes para comparar rendimiento frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion a 4 bits puede degradar la calidad respecto al modelo base, especialmente en tareas sensibles como matematicas o codigo; la precision mixta mitiga el efecto, pero no lo elimina.
- El checkpoint solo funciona con MLX; no es portable a otros runtimes sin conversion.
- Sensibilidad del autor: 0 descargas y 0 likes; el repositorio es reciente (creado el 24 de diciembre de 2026) y no se ha validado ampliamente.
- Licencia no disponible: no debe asumirse libre de restricciones para uso comercial hasta confirmar la licencia del modelo base.
- Idiomas y contexto no documentados.
- Riesgo de alucinacion inherente a modelos de lenguaje; la cuantizacion puede aumentarlo.
- La cabeza MTP requiere implementacion especifica; su mal uso puede reducir la calidad de la salida.

## Enlaces

- Hugging Face: https://huggingface.co/cspenn/Qwen4-35B-A3B-Unbound-oQ4e-mtp
- Repositorio oQ: https://github.com/jundot/omlx
