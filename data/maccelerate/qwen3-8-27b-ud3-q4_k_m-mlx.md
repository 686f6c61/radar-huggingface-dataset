# maccelerate/Qwen3.8-27B-UD3-Q4_K_M-MLX

## Resumen

Qwen3.8-27B-UD3-Q4_K_M-MLX es una re-codificacion cuantizada del modelo Qwen/Qwen3.8-27B de Alibaba Qwen, publicada por el usuario maccelerate. No se trata de un modelo entrenado desde cero, sino de una conversion del GGUF Qwen3.8-27B-UD-Q4_K_M de Unsloth (asignacion dinamica v3.0 por tensor) al formato afín nativo de MLX, tomando como referencia los pesos bf16 limpios del modelo original. El resultado es un checkpoint de 16,72 GB con 4,894 bits efectivos por peso cuantizado y 27.320.697.856 parametros totales, pensado exclusivamente para inferencia en Apple Silicon mediante el runtime mlx-serve.

La relevancia de esta ficha es doble: por un lado, permite ejecutar un modelo de 27B en un Mac con memoria unificada relativamente modesta gracias a la cuantizacion mixta (de 3 a 8 bits por tensor); por otro, conserva la cabeza MTP (multi-token prediction) del modelo original, lo que habilita decodificacion especulativa en el runtime. Es una release de texto, sin torre de vision, y con licencia Apache-2.0 heredada del modelo base.

Conviene subrayar que este checkpoint no es una conversion sin perdidas del GGUF ni pretende paridad numerica con los codebooks K-quant o IQ de llama.cpp: reproduce la misma asignacion de anchos por tensor, pero re-codificada en el formato afín de MLX. El autor advierte que mlx-lm estandar no es un runtime soportado para estos layouts MTP de Qwen3.8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia qwen3_5), con cabeza MTP inline para decodificacion especulativa |
| Parametros totales | 27.320.697.856 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Mixta por tensor: 8 bits (106 tensores), 6 bits (30), 5 bits (131), 4 bits (228), 3 bits (11); 4,894 bits efectivos por peso |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache-2.0 |
| Formato de pesos | SafeTensors (8 shards), formato afín MLX; 16,72 GB |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.8-27B, un transformer denso de la familia qwen3_5 con 27.320.697.856 parametros. Esta publicacion no entrena ni afina el modelo: parte de los pesos bf16 oficiales (revision 1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0) y aplica una re-codificacion cuantizada en formato afín MLX respetando la asignacion por tensor del GGUF Qwen3.8-27B-UD-Q4_K_M de Unsloth. La matriz de cuantizacion usa un fichero imatrix (imatrix_unsloth.gguf) para guiar la asignacion de anchos.

La innovacion tecnica principal es la cuantizacion mixta dinamica: 506 tensores repartidos entre 3 y 8 bits, con los tensores mas sensibles conservados a mayor precision. Ademas, el checkpoint retiene inline una capa MTP (multi-token prediction), que permite decodificacion especulativa cuando el runtime la habilita. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base dentro de la informacion proporcionada. La release es solo de texto: la torre de vision fue omitida deliberadamente.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun el pipeline declarado (text-generation, conversational).
- Razonamiento y codigo: capacidades heredadas del modelo base Qwen3.8-27B, si bien no se detallan en la model card.
- Decodificacion especulativa mediante la cabeza MTP incluida en el checkpoint, si el runtime la activa.
- Soporte de tool calling y function calling: no confirmado en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision: no incluida (release solo de texto).
- Audio: no incluido.

## Casos de uso

