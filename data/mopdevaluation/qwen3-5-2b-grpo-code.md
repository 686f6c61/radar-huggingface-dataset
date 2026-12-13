# mopdEvaluation/Qwen3.5-2B-GRPO-code

## Resumen

Qwen3.5-2B-GRPO-code es un ajuste fino del modelo base Qwen/Qwen3.5-2B-Base, publicado por el usuario mopdEvaluation en Hugging Face. El modelo base pertenece a la familia Qwen3.5 de Alibaba (Qwen), una generacion que integra fusion temprana de vision y lenguaje, arquitectura hibrida con Gated Delta Networks y atencion dispersa, y un contexto nativo de 262.144 tokens. El sufijo "GRPO-code" sugiere un entrenamiento con optimizacion de politica por gradiente de recompensa (GRPO) orientado a tareas de codigo, aunque la model card no documenta el proceso de ajuste especifico.

El modelo tiene 2.274.069.824 parametros segun los pesos en safetensors y un tamano de repositorio de 4,6 GB. Es un modelo multimodal de tipo image-text-to-text, es decir, acepta imagenes y texto como entrada y genera texto. Por su escala, esta pensado para prototipado, ajuste fino especifico de tarea y fines de investigacion o desarrollo, no para despliegues de maxima exigencia.

Su relevancia actual radica en que combina un contexto muy largo (262.144 tokens) con capacidades multimodales y un tamano reducido que cabe en GPU de consumo con cuantizacion. La licencia Apache 2.0 facilita su uso comercial, aunque el ajuste concreto publicado por mopdEvaluation no documenta benchmarks propios ni datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con codificador de vision; hibrida con Gated DeltaNet (atencion lineal) y Gated Attention, mas FFN |
| Parametros totales | 2.274.069.824 (2B) |
| Parametros activos | no disponible (la model card no indica configuracion MoE para esta variante; el texto generico de Qwen3.5 menciona MoE disperso, pero la ficha tecnica del 2B describe una sola FFN de 6144) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos publicados en safetensors; no se listan variantes GGUF ni AWQ) |
| Idiomas soportados | no disponible en la ficha del ajuste; la model card del base declara cobertura de 201 idiomas y dialectos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con transformers, vLLM, SGLang, KTransformers) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-2B emplea una arquitectura hibrida: 24 capas organizadas en 6 bloques de la forma 3 x (Gated DeltaNet -> FFN) seguido de 1 x (Gated Attention -> FFN). Las capas Gated DeltaNet usan atencion lineal con 16 cabezas para V y 16 para QK, dimension de cabeza 128. Las capas Gated Attention usan 8 cabezas para Q y 2 para KV, dimension de cabeza 256 y embedding rotatorio de dimension 64. La dimension oculta es 2048, la FFN intermedia 6144 y el embedding de tokens 248.320 (con padding, atado a la salida LM). Incluye entrenamiento con multi-token prediction (MTP) en varios pasos.

El modelo base se entrena en dos fases, preentrenamiento y postentrenamiento, con fusion temprana sobre tokens multimodales. Qwen declara paridad con Qwen3 y mejora sobre Qwen3-VL en razonamiento, codigo, agentes y comprension visual, ademas de un escalado de RL sobre entornos de millones de agentes. El ajuste GRPO-code parte de ese base; la model card no detalla el dataset de RL, el numero de tokens ni la composicion del conjunto de entrenamiento del ajuste concreto, por lo que esos datos deben considerarse no disponibles.

## Capacidades

- Generacion de texto y razonamiento en modo instructivo (non-thinking) y presumiblemente con etiquetas think, segun el comportamiento de la familia Qwen3.5.
- Procesamiento de imagen y texto (image-text-to-text): comprension visual y respuesta textual sobre imagenes.
- Generacion de codigo, reforzada por el ajuste GRPO-code orientado a tareas de programacion.
- Razonamiento matematico y resolucion de problemas de varios pasos.
- Soporte de tool calling y function calling, habitual en la familia Qwen3.5.
- Capacidades de agente y razonamiento multi-paso, con entrenamiento de RL escalado en el base.
- Multilingue: la model card del base declara 201 idiomas y dialectos.
- Contexto largo de hasta 262.144 tokens para documentos extensos o conversaciones prolongadas.

## Casos de uso

