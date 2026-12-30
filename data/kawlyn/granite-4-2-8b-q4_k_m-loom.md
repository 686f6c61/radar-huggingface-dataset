# Kawlyn/granite-4.2-8b-q4_k_m-loom

## Resumen

Kawlyn/granite-4.2-8b-q4_k_m-loom es un paquete de inferencia nativo del runtime HRX Loom (version 0.3.0) que empaqueta el modelo IBM Granite-4.2-8B en cuantizacion Q4_K_M, compilado especificamente para GPU AMD de las generaciones RDNA 4 (gfx1201, RX 9070 XT) y RDNA 3 (gfx1103, Radeon 780M / Ryzen Z1 Extreme). No es un modelo nuevo: es una distribucion optimizada del modelo base de IBM, orientada a ejecutar inferencia local sobre hardware AMD mediante el backend IREE.

El modelo subyacente es un Transformer denso de 40 capas con dimension oculta H=4096, 8.791.592.960 parametros totales segun los metadatos del Hub, ventana de contexto de 16.384 tokens y una huella total en memoria de 11,0 GiB tras la cuantizacion. Se distribuye bajo licencia Apache 2.0 y expone una API compatible con OpenAI (/v1/chat/completions) con conmutacion nativa de las etiquetas think mediante enable_thinking.

Su relevancia radica en que cubre un nicho poco atendido: inferencia de un modelo de 8B con contexto de 16K sobre GPUs AMD de escritorio y APUs integradas, con metricas publicadas de TTFT, prefill y decodificacion. Con 316 descargas y creado en diciembre de 2026, es un artefacto reciente y de proposito experimental para benchmarking, no un modelo generalista de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, 40 capas, H=4096 |
| Parametros totales | 8.791.592.960 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 16.384 tokens |
| Tipos de cuantizacion | Q4_K_M (GGUF); otros formatos no disponibles en este repositorio |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF cuantizado Q4_K_M, empaquetado como bundle HRX Loom (model.json) |

## Arquitectura y entrenamiento

El modelo base ibm-granite/granite-4.2-8b es un Transformer denso puro de 40 capas con dimension oculta de 4096 y 8.791.592.960 parametros. Esta ficha no dispone de informacion sobre datos de entrenamiento del modelo base (numero de tokens, composicion del corpus, uso de RLHF o DPO), por lo que esos datos quedan como no disponibles.

La contribucion especifica de este repositorio es el empaquetado: los pesos cuantizados Q4_K_M se compilan para dos targets de AMD mediante IREE y el runtime HRX Loom 0.3.0, generando artefactos especificos para gfx1201 (RDNA 4) y gfx1103 (RDNA 3). El bundle se sirve con loom-serve exponiendo endpoints compatibles con OpenAI, e incluye soporte nativo para activar o desactivar el modo de razonamiento mediante chat_template_kwargs con enable_thinking.

## Capacidades

- Generacion de texto conversacional multi-turno mediante la API compatible con OpenAI.
- Modo de razonamiento conmutable: se puede activar o desactivar mediante enable_thinking en los kwargs del chat template; las metricas publicadas se han obtenido con el modo desactivado.
- Soporte de contexto de 16.384 tokens, validado con una prueba Mini-NIAH de 3/3 aciertos en el target RDNA 4.
- Decodificacion de codigo (medida a 76,0 tok/s en RX 9070 XT).
- Ejecucion sobre GPU discretas AMD RDNA 4 y sobre APUs RDNA 3 con memoria compartida (GTT) o memoria DDR5.
- Capacidad de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision y audio: no disponibles.

## Casos de uso

- Inferencia local en estaciones de trabajo con RX 9070 XT: despliegue del modelo con loom-serve y 16 GB de VRAM, obteniendo 91,1 tok/s de decodificacion y 5.743,1 tok/s de prefill a 1K tokens, adecuado para asistentes de codigo interactivos con baja latencia.
- Prototipado en portatiles gaming con Ryzen Z1 Extreme (Legion Go): el target RDNA 3 permite cargar el modelo en 12 GB de GTT con 18,4 tok/s de decodificacion, suficiente para resumen de documentos y chat en tiempo casi real.
- Evaluacion en APUs integradas Radeon 780M sobre DDR5: con 6,3 tok/s de decodificacion y 5,2 tok/s en codigo, sirve para tareas por lotes no interactivas, como clasificacion de texto o generacion de resumenes en segundo plano.
- Benchmarking comparativo de runtimes en AMD: el repositorio forma parte del proyecto rx9070xt-loom-models, orientado a comparar HRX Loom frente a Lemonade y otros runtimes con cargas reproducibles (essay decode, code decode, prefill 1K/8K, Mini-NIAH).
- Servicio local compatible con OpenAI: al exponer /v1/chat/completions, puede integrarse como backend de herramientas que esperan la API de OpenAI sin modificar el cliente, con alternancia de modo think por peticion.
- Automatizacion de tareas de razonamiento con contexto medio: los 16.384 tokens permiten analisis de documentos largos y resumenes encadenados en entornos sin acceso a la nube.
- Generacion asistida de codigo en pipelines de desarrollo: la velocidad de decodificacion de codigo (76,0 tok/s en RX 9070 XT) es compatible con autocompletado y generacion de parches en local, sin enviar codigo propiedad de la empresa a servicios externos.

## Benchmarks y rendimiento

Metricas publicadas por el autor con hrx-loom 0.3.0 y enable_thinking: false:

