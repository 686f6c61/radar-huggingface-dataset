# mavis-ai/Gemma4-12B-Q6T

## Resumen

mavis-ai/Gemma4-12B-Q6T es una cuantizacion derivada del checkpoint oficial google/gemma-4-12B-it, un modelo denso multimodal (texto, imagen y video) de 12 mil millones de parametros nominales. La desarrolla mavis-ai como build especifico para R.E.V.I.S., un sistema operativo cognitivo local para Mac orientado a IA multiagente sobre Apple Silicon. No es un fine-tune: no se aplico entrenamiento de ningun tipo, solo una receta de cuantizacion sin datos de calibracion.

El modelo base mantiene una arquitectura transformer de 48 capas (40 de atencion de ventana deslizante de 1.024 tokens y 8 de atencion completa), tamano oculto 3840, MLP intermedio 15360 y vocabulario de 262.144 tokens, con una longitud de contexto declarada de 262.144 tokens. La particularidad de este pack es el formato Q6T: las proyecciones MLP se almacenan como tensores codificados en trellis (K6, 6 bits por peso, codebook EXL3) y las proyecciones de atencion y embeddings como 8-bit affine con grupo 64, lo que reduce el peso a 10,11 GB (9,4 GiB) e incluye un drafter de decodificacion especulativa MTP de 0,58 GB.

Su relevancia es acotada pero concreta: demuestra una via de cuantizacion extrema sin calibracion sobre un modelo multimodal grande, empaquetada con decodificacion especulativa para inferencia local en Mac. El precio es una compatibilidad muy restringida: los kernels de decodificacion trellis solo existen en el motor de inferencia propio de R.E.V.I.S. (v1.3.4 o superior), por lo que no funciona en mlx-lm, mlx-vlm, transformers ni vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (48 capas: 40 sliding-window attention con ventana 1.024 + 8 full attention), hidden size 3840, MLP intermedio 15360 |
| Parametros totales | 6.654.079.024 (dato de safetensors del pack cuantizado); modelo base nominal de 12B |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens (segun model card del base) |
| Tipos de cuantizacion | Q6T: MLP en trellis K6 (6 bits, codebook EXL3, receta v3-gss100, rotacion Hadamard de 128 puntos); atencion q/k/v/o en 8-bit affine grupo 64; embeddings y LM head en 8-bit affine grupo 64; normas y layer scalars en BF16; embedders de vision y audio en BF16; KV cache en 8-bit en runtime |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (con license_link a los terminos de Gemma 4 de Google) |
| Formato de pesos | safetensors (un core de 3,73 GB + 6 ficheros trellis de 1,06 GB cada uno), mas drafter MTP en safetensors; requiere decodificacion trellis propietaria |

## Arquitectura y entrenamiento

El modelo base es un transformer denso con atencion hibrida: 40 de sus 48 capas usan atencion de ventana deslizante de 1.024 tokens y 8 usan atencion completa, combinacion pensada para abaratar el coste de contexto largo manteniendo acceso global en capas seleccionadas. El vocabulario es de 262.144 tokens y el modelo es multimodal de entrada (texto, imagen, video y audio; el motor R.E.V.I.S. todavia no acepta audio). No hay torre de vision separada: los embedders de vision y audio y sus proyecciones se conservan en BF16.

El proceso aplicado por mavis-ai es exclusivamente de cuantizacion, sin datos: las 144 proyecciones MLP (gate, up y down de las 48 capas) se codifican en trellis K6 minimizando el MSE sobre pesos rotados con una rotacion Hadamard de 128 puntos y vectores de signo por canal (suh, svh); no hay conjunto de calibracion, redondeo Hessiano, matriz de importancia ni QAT. Las proyecciones de atencion y los embeddings se cuantizan a 8-bit affine con grupo 64 mediante mx.quantize (redondeo al mas cercano). La regla R1 del conversor marcaria un tensor (gate_proj de la capa 10) para almacenarse en 8-bit, pero el pack lo mantiene en K6 como los otros 143. Se incluye ademas un drafter de decodificacion especulativa MTP (Draft-Q8 de 0,46 GB mas un ProposalHead de 0,12 GB) para acelerar la generacion.

## Capacidades

