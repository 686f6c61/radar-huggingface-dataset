# jayyun98/Looped-Qwen4-35B-A3B-Trained-T2-AES

## Resumen
Looped Qwen4-35B-A3B-Trained-T2-AES es un adaptador experimental de razonamiento sobre el modelo base Qwen4-35B-A3B (arquitectura MoE de 35.000 millones de parametros totales y 3.000 millones activos, segun la nomenclatura del ID). Lo publica el usuario jayyun98 y aplica una modificacion conocida como T2 (recurrent-depth) que ejecuta las capas 12-27 dos veces con estado de cache separado, generando 56 slots logicos con una entrada aprendida y cuatro mixers activos. Sobre esa base, el adaptador AES (Adaptive Entropy-Sparing) se entrena con 24 respuestas de tres problemas de programacion, actualizando unicamente `lora.31.b` y con retropropagacion limitada a los primeros 768 tokens de respuesta.

El modelo esta pensado para generacion de codigo y razonamiento en modo "thinking" sobre Apple Silicon mediante MLX, con soporte experimental en NVIDIA via vLLM y SGLang en formato FP8. Su relevancia es acotada: se trata de una prueba de concepto que documenta una mejora marginal (2/8 frente a 0/8 en LiveCodeBench v6 con limite de 2.048 tokens) y que el propio autor advierte que no establece una mejora general. El repositorio pesa 196,5 GB porque incluye cuatro conjuntos de pesos base (Q4, Q6, Q8 y FP8), pero solo es necesario descargar una carpeta mas el adaptador de 23,4 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con recurrent-depth (loop T2 sobre capas 12-27) y adaptador AES |
| Parametros totales | 35B (segun nomenclatura del ID; no se detalla en la model card) |
| Parametros activos | 3B (segun nomenclatura del ID; no se detalla en la model card) |
| Longitud de contexto | 2.048 tokens por defecto en el preset xhigh; opcion de 8.192 tokens con `--native --max-tokens 8192`; 4.096 en el lanzador NVIDIA |
| Tipos de cuantizacion | MLX 4-bit (31,26 GB), MLX 6-bit (45,14 GB), MLX 8-bit affine (59,88 GB), FP8 (60,17 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX y FP8); adaptador `aes.safetensors` en FP32 de 23,4 MB |
| Modelo base | Qwen/Qwen4-35B-A3B-FP8 y variantes MLX de mlx-community (4bit-text, 6bit-text, 8bit) |
| Libreria | mlx |
| Tamano del repositorio | 196,5 GB (incluye los cuatro conjuntos de pesos) |

## Arquitectura y entrenamiento
El modelo parte de Qwen4-35B-A3B, un transformer con mezcla de expertos. La adaptacion T2 introduce recurrent-depth: las capas 12 a 27 se ejecutan dos veces con estado de cache independiente, lo que produce 56 slots logicos en lugar de los 28 originales. El mecanismo incluye una entrada aprendida y cuatro mixers activos. Sobre esta arquitectura se entrena el adaptador AES, una adaptacion experimental de razonamiento de Adaptive Entropy-Sparing (arXiv:2611.11901).

El entrenamiento del adaptador es muy reducido: 24 respuestas procedentes de tres problemas, una unica actualizacion que modifica solo `lora.31.b` y retropropagacion sobre los primeros 768 tokens de cada respuesta. El autor indica explicitamente que no se trata de una replicacion completa de AES sobre respuestas completas. El adaptador FP32 de 23,4 MB se entrena una sola vez sobre la cuantizacion Q4 y se comparte entre todas las precisiones. Cargar unicamente la carpeta base ejecuta Qwen4 estandar; el bucle y los pesos entrenados requieren el runner incluido en el repositorio.

## Capacidades
- Generacion de texto y razonamiento en modo thinking, con presets `xhigh` (por defecto) y `high`.
- Generacion de codigo en Python: el runner imprime un programa propuesto sin ejecutarlo.
- Gestion de problemas con formato de entrada y salida especificado en UTF-8.
- Reserva de respuesta: el preset `xhigh` reserva 768 de los 2.048 tokens para codigo y cierra el bloque de razonamiento con un prefijo contado de cinco tokens si sigue abierto en el token 1.280.
- Soporte de decodificacion greedy por solicitud (una solicitud por problema en las pruebas publicadas).
- Capacidades multilingues: no disponibles (los idiomas no se detallan en la model card).
- Tool calling, function calling, agentes y vision: no disponibles en la informacion proporcionada; el runner de MLX es solo texto (la carpeta Q8 incluye pesos de vision, pero el runner no los usa).

