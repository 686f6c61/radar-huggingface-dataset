# mavis-ai/Gemma4-31B-Q4T

## Resumen

Gemma4-31B-Q4T es una derivada cuantizada del modelo multimodal Google DeepMind Gemma 4 31B (checkpoint instructivo `google/gemma-4-31B-it`), publicada por mavis-ai. No es un fine-tune: se trata de una cuantizacion data-free (sin datos de calibracion) que aplica la receta propietaria Q4T del autor, con un esquema mixto que combina MLPs en 4 bits codificados con trellis (K4, estilo EXL3 con codebook MCG) y proyecciones de atencion en 6 bits afines con grupo 64.

El modelo esta empaquetado especificamente para R.E.V.I.S., un "Cognitive OS" local para IA multiagente en macOS, e incluye un drafter de decodificacion especulativa (MTP `Draft-Q8` mas un `ProposalHead`). Su relevancia practica radica en que reduce un modelo denso multimodal de 31B a 19,95 GB (18,6 GiB) de pesos, lo que permite ejecutarlo en Apple Silicon con un motor de inferencia propio (Q.E.L.V.A.R.I.), a costa de perder compatibilidad con el ecosistema estandar (`mlx-lm`, `transformers`, vLLM).

La arquitectura subyacente es un transformer denso multimodal de 60 capas (50 de atencion con ventana deslizante de 1.024 tokens y 10 de atencion completa), hidden size 5.376, MLP intermedio de 21.504 y vocabulario de 262.144 tokens, con una longitud de contexto de 262.144 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (50 capas sliding-window de 1.024 tokens + 10 de atencion completa), 60 capas en total |
| Parametros totales | 31B (segun nombre del modelo base; no verificado en la informacion disponible) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q4T: MLP 4-bit trellis (K4) + proyecciones de atencion 6-bit affine g64 + embeddings/LM head 8-bit affine g64; normas y vision tower en BF16; KV cache 8-bit en runtime |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4) |
| Formato de pesos | Safetensors (core + 8 ficheros trellis), mas drafter MTP en safetensors |

Datos adicionales del paquete:

| Parametro | Valor |
|---|---|
| Tamano de pesos | 19,95 GB decimales (18,6 GiB) |
| Drafter incluido | MTP Draft-Q8 + ProposalHead (0,63 GB) |
| Tamano del repo | 20,6 GB |
| Hidden size | 5.376 |
| MLP intermedio | 21.504 |
| Vocabulario | 262.144 |
| Datos de calibracion | Ninguno (data-free) |
| Libreria / runtime | `trellis`; requiere Q.E.L.V.A.R.I. (R.E.V.I.S. v1.3.4+) |

## Arquitectura y entrenamiento

El modelo base Gemma 4 31B es un transformer denso multimodal con atencion hibrida: 50 de sus 60 capas usan atencion de ventana deslizante de 1.024 tokens y las 10 restantes usan atencion completa, lo que permite mantener un contexto efectivo de 262.144 tokens con un coste de atencion reducido en la mayoria de capas. Incluye una torre de vision y una proyeccion multimodal, por lo que acepta texto, imagenes y video como entrada.

Sobre el entrenamiento del modelo base no se proporciona informacion en la model card (numero de tokens, composicion del dataset, RLHF/DPO): no disponible. Lo que si se detalla es el proceso de cuantizacion de esta derivada: los 180 tensores MLP (gate, up y down de las 60 capas) se almacenan como codigos trellis de 4 bits por peso con codebook MCG estilo EXL3 (receta `v3-gss110`), rotacion Hadamard de 128 puntos y vectores de signo por canal (`suh`, `svh`); la codificacion minimiza el MSE sobre pesos rotados, sin conjunto de calibracion, redondeo Hessian, matriz de importancia ni QAT. Las proyecciones q/k/v/o se cuantizan a 6 bits affine (grupo 64) con `mx.quantize` round-to-nearest desde el BF16 original. Existe una regla R1 que degradaria a 8-bit affine cualquier tensor MLP cuyo error de codificacion trellis supere 1,5 veces la mediana de su clase, pero ningun tensor de este paquete la activa.

