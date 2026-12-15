# darrellbest/Qwen3.8-Flash-Next-heretic-Magma-MLX-PerExpert

## Resumen

Qwen3.8-Flash-Next-heretic-Magma-MLX-PerExpert es una cuantizacion comunitaria no oficial para Apple MLX de un modelo Qwen3.8-Flash-Next previamente "abliterado" (sin censura) mediante la herramienta Heretic. Lo publica el usuario darrellbest, que solo realiza la cuantizacion; la abliteracion corresponde a trohrbaugh y el modelo original a Qwen (Alibaba). El pack usa un esquema de cuantizacion por experto (tiers de 2 a 8 bits por proyeccion de experto enrutado, bajo un presupuesto de bytes equivalente a Q4 uniforme) y solo es cargable con Magma (magma-mlx), no con mlx-lm ni mlx-serve estandar.

El modelo conserva intacta la tabla n-gram (PLE) de 102 GB en BF16 del original, incluida como `ngram_table.bin` y mapeada en memoria, por lo que el repo ocupa 177,9 GB en disco. La relevancia de esta ficha es acotada: se trata de un artefacto experimental de cuantizacion para hardware Apple, con evaluacion pendiente en Apple silicon y con las advertencias propias de un modelo abliterado, que acepta peticiones daninas con mucha mas frecuencia que el original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun los tags `qwen4_exp` y la existencia de expertos enrutados y expertos compartidos; detalles completos no disponibles |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado y no debe inferirse del tamano de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Per-expert: cada proyeccion de experto enrutado a su propio ancho de bits (2-8 bits) bajo presupuesto Q4 uniforme; tabla n-gram incluida en BF16 (`bits: 16`); tablas alternativas de 8, 6 y 4 bits en repo separado |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (Qwen Community License 1.0) |
| Formato de pesos | MLX safetensors con layout `qwen4_exp` (compatible con Magma / magma-mlx); incluye `ngram_table.bin` en BF16 |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-Flash-Next, de arquitectura transformer con mezcla de expertos y una tabla n-gram (PLE) de 102 GB que se consulta por filas en cada token. Sobre ese base, trohrbaugh aplico Heretic (fork personalizado v1.3.0+custom) para abliterar el modelo: segun la comparacion tensor a tensor del autor, solo difieren 26 tensores, concretamente los `down_proj` de expertos y expertos compartidos de las capas 31-35 y las proyecciones de salida de atencion (`o_proj` / `out_proj` de atencion lineal) de las capas 32-47. La tabla n-gram (los 128 shards) y la cabeza MTP son byte a byte identicas al Qwen3.8-Flash-Next original.

La cuantizacion de este repo parte del checkpoint bf16 heretic y aplica un imatrix heretic recalculado, con un layout `qwen4_exp` de mlx-serve (MIT) tensor a tensor. Los tensores densos y los expertos enrutados se cuantizan con tiers por experto de 2 a 8 bits. No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esos datos corresponden al modelo original de Qwen y no se detallan en la model card.

## Capacidades

- Generacion de texto y razonamiento: heredadas del Qwen3.8-Flash-Next base, aunque no se documentan en la model card.
- Codigo y uso como agente: la cuantizacion se calibro explicitamente para uso en programacion y agentes.
- Mezcla de expertos con expertos compartidos y expertos enrutados, con atencion lineal en parte de las capas (se mencionan `o_proj` y `out_proj` de atencion lineal en las capas 32-47).
- Tabla n-gram (PLE) de 102 GB en BF16, consultada por filas y mapeada en memoria.
- Cabeza MTP (multi-token prediction) presente e identica al original.
- Comportamiento "uncensored": al estar abliterado, acepta peticiones daninas con mucha mas frecuencia que el modelo original.
- Soporte de tool calling, agentes multi-paso, capacidades multilingues y modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Apple silicon con Magma: el pack esta pensado para cargarse con magma-mlx en Macs con memoria unificada amplia; la tabla n-gram se mapea en memoria desde NVMe rapido, de modo que cuesta disco y no RAM unificada.
- Experimentacion con cuantizacion por experto: util para investigar el impacto de asignar 2-8 bits por proyeccion de experto frente a una cuantizacion uniforme Q4, comparando perplejidad y KL en el mismo presupuesto de bytes.
- Evaluacion de abliteracion: permite medir tasas de rechazo y calidad tras eliminar la censura en las capas 31-47, comparando con el modelo heretic en bf16 y con el Qwen3.8-Flash-Next original.
- Investigacion sobre decodificacion asistida por n-gram: la tabla PLE en BF16 permite estudiar el efecto de la consulta por filas en la calidad de generacion sin cuantizar la tabla.
- Pipelines de codigo y agentes en local: la calibracion del imatrix esta orientada a programacion y agentes, por lo que es el escenario previsto por el autor, siempre que se acepten las limitaciones de un modelo abliterado.
- Ahorro de disco con tablas cuantizadas: para entornos con poco almacenamiento se puede sustituir `ngram_table.bin` por las versiones de 8, 6 o 4 bits del repo `darrellbest/Qwen3.8-Flash-Next-heretic-Magma-NgramTable`, a costa de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la evaluacion (puntuaciones KL y de rechazo en Apple silicon) esta pendiente y que los numeros medidos para los mismos pesos en llama.cpp estan en el repo GGUF.

