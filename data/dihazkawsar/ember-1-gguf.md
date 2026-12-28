# dihazkawsar/Ember-1-GGUF

## Resumen

Ember-1-GGUF es la distribucion en formato GGUF del modelo de lenguaje Ember-1, publicado por el usuario dihazkawsar en Hugging Face. El repositorio contiene un juego completo de cuantizaciones (desde BF16 de 16 bits hasta IQ1_S de 1,5 bits, pasando por Q8_0, Q6_K, MXFP4_MOE, Q4_K_M, Q3_K_M, Q2_K e IQ2_XXS) destinadas a inferencia local con llama.cpp, Ollama y LM Studio, tanto en CPU como en GPU de gama baja. Ademas incluye un fichero borrador opcional de 5 tokens, Ember-1-DSpark-BF16.gguf, pensado para decodificacion especulativa.

El modelo base dihazkawsar/Ember-1 declara 504.075.292 parametros en los metadatos del Hub (aproximadamente 504 millones, encuadrado como small language model) y una ventana de contexto de 8192 tokens segun el ejemplo de uso de llama-cli. Las etiquetas del repositorio lo vinculan a una arquitectura MoE con innovaciones declaradas como MTP, speculative decoding y "engram", aunque la model card de esta variante GGUF no detalla la arquitectura interna ni el entrenamiento, y remite al repositorio del modelo base para esos datos.

Su relevancia ahora radica en la combinacion de tamano reducido (el fichero recomendado Q4_K_M ocupa 313,8 MiB), licencia MIT y disponibilidad en cuantizaciones muy agresivas con imatrix, lo que permite ejecutar el modelo en equipos sin GPU dedicada o en entornos edge. El repositorio acumula 6188 descargas y fue actualizado el 25 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la model card de esta variante; las etiquetas del repositorio indican MoE y mencionan MTP y speculative decoding |
| Parametros totales | 504.075.292 (metadatos del Hub) |
| Parametros activos | No disponible |
| Longitud de contexto | 8192 tokens (valor empleado en los ejemplos de llama-cli; no se declara como maximo oficial) |
| Tipos de cuantizacion | BF16 (16 bits), Q8_0, Q6_K, MXFP4_MOE (4 bits), Q4_K_M, Q3_K_M (imatrix), Q2_K (imatrix), IQ2_XXS (imatrix), IQ1_M (imatrix, ~1,75 bits), IQ1_S (imatrix, ~1,5 bits) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF; se incluye fichero imatrix.gguf y un Modelfile para Ollama |

Tamano de los ficheros publicados:

| Fichero | Tipo | Tamano |
|---|---|---|
| Ember-1-BF16.gguf | 16 bits | 967,8 MiB |
| Ember-1-Q8_0.gguf | 8 bits | 517,4 MiB |
| Ember-1-Q6_K.gguf | 6 bits | 416,4 MiB |
| Ember-1-MXFP4_MOE.gguf | 4 bits MXFP4 | 366,8 MiB |
| Ember-1-Q4_K_M.gguf | 4 bits | 313,8 MiB |
| Ember-1-Q3_K_M.gguf | 3 bits (imatrix) | 259,6 MiB |
| Ember-1-Q2_K.gguf | 2 bits (imatrix) | 220,6 MiB |
| Ember-1-IQ2_XXS.gguf | 2 bits IQ (imatrix) | 182,6 MiB |
| Ember-1-IQ1_M.gguf | ~1,75 bits IQ (imatrix) | 171,6 MiB |
| Ember-1-IQ1_S.gguf | ~1,5 bits IQ (imatrix) | 164,9 MiB |
| Ember-1-DSpark-BF16.gguf | Borrador DSpark (BF16) | 52,0 MiB |

## Arquitectura y entrenamiento

