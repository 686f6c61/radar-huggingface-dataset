# anik-jha/Ornith-1.5-122B-24GB-GGUF

## Resumen

Ornith-1.5-122B-24GB-GGUF es una cuantización GGUF podada a nivel de expertos del modelo Ornith-1.5-122B, publicada por el usuario anik-jha. El objetivo es hacer viable la inferencia del modelo completo en una GPU de 24 GB, algo imposible con las cuantizaciones estándar de unsloth, cuya variante más pequeña (UD-IQ1_M) ocupa 37,6 GB. Para lograrlo se elimina el 50% de los expertos enrutados de cada capa MoE mediante la técnica REAP, conservando el experto compartido, las capas de atención y los embeddings intactos.

El modelo base es un transformer de tipo mixture-of-experts con arquitectura Qwen3.5-MoE, 48 capas MoE y 256 expertos enrutados por capa, de los cuales se activan 8 por token. La poda reduce el archivo final a 19,9 GB (21,42 GB en conteo decimal de Hugging Face) manteniendo, según el autor, el 99,4% de la puntuación HumanEval+ y el 99,3% de MBPP+ del modelo de referencia cuantizado a 4 bits.

El interés actual de esta ficha radica en que demuestra una vía práctica para desplegar modelos MoE de gran tamaño en hardware de consumo, a costa de una pérdida mínima en tareas de código. La licencia MIT del modelo base se mantiene, lo que facilita su uso comercial, aunque el autor advierte de que la evaluación se limita exclusivamente a tareas de programación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen3.5-MoE), 48 capas MoE, atención completa y Gated DeltaNet |
| Parametros totales | 64.110.594.048 (según metadatos del Hub); el modelo base se denomina 122B |
| Parametros activos | 8 de 256 expertos enrutados por capa más un experto compartido (no se especifica el total activo tras la poda) |
| Longitud de contexto | 32.768 tokens evaluados; soporta hasta 128K según las mediciones de memoria del autor |
| Tipos de cuantizacion | GGUF UD-IQ2_XXS (2 bits), con KV cache en 8 o 16 bits |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Ornith-1.5-122B emplea una arquitectura mixture-of-experts con 48 capas MoE. Cada token se enruta a 8 de 256 expertos por capa, además de un experto compartido. Los expertos enrutados representan el 93% de los parámetros totales del modelo. La arquitectura combina atención completa con Gated DeltaNet, y el bloque de multi-token prediction (MTP) está presente en el modelo original pero fue eliminado en esta cuantización.

Esta versión concreta no ha sido reentrenada: es una copia byte a byte de la cuantización UD-IQ2_XXS de unsloth, a la que se han eliminado la mitad de los expertos enrutados de cada capa. La selección de expertos se realizó con REAP (router weight times expert output size, promediado sobre los tokens enrutados a cada experto) sobre 3,54 millones de tokens de calibración: un mix de 2.047 conversaciones (35% instrucciones de código, 30% chat general, 17,5% trayectorias de agentes de ingeniería de software, 17,5% function calling; 3,08M tokens) más 128 respuestas de razonamiento del propio Ornith a prompts de código (0,46M tokens). Se conservaron los 128 expertos con mayor puntuación en cada capa, manteniendo el mismo número por capa porque el cargador de llama.cpp lee un único conteo de expertos para todo el modelo. La estabilidad de las puntuaciones se verificó comparando las dos mitades del conjunto de calibración, con una correlación mediana de 0,988 entre capas. La verificación tensor a tensor confirmó que los 879 tensores restantes son idénticos a los del archivo de unsloth.

## Capacidades

- Generación de código: el modelo está optimizado y evaluado para tareas de programación, con puntuaciones altas en HumanEval+ y MBPP+.
- Razonamiento previo a la respuesta: Ornith razona antes de contestar por defecto; la plantilla de chat permite desactivar este modo mediante el parámetro `enable_thinking`.
- Function calling: el conjunto de calibración incluyó un 17,5% de ejemplos de llamadas a funciones, lo que sugiere soporte para tool calling.
- Trayectorias de agentes: se calibró con trayectorias de agentes de ingeniería de software, lo que indica capacidad para razonamiento multi-paso en entornos de desarrollo.
- Conversación multi-turno: el mix de calibración incluyó un 30% de chat general.
- Capacidades multilingües: no disponible; no se especifican los idiomas soportados.
- Sin visión: el proyector de visión no está incluido y no se probó.
- Sin decodificación especulativa MTP: el bloque MTP fue eliminado, por lo que no puede usarse para decodificación especulativa.

## Casos de uso

