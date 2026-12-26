# divelab/OPDLM-4B-Block16

## Resumen

OPDLM-4B-Block16 es un modelo de lenguaje de difusion por bloques (block diffusion language model, DLLM) desarrollado por DIVE Lab (Texas A&M University) que se obtiene al convertir un modelo autorregresivo ya entrenado, Qwen3-4B, en un modelo de difusion mediante destilacion on-policy. El modelo base es Qwen/Qwen3-4B, con aproximadamente 4.022 millones de parametros, y la variante publicada aqui utiliza un tamano de bloque de 16 (frente al tamano de bloque 4 de la version OPDLM-4B del mismo autor).

La propuesta relevante es que el modelo no se entrena desde cero: reutiliza el previo del modelo autorregresivo y lo adapta a un esquema de denoising por bloques, lo que permite decodificacion paralela de tokens dentro de cada bloque y, en principio, una inferencia mas eficiente que la decodificacion autoregresiva clasica. La ficha acompania a un articulo de arXiv (2606.06712) sobre modelos autorregresivos-a-difusion eficientes en datos mediante destilacion on-policy.

El modelo se publica bajo licencia MIT, en formato safetensors y con integracion mediante `transformers`, con un repositorio de 8,1 GB. El idioma declarado es unicamente ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaja de difusion por bloques (DLLM), derivado de decoder transformer de Qwen3-4B |
| Parametros totales | 4.022.468.096 (~4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tamano de bloque | 16 (no se almacena en config.json; debe fijarse en el sampler) |
| Pasos de denoising | 16 por bloque |
| Modelo base | Qwen/Qwen3-4B |
| Dataset de entrenamiento | divelab/opdlm_train_data |
| Biblioteca | transformers |

## Arquitectura y entrenamiento

OPDLM-4B-Block16 es un modelo de difusion por bloques construido sobre Qwen3-4B. En lugar de generar token a token de forma autoregresiva, el modelo descompone la secuencia en bloques de 16 tokens y aplica un proceso de denoising iterativo (16 pasos de denoising por bloque) que decodifica en paralelo los tokens dentro de cada bloque. El objetivo es conservar el previo del modelo autorregresivo de partida mientras se gana eficiencia en la decodificacion.

El entrenamiento se realiza mediante destilacion on-policy desde un modelo autorregresivo congelado (teacher) hacia el estudiante de difusion por bloques. En este esquema, las muestras se generan bajo la distribucion del propio estudiante y se supervisan con el teacher, lo que reduce el desplazamiento entre el estado de entrenamiento y el de inferencia tipico de la destilacion off-policy. El dataset empleado es divelab/opdlm_train_data. El detalle completo del metodologia y de los hiperparametros esta en el articulo arXiv 2606.06712. Nota practica de uso: las prompts emplean la plantilla de chat de Qwen3 en modo no-thinking (etiquetas think vacias) y el tamano de bloque debe configurarse manualmente en el sampler, ya que no se encuentra en `config.json`.

## Capacidades

- Generacion de texto en ingles mediante decodificacion paralela por bloques.
- Compatible con el pipeline `text-generation` de Hugging Face y con la interfaz de `transformers`.
- Plantilla de chat de Qwen3 en modo no-thinking, lo que permite conversaciones de tipo instructivo.
- Decodificacion de tokens dentro de cada bloque en paralelo (16 tokens por bloque, 16 pasos de denoising), con la ventaja de latencia potencial frente a la generacion autoregresiva.
- Compatible con endpoints de Hugging Face (`endpoints_compatible` en los metadatos).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de vision, audio o thinking mode: no disponibles.
- Multilinguismo: limitado al ingles segun la model card.

## Casos de uso

- Generacion de texto interactiva en ingles: el modelo puede servir como base para conversaciones en modo no-thinking con la plantilla de chat de Qwen3, aprovechando la decodificacion por bloques para reducir latencia en respuestas cortas.
- Prototipos de investigacion en modelos de difusion de lenguaje: es una pieza lista para experimentar con block diffusion, variar el tamano de bloque en el sampler y comparar frentes de decodificacion paralela frente a una base autorregresiva equivalente.
- Evaluacion de destilacion on-policy: util como estudiante de referencia para reproducir o extender el pipeline de destilacion desde un ARLM congelado.
- Rellenado y completado de texto en ingles: la formulacion de denoising por bloques encaja de forma natural con tareas de tipo fill-mask o completado de fragmentos en documentos.
- Generacion de texto en entornos con restricciones de latencia: el paralelismo intra-bloque permite obtener varios tokens por paso de denoising, lo que resulta util cuando se necesita completar respuestas breves con pocas iteraciones.
- Investigacion sobre eficiencia en datos en post-entrenamiento: el articulo asociado apunta a modelos ARLM-a-difusion eficientes en datos, de modo que el modelo sirve como banco de pruebas para estudiar cuanto previo autoregresivo se transfiere a un DLLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al articulo arXiv 2606.06712 para resultados detallados.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): ~8 GB de pesos, mas overhead de activaciones y cache, en torno a 10-12 GB en la practica.
- En cuantizacion de 8 bits: ~4-5 GB de pesos; en 4 bits: ~2,5-3 GB. No se han publicado checkpoints cuantizados oficiales.
- GPU recomendadas: A100/H100 para despliegues de mas rendimiento; RTX 4090 cabe en fp16 para inferencias individuales; RTX 3080/3090 (10-24 GB) tambien son adecuadas para fp16 o 8 bits.
- Consumidor: si cabe en GPU de consumo con 12 GB o mas en fp16, y con 8 GB si se cuantiza a 4 bits.
- Opciones de despliegue: `transformers` de serie (el modelo usa `library_name: transformers`). No consta soporte explicito para vLLM, llama.cpp, Ollama o TGI en la informacion disponible; la decodificacion por bloques requiere un sampler especifico que fije el block size a 16 y los 16 pasos de denoising.
- Latencia y throughput: no disponibles. En teoria el paralelismo intra-bloque puede reducir el numero de pasos de decodificacion respecto a un ARLM del mismo tamano, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Arquitectura | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OPDLM-4B-Block16 | ~4B | DLLM (block diffusion), block size 16 | no disponible | MIT | Hugging Face: divelab/OPDLM-4B-Block16 |
| OPDLM-4B | ~4B | DLLM (block diffusion), block size 4 | no disponible | MIT | Hugging Face: divelab/OPDLM-4B |
| Qwen3-4B (modelo base) | ~4B | Transformer autoregresivo | no disponible | no disponible en la informacion | Hugging Face: Qwen/Qwen3-4B |

