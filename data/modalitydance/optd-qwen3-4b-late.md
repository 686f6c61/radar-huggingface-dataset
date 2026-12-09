# ModalityDance/OPTD-Qwen3-4B-Late

## Resumen

OPTD-Qwen3-4B-Late es un ajuste fino del modelo Qwen3-4B desarrollado por ModalityDance mediante una tecnica denominada On-Policy Transition Distillation (OPTD), presentada en el paper arXiv:2610.28048. El modelo parte de los pesos de Qwen/Qwen3-4B y se especializa en matematicas y programacion, manteniendo la arquitectura transformer densa original de aproximadamente 4.400 millones de parametros.

La innovacion principal de OPTD consiste en que el estudiante no solo aprende la prediccion final del profesor, sino tambien como cambian esas predicciones a traves de las capas intermedias, usando respuestas generadas por el propio estudiante (on-policy). El sufijo "Late" identifica la colocacion de la supervision de transicion en las capas 14, 19 y 24 (indexadas desde cero), no una version ni un ranking de calidad frente a las variantes Mid.

El modelo es relevante para quienes investigan destilacion de modelos de razonamiento en entornos con recursos limitados: ofrece un checkpoint completo en BF16 listo para inferencia con Transformers, sin necesidad de los modelos profesor ni del framework de entrenamiento. Segun la model card, debe usarse en modo no-thinking (`enable_thinking=False`), lo que lo orienta a generacion directa en lugar de cadenas de razonamiento extendidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B) |
| Parametros totales | 4.411.424.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16 safetensors) |
| Idiomas soportados | en |
| Licencia | no disponible (sujeta a las licencias upstream de Qwen3-4B y los modelos especialistas) |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer densa de Qwen3-4B. El entrenamiento aplica On-Policy Transition Distillation: el estudiante genera sus propias respuestas y aprende tanto la distribucion final del profesor como la evolucion de sus predicciones entre capas. La supervision de transicion se aplica en las capas intermedias 14, 19 y 24 (zero-based), lo que da nombre a la variante "Late". El entrenamiento consta de 50 actualizaciones y se centra en los dominios de matematicas y programacion, con profesores especialistas en esas areas.

El repositorio incluye los pesos completos en BF16, el tokenizer y la configuracion de generacion, ademas de `training_metadata.json` (configuracion de entrenamiento) y `checksums.json` (hashes SHA256 del checkpoint y tokenizer). No se incluye el estado del optimizador. La model card no detalla el volumen de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron etapas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento matematico: resolucion de ecuaciones y problemas aritmeticos/algebraicos (el ejemplo de la model card es "Solve 2x + 5 = 17").
- Generacion de codigo, dado el entrenamiento con especialistas en programacion.
- Modo no-thinking recomendado (`enable_thinking=False`); la model card no documenta el comportamiento en modo thinking.
- Soporte de plantilla de chat mediante `apply_chat_template` de Transformers.
- Compatibilidad declarada con text-generation-inference y endpoints compatibles.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles; el pipeline es text-generation.

## Casos de uso

- Asistencia en resolucion de problemas matematicos: el modelo esta entrenado con especialistas en matematicas, por lo que puede emplearse en tutoria o generacion de soluciones paso a paso en ingles, con verificacion posterior de los resultados.
- Generacion de codigo en entornos de desarrollo: su especializacion en programacion lo hace adecuado para autocompletar funciones o proponer fragmentos, ejecutando siempre el codigo generado en un sandbox aislado, como advierte la model card.
- Prototipado de pipelines de razonamiento en investigacion: sirve como estudiante de referencia para reproducir o comparar resultados de destilacion on-policy frente a Qwen3-4B original.
- Despliegue en hardware de gama media: con 4.400 millones de parametros, puede servirse en una unica GPU consumer con cuantizacion, lo que facilita entornos de pruebas y demos.
- Generacion de datos sinteticos para matematicas y codigo: puede producir pares pregunta-respuesta en esos dominios para aumentar datasets de entrenamiento, con filtrado y validacion manual.
- Evaluacion comparativa de tecnicas de destilacion: util como checkpoint "Late" para contrastar con variantes "Mid" u otros metodos de distillation en experimentos academicos.
- Integracion en asistentes conversacionales en ingles: mediante la plantilla de chat de Qwen3 y el modo no-thinking, encaja en aplicaciones de respuesta directa de baja latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la evaluacion del paper, indicando que las comparaciones deben realizarse con el modo de prompt, las revisiones de dataset, el numero de muestras y los graders del articulo, pero no incluye cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 9 GB solo para pesos, mas overhead de activaciones y cache KV (el repo ocupa 8,8 GB).
- VRAM estimada en cuantizacion de 8 bits: en torno a 5 GB; en 4 bits, en torno a 3 GB (estimaciones teoricas, no confirmadas por el autor).
- GPU recomendadas: A100 o H100 para produccion en BF16; RTX 4090 o similar para inferencia en BF16 con margen.
- GPU consumer: cabe en tarjetas con 12-16 GB o mas en BF16; con cuantizacion puede ejecutarse en GPUs de 8 GB.
- Opciones de despliegue: Transformers con Accelerate (soporte oficial documentado), text-generation-inference segun los tags; llama.cpp, Ollama o vLLM no estan confirmados por el autor.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OPTD-Qwen3-4B-Late | 4.411 M | no disponible | Matematicas y codigo (destilado) | no disponible (upstream Qwen3-4B) | Hugging Face |
| Qwen/Qwen3-4B | ~4.000 M | no disponible en esta ficha | Proposito general, con modo thinking | Apache 2.0 (segun el modelo base, verificar) | Hugging Face |
| Modelos de 4B comparables de la familia Qwen3 (variantes Mid/otros checkpoints OPTD) | ~4.000 M | no disponible | Matematicas y codigo | no disponible | Coleccion ModalityDance/optd |

La comparacion cuantitativa de rendimiento con alternativas no esta disponible, ya que la model card no publica cifras de benchmarks.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al derivar de Qwen3-4B, puede heredar sesgos del modelo base y de los datos de destilacion.
- Riesgo de alucinacion: la model card advierte explicitamente que las respuestas generadas pueden ser incorrectas.
- Codigo generado: debe ejecutarse unicamente en un sandbox aislado, segun la advertencia del autor.
- Idioma: solo se declara soporte de ingles; el rendimiento en castellano no esta garantizado.
- Contexto: la longitud de contexto no se especifica en la informacion disponible.
- Modo thinking: la model card recomienda el modo no-thinking para esta variante; el comportamiento con thinking habilitado no esta documentado.
- Licencia: no hay una licencia nueva otorgada; se aplican los terminos upstream de Qwen3-4B y de los modelos especialistas, por lo que debe revisarse antes de uso comercial o redistribucion.
- Madurez: el modelo tiene muy pocas descargas (30) y ningun "like", lo que sugiere escasa validacion externa; conviene tratarlo como checkpoint de investigacion.

## Enlaces

- Hugging Face: https://huggingface.co/ModalityDance/OPTD-Qwen3-4B-Late
- Paper arXiv: https://arxiv.org/abs/2610.28048
- Hugging Face Paper: https://huggingface.co/papers/2610.28048
- Coleccion OPTD: https://huggingface.co/collections/ModalityDance/optd
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