La innovacion tecnica destacable es el empaquetado con decodificacion especulativa: se incluye un drafter MTP cuantizado a 8 bits (`Draft-Q8`, 0,51 GB) y un `ProposalHead` (0,12 GB) para acelerar la generacion. Los pesos estan divididos en un fichero core (atencion, embeddings, normas, torre de vision, 9,54 GB) y 8 ficheros trellis (7 de 1,39 GB y uno de 0,69 GB, 8 capas por fichero salvo el ultimo con 4), de modo que el motor Q.E.L.V.A.R.I. pueda mapear los tensores MLP de forma independiente.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat (`chat_template.jinja`).
- Comprension de imagenes y video (pipeline `image-text-to-text`, torre de vision en BF16).
- Razonamiento y respuesta a instrucciones heredados del checkpoint instructivo Gemma 4 31B.
- Generacion de codigo y matematicas (capacidad del modelo base, no verificada con benchmarks en la informacion disponible).
- Contexto largo de hasta 262.144 tokens, util para documentos extensos o conversaciones prolongadas.
- Decodificacion especulativa integrada mediante drafter MTP, pensada para reducir latencia en Apple Silicon.
- Soporte multilingue: no disponible (los idiomas no estan listados en la model card).
- Tool calling / function calling y modo agente: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente local multimodal en macOS: el modelo puede procesar capturas de pantalla, imagenes y video junto con texto dentro de R.E.V.I.S., aprovechando la torre de vision en BF16 y el contexto de 262.144 tokens para mantener el hilo de una sesion larga de trabajo.
- Analisis de documentos extensos: con 262.144 tokens de contexto se pueden cargar informes, contratos o libros completos y hacer preguntas sobre ellos en una sola pasada, sin troceado previo.
- Orquestacion multiagente local: R.E.V.I.S. esta disenado como Cognitive OS multiagente; este checkpoint actua como modelo principal en flujos donde varios agentes comparten contexto y el drafter MTP reduce la latencia por token en cada turno.
- Generacion de codigo asistida en estaciones de trabajo Apple Silicon: el modelo base instructivo de 31B es adecuado para autocompletado y explicacion de codigo en un entorno 100% local, sin enviar codigo propietario a la nube.
- Investigacion sobre cuantizacion trellis: el paquete incluye manifiestos (`q4t_manifest.json`, `quantization_policy.json`, `q4t-split-lineage.json`) y sumas SHA-256 que permiten reproducir y auditar el proceso de cuantizacion K4 + 6-bit, util para lineas de investigacion en compresion de modelos.
- Prototipado de decodificacion especulativa: el drafter MTP y su ProposalHead se pueden estudiar como caso practico de aceleracion de inferencia con modelos densos de 31B en hardware consumer.
- Evaluacion de modelos multimodales en entornos aislados: al ejecutarse totalmente en local con R.E.V.I.S., encaja en escenarios con requisitos de privacidad donde no se permite salida a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada para inferencia: los pesos ocupan 19,95 GB (18,6 GiB); el drafter anade 0,63 GB. Hay que sumar la KV cache en 8-bit, cuyo tamano depende de la longitud de contexto usada (no se proporciona cifra concreta).
- GPU recomendadas: no disponible. El modelo esta orientado explicitamente a Apple Silicon (tag `apple-silicon`), por lo que el hardware objetivo son Macs con memoria unificada suficiente para alojar ~20 GB de pesos mas KV cache (equipos con 32 GB o mas de memoria unificada serian el minimo razonable, aunque el autor no lo especifica).
- Cabe en GPU consumer: no hay datos del autor; por tamano de pesos, una RTX 4090 (24 GB) tendria margen limitado y, ademas, el modelo no es ejecutable con los motores estandar (ver limitaciones).
- Opciones de despliegue: exclusivamente R.E.V.I.S. v1.3.4 o superior con su motor Q.E.L.V.A.R.I., que incluye los kernels de decodificacion trellis. No funciona en `mlx-lm`, `mlx-vlm`, `transformers` ni vLLM.
- Latencia y throughput estimados: no disponible. La decodificacion especulativa con el drafter MTP esta pensada para mejorar la latencia, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mavis-ai/Gemma4-31B-Q4T | 31B (denso) | 262.144 | Q4T (trellis K4 + 6-bit affine), safetensors | Apache 2.0 | Solo R.E.V.I.S. / Q.E.L.V.A.R.I. |
| google/gemma-4-31B-it | 31B (denso) | 262.144 | BF16 original | Licencia Gemma 4 | `transformers`, `mlx-vlm`, vLLM y otros |
| Gemma4-31B Q5T / Q3T (misma familia T) | 31B (denso) | 262.144 | Q5T: K5 + 8-bit; Q3T: K3 + 6-bit | Apache 2.0 | Solo R.E.V.I.S. / Q.E.L.V.A.R.I. |

La comparativa con alternativas de otros autores (mismo tamano o misma tarea) no esta disponible en la informacion proporcionada. Frente al checkpoint original, la version Q4T reduce el peso de ~62 GB en BF16 a 19,95 GB, a cambio de quedar atada al runtime propietario.

## Limitaciones y advertencias

- Compatibilidad restringida: los tensores MLP usan codificacion trellis (`.trellis`, `.suh`, `.svh`) que requiere los kernels de Q.E.L.V.A.R.I.; el modelo no arranca en `mlx-lm`, `mlx-vlm`, `transformers` ni vLLM. Solo funciona en R.E.V.I.S. v1.3.4 o superior.
- La cuantizacion es data-free: no se uso conjunto de calibracion ni QAT, por lo que la perdida de calidad frente al BF16 original no esta medida con benchmarks en la informacion disponible; conviene validar en la tarea concreta antes de produccion.
- Los flags de los manifiestos (`runtime_forward_verified`, `inference_test_run`) describen solo el paso de conversion (verificacion de bytes contra la especificacion), no una pasada forward real de Q.E.L.V.A.R.I.
- Riesgo de alucinacion inherente a los modelos de lenguaje del orden de 31B; no hay evaluaciones publicadas para esta cuantizacion.
- Idiomas soportados no documentados en la model card; no se puede asumir cobertura multilingue sin verificar.
- La licencia declarada es Apache 2.0, pero el enlace de licencia apunta a los terminos de Gemma 4; en uso comercial conviene revisar ambas condiciones, ya que los derechos del modelo subyacente siguen siendo de sus autores originales.
- El autor declara no tener propiedad sobre el modelo; es una derivada redistribuida, no un fine-tune (no se aplico entrenamiento alguno).
- El contexto maximo de 262.144 tokens implica un consumo de KV cache proporcional que puede agotar la memoria unificada en equipos Apple Silicon de gama media; no hay cifras publicadas de memoria por token.
- El recuento de parametros (31B) procede del nombre del modelo base y no esta verificado en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mavis-ai/Gemma4-31B-Q4T
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Web oficial de R.E.V.I.S.: https://mavis-ai.co.jp/revis/
- Cuenta en X de mavis-ai: https://x.com/mavis_ai_jp
- Paper referenciado en los tags: arxiv:2607.02770 (sin URL completa en la informacion disponible)
