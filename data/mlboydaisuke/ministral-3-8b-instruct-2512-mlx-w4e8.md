# mlboydaisuke/Ministral-3-8B-Instruct-2512-MLX-w4e8

## Resumen

Ministral-3-8B-Instruct-2512-MLX-w4e8 es una version cuantizada para MLX del modelo mistralai/Ministral-3-8B-Instruct-2512-BF16, desarrollado por Mistral AI y redistribuido por el usuario mlboydaisuke. El original es un modelo de 8.000 millones de parametros orientado a generacion de texto e instrucciones, con arquitectura mistral3, y esta variante lo adapta para ejecutarse en Apple Silicon mediante la libreria mlx-lm.

La aportacion concreta de esta ficha es una cuantizacion mixta: las capas lineales del cuerpo y la cabeza de salida se almacenan en 4 bits, el embedding de tokens en 8 bits y los tensores pequenos (69, como las normas) en bfloat16, todo con group_size 32. Este esquema busca reproducir exactamente los mismos anchos de cuantizacion que otras distribuciones comparables (un archivo .litertlm int4 y un GGUF Q4_0 con embedding Q8_0) para usarlo en el banco de pruebas edge-llm-bench.

Su relevancia es de nicho pero util: permite evaluar en igualdad de condiciones el rendimiento de distintos runtimes (MLX frente a LiteRT y llama.cpp) sobre el mismo modelo y los mismos anchos de cuantizacion, en hardware de sobremesa y portatil. Ademas, el repositorio ocupa 5,6 GB y se puede cargar directamente con mlx-lm 0.32.2 sin infraestructura adicional. Esta variante es solo de texto: el codificador de vision del modelo fuente no esta incluido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | mistral3 (transformer) sobre el modelo base mistralai/Ministral-3-8B-Instruct-2512-BF16 |
| Parametros totales | el nombre indica 8B; recuento sin verificar, no disponible |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX affine 4-bit (cuerpo, group_size 32), 8-bit (embedding de tokens, group_size 32), 4-bit (cabeza de salida), bfloat16 (tensores pequenos, 69) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX), libreria mlx |

## Arquitectura y entrenamiento

El modelo fuente es un transformer de tipo mistral3 integrado en la familia Ministral de Mistral AI, ajustado para instrucciones. Sobre esa base, esta variante aplica cuantizacion afine de MLX con mlx-lm 0.32.2 mediante un predicado de cuantizacion: todas las capas lineales con metodo to_quantized se cuantizan a 4 bits con group_size 32, salvo language_model.model.embed_tokens, que se mantiene a 8 bits con el mismo group_size. La cabeza de salida queda a 4 bits y los pequenos tensores (normas) permanecen en bfloat16. El procedimiento exacto se documenta en la model card con el script de convertible correspondiente.

El origen es la revision fb3313d27dd71163eb24636a1845883489b542f2 del repositorio BF16 de Mistral AI. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni fases de alineamiento (RLHF/DPO) del modelo fuente. No hay innovaciones tecnicas adicionales documentadas en esta variante mas alla de la cuantizacion mixta descrita.

## Capacidades

- Generacion de texto conversacional y seguimiento de instrucciones en un solo turno y multiturno.
- Generacion de codigo y razonamiento formal, heredados del modelo instruct original (alcance exacto no verificado en esta distribucion).
- Capacidad multimodal eliminada en esta variante: el codificador de vision del modelo fuente no se incluye porque mlx-lm 0.32.2 lo excluye al cargar el modelo. Funciona solo con texto.
- Soporte de plantilla de chat y formato instruct (pipeline_tag text-generation, tag conversational).
- No se documenta tool calling, function calling, modo pensamiento ni capacidades de audio en la informacion disponible.
- Multilingue: no disponible (idiomas del modelo base no detallados).

## Casos de uso

- Evaluacion comparativa de runtimes en Apple Silicon: usar exactamente este checkpoint junto a las variantes LiteRT int4 y GGUF Q4_0/Q8_0 para medir latencia y throughput de MLX frente a LiteRT y llama.cpp sin que la cuantizacion introduzca sesgo en la comparacion.
- Prototipado de asistentes locales en macOS: ejecutar con mlx-lm 0.32.2 mediante mlx_lm.generate para probar prompts y plantillas de chat antes de llevar el modelo a produccion.
- Verificacion funcional en entornos Linux x86_64: la model card indica que el modelo respondio correctamente a cuatro preguntas cortas en una comprobacion basica con la CPU, por lo que sirve como smoke test de integracion.
- Generacion de texto en cuadernos de investigacion: cuantizacion por debajo de 6 GB permite cargar el modelo en portatiles con memoria unificada de 16 GB junto al sistema operativo.
- Educacion y demostraciones: explicar tecnicas de cuantizacion mixta comparando los anchos de bits por componente (cuerpo, embedding, cabeza, normas).
- Reproduccion de experimentos de cuantizacion: el script publicado (convert con q_bits=4, q_group_size=32 y q_predicate) permite replicar el proceso y probar predicados alternativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El tag benchmark del repositorio se refiere al uso dentro del proyecto edge-llm-bench, no a puntuaciones reportadas. La unica comprobacion funcional documentada es que el modelo respondio correctamente cuatro preguntas cortas en Linux x86_64 con CPU usando mlx-lm 0.32.2.