- Generacion de codigo en produccion: el ajuste GRPO-code esta orientado a tareas de programacion; puede integrarse en pipelines de CI/CD para sugerencias, parches y revision de codigo, con soporte de tool calling para invocar herramientas del entorno.
- Asistente de desarrollo en IDE: con 262.144 tokens de contexto puede mantener el estado de un repositorio o de varios ficheros abiertos y responder consultas sobre ellos.
- Atencion al cliente automatizada: gestiona conversaciones multi-turno largas gracias a la ventana de contexto y a su capacidad multilingue.
- Analisis de documentos con imagenes: al ser image-text-to-text, puede extraer y razonar sobre capturas, diagramas o documentos escaneados junto con el texto asociado.
- Prototipado e investigacion: su tamano de 2B permite experimentar con ajuste fino y evaluacion en una sola GPU, como indica la propia model card para fines de desarrollo.
- Agentes autonomos de tareas de codigo: combinando tool calling y razonamiento multi-paso, puede orquestar llamadas a APIs, ejecutar tests y corregir errores en bucles acotados.
- Generacion de tests y documentacion tecnica: a partir de fragmentos de codigo o de especificaciones, produce pruebas unitarias y documentacion, con contexto suficiente para abarcar modulos completos.

## Benchmarks y rendimiento

La model card del base incluye resultados de benchmarks de lenguaje en modo instructivo (non-thinking). Se reproducen los valores disponibles para Qwen3.5-2B junto a las referencias Qwen3-4B-2507 y Qwen3-1.7B:

| Benchmark | Qwen3-4B-2507 | Qwen3-1.7B | Qwen3.5-2B | Qwen3.5-0.8B |
|---|---|---|---|---|
| MMLU-Pro | 69,6 | 40,2 | 55,3 | 29,7 |
| MMLU-Redux | 84,2 | 64,4 | 69,2 | 48,5 |
| C-Eval | 80,2 | 61,0 | 65,2 | 46,4 |

No se han publicado resultados de benchmarks especificos del ajuste GRPO-code en la informacion disponible. Los datos anteriores corresponden al modelo base Qwen3.5-2B, no al ajuste de mopdEvaluation.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (BF16): aproximadamente 4,5 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, unos 6-8 GB para contextos moderados.
- Cuantizacion a 8 bits: alrededor de 2,3 GB de pesos; a 4 bits, alrededor de 1,2 GB, lo que permite ejecucion en GPU de consumo de gama media.
- GPU recomendadas: A100 o H100 para despliegues de alta concurrencia y contexto completo de 262.144 tokens; RTX 4090, RTX 3090 o RTX 4080 para inferencia local en BF16 o cuantizada.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en BF16 para contextos cortos, y en tarjetas de 4-6 GB con cuantizacion de 4 bits.
- Opciones de despliegue: transformers, vLLM, SGLang y KTransformers segun la model card; llama.cpp y Ollama no se confirman en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-GRPO-code | 2,27B | 262.144 | no disponible para el ajuste | Apache 2.0 | Hugging Face |
| Qwen3.5-2B (base) | 2B | 262.144 | 55,3 | Apache 2.0 | Hugging Face |
| Qwen3-1.7B | 1,7B | no disponible | 40,2 | Apache 2.0 | Hugging Face |
| Qwen3-4B-2507 | 4B | no disponible | 69,6 | Apache 2.0 | Hugging Face |

El ajuste GRPO-code comparte arquitectura y contexto con el base Qwen3.5-2B; la diferencia esta en el postentrenamiento con GRPO orientado a codigo, cuyos efectos no estan cuantificados en la informacion disponible.

## Limitaciones y advertencias

- No hay benchmarks publicados del ajuste GRPO-code; el rendimiento real en codigo no esta verificado de forma independiente.
- La model card es la del modelo base Qwen3.5-2B y no documenta el proceso de ajuste, el dataset de RL ni los hiperparametros de GRPO.
- Riesgo de alucinacion inherente a modelos de 2B: menor fiabilidad en razonamiento complejo y codigo de gran extension que modelos mayores.
- El repositorio no registra descargas ni likes, lo que sugiere escasa validacion por parte de la comunidad.
- Aunque la licencia es Apache 2.0, conviene revisar la licencia del modelo base enlazada en la model card antes de un uso comercial.
- El contexto de 262.144 tokens exige mucha memoria KV; en GPU de consumo el contexto efectivo sera mucho menor.
- La lista de idiomas del ajuste no esta documentada; la cobertura de 201 idiomas corresponde al base y puede no mantenerse tras el ajuste.
- Modelo pensado por el autor para prototipado e investigacion; no se recomienda como unico modelo en produccion critica sin evaluacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mopdEvaluation/Qwen3.5-2B-GRPO-code
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B-Base
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-2B/blob/main/LICENSE