| GPU | Target | Load | TTFT | Essay Decode | Code Decode | 1K Prefill | 8K Prefill | Mini-NIAH |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | :---: |
| Radeon RX 9070 XT (16 GB) | @rdna4 | 2,02 s | 27,4 ms | 91,1 tok/s | 76,0 tok/s | 5.743,1 tok/s | 5.398,0 tok/s | 3/3 |
| Legion Go Z1 Extreme (12 GB GTT) | @rdna3 | 8,18 s | 832,5 ms | 18,4 tok/s | no disponible | no disponible | no disponible | no disponible |
| Radeon 780M iGPU (DDR5) | @rdna3 | 2,02 s | 239,4 ms | 6,3 tok/s | 5,2 tok/s | 395,6 tok/s | no disponible | no disponible |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM / memoria estimada: huella total de 11,0 GiB con Q4_K_M, segun la model card. El repositorio ocupa 5,3 GB en disco.
- GPU recomendadas: AMD Radeon RX 9070 XT (RDNA 4, gfx1201) para el mejor rendimiento; Ryzen Z1 Extreme y Radeon 780M (RDNA 3, gfx1103) como targets soportados.
- Colocacion en GPU de consumo: si, en RX 9070 XT de 16 GB (holgada) y en APUs RDNA 3 con 12 GB de GTT; en Radeon 780M con DDR5 funciona pero a 6,3 tok/s. No hay version para NVIDIA ni macOS en este repositorio.
- Despliegue: runtime HRX Loom (loom-serve) con el bundle integral; no se han publicado adaptadores para vLLM, llama.cpp, Ollama o TGI en este repositorio, aunque los pesos son GGUF Q4_K_M y el modelo base podria cuantizarse o servir con otras herramientas no verificadas aqui.
- Latencia y throughput: TTFT de 27,4 ms y 91,1 tok/s de decodificacion en RX 9070 XT; 832,5 ms y 18,4 tok/s en Z1 Extreme; 239,4 ms y 6,3 tok/s en 780M. Prefill de 5.743,1 tok/s a 1K y 5.398,0 tok/s a 8K en RX 9070 XT.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Disponibilidad |
| :--- | ---: | ---: | :--- | :--- | :--- |
| Kawlyn/granite-4.2-8b-q4_k_m-loom | 8,79B | 16.384 | Q4_K_M, bundle HRX Loom (IREE) | Apache 2.0 | Hub de Hugging Face; solo runtime HRX Loom sobre AMD RDNA 3/4 |
| ibm-granite/granite-4.2-8b | 8,79B | 16.384 | safetensors, pesos originales | Apache 2.0 | Hub de Hugging Face; serve con vLLM, TGI, transformers, cuantizable a GGUF |
| Otros 8B densos de codigo abierto (por ejemplo familias Mistral o Llama 3 de 8B) | alrededor de 8B | 8K-32K segun modelo | GGUF, safetensors | licencias diversas (Apache 2.0, licencia propia) | amplia en Hugging Face, Ollama y vLLM |

El valor distintivo de este paquete frente al modelo base es la compilacion especifica para AMD RDNA 4/3 y las metricas de runtime; frente a alternativas de 8B, la ventaja es la licencia Apache 2.0 sin restricciones y la paridad de tamano, mientras que su desventaja es la dependencia exclusiva del runtime HRX Loom y la ausencia de un ecosistema amplio de despliegue.

## Limitaciones y advertencias

- Dependencia del runtime: el bundle esta compilado para HRX Loom 0.3.0 y los targets AMD RDNA 3/4; no funciona en NVIDIA,Apple Silicon ni CPUs convencionales sin una reconversion del modelo base.
- No es un modelo nuevo: todos los posibles sesgos, riesgos de alucinacion y limitaciones de idioma son los del modelo base ibm-granite/granite-4.2-8b, cuya evaluacion de calidad no se incluye en esta informacion.
- Riesgo de alucinacion en tareas factuales: un modelo denso de 8B cuantizado a Q4_K_M puede degradar precision frente a los pesos en bf16/fp16; no hay mediciones de calidad (MMLU, HumanEval) en la informacion disponible.
- Ventana de contexto limitada a 16.384 tokens: no apto para documentos muy largos; el prefill de 8K se acerca a los 5.398 tok/s en RX 9070 XT, pero no hay datos de rendimiento mas alla de ese tramo.
- Rendimiento en iGPU: 6,3 tok/s en Radeon 780M limita su uso a tareas por lotes, no interactivas.
- Idiomas: no hay lista de idiomas publicada; la calidad en idiomas distintos del ingles no se puede suponer.
- Licencia: Apache 2.0 permite uso comercial y modificacion sin atribucion adicional; conviene verificar el origen de los datos del modelo base si el despliegue es comercial.
- Madurez: 316 descargas y 0 likes en la fecha de consulta; con fecha de creacion 2026-12-26 es un artefacto muy reciente, sin validacion comunitaria amplia.
- El repository no lista pipeline de Hugging Face, por lo que no se puede usar directamente con frameworks de transformers sin adaptarlo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Kawlyn/granite-4.2-8b-q4_k_m-loom
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
- Runtime HRX Loom: https://github.com/loom-fun/loom
- Scripts de compilacion y benchmarks: https://github.com/kawlyn/rx9070xt-loom-models
- Informe interactivo de benchmarks: https://lemoncream.paniclab.org/