La model card de esta variante no describe la arquitectura interna del modelo; se limita a indicar que se trata de compilaciones GGUF del modelo dihazkawsar/Ember-1 y que los detalles de entrenamiento y el uso en PyTorch deben consultarse en el repositorio del modelo base. Las etiquetas del repositorio apuntan a una arquitectura de mezcla de expertos (MoE) con las etiquetas "moe", "mtp", "speculative-decoding" y "engram", y el fichero MXFP4_MOE.gguf se presenta como cuantizacion nativa de 4 bits para MoE.

El unico componente tecnico documentado de forma explicita es el modulo borrador DSpark, un cabezal especulativo de 5 tokens (Ember-1-DSpark-BF16.gguf, BF16, 52,0 MiB) que se carga con el parametro `--spec-type draft-dspark` de llama-cli para acelerar la decodificacion mediante decodificacion especulativa. No hay en la informacion disponible datos sobre numero de tokens de entrenamiento, composicion del dataset, fases de alineacion (RLHF/DPO) ni detalles de atencion o normalizacion.

## Capacidades

- Generacion de texto en ingles, con tareas de conversacion (la etiqueta `conversational` aparece en el repositorio).
- Inferencia local en CPU y en GPU de gama baja gracias a las cuantizaciones de 1,5 a 16 bits.
- Decodificacion especulativa mediante el modulo borrador DSpark de 5 tokens en llama.cpp.
- Integracion con llama.cpp, Ollama y LM Studio, ademas de un Modelfile de Ollama incluido en el repositorio.
- Compatibilidad con endpoints (`endpoints_compatible` aparece en las etiquetas del Hub).
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Capacidades de agente, razonamiento multi-paso o math: no disponibles como declaracion explicita en la model card; el modelo se presenta como small language model de proposito general solo para texto.
- Capacidades multilingues: limitadas al ingles segun el campo `language`.
- Vision o audio: no disponible.

## Casos de uso

- Inferencia en CPU sin GPU dedicada: con el fichero IQ1_S (164,9 MiB) o IQ2_XXS (182,6 MiB) el modelo cabe en cualquier portatil actual y se ejecuta con llama.cpp en un solo nucleo o con pocos hilos, util para pruebas y prototipos en maquinas limitadas.
- Asistentes locales de escritorio con Ollama: la ejecucion con `ollama run hf.co/dihazkawsar/Ember-1-GGUF:Q4_K_M` permite desplegar un asistente conversacional en ingles sobre el fichero recomendado de 313,8 MiB, adecuado para entornos sin conexion.
- Generacion de texto en aplicaciones edge: la licencia MIT y el tamano reducido permiten incrustar el modelo en dispositivos con 1 o 2 GB de memoria libre para tareas de resumen, clasificacion o reescritura de textos cortos.
- Aceleracion de inferencia con decodificacion especulativa: cargando Ember-1-DSpark-BF16.gguf (52,0 MiB) junto con el modelo principal en llama-cli con `--spec-type draft-dspark`, se reduce la latencia por token en tareas de generacion larga respecto a la decodificacion autoregresiva estandar.
- Integracion en LM Studio para evaluacion de prompts: los ficheros GGUF son directamente cargables, permitiendo comparar la calidad entre cuantizaciones (Q8_0 frente a Q4_K_M o Q3_K_M) y medir el efecto de la cuantizacion sobre la calidad antes de fijar una version en produccion.
- Despliegue de bajo coste en contenedores: al ocupar menos de 400 MiB en los formatos de 4 bits o inferiores, el modelo se puede empaquetar en imagenes Docker pequenas con llama-cpp-python o el servidor de llama.cpp para servicios de generacion de texto con una ventana de 8192 tokens.
- Pipeline de pruebas automatizadas: el modelo pequeno y rapido puede servir como generador de datos sinteticos, reformulador de prompts o filtro de texto en pipelines de CI/CD donde no sea viable llamar a una API externa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de MMLU, HumanEval, GSM8K ni comparativas con otros modelos; solo documenta los tamanos de fichero de cada cuantizacion.

## Requisitos de hardware

