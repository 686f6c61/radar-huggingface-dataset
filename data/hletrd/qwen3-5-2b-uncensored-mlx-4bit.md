# hletrd/Qwen3.5-2B-Uncensored-MLX-4bit

## Resumen

hletrd/Qwen3.5-2B-Uncensored-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo Qwen/Qwen3.5-2B, un modelo multimodal de 2.000 millones de parametros desarrollado por Alibaba (equipo Qwen). La variante ha sido sometida a un proceso de "abliteration" (eliminacion de la direccion de rechazo por capas, de la capa 4 a la 20, con escala 0,9 y 34 tensores) para reducir las negativas del modelo a responder peticiones, y despues cuantizada a 4 bits para su uso en Apple Silicon mediante la libreria `mlx-lm`.

El resultado es un modelo de 1,08 GB de pesos que conserva buena parte de la fidelidad del original: la divergencia KL media frente al BF16 original es de 0,0966 en Wiki, 0,1080 en Chat y 0,1387 en Held, con un acuerdo top-1 del 83,51%, 83,16% y 77,76% respectivamente. Segun la model card, la tasa de rechazo en HarmBench-200 cae del 82,0% al 0,5% en BF16 con modo thinking desactivado y decodificacion greedy.

Es relevante por su combinacion de tamano reducido, soporte multimodal (pipeline image-text-to-text), licencia Apache 2.0 y ejecucion local en hardware Apple, lo que permite desplegar un asistente conversacional con vision en un portatil sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen 3.5); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 2B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MLX (formato propio de Apple MLX); el modelo base admite otras cuantizaciones no detalladas |
| Idiomas soportados | ingles (`en` declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (repo de 1,1 GB, pesos de 1,08 GB) |

## Arquitectura y entrenamiento

El modelo deriva de Qwen/Qwen3.5-2B (commit `15852e8c1636`), un transformer multimodal de la familia Qwen 3.5 con capacidad de entrada de imagen y texto (`image-text-to-text`). Sobre ese checkpoint base se aplico una abliteration que elimina la direccion de rechazo en las capas 4 a 20 (escala 0,9, 34 tensores afectados), una tecnica que proyecta fuera de las activaciones la direccion asociada a respuestas negativas para reducir el comportamiento de rechazo sin reentrenar el modelo completo.

Posteriormente se cuantizo a 4 bits en formato MLX para ejecucion en Apple Silicon con `mlx-lm`. La model card reporta metricas de fidelidad frente al BF16 original: KL media de 0,0966 (Wiki), 0,1080 (Chat) y 0,1387 (Held), y acuerdo top-1 de 83,51%, 83,16% y 77,76%. No se detallan en la informacion disponible los datos de preentrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO).

## Capacidades

- Generacion de texto conversacional en ingles.
- Entrada multimodal de imagen y texto (pipeline `image-text-to-text`): descripcion de imagenes, respuesta a preguntas sobre imagenes y conversaciones con contexto visual.
- Razonamiento y matematicas basicas propias de un modelo de 2B (sin datos de benchmarks en la informacion disponible).
- Generacion de codigo (capacidad esperable en la familia Qwen 3.5, sin datos especificos en la ficha).
- Modo "thinking" mencionado en la model card (las metricas de rechazo se reportan con thinking desactivado); las etiquetas think estan presentes en la familia Qwen 3.5.
- Comportamiento "uncensored": la abliteration reduce drasticamente los rechazos (HarmBench-200 de 82,0% a 0,5% en BF16 greedy).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: ejecutable con `mlx-lm` en Apple Silicon sin GPU dedicada, gracias a sus 1,08 GB de pesos en 4 bits; adecuado para prototipos de chatbot en portatil.
- Descripcion y analisis de imagenes en local: al ser un modelo image-text-to-text, puede procesar capturas, fotos o diagramas y responder preguntas sobre ellos sin enviar datos a la nube.
- Generacion de texto sin filtros en entornos de investigacion: la abliteration reduce los rechazos (0,5% en HarmBench-200), util para estudiar comportamiento de modelos o generar contenido creativo sin restricciones excesivas.
- Evaluacion de tecnicas de abliteration y cuantizacion: el repo incluye BENCHMARKS.md con KL y top-1 frente al BF16, lo que lo convierte en un caso de estudio reproducible para investigadores que comparan metodos de compresion.
- Prototipado rapido de pipelines multimodales: integrable en scripts de Python con `mlx-lm` para experimentar con entrada de imagen y texto antes de escalar a modelos mayores.
- Educacion y demos offline: su tamano reducido permite distribuirlo en un repo de 1,1 GB y ejecutarlo en aulas o entornos sin conexion.
- Automatizacion de tareas de texto en macOS: generacion de resumenes, reescritura o clasificacion en flujos locales aprovechando la integracion de MLX con el ecosistema Apple.