- Generacion de texto conversacional y razonamiento general, heredadas del checkpoint instruct gemma-4-12B-it.
- Entrada multimodal de imagen y video (pipeline image-text-to-text); el audio esta soportado por el modelo pero el motor R.E.V.I.S. aun no lo acepta.
- Contexto largo de hasta 262.144 tokens en el modelo base, con atencion de ventana deslizante en la mayoria de capas.
- Decodificacion especulativa integrada mediante drafter MTP, orientada a reducir latencia en generacion token a token.
- Capacidad de operar como componente de un sistema multiagente local (R.E.V.I.S.) en Mac.
- Soporte de tool calling, function calling y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente cognitivo local en Mac: el pack esta disenado para ejecutarse dentro de R.E.V.I.S. v1.3.4 o superior sobre Apple Silicon, de modo que un usuario puede desplegar un modelo multimodal de 12B en local sin depender de la nube, con un peso de 10,11 GB en disco.
- Procesamiento de documentos con imagenes: al aceptar entrada image-text-to-text, sirve para extraer y razonar sobre capturas, escaneos o diagramas dentro de un flujo conversacional local, apoyandose en el contexto largo del base.
- Analisis de video corto en local: la entrada de video permite resumir o describir clips dentro de una aplicacion de escritorio, aunque limitado por el throughput de Apple Silicon y por la ausencia de soporte de audio en el motor.
- Generacion asistida con baja latencia: el drafter MTP incluido permite decodificacion especulativa, adecuada para aplicaciones interactivas donde importa el tiempo por token mas que el throughput agregado.
- Prototipado de agentes multiagente en estacion de trabajo: R.E.V.I.S. esta orientado a IA multiagentica, por lo que el modelo puede actuar como motor de razonamiento de uno o varios agentes en un entorno 100% local.
- Evaluacion de tecnicas de cuantizacion trellis: util para investigadores que quieran medir el impacto de un esquema K6 sin calibracion sobre un modelo multimodal grande, siempre dentro del motor R.E.V.I.S., ya que no hay soporte en otras herramientas.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse integramente en local y no requerir servicios externos, encaja en escenarios donde los datos no pueden salir del dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una seccion de benchmarks, pero no incluye cifras numericas en el material proporcionado, por lo que no se pueden presentar comparaciones cuantitativas con MMLU, HumanEval, GSM8K ni otras pruebas.

## Requisitos de hardware

- VRAM/unificada estimada: el pack pesa 10,11 GB (9,4 GiB) en disco mas 0,58 GB del drafter MTP; en Apple Silicon la memoria unificada debe acomodar pesos, KV cache en 8-bit y estado del motor, por lo que se recomienda un minimo practico de 16 GB de memoria unificada y 24-32 GB para contexto largo.
- GPU recomendadas: el modelo esta pensado para Apple Silicon (Mac con chip M-series); no hay soporte documentado para A100, H100 ni RTX 4090, ya que los kernels trellis solo existen en el motor R.E.V.I.S.
- Cabe en GPU de consumo: si, en Mac con memoria unificada suficiente; no se documenta soporte en GPUs discretas de consumo.
- Opciones de despliegue: exclusivamente R.E.V.I.S. v1.3.4 o superior. No funciona en vLLM, llama.cpp, Ollama, TGI, transformers, mlx-lm ni mlx-vlm.
- Latencia y throughput: no disponibles; el drafter MTP esta disenado para reducir latencia mediante decodificacion especulativa, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mavis-ai/Gemma4-12B-Q6T | 6.654.079.024 en el pack (base 12B) | 262.144 | Q6T trellis + 8-bit affine, solo R.E.V.I.S. | apache-2.0 | Hugging Face, 0 descargas |
| google/gemma-4-12B-it (base) | 12B | 262.144 | BF16 original | licencia Gemma 4 | Hugging Face, oficial |
| Otras cuantizaciones del mismo base (p. ej. 8-bit o 4-bit estandar) | variable | 262.144 | safetensors/GGUF segun herramienta | segun derivado | no disponible en la informacion |

La comparacion con alternativas de la misma categoria (mismo tamano o misma tarea) no esta disponible en la informacion proporcionada; solo se puede contrastar con el checkpoint base del que deriva.

## Limitaciones y advertencias

- Compatibilidad extremadamente restringida: los tensores MLP en trellis requieren kernels propios y el modelo no se ejecuta en mlx-lm, mlx-vlm, transformers ni vLLM; solo funciona en R.E.V.I.S. v1.3.4 o superior.
- La cuantizacion es sin datos y sin QAT, por lo que puede degradar la calidad respecto al BF16 original en tareas sensibles; no se publican metricas que cuantifiquen esa perdida.
- La regla R1 del conversor marco un tensor (gate_proj de la capa 10) para 8-bit, pero el pack lo mantiene en K6, lo que introduce una desviacion respecto a la receta declarada.
- El motor R.E.V.I.S. no acepta entrada de audio aunque el modelo base la soporte, lo que limita parte de la multimodalidad.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada; deben asumirse los del checkpoint base gemma-4-12B-it.
- Idiomas soportados no disponibles: no se puede confirmar cobertura multilingue ni calidad por idioma.
- Licencia: el pack se redistribuye como apache-2.0, pero enlaza a los terminos de Gemma 4 de Google; conviene revisar esas condiciones antes de un uso comercial, ya que pueden imponer restricciones adicionales al modelo subyacente.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la ficha, sin validacion de la comunidad; el autor declara no tener derechos sobre el modelo base.
- Los flags del conversor (runtime_forward_verified, inference_test_run) describen la verificacion de bytes contra la especificacion, no una pasada forward del motor; el soporte del motor llego despues, con R.E.V.I.S. v1.3.4.

## Enlaces

- Hugging Face: https://huggingface.co/mavis-ai/Gemma4-12B-Q6T
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Web oficial de R.E.V.I.S.: https://mavis-ai.co.jp/revis/
- Actualizaciones en X: https://x.com/mavis_ai_jp
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Paper referenciado en tags: arxiv:2607.02770 (no verificado en la informacion proporcionada)
