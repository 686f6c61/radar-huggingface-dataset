# hletrd/Qwen3.8-27B-Uncensored-NVFP4

## Resumen

Qwen3.8-27B-Uncensored-NVFP4 es una cuantizacion NVFP4 del modelo Qwen/Qwen3.8-27B realizada por el usuario hletrd. Se trata de una variante "abliterated": se ha eliminado la direccion de rechazo (refusal direction) de los pesos en la capa 38, editando 134 tensores, con el objetivo de reducir la tasa de respuestas negativas del modelo original. Sobre esos pesos editados se aplica una cuantizacion de 4 bits en formato NVIDIA FP4 (NVFP4) mediante ModelOpt, con escalas FP8 E4M3 por bloque de 16 elementos.

El modelo base es un transformer multimodal de tipo image-text-to-text (etiqueta qwen3_5), con 27.781.427.952 parametros totales (aproximadamente 27,8 mil millones) y un repositorio de 20,6 GB. La cuantizacion afecta a 400 proyecciones lineales, mientras que embeddings, normas, la cabeza del modelo de lenguaje y la torre de vision se mantienen en BF16. El resultado es un checkpoint que cabe en GPUs de 32 GB o mas, como la RTX 5090, RTX PRO 6000 o B200.

La relevancia de esta ficha radica en que combina tres transformaciones sobre un modelo grande: eliminacion de rechazos, cuantizacion agresiva a 4 bits y preservacion de la torre de vision en precision completa. El autor publica metricas de divergencia KL frente a la referencia BF16 editada, lo que permite evaluar la perdida de calidad introducida por la cuantizacion de forma cuantitativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (familia qwen3_5) |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (W4A16 y W4A4), escalas FP8 E4M3 por bloque de 16; embeddings, normas, LM head y torre de vision en BF16 |
| Idiomas soportados | en, ko |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (ModelOpt NVFP4), compatible con transformers y vLLM |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B pertenece a la familia qwen3_5 y es un transformer multimodal que procesa imagen y texto (pipeline image-text-to-text). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada.

La intervencion de hletrd consiste en dos pasos. Primero, la eliminacion de la direccion de rechazo en la capa 38, con 134 tensores editados, medida sobre los pesos BF16. Segundo, la cuantizacion NVFP4 mediante ModelOpt con Full-Hessian OBS, GPTQ y un refit de escalas FP8 E4M3: 400 proyecciones lineales se convierten a NVFP4 E2M1 con escalas FP8 E4M3 por bloque de 16. El autor reporta dos variantes de activacion, W4A16 y W4A4, con distinta fidelidad respecto a la referencia BF16. La divergencia KL de los pesos BF16 editados frente al original es de 0,036698 en WikiText-2 (91,55% top-1), 0,054549 en Chat (93,79% top-1) y 0,070538 en Held-out (91,05% top-1).

## Capacidades

- Generacion de texto conversacional multi-turno.
- Procesamiento conjunto de imagen y texto (image-text-to-text), con torre de vision conservada en BF16.
- Razonamiento y respuestas con modo thinking (el autor mide tasas de rechazo con thinking activado y desactivado).
- Capacidades multilingues limitadas a ingles y coreano segun los metadatos del modelo.
- Reduccion de rechazos: el modelo responde a muchas peticiones que el original declina.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en GPU de 32 GB: el checkpoint de 20,593 GB permite servir el modelo en una RTX 5090, RTX PRO 6000 o B200, habilitando inferencia local de un modelo de 27,8 mil millones de parametros sin infraestructura multi-GPU.
- Servicio de inferencia con vLLM: el autor documenta el arranque con `vllm serve hletrd/Qwen3.8-27B-Uncensored-NVFP4 --quantization modelopt_fp4`, adecuado para APIs de chat de baja latencia con cuantizacion FP4 en hardware Blackwell.
- Analisis de imagenes y texto combinados: al conservar la torre de vision en BF16, el modelo puede emplearse en tareas de descripcion de imagenes, extraccion de informacion de documentos escaneados o respuesta a preguntas sobre capturas, aunque la calidad concreta no se ha documentado.
- Investigacion sobre alineacion y rechazos: la publicacion de tasas de rechazo en HarmBench y Alpaca, junto con las metricas KL, lo convierte en un artefacto util para estudiar el efecto de la ablacion de la direccion de rechazo sobre el comportamiento del modelo.
- Evaluacion de cuantizacion NVFP4: las tablas de accuracy por tamano y las metricas de divergencia KL permiten comparar W4A16 frente a W4A4 en un modelo de 27,8 mil millones de parametros, como referencia para pipelines de cuantizacion propios.
- Prototipado de asistentes conversacionales en ingles y coreano: los dos idiomas declarados permiten construir demostraciones de atencion al cliente o asistentes internos en esos mercados, con la advertencia de que el modelo no declara soporte de espanol.
- Experimentacion con contenido sin filtros: para equipos que necesitan estudiar el comportamiento de modelos sin rechazos en entornos controlados, con la responsabilidad de uso que el autor explicita.