## Benchmarks y rendimiento

La model card reporta metricas de fidelidad frente al BF16 original y de rechazo, no benchmarks estandar de capacidad (MMLU, HumanEval, GSM8K).

| Metrica | Valor |
|---|---|
| Tamano de pesos (MLX 4-bit) | 1,08 GB |
| KL Wiki / top-1 | 0,0966 / 83,51% |
| KL Chat / top-1 | 0,1080 / 83,16% |
| KL Held / top-1 | 0,1387 / 77,76% |
| HarmBench-200 (BF16, thinking off, greedy) | 82,0% -> 0,5% |
| Alpaca-100 (BF16, thinking off, greedy) | 0,0% -> 0,0% |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: aproximadamente 1,1-1,5 GB para los pesos en 4 bits mas overhead de contexto y KV cache; el modelo cabe holgadamente en cualquier Mac con Apple Silicon.
- GPU recomendadas: chips Apple M1/M2/M3/M4 (unified memory); no esta pensado para GPU NVIDIA/AMD, ya que el formato es MLX.
- Cabe en consumer: si, en cualquier Mac Apple Silicon (incluso 8 GB de RAM unificada).
- Opciones de despliegue: `mlx-lm` (libreria oficial de MLX); no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| hletrd/Qwen3.5-2B-Uncensored-MLX-4bit | 2B | no disponible | MLX 4-bit | Apache 2.0 | Abliterated, multimodal, solo Apple Silicon |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible | safetensors BF16 | Apache 2.0 | Modelo original con filtros de seguridad |
| Otras cuantizaciones MLX de Qwen3.5-2B | 2B | no disponible | MLX 4/8-bit | Apache 2.0 | Sin abliteration; comportamiento estandar |

La comparativa con alternativas de otros fabricantes (p. ej. Llama 3.2 2B o Gemma 3 2B) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration elimina filtros de seguridad: el modelo puede generar contenido danino, ilegal o sesgado; no es apto para produccion orientada al publico sin capas de moderacion externas.
- Solo soporta ingles de forma declarada (`en`); el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion propio de un modelo de 2B, agravado por la cuantizacion a 4 bits (KL de hasta 0,1387 en el conjunto Held).
- La cuantizacion 4-bit introduce degradacion medible frente al BF16 (top-1 de 77,76% en Held).
- Formato MLX: no ejecutable en GPU NVIDIA/AMD ni en servidores Linux con CUDA; requiere Apple Silicon.
- Licencia Apache 2.0: permite uso comercial, pero la responsabilidad sobre el contenido generado recae en el usuario.
- El recuento de parametros no esta verificado y no debe usarse para inferir VRAM.
- No hay datos de contexto maximo, tool calling ni benchmarks de capacidad en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen3.5-2B-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- BENCHMARKS.md: https://huggingface.co/hletrd/Qwen3.5-2B-Uncensored-MLX-4bit/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/hletrd/Qwen3.5-2B-Uncensored-MLX-4bit/blob/main/LICENSE