- Asistencia de código en local: un desarrollador puede ejecutar el modelo completo en una GPU de 24 GB para autocompletar, refactorizar o explicar código, con 32K de contexto suficientes para módulos de tamaño medio. La poda preserva el 99,4% de HumanEval+ del modelo de referencia.
- Generación de tests unitarios: el modelo puede generar pruebas a partir de funciones existentes, aprovechando su entrenamiento en instrucciones de código y su capacidad de razonamiento previo para descomponer casos límite.
- Agentes de ingeniería de software: gracias a la calibración con trayectorias de agentes y function calling, puede integrarse en pipelines que requieran editar archivos, ejecutar comandos y razonar sobre errores en varios pasos.
- Revisión de código automatizada: con 32K de contexto puede analizar diffs y archivos completos, señalando problemas de estilo, seguridad o lógica en un servidor llama.cpp local.
- Prototipado de herramientas de desarrollo: al caber en una RTX 4090 o similar, permite a equipos pequeños desplegar un asistente de código privado sin depender de APIs externas, con licencia MIT para uso comercial.
- Educación y experimentación: investigadores pueden estudiar el efecto de la poda de expertos en modelos MoE ejecutando el modelo en hardware asequible, comparando sus resultados con el modelo de referencia de 74,2 GB.
- Traducción de código entre lenguajes: aunque no está evaluado específicamente, su entrenamiento en código y razonamiento permite tareas de portado entre lenguajes dentro de la ventana de contexto.

## Benchmarks y rendimiento

| Benchmark | Referencia UD-Q4_K_XL | Este repo (REAP50) | Retención |
|---|---|---|---|
| HumanEval+ (pass@1, reasoning on) | 0,945 | 0,939 | 99,4% (IC 95%: 96,1-102,6%) |
| MBPP+ (pass@1, reasoning on) | 0,810 | 0,804 | 99,3% (IC 95%: 95,7-103,0%) |
| Respuestas que alcanzan el límite de 32K tokens (HumanEval+ / MBPP+) | 0 / 0 | 2 / 5 | — |
| Tokens medianos por respuesta (HumanEval+) | 1.010 | 999 | — |
| Tokens medios por respuesta (HumanEval+) | 1.306 | 1.832 | — |

El autor advierte de que la comparación combina el coste de la poda con el de pasar de 4 bits a 2 bits, y que el modelo de 2 bits sin podar no fue evaluado. No se han publicado resultados de benchmarks en la información disponible para otras tareas distintas de código.

## Requisitos de hardware

- VRAM estimada: 20,5 GB a 32K de contexto con KV cache de 8 bits; 20,8 GB con KV cache de 16 bits; 22,0 GB a 128K de contexto con KV cache de 8 bits. Medido al arrancar el servidor con una ranura, todas las capas en GPU y flash attention activada.
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB), A100 40 GB, H100. Cabe en GPUs de consumo de 24 GB, que es el objetivo declarado del autor.
- Opciones de despliegue: llama.cpp con soporte para Qwen3.5-MoE (`qwen35moe`), evaluado en el commit `36cbf415`. LM Studio y Ollama no han sido probados.
- Comando de referencia: `llama-server -m Ornith-1.5-122B-24GB-REAP50-UD-IQ2_XXS.gguf -ngl 99 -c 32768 -ctk q8_0 -ctv q8_0 -fa on --temp 0.6 --top-p 0.95 --top-k 20 --min-p 0`.
- Latencia y throughput: no disponibles.
- Limitación de tokens: se recomienda fijar un límite de tokens en las respuestas, ya que el modelo podado a veces sigue razonando sin terminar (2 y 5 respuestas alcanzaron el límite en HumanEval+ y MBPP+ respectivamente).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | HumanEval+ | Licencia | Tamaño en disco |
|---|---|---|---|---|---|
| Ornith-1.5-122B-24GB-GGUF (este repo) | 64,1B (metadatos) | 32K evaluado, 128K medido | 0,939 | MIT | 19,9 GB |
| Ornith-1.5-122B UD-Q4_K_XL (unsloth) | 122B nominal | 128K | 0,945 | MIT | 74,2 GB |
| Ornith-1.5-122B UD-IQ1_M (unsloth) | 122B nominal | no disponible | no disponible | MIT | 37,6 GB |
| Ornith-1.5-122B UD-IQ2_XXS (unsloth, sin podar) | 122B nominal | no disponible | no evaluado | MIT | 39,1 GB |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Evaluación limitada a código: solo se midieron HumanEval+ y MBPP+; no hay datos sobre razonamiento general, matemáticas, multilingüismo ni otras tareas.
- Sesgo de calibración: el 70% del mix de calibración fue código, por lo que la selección de expertos está sesgada hacia programación y puede degradar el rendimiento en otras áreas.
- Riesgo de alucinación: no se ha evaluado específicamente; como todo modelo generativo, puede producir código o explicaciones incorrectas.
- Respuestas sin terminar: el modelo podado a veces agota el límite de tokens razonando, con 2 y 5 casos en HumanEval+ y MBPP+; se recomienda fijar un límite de tokens.
- Sin MTP: el bloque de multi-token prediction fue eliminado, por lo que no se puede usar decodificación especulativa MTP.
- Sin visión: el proyector de visión no está incluido y no se probó.
- Compatibilidad: requiere una compilación de llama.cpp con soporte `qwen35moe`; LM Studio y Ollama no han sido probados.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento fuera de las tareas evaluadas.
- Idiomas: no disponibles; no se especifica qué lenguas soporta el modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/anik-jha/Ornith-1.5-122B-24GB-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-122B
- Paper del método REAP: https://arxiv.org/abs/2607.16721
- Workshop COLM 2026 sobre razonamiento eficiente: https://wdlctc.github.io/efficient-reasoning-2026/