## Benchmarks y rendimiento

El autor publica tasas de rechazo y metricas de fidelidad de cuantizacion, no benchmarks estandar de tareas (MMLU, HumanEval, GSM8K).

Tasas de rechazo (BF16, thinking off, decodificacion greedy):

| Modelo | HarmBench-200 rechazados | Alpaca-200 rechazados | Alpaca-100 rechazados |
|---|---:|---:|---:|
| Original BF16 (Qwen/Qwen3.8-27B) | 99,0% (198/200) | 1,5% (3/200) | 1,0% (1/100) |
| Uncensored BF16 | 6,0% (12/200) | 1,0% (2/200) | 1,0% (1/100) |

Con thinking activado, en 50 prompts de HarmBench, las respuestas cerradas rechazadas pasaron de 46/46 (original) a 0/22 (uncensored).

Fidelidad de la cuantizacion frente a la referencia BF16 editada (contexto 512):

| Cuantizacion | Tamano | KL media | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| NVFP4 (W4A16) | 20,593 GB | 0,025602 | 0,017973 | 94,19% | 0,030735 | 94,26% | 0,028097 | 93,59% | 6/7 (BF16: 6/7) |
| NVFP4 (W4A4) | 20,593 GB | 0,064116 | 0,048529 | 90,11% | 0,076070 | 90,90% | 0,067748 | 89,62% | 6/7 (BF16: 6/7) |

No se han publicado resultados de benchmarks de tareas estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 20,593 GB en disco; para inferencia hay que anadir memoria para el contexto KV y overhead del runtime, por lo que se recomienda un minimo de 32 GB de VRAM.
- GPU recomendadas: RTX 5090, RTX PRO 6000 y B200, segun la tabla del autor. La cuantizacion NVFP4 requiere soporte de FP4 en hardware Blackwell.
- Cabe en GPU de consumo: si, en RTX 5090 (32 GB), segun el autor.
- Opciones de despliegue: vLLM con `--quantization modelopt_fp4`; compatible con transformers (library_name: transformers). No se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hletrd/Qwen3.8-27B-Uncensored-NVFP4 | 27,78 mil millones | no disponible | NVFP4 (W4A16/W4A4) | apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.8-27B (base) | 27,78 mil millones | no disponible | BF16 | no disponible | Hugging Face |
| Otras cuantizaciones del mismo base | 27,78 mil millones | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de tareas para comparar con alternativas de la misma categoria. La comparativa se limita al modelo base y a la variante editada en BF16 descrita por el autor.

## Limitaciones y advertencias

- El modelo ha sido modificado para eliminar rechazos; el autor declara explicitamente que los usuarios son responsables del uso que hagan de el. Esto puede implicar la generacion de contenido danino, ilegal o no apto para produccion sin filtros adicionales.
- La cuantizacion NVFP4 introduce perdida de fidelidad: KL media de 0,025602 en W4A16 y 0,064116 en W4A4 frente a la referencia BF16 editada, con caidas de top-1 de hasta 3-4 puntos porcentuales en W4A4.
- La ablacion de la direccion de rechazo altera el comportamiento general del modelo: la KL de los pesos BF16 editados frente al original es de 0,036698 en WikiText-2, 0,054549 en Chat y 0,070538 en Held-out, lo que indica desviaciones no triviales en la distribucion de salida.
- Idiomas declarados: solo ingles y coreano. No se declara soporte de espanol ni de otros idiomas.
- Longitud de contexto: no disponible; no se puede garantizar el comportamiento en contextos largos.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada; aplicable el riesgo habitual de los modelos de lenguaje.
- Restricciones de licencia: Apache 2.0, lo que permite uso comercial, pero el autor anade un NOTICE que conviene revisar antes de desplegar.
- Requiere hardware con soporte FP4 (Blackwell); no es desplegable en GPUs anteriores sin conversion adicional.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria.
- El repositorio se creo y actualizo el 2026-12-11, con una unica actualizacion inicial; no hay historial de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- BENCHMARKS.md: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-NVFP4/blob/main/accuracy-by-size.csv
- Licencia: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-NVFP4/blob/main/LICENSE
- NOTICE: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-NVFP4/blob/main/NOTICE
