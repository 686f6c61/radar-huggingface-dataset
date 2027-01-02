# DESpear/Inkling-2-Mini-Ternary-Q2_0-GGUF

## Resumen

Inkling-2-Mini Ternary Q2_0 es una cuantizacion GGUF de 1.58 bits (ternaria) del modelo thinkingmachines/Inkling-2-Mini, una arquitectura MoE de tipo loop (inkling2_loop) con aproximadamente 24,46 mil millones de parametros en sus expertos enrutados. La cuantizacion ha sido publicada por el usuario DESpear como artefacto reproducible para probar el soporte de prism.hadamard en llama.cpp sobre la arquitectura inkling2_loop.

El modelo aplica una rotacion ortogonal mediante la transformada de Walsh-Hadamard (bloque de 128, sign_mode=identity) antes de cuantizar los expertos a Q2_0 (QK2_0=64), un esquema ternario de 1,58 bits calibrado con OBS-GPTQ con Empirical-Bayes en tres pasadas y un ajuste quirurgico con KL-QAT. El resultado es un archivo de unos 9,5 GB que conserva los modulos criticos (atencion, controladores de bucle, routers y embeddings) en Q8_0 o BF16.

Es relevante porque demuestra que un MoE de aproximadamente 24 mil millones de parametros puede ejecutarse en una GPU de consumo (RTX 3090 de 24 GiB) con un rendimiento de 94,8 tokens por segundo en generacion y una perplejidad en WikiText-2 de 9,81 a 10,25, manteniendo cifras altas en benchmarks publicos (93 % ARC-Challenge, 92 % GSM8K, 80 % HumanEval, 80 % MMLU-Pro STEM).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE de tipo loop (inkling2_loop), compatible con llama.cpp |
| Parametros totales | no disponible (los expertos enrutados suman 24,46 B, el 92,7 %) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_0 ternaria (1,58 bits, QK2_0=64) para expertos enrutados; Q8_0 y BF16 para core, atencion, controladores de bucle, routers y embeddings |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es thinkingmachines/Inkling-2-Mini, con arquitectura inkling2_loop, un diseno MoE con bucle (loop controllers) implementado en llama.cpp bajo el codigo de arquitectura LLM_ARCH_INKLING2_LOOP. El artefacto aqui descrito es una cuantizacion posterior: los expertos enrutados (24,46 B de parametros, 92,7 % del total) se comprimen a 1,58 bits en una base ortonormal de Walsh-Hadamard con prism.hadamard v1 (block_size=128, sign_mode=identity), mientras que atencion, controladores de bucle, routers y embeddings se mantienen en Q8_0 o BF16.

La calibracion combina OBS-GPTQ con Empirical-Bayes en tres pasadas sobre el modelo en bucle, seguida de un ajuste quirurgico con KL-QAT. No se distinguen en la informacion proporcionada procesos de RLHF o DPO aplicados a esta version. El proposito principal del artefacto es verificar el soporte de prism.hadamard en llama.cpp para la arquitectura inkling2_loop y ofrecer una ruta de despliegue en GPU de consumo con perdida de calidad moderada (WikiText-2 PPL entre 9,81 y 10,25).

## Capacidades

- Generacion de texto y razonamiento: obtiene 93 % en ARC-Challenge y 80 % en MMLU-Pro STEM segun los benchmarks publicados.
- Resolucion de problemas matematicos: 92 % en GSM8K.
- Generacion de codigo: 80 % en HumanEval.
- Ejecucion local eficiente: rendimiento de 2.840 tokens/s en prefill de 512 y 94,8 tokens/s en generacion sobre RTX 3090.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, modo thinking): no disponible.

## Casos de uso