- VRAM/RAM para inferencia: el fichero mas grande (BF16, 967,8 MiB) requiere aproximadamente 1 GB de memoria libre mas el espacio de la cache KV para 8192 tokens; el fichero recomendado Q4_K_M (313,8 MiB) requiere alrededor de 0,4-0,6 GB; el IQ1_S (164,9 MiB) requiere menos de 0,3 GB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM puede cargar las versiones de 4 bits o inferiores; el modelo es igualmente viable en A100, H100 o RTX 4090, pero por su tamano estaria sobredimensionado en esos aceleradores.
- GPU de consumo: cabe sobradamente en RTX 3060, RTX 4060, RTX 4090 y en GPUs integradas con memoria compartida moderada; las cuantizaciones Q3_K_M, Q2_K, IQ1 e IQ2 estan pensadas explicitamente para CPU (`cpu-inference`, `edge-ai`).
- Opciones de despliegue: llama.cpp (`llama-cli -m Ember-1-Q4_K_M.gguf -c 8192 --temp 0.6 --top-p 0.95`), Ollama (`ollama run hf.co/dihazkawsar/Ember-1-GGUF:Q4_K_M`), LM Studio y, para el modelo base, PyTorch segun el repositorio principal. No se documenta soporte para vLLM ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

Los datos publicados no permiten una comparativa numerica: el repositorio no aporta benchmarks ni describe el reparto de parametros activos, y las alternativas de la misma categoria no se mencionan en la model card.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ember-1-GGUF | 504.075.292 totales (activos no disponibles) | 8192 tokens (ejemplo de uso) | No disponible | MIT | Hugging Face, GGUF para llama.cpp/Ollama/LM Studio |
| Alternativas de tamano comparable | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Idioma: el modelo esta declarado solo para ingles (`language: en`); el rendimiento en castellano u otros idiomas no esta documentado y no debe asumirse.
- Cuantizaciones agresivas: IQ1_S, IQ1_M e IQ2_XXS son formatos experimentales de 1,5 a 2 bits; el propio repositorio describe IQ1_M como "experimental 1-bit", por lo que la perdida de calidad frente a Q4_K_M o Q8_0 puede ser significativa y conviene validarla por tarea.
- Alucinacion: al ser un modelo de aproximadamente 504 millones de parametros, la tasa de alucinacion en tareas de conocimiento factual o razonamiento complejo es un riesgo relevante y no se han publicado evaluaciones al respecto.
- Documentacion incompleta: la model card no describe arquitectura interna, datos de entrenamiento, numero de parametros activos ni procedimiento de alineacion; cualquier uso en produccion debe acompanarse de evaluaciones propias.
- Restricciones de licencia: MIT permite uso comercial, modificacion y redistribucion con atribucion; sin embargo, el repositorio no aclara si hay restricciones derivadas del modelo base mas alla de la licencia declarada.
- Contexto efectivo: los 8192 tokens provienen de los comandos de ejemplo, no de una especificacion formal del modelo, y una ventana mayor podria no estar soportada o degradar la calidad.
- Soporte de tool calling y agentes: no esta declarado, por lo que no se recomienda integrar el modelo en flujos que dependan de function calling sin verificarlo previamente.
- Carga de ficheros: el Modelfile de Ollama y el imatrix.gguf estan incluidos en el repositorio, pero no se detallan tiempos de carga ni requisitos de disco mas alla de los tamanos listados; el repo completo ocupa 7,6 GB.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/dihazkawsar/Ember-1-GGUF
- Repositorio del modelo base: https://huggingface.co/dihazkawsar/Ember-1
- Ejecucion con Ollama: https://ollama.com (comando `ollama run hf.co/dihazkawsar/Ember-1-GGUF:Q4_K_M`)
- llama.cpp (proyecto de inferencia GGUF): https://github.com/ggml-org/llama.cpp
- LM Studio: https://lmstudio.ai
- Paper, blog o demo del autor: no disponibles en la informacion proporcionada.
