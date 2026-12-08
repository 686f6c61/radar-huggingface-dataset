# expedient-ai/CTRL-35B-A3B-XeBit3.6m-Preview

## Resumen

CTRL-35B-A3B-XeBit3.6m-Preview es una cuantizacion en formato XeBit del modelo CTRL-35B-A3B-Preview, un mixture of experts (MoE) de 35.000 millones de parametros con 3.000 millones activos por token y una ventana de contexto de 1 millon de tokens. El modelo base es un post-entrenamiento de Qwen4-35B-A3B orientado a responder preguntas sobre historia documentada a partir de registros fechados. Lo desarrolla expedient-ai, y esta variante concreta la construye Sergio Barrientos empaquetando los pesos para GPUs Intel Arc de segunda generacion (Xe2).

La particularidad de este checkpoint es el motor y el formato: esta pensado para ejecutarse con xe-serve sobre tarjetas Intel Arc Pro B50, B60, B65 y B70, usando pesos rotados con Hadamard, escalas de grupo 16 y empaquetado mixto (4 bits en los modulos mas sensibles, 3 bits en el resto, unos 3,6 bits por peso). El objetivo es hacer viable un MoE de 35B con contexto de 1M en hardware de consumo profesional de Intel, algo que con pesos BF16 requeriria mucha mas memoria.

Se trata de una preview de la epoca 1 del entrenamiento, conservada como revision etiquetada mientras se publica la version final. El autor advierte de que aun no se ha ejecutado en hardware Intel por su parte, por lo que velocidad y calidad en Arc estan pendientes de verificacion. Es relevante ahora porque demuestra un pipeline de cuantizacion reproducible y especifico por modulo para aceleradores Intel, un ecosistema tradicionalmente menos cubierto que NVIDIA o Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B) con atencion lineal hibrida, hyper-connections y cabezas MTP y draft |
| Parametros totales | 35B (segun model card); el repo safetensors declara 5.678.572.707 tensores de parametros cuantizados |
| Parametros activos | 3B por token |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | XeBit3.6m (mixto: 4 bits en modulos sensibles, 3 bits en el resto, ~3,6 bits por peso), escalas de grupo 16, rotacion Hadamard bloque 128, semilla de signo 101 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (XeBit empaquetado para Xe2), mas tabla n-gram PLE en INT8 (`ngram_int8_row128.bin`) |

## Arquitectura y entrenamiento

El modelo base es un MoE derivado de Qwen4-35B-A3B: 35B de parametros totales con 3B activos por token, atencion lineal en la mayoria de capas (30) y atencion completa en 10 capas, expertos enrutados, un experto compartido con proyecciones gate/up/down, hyper-connections y cabezas de decodificacion especulativa (MTP y draft). Ademas incorpora una tabla n-gram PLE (probablemente un mecanismo de lookup de n-gramas) en INT8 que ocupa 20,8 GB y que el merge de CTRL no modifica. Sobre el post-entrenamiento, la model card menciona datos de Arete y Propaganda_Eval de Nous Research, pero no detalla el numero de tokens ni si hubo RLHF o DPO.

La innovacion de esta variante es el formato de cuantizacion XeBit: los pesos se rotan con Hadamard, se cuantizan con escalas de grupo 16 y se empaquetan para los motores matriciales de Xe2, descomprimiendose en registros en tiempo de ejecucion. El merge de CTRL re-cuantiza 250 proyecciones densas (in_proj_qkv, in_proj_z y out_proj de la atencion lineal; q/k/v/o_proj de la atencion completa; gate/up/down del experto compartido) con el codigo publico de empaquetado, manteniendo intactos el resto de tensores. Las comprobaciones reportadas incluyen coseno 0,996 al decodificar los tensores empaquetados frente a los pesos Qwen4 base y reproduccion de los hashes del manifiesto. Una diferencia respecto a los ficheros originales: las 250 proyecciones re-cuantizadas usan la busqueda de escalas propia del formato sin calibracion, en lugar de GPTQ sobre texto de calibracion, y el coste de esa decision no se ha medido.

## Capacidades