- Asistente local en Mac: el modelo cabe en 16,72 GB de disco y puede servirse con mlx-serve en un Apple Silicon con memoria unificada suficiente, lo que permite un asistente conversacional privado sin conexion a la nube.
- Prototipado de aplicaciones de texto en Apple Silicon: util para desarrolladores que quieran validar prompts, plantillas y flujos conversacionales con un modelo de 27B antes de desplegar en infraestructura GPU mayor.
- Generacion de codigo en local: un modelo de 27B con cuantizacion mixta ofrece una calidad sensiblemente superior a modelos de 7B-8B para autocompletado y explicacion de codigo, ejecutable en un portatil Mac de gama alta.
- Experimentacion con decodificacion especulativa: la cabeza MTP inline permite medir aceleraciones de throughput con mlx-serve frente a decodificacion autoregresiva estandar.
- Evaluacion de cuantizacion mixta: investigadores pueden comparar la asignacion dinamica de Unsloth re-codificada en MLX frente al GGUF original para estudiar el impacto de la precision por tensor en tareas concretas.
- Servicio de inferencia de bajo coste en flota de Mac: para equipos con parque de Apple Silicon, este checkpoint permite montar un endpoint de generacion de texto con coste marginal cero de GPU cloud.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: el autor no declara una configuracion minima; los ficheros ocupan 16,72 GB y el consumo real depende de la cache KV, la longitud de contexto y las peticiones concurrentes.
- Disco: al menos 17 GB libres para los pesos, mas espacio de trabajo para la descarga.
- GPU: exclusivamente Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con macOS; no hay soporte para CUDA ni ROCm en esta release.
- Cabe en GPU de consumo: si, en Mac con memoria unificada; no esta pensado para RTX 4090 ni A100/H100.
- Despliegue: mlx-serve (runtime recomendado y soportado); mlx-lm estandar no esta soportado para este layout MTP. Ejemplo: `mlx-serve --model /path/to/Qwen3.8-27B-UD3-Q4_K_M-MLX --kv-quant 8`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Runtime |
|---|---|---|---|---|---|
| maccelerate/Qwen3.8-27B-UD3-Q4_K_M-MLX | 27,3B | No disponible | Mixta 3-8 bits (4,894 bits efectivos) | Apache-2.0 | mlx-serve (Apple Silicon) |
| unsloth/Qwen3.8-27B-GGUF (UD-Q4_K_M) | 27,3B | No disponible | GGUF K-quant dinamico | Apache-2.0 | llama.cpp, Ollama, LM Studio |
| Qwen/Qwen3.8-27B (bf16) | 27,3B | No disponible | bf16 sin cuantizar | Apache-2.0 | vLLM, TGI, transformers |

La diferencia clave frente al GGUF de Unsloth es el formato de pesos y el runtime: misma asignacion por tensor, pero re-codificada para MLX y sin paridad numerica garantizada con el GGUF. Frente al bf16 original, esta release sacrifica precision a cambio de reducir el peso a 16,72 GB y hacer viable la inferencia en Apple Silicon.

## Limitaciones y advertencias

- No es una conversion sin perdidas: el autor declara explicitamente que no hay paridad numerica con el GGUF de origen ni con los codebooks K-quant o IQ de llama.cpp.
- Runtime restringido: mlx-lm estandar no esta soportado para este layout MTP; cargar el modelo puede tener exito sin producir resultados validos.
- Solo texto: la torre de vision fue omitida, por lo que no admite entradas de imagen.
- Idiomas, contexto y benchmarks no documentados en la model card: no se pueden verificar capacidades multilingues ni el rendimiento real sin evaluacion propia.
- Riesgo de alucinacion: inherente a los modelos generativos; no hay evaluacion publicada especifica para esta cuantizacion.
- Sesgos: no documentados en la informacion proporcionada; se heredan del modelo base Qwen3.8-27B.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar las model cards del modelo base y del GGUF de origen para atribucion y terminos adicionales.
- La revision del GGUF de origen y la del conversor maccelerate no quedaron registradas en el manifest publicado, lo que dificulta la reproducibilidad exacta.
- El flag `--kv-quant 8` es una configuracion de referencia, no una garantia de memoria para cualquier longitud de contexto o carga concurrente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/maccelerate/Qwen3.8-27B-UD3-Q4_K_M-MLX
- Modelo base bf16: https://huggingface.co/Qwen/Qwen3.8-27B
- GGUF de origen: https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
- Runtime mlx-serve: https://github.com/ddalcu/mlx-serve
- Conversor maccelerate: https://github.com/maccelerate-ai/maccelerate
