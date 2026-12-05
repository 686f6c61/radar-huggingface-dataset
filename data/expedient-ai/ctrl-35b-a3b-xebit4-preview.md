# expedient-ai/CTRL-35B-A3B-XeBit4-Preview

## Resumen

CTRL-35B-A3B es un modelo de lenguaje de tipo mixture of experts (MoE) desarrollado por expedient-ai, derivado mediante post-entrenamiento de Qwen4-35B-A3B. Su especialidad declarada es responder preguntas sobre historia documentada a partir de registros fechados. El modelo cuenta con 35B parametros totales y 3B activos por token, con una ventana de contexto de 1M tokens, y capacidad declarada de vision-lenguaje segun el banner de su model card.

La variante CTRL-35B-A3B-XeBit4-Preview es una cuantizacion a 4 bits especifica para GPUs Intel Arc Pro (arquitectura Xe2), empaquetada en el formato XeBit desarrollado por Sergio Barrientos y ejecutable con su motor xe-serve. Se trata de una preview correspondiente al checkpoint de la epoca 1 del modelo base, conservada como referencia hasta la publicacion de la version final.

La relevancia de esta ficha es doble: por un lado documenta un modelo de conocimiento historico con contexto muy largo; por otro, ilustra un ecosistema de cuantizacion alternativo (XeBit, xe-serve) orientado al hardware Intel Arc, fuera del circuito habitual de CUDA. Conviene senalar que el autor indica que esta build aun no ha sido ejecutada en hardware Intel por su parte, por lo que velocidad y calidad en Arc estan pendientes de verificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion lineal hibrida y atencion completa (qwen4_moe), con hiper-conexiones, cabeza MTP y cabeza draft |
| Parametros totales | 35B (MoE); el checkpoint safetensors de esta build declara 6.374.827.171 parametros almacenados |
| Parametros activos | 3B por token |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | XeBit4 (4 bits, escalas de grupo 16, aproximadamente 4,3 bits por peso); existen variantes XeBit3.6m, XeBit3, GGUF, MLX 4-bit, MLX 8-bit y NPU Q4_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (XeBit empaquetado) + tabla n-gram en `ngram_int8_row128.bin` (INT8) + manifiesto SHA-256 |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un MoE con 35B parametros totales y 3B activos por token. La arquitectura combina capas de atencion lineal y capas de atencion completa (30 capas con `in_proj_qkv`, `in_proj_z` y `out_proj`; 10 capas con `q/k/v/o_proj`), expertos enrutados, un experto compartido, hiper-conexiones, una cabeza MTP (multi-token prediction) para decodificacion especulativa nativa y una cabeza draft. Incorpora ademas una tabla n-gram PLE en INT8 para prediccion de tokens, que en esta build ocupa 20,8 GB y es identica a la del modelo base.

El post-entrenamiento de expedient-ai (merge CTRL) modifica 250 proyecciones densas: las de atencion lineal (30 capas), las de atencion completa (10 capas) y las del experto compartido (`gate/up/down_proj`, 40 capas). En esta build XeBit4 esas 250 proyecciones se recuantizaron a partir de los pesos CTRL con el codigo publico de empaquetado de Sergio Barrientos, manteniendo el mismo ancho de bits, bloque Hadamard de 128 y semilla de signo 101. El resto de tensores (expertos enrutados, router, hiper-conexiones, cabeza MTP, cabeza draft, tabla n-gram) son byte a byte los de su checkpoint Qwen4-35B-A3B-XeBit4. Una diferencia relevante: las proyecciones densas originales se resolvieron con GPTQ sobre texto de calibracion, mientras que las 250 recuantizadas usan la busqueda de escalas propia del formato sin calibracion, y el coste de esa diferencia no esta medido.

## Capacidades