- Generacion de texto conversacional y respuesta a preguntas sobre historia documentada a partir de registros fechados (objetivo declarado del post-entrenamiento CTRL).
- Razonamiento multi-paso y modo de pensamiento implicito segun el modelo base Qwen4 (no detallado en la informacion disponible).
- Capacidades de vision-lenguaje anunciadas en el banner de la model card ("vision-language mixture of experts"), aunque no se detallan en el texto.
- Contexto largo de hasta 1M tokens, adecuado para documentos extensos y conversaciones multi-turno prolongadas.
- Decodificacion especulativa nativa mediante cabezas MTP y draft, con soporte de `--mtp-k` en xe-serve.
- Servidor compatible con la API de OpenAI en xe-serve (`serve --port 8000`), lo que facilita integracion con clientes existentes.
- Soporte de tensor parallelism (`--tp 2`) para repartir el modelo entre dos GPUs Arc.
- Tabla n-gram PLE con residencia configurable (`--ngram-residency auto`) y streaming desde NVMe en hosts con 8-16 GB de RAM.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente historiografico: el modelo esta post-entrenado para responder preguntas sobre historia documentada a partir de registros fechados; se usaria como chatbot o API de consulta donde la respuesta deba anclarse a fuentes datadas, aprovechando el contexto de 1M tokens para cargar corpus documentales completos.
- Analisis de archivos y corpus largos: con 1M tokens de ventana se pueden ingerir libros, colecciones de documentos o transcripciones extensas en una sola pasada, sin trocear, y pedir resumenes o extraccion de entidades.
- Despliegue en estaciones de trabajo con GPU Intel Arc: equipos con una o dos Arc Pro B70 pueden servir el modelo con xe-serve en formato XeBit3.6m, evitando la necesidad de GPUs NVIDIA para un MoE de 35B.
- Servidor interno compatible con OpenAI: mediante `xe-serve serve --tp 2 --max-concurrent 8` se expone un endpoint OpenAI-compatible para integrarlo en aplicaciones existentes sin reescribir clientes.
- Prototipado de agentes con contexto largo: la decodificacion especulativa MTP y el contexto de 1M permiten iteraciones de agente sobre trazas y documentos extensos con latencia reducida en comparacion con decodificacion autoregresiva pura.
- Investigacion en cuantizacion para Xe2: el repo documenta el pipeline de re-cuantizacion por modulo con codigo publico, lo que lo convierte en material de referencia para estudiar el impacto de la cuantizacion mixta 4/3 bits en MoE sobre aceleradores Intel.
- Evaluacion comparativa de formatos: al existir variantes GGUF, MLX 4-bit, MLX 8-bit, NPU Q4_0, XeBit4 y XeBit3 del mismo modelo, sirve para comparar calidad y rendimiento entre backends en una misma carga de trabajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento reportados corresponden al modelo base en el mismo motor:

| Metrica | Valor | Contexto |
|---|---|---|
| Divergencia KL WikiText-2 vs BF16 | 0,1225 | Medida por Sergio Barrientos sobre el modelo base |
| Throughput | 163,5 tok/s | Una Arc Pro B70 con MTP-1, xe-serve v0.1.0 |
| Coseno de reconstruccion | 0,996 | Tensores empaquetados frente a pesos Qwen4 base |