## Requisitos de hardware

- Tendencia de memoria: la cuantizacion 4 bits con embedding 8 bits sitúa el modelo alrededor de los 4-5 GB de pesos, coherente con los 5,6 GB del repositorio; la VRAM efectiva depende de la longitud de contexto y del runtime, dado que la longitud de contexto no esta disponible.
- Hardware recomendado: Apple Silicon con memoria unificada desde 16 GB para ejecucion comoda con mlx-lm (el modelo esta disenado explicitamente para Mac con Apple silicon). En Linux x86_64 puede ejecutarse en CPU segun la model card, aunque sin cifras de rendimiento publicadas.
- GPU consumer: factible en tarjetas con 8 GB o mas de VRAM si el runtime lo permite, aunque el formato MLX esta pensado para Apple Silicon; en NVIDIA o AMD no es el formato nativo.
- Opciones de despliegue: mlx-lm 0.32.2 (comando mlx_lm.generate documentado). Existen distribuciones equivalentes en LiteRT y GGUF (llama.cpp) con los mismos anchos de cuantizacion que pueden sustituir a esta variante en otras plataformas.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| mlboydaisuke/Ministral-3-8B-Instruct-2512-MLX-w4e8 | 8B (sin verificar) | no disponible | safetensors MLX | 4 bits (cuerpo/cabeza), 8 bits (embedding), bf16 (normas) | apache-2.0 | Hugging Face, 102 descargas |
| mistralai/Ministral-3-8B-Instruct-2512-BF16 | 8B | no disponible | safetensors | bf16 | apache-2.0 | Hugging Face (modelo base) |
| litert-community/Ministral-3-8B-Instruct-2512 (int4.litertlm) | 8B | no disponible | litertlm | int4 con embedding de ancho equivalente | no disponible | Hugging Face |
| Ministral-3-8B-Instruct-2512-Q4_0-emb-Q8_0 (GGUF) | 8B | no disponible | GGUF | Q4_0 con embedding Q8_0 | no disponible | Hugging Face (mlboydaisuke/edge-llm-bench-files) |

Las tres distribuciones cuantizadas comparten modelo fuente y anchos de bits por componente, diferenciandose en el runtime objetivo (MLX para Apple Silicon, LiteRT y llama.cpp). No hay datos de rendimiento publicados para comparar su calidad numerica.

## Limitaciones y advertencias

- Vision no soportada: el codificador de vision del modelo fuente se ha omitido, por lo que el modelo solo procesa texto.
- Cuantizacion: la reduccion a 4 bits introduce perdida de precision frente al BF16 original; el efecto sobre tareas concretas no esta medido.
- Recuento de parametros sin verificar: los 8B provienen del nombre del repositorio y no de un recuento comprobado; no debe usarse para inferir requisitos de memoria.
- Licencia: el repositorio original no incluye archivo de licencia; la model card cita la frase "This model is licensed under the Apache 2.0 License" y el repositorio redistribuye el texto estandar de Apache 2.0. Conviene verificar la licencia en el repositorio fuente antes de uso comercial.
- Idiomas y sesgos: no se documentan idiomas ni sesgos conocidos en la informacion disponible; suelen ser los del modelo fuente, no verificados aqui.
- Riesgo de alucinacion: no documentado para este checkpoint; aplica el comportamiento general de modelos instruct de 8B.
- Disponibilidad: solo 102 descargas y 0 likes, sin mantenimiento declarado; es un checkpoint orientado a pruebas de banco, no a produccion sin validacion previa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mlboydaisuke/Ministral-3-8B-Instruct-2512-MLX-w4e8
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Revision usada del modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16/tree/fb3313d27dd71163eb24636a1845883489b542f2
- Proyecto edge-llm-bench: https://github.com/john-rocky/edge-llm-bench
- Distribucion LiteRT comparable: https://huggingface.co/litert-community/Ministral-3-8B-Instruct-2512
- Ficheros GGUF comparables: https://huggingface.co/mlboydaisuke/edge-llm-bench-files
- Licencia en el repositorio: https://huggingface.co/mlboydaisuke/Ministral-3-8B-Instruct-2512-MLX-w4e8/blob/main/LICENSE
