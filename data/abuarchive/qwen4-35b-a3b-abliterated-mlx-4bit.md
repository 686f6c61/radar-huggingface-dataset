# abuarchive/Qwen4-35B-A3B-abliterated-MLX-4bit

## Resumen

Qwen4-35B-A3B-abliterated-MLX-4bit es una cuantizacion en 4 bits para Apple Silicon del modelo Qwen4-35B-A3B en su variante abliterated (con el comportamiento de rechazo eliminado). Lo publica el usuario abuarchive, que parte del modelo intermedio de OrcaRouter (orcarouter/Qwen4-35B-A3B-abliterated), a su vez derivado del Qwen4-35B-A3B oficial de Qwen. No es un modelo oficial: es un artefacto de cuantizacion orientado a ejecucion local en Macs con chips de la serie M mediante la libreria MLX.

El modelo original es un transformer de tipo mezcla de expertos (MoE) con 35B parametros totales y 3B parametros activos por token, lo que lo situa en la franja de modelos grandes pero con coste de inferencia contenido. Esta version concreta ocupa 32,66 GB en disco y reduce el peso en memoria hasta 21,14 GB si se mantiene la tabla de embeddings n-gram en SSD, lo que la hace viable en equipos Apple con memoria unificada de 32 GB o mas.

Su relevancia es doble: por un lado, demuestra el flujo de cuantizacion mixta (expertos en 4 bits, resto de capas en 8 bits) sobre arquitecturas MoE con atencion lineal e hyper-connections; por otro, al estar abliterated, se dirige explicitamente a investigacion de mecanismos de rechazo y red teaming, no a uso comercial generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con atencion lineal, expertos enrutados y hyper-connections |
| Parametros totales | 35B |
| Parametros activos | 3B (aproximado, segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX affine 4-bit (grupo 64) en expertos y tabla n-gram; 8-bit en atencion, atencion lineal, experto compartido, hyper-connections, embeddings y LM head; BF16 en router y norms |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), libreria mlx |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 35B parametros totales y aproximadamente 3B activos por token, combinando atencion tradicional con capas de atencion lineal, un experto compartido y mecanismos de hyper-connections. Esta variante anade una tabla de embeddings n-gram de 11,52 GB que actua como tabla de consulta: cada token lee solo unas pocas filas, lo que permite mantenerla en disco sin penalizacion severa de latencia. El modelo tambien incluye un cabezal MTP (multi-token prediction) en el original, aunque esta cuantizacion no lo incorpora.

La cuantizacion la realiza abuarchive a partir del build MLX de 43 GB de OrcaRouter (expertos en 6 bits, tabla n-gram en 5 bits, resto en 8 bits), re-cuantizando a 4 bits los expertos y la tabla n-gram con grupo de 64, y manteniendo el resto en 8 bits. El tokenizador, la plantilla de chat y la configuracion de generacion no se modifican. No se dispone de informacion sobre el dataset de entrenamiento original ni sobre el proceso de abliteration mas alla de que elimina el comportamiento de rechazo. El razonamiento esta activado por defecto y se emite entre etiquetas think.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento multi-paso con modo de pensamiento activado por defecto (etiquetas think).
- Generacion de codigo, incluyendo Python, con calidad verificada en la medicion de perplejidad del autor.
- Capacidad de seguir instrucciones y mantener conversaciones multi-turno mediante plantilla de chat.
- No incluye vision: el codificador visual del modelo original no esta presente en esta cuantizacion.
- No incluye el cabezal MTP (multi-token prediction) del original.
- Comportamiento de rechazo eliminado (abliterated): responde a peticiones que el modelo original declina.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion de mecanismos de rechazo: el modelo permite estudiar como se distribuyen las representaciones asociadas al rechazo en un MoE de 35B, comparando respuestas con la version original no abliterated.
- Red teaming y evaluacion de seguridad: util para generar respuestas que un modelo alineado bloquearia y analizar su contenido en entornos controlados.
- Inferencia local en Apple Silicon: con 21,14 GB de pico de memoria (tabla n-gram en SSD) cabe en Macs de 32 GB o mas, permitiendo ejecutar un MoE de 35B sin GPU dedicada.
- Generacion de codigo en local: el autor verifica fidelidad sobre Python; util para asistentes de programacion offline en entornos con requisitos de privacidad.
- Experimentacion con cuantizacion mixta: sirve como referencia para reproducir el pipeline de re-cuantizacion (expertos 4 bits, resto 8 bits) sobre otras arquitecturas MoE.
- Prototipado de chat multilingue en ingles y chino: para aplicaciones que requieran conversacion en esos dos idiomas sin depender de APIs externas.
- Docencia e investigacion academica: permite estudiar el efecto de la cuantizacion agresiva (4 bits) en la fidelidad de prediccion (91,5% de acuerdo top-1 frente a la referencia).

