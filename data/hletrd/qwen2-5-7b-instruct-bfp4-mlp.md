# hletrd/Qwen2.5-7B-Instruct-BFP4-MLP

## Resumen

Qwen2.5-7B-Instruct-BFP4-MLP es una cuantizacion del modelo Qwen2.5-7B-Instruct de Alibaba Qwen, publicada por el usuario hletrd y orientada especificamente a las NPU Tensix de Tenstorrent. No se trata de un modelo nuevo entrenado desde cero, sino de una conversion de pesos que aplica block floating point (BFP) de 4 y 8 bits a distintas partes de la red para que pueda ejecutarse sobre hardware Tensix mediante el runtime tt-metal/ttnn y la herramienta tensix-runner.

El modelo base, Qwen2.5-7B-Instruct, es un transformer decoder-only de aproximadamente 7.600 millones de parametros con 32.768 tokens de contexto, entrenado por Qwen Team y publicado en septiembre de 2024. Esta version cuantizada conserva la licencia Apache 2.0 del original y se distribuye en dos carpetas empaquetadas: una con MLP en bfloat4_b y atencion en bfloat8_b (6,269 GB), y otra con atencion y MLP en bfloat8_b (9,121 GB).

Su relevancia es practica: permite desplegar un modelo de 7B en aceleradores Tenstorrent (Blackhole, Wormhole, TT-QuietBox) reduciendo el peso a la mitad o menos respecto a bf16, con una degradacion medida en KL de 0,0470 (BFP4) y 0,00158 (BFP8) frente al modelo en bf16 sobre 16.104 posiciones de texto en ingles y coreano. El repo tiene 116 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), pesos cuantizados en block floating point para Tensix |
| Parametros totales | no disponible (el recuento del Hub no esta verificado; el modelo base Qwen2.5-7B-Instruct tiene ~7,6 B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en esta ficha (el modelo base soporta 32.768 tokens) |
| Tipos de cuantizacion | bfloat4_b (MLP) + bfloat8_b (atencion) en BFP4; bfloat8_b (atencion y MLP) en BFP8; resto en bf16 |
| Idiomas soportados | en (segun model card); el modelo base es multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | Tensix tile bytes empaquetados (`tensix_pack.json`, `quant4.json`); convertible a bf16 para Transformers |
| Tamano del repo | 13,2 GB |
| Tamano empaquetado BFP4 | 6,269 GB |
| Tamano empaquetado BFP8 | 9,121 GB |
| KL medio a BF16 (BFP4) | 0,0470 |
| KL medio a BF16 (BFP8) | 0,00158 |
| Runtime requerido | tensix-runner e4361257 o posterior |
| Libreria declarada | transformers |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-7B-Instruct: un transformer decoder-only con atencion causal, RoPE, normalizacion RMSNorm y capas MLP con activacion SwiGLU. El modelo original fue entrenado por Qwen Team con un corpus multilingue de varios billones de tokens y posteriormente ajustado con instrucciones y preferencias (SFT y optimizacion de preferencias) para comportamiento conversacional. No hay informacion en la model card sobre el volumen exacto de tokens ni la composicion del dataset de esta version cuantizada, porque no se reentrena: solo se comprimen los pesos.

La innovacion tecnica reside en la cuantizacion en block floating point para las NPU Tensix. BFP4 aplica bfloat4_b a las capas MLP y bfloat8_b a la atencion, dejando el resto en bf16; BFP8 aplica bfloat8_b tanto a atencion como a MLP. Los pesos se almacenan como tiles Tensix nativos (bytes empaquetados con metadatos `tensix_pack.json` y `quant4.json`), lo que evita la conversion en tiempo de carga. Las herramientas asociadas son tensix-runner (ejecucion) y tensix-bfp-gptq (desempaquetado a bf16 para Transformers). No se documentan tecnicas de decodificacion especulativa ni atencion lineal.

## Capacidades

- Generacion de texto conversacional e instruccional, heredada del modelo base Qwen2.5-7B-Instruct.
- Razonamiento de varios pasos y respuesta a preguntas.
- Generacion de codigo y matematicas a nivel del modelo base (no se documentan evaluaciones especificas en esta cuantizacion).
- Soporte de tool calling y function calling segun las capacidades del modelo base.
- Capacidades multilingues del modelo base, aunque la model card solo declara ingles para esta version.
- Ejecucion en NPU Tenstorrent Tensix mediante tensix-runner.
- Conversion a bf16 para su uso en Transformers si se necesita portabilidad.
- No se documentan modos de pensamiento explicito, vision ni audio en esta ficha.

## Casos de uso

- Despliegue en hardware Tenstorrent: cargar la carpeta `bfp4-packed/` o `bfp8-packed/` con tensix-runner para servir un modelo de 7B en aceleradores Blackhole o Wormhole sin GPU convencional, reduciendo el peso a 6,3 GB o 9,1 GB.
- Inferencia de bajo consumo en edge: usar BFP4 para entornos con memoria limitada donde la perdida de calidad (KL 0,0470) es aceptable frente al ahorro de espacio.
- Servicio de chat interno: ejecutar el modelo como asistente conversacional en una TT-QuietBox 2, aprovechando la ventana de contexto del modelo base para conversaciones multi-turno.
- Prototipado de pipelines de agentes: emplear el soporte de tool calling del modelo base en flujos de automatizacion que corran sobre Tensix.
- Evaluacion de cuantizacion: comparar BFP4 y BFP8 contra bf16 usando la metrica KL publicada para decidir el compromiso calidad/memoria en produccion.
- Generacion de codigo asistida: integrar el modelo en herramientas de desarrollo que se ejecuten en infraestructura Tenstorrent, con la calidad del Qwen2.5-7B-Instruct original.
- Investigacion en compresion: usar tensix-bfp-gptq para desempaquetar a bf16 y estudiar el efecto de BFP en tareas concretas.

## Benchmarks y rendimiento

| Metrica | BFP4 | BFP8 | Referencia |
|---|---|---|---|
| KL medio a BF16 (16.104 posiciones, WikiText-2 test + Wikipedia coreano) | 0,0470 | 0,00158 | BF16 = 0 |
| Tamano empaquetado | 6,269 GB | 9,121 GB | no disponible |
| Resultados en Blackhole (TT-QuietBox 2) | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card remite a BENCHMARKS.md para la comparativa completa, pero no incluye cifras de tareas en el texto proporcionado.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix (Blackhole, Wormhole, TT-QuietBox 2). No esta pensado para GPU convencional en su formato empaquetado.
- Memoria: el peso empaquetado ocupa 6,269 GB (BFP4) o 9,121 GB (BFP8); a ello hay que sumar activaciones y cache KV, no cuantificados en la ficha.
- GPU consumer: no aplica en formato Tensix; tras desempaquetar a bf16 el modelo base de 7B requiere del orden de 15-16 GB en bf16, por lo que cabria en GPUs con 16 GB o mas, pero ese dato no lo confirma la model card.
- Despliegue: tensix-runner (e4361257 o posterior) para Tensix; Transformers tras desempaquetar con `tensix_bfp.packed unpack`.
- vLLM, llama.cpp, Ollama y TGI: no documentados para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct-BFP4-MLP (este) | ~7,6 B (base) | no disponible (base 32.768) | BFP4/BFP8 para Tensix | Apache 2.0 | Hugging Face, 116 descargas |
| Qwen/Qwen2.5-7B-Instruct | ~7,6 B | 32.768 | bf16 | Apache 2.0 | Hugging Face, ampliamente usado |
| Qwen2.5-7B-Instruct-Tenstorrent-Tensix (Xylolabs) | ~7,6 B | no disponible | BFP4/BFP8 para Tensix | Apache 2.0 | Hugging Face (repo referenciado en la model card) |
| Otras cuantizaciones GGUF/AWQ de Qwen2.5-7B-Instruct | ~7,6 B | 32.768 | 4-8 bits | Apache 2.0 | Hugging Face, ecosistema llama.cpp/vLLM |

La comparativa se limita al ecosistema Qwen2.5-7B y a variantes para Tensix; no hay datos de rendimiento por tarea que permitan comparar calidad entre ellas mas alla de la KL publicada.

## Limitaciones y advertencias

- Solo funciona en hardware Tenstorrent Tensix con tensix-runner e4361257 o posterior; no es cargable directamente en Transformers sin desempaquetar.
- La model card declara solo ingles como idioma, aunque el modelo base es multilingue; el comportamiento en otros idiomas no esta verificado.
- La cuantizacion BFP4 introduce una degradacion medible (KL 0,0470 frente a bf16); puede afectar a tareas sensibles a la precision como matematicas o codigo.
- No hay resultados de benchmarks de tareas publicados en la informacion disponible, por lo que el impacto real en MMLU, HumanEval o GSM8G es desconocido.
- No hay resultados en Blackhole (TT-QuietBox 2) segun la propia model card.
- Riesgo de alucinacion y sesgos heredados del modelo base Qwen2.5-7B-Instruct, no evaluados en esta cuantizacion.
- Licencia Apache 2.0 permite uso comercial, pero el aviso NOTICE documenta los cambios; conviene revisarlo antes de redistribuir.
- El repo tiene muy poca traccion (116 descargas, 0 likes), lo que reduce la validacion comunitaria.
- Las carpetas desempaquetadas (`bfp4/`, `bfp8/`) se eliminaron el 2026-12-12; solo quedan las empaquetadas.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen2.5-7B-Instruct-BFP4-MLP
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Repo Tensix referenciado: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- Paper Qwen2: https://arxiv.org/abs/2407.10671