## Casos de uso
- Generacion asistida de codigo para problemas competitivos: el modelo propone programas Python a partir de enunciados con formato de entrada/salida, con un preset xhigh que reserva tokens para el bloque de codigo final. Es adecuado para experimentacion con razonamiento multi-paso en problemas de dificultad media.
- Evaluacion de tecnicas de recurrent-depth: investigadores pueden reproducir el bucle T2 (capas 12-27 ejecutadas dos veces) y medir el efecto del adaptador AES frente al base original, como hace el autor en LiveCodeBench v6.
- Pruebas de adaptadores de bajo rango en modelos MoE: el adaptador de 23,4 MB entrenado sobre una sola actualizacion de `lora.31.b` sirve como caso de estudio minimo para investigar tecnicas de adaptacion eficiente en parametros.
- Despliegue local en Apple Silicon: con MLX Q4 (31,26 GB) el modelo cabe en un Mac con 64 GiB de memoria unificada (M5 Pro en las pruebas del autor), lo que permite ejecutar inferencia sin GPU dedicada.
- Experimentacion con servidores OpenAI-compatibles: la carpeta FP8 y los lanzadores para vLLM y SGLang permiten exponer el modelo en un endpoint local con contexto de 4.096 tokens, en modo eager y sin paralelismo.
- Investigacion sobre reserva de tokens de respuesta: el mecanismo de cierre contado del bloque de razonamiento a los 1.280 tokens es un objeto de estudio reproducible para comparar politicas de asignacion de presupuesto de decodificacion.

## Benchmarks y rendimiento

| Configuracion (Q4, M5 Pro 64 GiB) | Resueltos | Limite alcanzado | Tiempo total |
|---|---:|---:|---:|
| Original T2 | 0/8 | 8/8 | 430,59 s |
| AES (`--native`) | 2/8 | 6/8 | 405,41 s |
| Original T2 + reserva de respuesta | 1/8 | 2/8 | 350,70 s |
| AES + reserva de respuesta (por defecto) | 2/8 | 3/8 | 361,73 s |

Los resultados corresponden a ocho problemas de LiveCodeBench v6 con esfuerzo `xhigh` y limite de 2.048 tokens, una solicitud greedy por problema, incluyendo prefill y fallos, excluyendo carga y evaluacion. Las dos victorias de AES fueron de dificultad Media; ninguno de los cuatro problemas Dificiles se resolvio, ni siquiera con 8K. En un panel separado de alto esfuerzo, el T2 original resolvio 2/4 y AES 1/4. El autor advierte que esta prueba pequena no establece una mejora general. No hay mediciones de rendimiento en CUDA: las comprobaciones de CPU usaron capas de juguete con codigo de forward fijado y shards de marcador de posicion.

## Requisitos de hardware
- VRAM/memoria estimada para inferencia (el autor indica que los tamanos excluyen cache, sistema y memoria de runtime):
  - MLX 4-bit: 31,26 GB de pesos.
  - MLX 6-bit: 45,14 GB de pesos.
  - MLX 8-bit: 59,88 GB de pesos.
  - FP8: 60,17 GB de pesos.
- GPU recomendadas: Apple Silicon con memoria unificada (medido en un M5 Pro con 64 GiB); en NVIDIA, una GPU con capacidad para 60,17 GB de pesos FP8 en modo eager, sin tensor ni pipeline parallelism.
- Cabe en consumer GPU: en Apple Silicon, si (Q4 en equipos con 64 GiB o mas); en GPU consumer NVIDIA no hay datos que confirmen que quepa el conjunto FP8 de 60,17 GB.
- Opciones de despliegue:
  - MLX en Mac: `runtime/mlx/solve.py` con `--base` apuntando a `mlx-4bit`, `mlx-6bit` o `mlx-8bit`.
  - NVIDIA: vLLM (`vllm/vllm-openai@sha256:5db74326d369be645e368454e81e0fd46e5bc0b383996254838bd776ebcd88ae`, Linux AMD64) o SGLang (`lmsysorg/sglang@sha256:ee7b5f2e97a68a122f172f26bbb6bc76f7f3e505999f302059364fd4d44eefaf`, Linux ARM64), mediante `native/launch_trained.py`.
  - Ollama, llama.cpp y TGI: no disponibles en la informacion proporcionada.