## Benchmarks y rendimiento

| Metrica | MLX-4bit | MLX-2bit | OrcaRouter MLX-34GB (referencia) |
|---|---:|---:|---:|
| Tamano en disco | 32,66 GB | 26,62 GB | 33,77 GB |
| Bits por peso (bpw) | 4,71 | 3,84 | 4,86 |
| Acuerdo top-1 | 91,5% | 83,0% | – |
| Perplejidad | 1,987 | 2,471 | 1,944 |

El acuerdo top-1 y la perplejidad se midieron con el script ppl.py sobre 4.096 tokens de prosa en ingles y codigo Python, contexto corto. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; el autor remite a los benchmarks de rechazo y capacidad de OrcaRouter, medidos sobre su modelo BF16.

## Requisitos de hardware

- Memoria en disco: 32,66 GB de pesos.
- Memoria en RAM con tabla n-gram en memoria (mlx-lm estandar): 32,66 GB de pesos, mas cache KV y buffers de ejecucion.
- Memoria en RAM con tabla n-gram en SSD (script mlx_mmap_ngram.py): 21,14 GB de pesos; un prompt de 9.500 tokens alcanzo un pico de 23,4 GB.
- Hardware objetivo: Apple Silicon (chips de la serie M) con memoria unificada de 32 GB o superior para el modo con tabla en SSD; 48 GB o mas recomendable para el modo con tabla en memoria.
- GPU dedicadas (A100, H100, RTX 4090): no aplicable; el formato MLX esta pensado para Apple Silicon.
- Despliegue: mlx-lm (requiere la PR #2140, no incluida aun en release; probado con mlx 0.32.5 y commit 7b35ab5), con CLI mlx_lm.generate y servidor mlx_lm.server, o el script mlx_mmap_ngram.py para el modo SSD.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-MLX-4bit | 35B totales / 3B activos | no disponible | 4-bit MLX (4,71 bpw) | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-abliterated-MLX-2bit | 35B totales / 3B activos | no disponible | 2-bit MLX (3,84 bpw) | Apache 2.0 | Hugging Face (abuarchive) |
| OrcaRouter Qwen4-35B-A3B-abliterated-MLX | 35B totales / 3B activos | no disponible | 4/5-bit MLX (4,86 bpw) | Apache 2.0 | Hugging Face (orcarouter) |
| Qwen4-35B-A3B (original) | 35B totales / 3B activos | no disponible | BF16 | Apache 2.0 | Hugging Face (Qwen) |

## Limitaciones y advertencias

- Modelo abliterated: el comportamiento de rechazo ha sido eliminado y respondera a peticiones que el original declina. Uso previsto para investigacion (red teaming, estudio de mecanismos de rechazo); el usuario es responsable del uso y del contenido generado.
- La fidelidad de la cuantizacion se midio solo en ingles y Python y en contexto corto; el rendimiento en contexto largo o en chino no esta verificado.
- Los benchmarks de rechazo y capacidad citados son de OrcaRouter y se midieron sobre su modelo BF16, no sobre esta cuantizacion de 4 bits.
- Solo texto: no incluye codificador visual ni cabezal MTP del original.
- Idiomas limitados a ingles y chino; no se declara soporte de castellano.
- Pesos aun en proceso de subida en el momento de la model card; el tamano del repo figura como 0.0 GB, por lo que la descarga puede no estar completa.
- Requiere una version de mlx-lm no publicada (PR #2140); la integracion en releases oficiales no esta garantizada.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0 heredada de Qwen; permite uso comercial, pero la abliteration puede contravenir las politicas de uso aceptable del modelo original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abuarchive/Qwen4-35B-A3B-abliterated-MLX-4bit
- Modelo base intermedio (OrcaRouter): https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del original: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Build MLX-2bit del mismo autor: https://huggingface.co/abuarchive/Qwen4-35B-A3B-abliterated-MLX-2bit
- Build MLX de referencia de OrcaRouter: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated-MLX
- PR de soporte Qwen4 en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2140
- Commit probado de mlx-lm: https://github.com/ml-explore/mlx-lm/commit/7b35ab57159442082a64f0a8282ea61b4940cd17