- Inferencia local en GPU de consumo: el archivo de 9,5 GB cabe en una RTX 3090 (24 GiB) con margen para contexto y KV cache, permitiendo ejecutar un MoE de 24,46 B de parametros sin infraestructura de servidor; util para prototipado y desarrollo personal.
- Generacion de codigo asistida en IDE local: con 80 % en HumanEval y generacion a 94,8 tokens/s, es viable como autocompletado o generacion de funciones en entornos sin conexion o con requisitos de privacidad.
- Prototipado de aplicaciones de razonamiento matematico: el 92 % en GSM8K permite integrar el modelo en pipelines de validacion de problemas aritmeticos en local antes de escalar a modelos mayores.
- Evaluacion de la implementacion de llama.cpp para inkling2_loop y prism.hadamard: el modelo se publica como artefacto reproducible, de modo que los contribuyentes pueden ejecutar los mismos benchmarks y verificar regresiones en el codigo.
- Experimentos de investigacion sobre cuantizacion ternaria con base Hadamard: permite comparar diferentes configuraciones de block_size, sign_mode y calibracion OBS-GPTQ frente a cuantizaciones Q2_0 sin rotacion ortogonal.
- Generacion de preguntas-respuesta sobre ciencia en ingles: el 80 % en MMLU-Pro STEM y el 93 % en ARC-Challenge permiten usar el modelo como tutor o generador de ejercicios en entornos educativos offline.
- Servicio de chat con control de costes: al reducir el peso a 9,5 GB, se pueden desplegar instancias en hardware modesto y estimar el coste por token antes de justificar el uso de modelos mas grandes.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| ARC-Challenge | 93 % | modo determinista, llama.cpp con LLM_ARCH_INKLING2_LOOP |
| GSM8K | 92 % | modo determinista |
| MMLU-Pro STEM | 80,0 % | modo determinista |
| HumanEval | 80 % | modo determinista |
| WikiText-2 (perplejidad) | 9,81–10,25 | rango publicado |

Rendimiento medido en NVIDIA RTX 3090 (24 GiB, CUDA): pp512 de aproximadamente 2.840 tokens/s y tg128 de aproximadamente 94,8 tokens/s. No se han publicado comparaciones directas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 9,5 GB para los pesos en formato Q2_0 con modulos Q8_0 y BF16; se debe anadir la memoria del KV cache, dependiente de la longitud de contexto (no disponible).
- GPU probada: NVIDIA RTX 3090 (24 GiB) con CUDA.
- Caben en GPU de consumo: si, en una RTX 3090; para GPU con 12 GB o 16 GB habria que gestionar con cuidado el contexto y las capas en CPU, dado que las capas no cuantizadas (Q8_0/BF16) aumentan el consumo.
- Opciones de despliegue: llama.cpp con la rama que habilita LLM_ARCH_INKLING2_LOOP y prism.hadamard; no se mencionan vLLM, TGI ni Ollama como compatibles en la informacion proporcionada.
- Latencia y throughput: pp512 de aproximadamente 2.840 tokens/s y tg128 de aproximadamente 94,8 tokens/s en RTX 3090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DESpear/Inkling-2-Mini-Ternary-Q2_0-GGUF | 24,46 B en expertos enrutados (92,7 %) | no disponible | ARC-Challenge 93 %, GSM8K 92 %, HumanEval 80 % | Apache 2.0 | GGUF en Hugging Face |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | no disponible | no disponible | modelo base en Hugging Face |
| Otras cuantizaciones GGUF del mismo modelo | no disponible | no disponible | no disponible | Apache 2.0 (heredada del modelo base) | no disponible |

En la informacion proporcionada solo se dispone del modelo base y de esta cuantizacion; no se han encontrado alternativas comparables con datos verificables.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; al ser un modelo base de idioma no especificado, conviene evaluacion empatica antes de produccion.
- Riesgo de alucinacion: no cuantificado; los benchmarks de razonamiento y codigo no implican fiabilidad factual.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan disponibles en la informacion proporcionada, lo que impide garantizar su comportamiento en castellano o en contextos largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base puede tener condiciones propias no detalladas; revisar la model card de thinkingmachines/Inkling-2-Mini antes de distribuir el derivado.
- Estado de la cuantizacion: los datos de verificacion provienen de un fork de llama.cpp con LLM_ARCH_INKLING2_LOOP habilitado en prism.hadamard; sin ese parche la carga del GGUF puede fallar.
- Artefacto muy reciente y con cero descargas y likes en Hugging Face; no hay evidencia de uso en produccion ni reportes de la comunidad.
- Cuantizacion ternaria: los expertos enrutados se comprimen a 1,58 bits, lo que puede degradar tareas fuera de los benchmarks publicados (generacion larga, agentes multi-paso, tool calling).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DESpear/Inkling-2-Mini-Ternary-Q2_0-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