- Latencia y throughput: 405,41 s para 8 problemas con AES en Q4 (2.048 tokens, M5 Pro 64 GiB); 430,59 s para el T2 original. No hay mediciones de throughput en CUDA.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado LiveCodeBench v6 (panel de 8, Q4) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Looped Qwen4-35B-A3B-Trained-T2-AES | 35B totales / 3B activos | 2.048 (8.192 opcional) | 2/8 en 405,41 s | Apache 2.0 | Hugging Face, MLX y FP8 |
| Looped Qwen4-35B-A3B-MLX (T2 original) | 35B totales / 3B activos | 2.048 | 0/8 en 430,59 s | Apache 2.0 | Hugging Face, MLX |
| Qwen/Qwen4-35B-A3B-FP8 (base) | 35B totales / 3B activos | no disponible | no disponible | no disponible | Hugging Face, FP8 |

No hay datos publicados de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias
- El adaptador se entrena con 24 respuestas de tres problemas y una sola actualizacion de `lora.31.b`: la evidencia de mejora es muy limitada y el propio autor indica que la prueba de 8 problemas no establece una mejora general.
- En el panel de alto esfuerzo, AES resolvio menos problemas que el T2 original (1/4 frente a 2/4), lo que sugiere que el efecto del adaptador depende del preset.
- Ninguno de los cuatro problemas Dificiles se resolvio, ni siquiera con 8K de contexto.
- El runner de MLX es solo texto; aunque la carpeta Q8 incluye pesos de vision, no se usan.
- El despliegue en NVIDIA (FP8) no tiene generacion en CUDA verificada: solo se comprobaron fixtures de CPU y la proyeccion AES en FP32 y BF16. No hay medicion de throughput.
- La reserva de respuesta del preset xhigh de MLX no forma parte del servidor NVIDIA.
- El repositorio pesa 196,5 GB; descargar el repositorio completo es innecesario y el autor recomienda bajar una sola carpeta de pesos mas `aes.safetensors`.
- La licencia es Apache 2.0, con avisos adicionales de SGLang y Titus incluidos en el repositorio.
- Sesgos conocidos, riesgo de alucinacion e idiomas soportados: no disponibles en la informacion proporcionada.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/jayyun98/Looped-Qwen4-35B-A3B-Trained-T2-AES
- Modelo T2 original: https://huggingface.co/jayyun98/Looped-Qwen4-35B-A3B-MLX
- Modelo base FP8: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Paper AES: https://arxiv.org/abs/2611.11901
- Resultados por problema: https://huggingface.co/jayyun98/Looped-Qwen4-35B-A3B-Trained-T2-AES/blob/main/RESULTS.md
- Adaptador: https://huggingface.co/jayyun98/Looped-Qwen4-35B-A3B-Trained-T2-AES/resolve/main/aes.safetensors
- Manifiesto de revisiones y hashes: https://huggingface.co/jayyun98/Looped-Qwen4-35B-A3B-Trained-T2-AES/blob/main/manifest.json
- Verificacion CPU: https://huggingface.co/jayyun98/Looped-Qwen4-35B-A3B-Trained-T2-AES/blob/main/verification.json
- Licencia: https://huggingface.co/jayyun98/Looped-Qwen4-35B-A3B-Trained-T2-AES/blob/main/LICENSE
- Aviso SGLang: https://huggingface.co/jayyun98/Looped-Qwen4-35B-A3B-Trained-T2-AES/blob/main/LICENSE-code
- Aviso Titus: https://huggingface.co/jayyun98/Looped-Qwen4-35B-A3B-Trained-T2-AES/blob/main/LICENSE-titus