- Generacion de texto conversacional y respuesta a preguntas sobre historia documentada a partir de registros fechados.
- Razonamiento multi-paso y decodificacion especulativa nativa mediante cabeza MTP (`--mtp-k`).
- Capacidad declarada de vision-lenguaje (el banner de la model card describe el modelo como vision-language), aunque la model card no detalla el entrenamiento multimodal.
- Contexto muy largo (1M tokens) para recuperacion y sintesis sobre corpus extensos.
- Soporte de servidor compatible con la API de OpenAI en xe-serve (`serve`, `--port`, `--max-concurrent`).
- Ejecucion multi-GPU con tensor parallelism (`--tp 2`).
- Streaming de la tabla n-gram desde NVMe en hosts con 8-16 GB de RAM (`--ngram-residency auto`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Consulta historica documental: el modelo responde preguntas sobre eventos fechados apoyandose en su contexto de 1M tokens para incorporar cronologias y fuentes extensas en una sola pasada.
- Analisis de archivos y corpus largos: permite cargar transcripciones, actas o articulos completos y hacer preguntas cruzadas sin trocear el material, gracias a la ventana de 1M tokens.
- Despliegue en estaciones Intel Arc: con xe-serve y el formato XeBit4, el modelo puede servirse en GPUs Arc Pro B50/B60/B65/B70 sin depender de CUDA, util en entornos con hardware Intel.
- Servicio conversacional interno: el modo `serve` expone una API compatible con OpenAI, lo que facilita integrarlo en aplicaciones existentes que ya consumen ese contrato.
- Investigacion sobre cuantizacion: sirve como caso de estudio para medir la degradacion de calidad al recuantizar sin calibracion (KL frente a BF16) y para comparar formatos XeBit4, XeBit3.6m y XeBit3.
- Prototipado con memoria limitada: la residencia de la tabla n-gram en NVMe permite arrancar el modelo en hosts con 8-16 GB de RAM, adecuado para pruebas en equipos modestos.
- Evaluacion de sesgos en narrativa historica: al estar especializado en historia documentada, es util para auditar como reproduce o distorsiona fuentes fechadas (con las cautelas de la seccion de limitaciones).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos de rendimiento aportados son del modelo base en el mismo motor:

| Metrica | Valor | Contexto |
|---|---|---|
| Divergencia KL WikiText-2 vs BF16 | 0,0708 | Medida por Sergio Barrientos sobre la build XeBit4 del modelo base |
| Throughput | 186,1 tok/s | Una Arc Pro B70 con MTP-1, xe-serve v0.3.1 |
| Cosine de reconstruccion (pesos empaquetados) | 0,996 | Verificacion de las proyecciones densas del base |

El autor indica que estas cifras corresponden al modelo base y que velocidad y calidad en Arc para esta build CTRL estan pendientes de verificacion.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 42,4 GB, de los cuales 21,6 GB son pesos safetensors y 20,8 GB la tabla n-gram INT8. Con la tabla reducida a 4 bits de Sergio Barrientos (9,5 GB) el requisito baja considerablemente.
- GPU objetivo: Intel Arc Pro B50, B60, B65 y B70 (arquitectura Xe2). No se documenta soporte para NVIDIA ni AMD en esta build.
- Multi-GPU: soportado con tensor parallelism (`--tp 2`).
- RAM de host: 8-16 GB suficiente si se hace streaming de la tabla n-gram desde NVMe (`--ngram-residency auto`).
- Motor de despliegue: xe-serve v0.3.1 o superior (requerido). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI en esta variante; existen builds GGUF, MLX y NPU en el mismo repositorio de autor para otras plataformas.
- Latencia y throughput: 186,1 tok/s en una Arc Pro B70 con MTP-1 para el modelo base; sin datos especificos para esta build CTRL.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Plataforma |
|---|---|---|---|---|---|
| CTRL-35B-A3B-XeBit4-Preview | 35B (MoE) | 3B | 1M | Apache-2.0 | Intel Arc (xe-serve) |
| Qwen4-35B-A3B | 35B (MoE) | 3B | 1M | Apache-2.0 | Multiples (segun build) |
| Sergio Barrientos Qwen4-35B-A3B-XeBit4 | 35B (MoE) | 3B | 1M | Apache-2.0 | Intel Arc (xe-serve) |

La diferencia principal frente a Qwen4-35B-A3B es el post-entrenamiento CTRL orientado a historia documentada y la recuantizacion de 250 proyecciones densas. Frente a la build de Sergio Barrientos, comparte todos los tensores salvo esas 250 proyecciones, que aqui se recuantizaron sin calibracion GPTQ. No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Es una preview de la epoca 1 del checkpoint; la version final la reemplazara y esta quedara como revision etiquetada.
- El autor no ha ejecutado esta build en hardware Intel: velocidad y calidad en Arc estan pendientes de verificacion.
- Las 250 proyecciones recuantizadas no usan calibracion GPTQ, a diferencia de las del modelo base; el impacto en calidad no esta medido.
- El checkpoint safetensors declara 6.374.827.171 parametros almacenados, muy por debajo de los 35B nominales del MoE, lo que refleja el empaquetado cuantizado y no el numero real de parametros del modelo.
- Riesgo de alucinacion en contenido historico: el modelo responde sobre registros fechados y puede generar afirmaciones plausibles pero incorrectas; requiere verificacion contra fuentes primarias.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible; al especializarse en historia documentada, hereda los sesgos de las fuentes y del corpus de entrenamiento.
- Idiomas soportados: no disponible; no se garantiza un comportamiento multilingue equivalente al del modelo base.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen4-35B-A3B y de los checkpoints y herramientas de Sergio Barrientos citados.
- Dependencia de un motor no estandar (xe-serve) y de un formato propietario (XeBit), lo que limita la portabilidad frente a GGUF o safetensors convencionales.
- La tabla n-gram de 20,8 GB exige gestion de memoria o streaming desde NVMe; sin ello el despliegue en equipos modestos no es viable.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/expedient-ai/CTRL-35B-A3B-XeBit4-Preview
- Modelo base CTRL-35B-A3B-Preview: https://huggingface.co/expedient-ai/CTRL-35B-A3B-Preview
- Version final anunciada: https://huggingface.co/expedient-ai/CTRL-35B-A3B
- Coleccion CTRL de expedient-ai: https://huggingface.co/expedient-ai
- Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build XeBit4 de Sergio Barrientos: https://huggingface.co/SergiioB/Qwen4-35B-A3B-XeBit4
- Tabla PLE 4-bit reducida: https://huggingface.co/SergiioB/Qwen4-35B-A3B-PLE-Table
- Motor xe-serve: https://github.com/SergiioB/xe-serve
- Codigo de empaquetado: https://github.com/SergiioB/vllm-hf-int4-g16-xpu
- GGUF: https://huggingface.co/expedient-ai/CTRL-35B-A3B-GGUF-Preview
- MLX 4-bit: https://huggingface.co/expedient-ai/CTRL-35B-A3B-MLX-Preview
- MLX 8-bit: https://huggingface.co/expedient-ai/CTRL-35B-A3B-MLX-8bit-Preview
- NPU Q4_0: https://huggingface.co/expedient-ai/CTRL-35B-A3B-NPU-Preview
- XeBit3.6m: https://huggingface.co/expedient-ai/CTRL-35B-A3B-XeBit3.6m-Preview
- XeBit3: https://huggingface.co/expedient-ai/CTRL-35B-A3B-XeBit3-Preview