## Requisitos de hardware

- VRAM/RAM unificada: no disponible; el recuento de parametros no esta verificado y no debe inferirse del tamano de pesos. El repo ocupa 177,9 GB en disco, de los cuales 102 GB corresponden a `ngram_table.bin` en BF16.
- Almacenamiento: se recomienda NVMe rapido, porque la tabla n-gram se mapea en memoria y se leen unas pocas filas por token.
- GPU recomendadas: no disponible; el pack esta orientado a Apple silicon (MLX) y no a CUDA. El autor indica que los packs se construyeron en una maquina Linux/CUDA, pero la inferencia documentada es con Magma en Apple silicon.
- Compatibilidad con GPU de consumo: no disponible; requiere Magma (magma-mlx) para los tiers por experto; mlx-lm y mlx-serve estandar no pueden cargarlo.
- Opciones de despliegue: Magma (magma-mlx) para los tiers por experto; mlx-serve acepta una tabla BF16 sin cuantizar. No es compatible con vLLM, llama.cpp, Ollama ni TGI en este formato.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| darrellbest/Qwen3.8-Flash-Next-heretic-Magma-MLX-PerExpert | no disponible | no disponible | Evaluacion pendiente en Apple silicon | qwen-community-1.0 | MLX, solo con Magma |
| trohrbaugh/Qwen3.8-Flash-Next-heretic-2 | no disponible | no disponible | no disponible | qwen-community-1.0 | Checkpoint bf16 heretic, base de este pack |
| Qwen/Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | qwen-community-1.0 | Modelo original de Qwen, sin abliterar |
| darrellbest/Qwen3.8-Flash-Next-heretic-Magma-NgramTable | no aplica (tablas n-gram) | no disponible | no disponible | qwen-community-1.0 | Tablas n-gram en 8, 6 y 4 bits |

La comparativa se limita a la familia del propio modelo; no se dispone de datos de rendimiento ni de parametros para contrastar con alternativas de otros fabricantes.

## Limitaciones y advertencias

- Modelo abliterado: acepta peticiones daninas con mucha mas frecuencia que el original; el autor declara que la responsabilidad de uso recae en el usuario.
- Cuantizacion no oficial de la comunidad: no esta afiliada ni respaldada por Qwen, Alibaba ni los autores de Heretic.
- Solo carga con Magma (magma-mlx); mlx-lm y mlx-serve estandar no pueden cargar el layout `qwen4_exp` con tiers por experto.
- Evaluacion pendiente en Apple silicon: no hay puntuaciones KL ni de rechazo para este pack; los numeros disponibles son de los mismos pesos en llama.cpp (repo GGUF).
- La tabla n-gram en BF16 ocupa 102 GB de disco; sustituirla por versiones cuantizadas reduce el almacenamiento pero degrada la calidad.
- Licencia Qwen Community License 1.0: hay que conservar el aviso; los productos con mas de 100 millones de usuarios activos mensuales o 20 millones de USD de ingresos mensuales deben mostrar el nombre del modelo; los servicios de Model-as-a-Service o asistente de IA necesitan una licencia separada de Qwen antes del uso comercial.
- Riesgo de alucinacion, sesgos conocidos, limitaciones de contexto e idiomas: no disponible en la informacion proporcionada.
- El recuento de parametros del repo no esta verificado; no debe usarse para estimar VRAM.
- El propio autor indica que este repo permanecera hasta verificar su carpeta en el repo unificado `darrellbest/Qwen3.8-Flash-Next-heretic-Magma-MLX`.

## Enlaces

- Hugging Face: https://huggingface.co/darrellbest/Qwen3.8-Flash-Next-heretic-Magma-MLX-PerExpert
- Modelo base heretic: https://huggingface.co/trohrbaugh/Qwen3.8-Flash-Next-heretic-2
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Repo unificado de builds MLX heretic: https://huggingface.co/darrellbest/Qwen3.8-Flash-Next-heretic-Magma-MLX
- Tablas n-gram cuantizadas: https://huggingface.co/darrellbest/Qwen3.8-Flash-Next-heretic-Magma-NgramTable
- Heretic (abliteracion): https://github.com/p-e-w/heretic
- mlx-serve (layout MLX): https://github.com/ddalcu/mlx-serve