La comparativa directa mas relevante es con OPDLM-4B (mismo autor y misma base, pero block size 4) y con el modelo base Qwen3-4B, del que OPDLM hereda el previo. El resto de DLLMs publicos y modelos comparables no aparecen en la informacion proporcionada, por lo que no se incluyen datos comparativos adicionales.

## Limitaciones y advertencias

- Idiomas: la model card declara unicamente ingles, por lo que el uso en castellano u otros idiomas puede degradar la calidad.
- El block size no se guarda en `config.json`; si el sampler no se configura con block size 16 y 16 pasos de denoising, los resultados no corresponderan al esquema de entrenamiento.
- La plantilla de chat debe emplearse en modo no-thinking (etiquetas think vacias); no se garantiza el comportamiento en modo thinking.
- Riesgo de alucinacion inherente a los modelos generativos: no se han publicado analisis especificos de alucinacion ni de sesgos en la informacion disponible.
- No se han publicado benchmarks propios en la model card; el rendimiento real debe contrastarse en el articulo arXiv 2606.06712.
- Al ser un modelo de difusion por bloques, la longitud de contexto efectiva y las restricciones de posicionamiento no estan documentadas; conviene validar el comportamiento con secuencias largas.
- Licencia MIT: permite uso comercial, pero la disponibilidad de pesos cuantizados o de integraciones en motores de inferencia especializados (vLLM, llama.cpp) no esta confirmada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 26 de diciembre de 2026, por lo que se trata de un lanzamiento muy reciente sin validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divelab/OPDLM-4B-Block16
- Variante con block size 4: https://huggingface.co/divelab/OPDLM-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/divelab/opdlm_train_data
- Articulo arXiv: https://arxiv.org/abs/2606.06712