No hay mediciones de velocidad ni calidad especificas de este checkpoint CTRL en hardware Intel; el autor lo indica explicitamente como pendiente.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 39,6 GB en total, de los cuales 18,8 GB son el decodificador XeBit y 20,8 GB la tabla n-gram INT8. Con la tabla en NVMe (`--ngram-residency auto`) el modelo puede caber en una GPU con suficiente memoria para los 18,8 GB de pesos mas overhead; en dos GPUs con `--tp 2` se reparte.
- GPU recomendadas: Intel Arc Pro B50, B60, B65 y B70 (arquitectura Xe2). No hay soporte indicado para GPUs NVIDIA, AMD o Apple en este formato.
- GPU de consumo: las Arc Pro son tarjetas profesionales; no se indica compatibilidad con Arc de consumo ni con iGPU.
- RAM del host: 8-16 GB son suficientes si se hace streaming de la tabla n-gram desde NVMe.
- Opciones de despliegue: xe-serve v0.3.1 o posterior (CLI y servidor OpenAI-compatible). Existen variantes GGUF, MLX y NPU del mismo modelo para otros backends.
- Latencia y throughput: no medidos para este checkpoint. Como referencia, 163,5 tok/s en una Arc Pro B70 con MTP-1 sobre el modelo base en xe-serve v0.1.0.
- Alternativa de tabla: se puede usar la tabla PLE 4-bit de Sergio Barrientos (9,5 GB) en lugar de la INT8 de 20,8 GB mediante `--ngram-path`.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Backend principal |
|---|---|---|---|---|---|
| CTRL-35B-A3B-XeBit3.6m-Preview | 35B (MoE) | 3B | 1M | Apache-2.0 | Intel Arc (xe-serve) |
| Qwen4-35B-A3B (base) | 35B (MoE) | 3B | 1M | Apache-2.0 | Multiples (vLLM, TGI, etc.) |
| Qwen4-35B-A3B-XeBit3.6m (Sergio Barrientos) | 35B (MoE) | 3B | 1M | Apache-2.0 | Intel Arc (xe-serve) |
| CTRL-35B-A3B-GGUF-Preview | 35B (MoE) | 3B | 1M | Apache-2.0 | llama.cpp y derivados |

La comparativa con modelos de otros fabricantes (Llama, Mistral, DeepSeek) no esta disponible en la informacion proporcionada. La diferencia clave frente al Qwen4 base es el post-entrenamiento CTRL para historia documentada; frente al XeBit original, las 250 proyecciones densas re-cuantizadas sin calibracion GPTQ.

## Limitaciones y advertencias

- Es una preview de la epoca 1: la version final la sustituira y este checkpoint se conserva como revision etiquetada; no es recomendable para produccion estable.
- El autor no ha ejecutado el modelo en hardware Intel: velocidad y calidad en Arc estan sin verificar.
- Las 250 proyecciones densas re-cuantizadas usan busqueda de escalas sin calibracion en lugar de GPTQ; el coste en calidad no se ha medido.
- El formato XeBit esta atado a GPUs Intel Xe2 y al motor xe-serve; no es portable a otros backends sin conversion.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad historica ni de tasas de alucinacion, pese a que el objetivo declarado es responder sobre registros fechados.
- Sesgos conocidos: no disponibles en la informacion proporcionada; el uso de datos de Arete y Propaganda_Eval de Nous Research sugiere un entrenamiento orientado a robustez ideologica, pero sin datos publicados.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingue mas alla del modelo base.
- Requiere descargar 39,6 GB (o 18,8 GB mas la tabla 4-bit de 9,5 GB) y un host con NVMe para streaming si la RAM es limitada.
- Licencia Apache-2.0 permite uso comercial, pero la ausencia de benchmarks y de validacion en hardware hace arriesgado desplegarlo sin evaluacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/expedient-ai/CTRL-35B-A3B-XeBit3.6m-Preview
- Modelo base (preview): https://huggingface.co/expedient-ai/CTRL-35B-A3B-Preview
- Version final: https://huggingface.co/expedient-ai/CTRL-35B-A3B
- Coleccion CTRL: https://huggingface.co/expedient-ai
- Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- XeBit3.6m original de Sergio Barrientos: https://huggingface.co/SergiioB/Qwen4-35B-A3B-XeBit3.6m
- Tabla PLE 4-bit: https://huggingface.co/SergiioB/Qwen4-35B-A3B-PLE-Table
- Motor xe-serve: https://github.com/SergiioB/xe-serve
- Codigo de empaquetado: https://github.com/SergiioB/vllm-hf-int4-g16-xpu
- Variante GGUF: https://huggingface.co/expedient-ai/CTRL-35B-A3B-GGUF-Preview
- Variante MLX 4-bit: https://huggingface.co/expedient-ai/CTRL-35B-A3B-MLX-Preview
- Variante MLX 8-bit: https://huggingface.co/expedient-ai/CTRL-35B-A3B-MLX-8bit-Preview
- Variante NPU Q4_0: https://huggingface.co/expedient-ai/CTRL-35B-A3B-NPU-Preview
- Variante XeBit4: https://huggingface.co/expedient-ai/CTRL-35B-A3B-XeBit4-Preview
- Variante XeBit3: https://huggingface.co/expedient-ai/CTRL-35B-A3B-XeBit3-Preview
