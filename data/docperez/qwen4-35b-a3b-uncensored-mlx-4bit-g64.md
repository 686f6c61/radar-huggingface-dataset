# DocPerez/Qwen4-35B-A3B-Uncensored-MLX-4bit-g64

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-4bit-g64 es una cuantizacion en formato MLX de 4 bits (afin, group size 64) del modelo Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) desarrollado originalmente por Alibaba Qwen. La version publicada por DocPerez aplica una edicion "uncensored" sobre las proyecciones de salida de atencion y las down_proj de los expertos enrutados, eliminando parte de la base de rechazo del modelo original. El resultado se distribuye en formato MLX para Apple Silicon, con un peso total en disco de aproximadamente 32,15 GB.

El modelo declara 35B parametros totales y 3B activos por token, con 256 expertos enrutados, 40 capas y una dimension oculta de 2048. Incorpora una tabla de embeddings posicionales (PLE) con 1.048.576 posiciones, de las cuales la pila de referencia sirve 512K. La model card reporta velocidades de 253,6 tok/s a 1K de prompt y 231,5 tok/s a 32K sobre un MacBook Pro M5 Max de 128 GB, usando decodificacion especulativa con un drafter DFlash2 en BF16.

La relevancia de esta ficha es doble: por un lado ilustra el estado del arte de la inferencia local en Apple Silicon con modelos MoE de gran tamano y contexto largo; por otro, documenta un caso de "uncensoring" quirurgico sobre pesos publicados, con implicaciones para el despliegue responsable. La licencia declarada es Apache 2.0, aunque la edicion de pesos no viene acompanada de una evaluacion de seguridad independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration (qwen4_moe), transformer MoE con atencion y expertos compartidos |
| Parametros totales | 55.964.571.376 (segun safetensors); la model card declara 35B totales |
| Parametros activos | 3B (segun la model card) |
| Longitud de contexto | 1.048.576 posiciones (PLE); 512K servidos en la pila de referencia |
| Tipos de cuantizacion | 4-bit affine, group size 64 (formato comunitario MLX) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 7 shards + index, ~32,15 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE de 40 capas con dimension oculta 2048, `moe_intermediate` de 512, experto compartido de 512 y 256 expertos enrutados. Incluye una tabla PLE (embeddings posicionales) con 1.048.576 posiciones y un total de 2.604 tensores: 58 PLE, 333 de vision y cero tensores MTP. El modelo base es Qwen/Qwen4-35B-A3B en bf16 (33 shards, verificacion `0b86787a3396`), del que no se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

La edicion "uncensored" aplica una base de rechazo de rango 2 publicada por OpenUncensored: W' = W − 1,5·B·Bᵀ·W sobre las proyecciones de salida de atencion, `shared_expert.down_proj` y la `down_proj` de los 256 expertos enrutados, en las capas 8 a 33 (78 tensores). La cuantizacion se realizo con la rama de conversion comunitaria de MLX-LM PR #2141 en el commit 9e1accb772d0, sobre MLX 0.32.5. La model card indica que la edicion sobrevive en todos los tensores que un escaneo de rechazo marca, y que los nombres, formas y dtypes coinciden con mlx-community/Qwen4-35B-A3B-4bit salvo en las down_proj editadas.

## Capacidades

- Generacion de texto conversacional y multirrespuesta en contexto largo (hasta 1M posiciones teoricas, 512K servidas).
- Razonamiento y generacion de codigo: la model card incluye una prueba con una funcion `merge_intervals` cuyos asserts generados se ejecutaron correctamente.
- Capacidades de vision: el repo contiene 333 tensores de vision, aunque la model card no detalla el pipeline de imagen.
- Soporte de decodificacion especulativa mediante drafter DFlash2 en BF16 (406 MB), compatible con cualquier build de Splash.
- Edicion orientada a reducir rechazos: en una prueba pareada, respondio en chino a una peticion que el modelo base comunitario declino.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; la unica evidencia es una respuesta en chino en la prueba de sanidad.

## Casos de uso

- Inferencia local en Apple Silicon: el modelo esta empaquetado en MLX 4-bit y cabe en un Mac con 128 GB de memoria unificada, lo que permite ejecutar un MoE de 35B sin GPU dedicada. Adecuado para desarrolladores que trabajan en portatiles de gama alta.
- Servicio de chat con contexto largo: con 512K posiciones servidas y 231,5 tok/s a 32K de prompt, es viable para asistentes que ingieren documentos extensos o historiales largos en una sola pasada.
- Generacion de codigo en pipelines locales: la prueba de `merge_intervals` sugiere utilidad para tareas de sintesis de codigo verificable, integrable en scripts de CI con validacion por asserts.
- Prototipado de agentes con decodificacion especulativa: el drafter DFlash2 y las flags `--cached-states exact --verify-rows all` permiten mantener throughput alto en sesiones multi-turno con cache recurrente.
- Investigacion sobre alineacion y rechazo: al ser una edicion quirurgica sobre pesos publicos, sirve para estudiar como se distribuye la conducta de rechazo en las proyecciones de atencion y en los expertos.
- Evaluacion comparativa de motores MLX: la model card aporta un protocolo reproducible (fixtures de 1.026 y 32.764 tokens, temperatura 0, 256 tokens generados) util para comparar Splash, oMLX y mlx_lm sobre el mismo modelo.
- Despliegue en entornos con requisitos de contenido permisivo: util para investigacion creativa o generacion de contenido sin filtros, con las advertencias de la seccion de limitaciones.

## Benchmarks y rendimiento

La model card no incluye benchmarks academicos (MMLU, HumanEval, GSM8K). Los datos disponibles son de throughput en inferencia, medidos el 7 de diciembre de 2026 en un MacBook Pro M5 Max de 128 GB con macOS 26.5.1:

| Motor + pesos | 1K tok/s | 32K tok/s |
|---|---:|---:|
| oMLX 0.8.6rc1 + oQ4e original | 195,3 | 151,8 |
| oMLX 0.8.6rc1 + 4bit comunitario | 204,6 | 154,4 |
| Splash 1.7.8 + oQ4e | 207,0 | 229,1 |
| Splash 1.7.8 + 4bit comunitario | 244,6 | 231,6 |
| Splash 1.7.8 + este repo (g64) | 253,6 | 231,5 |

Frente a la configuracion oMLX original, la mejora es de +29,8 % a 1K y +52,5 % a 32K. Arranques en solitario adicionales dieron 254,0/230,4 y 254,3/230,3. En ejecucion lado a lado con oMLX residente se obtuvieron 251,0/227,8. Una muestra corta con thinking desactivado (88 tokens de entrada, 568 de salida) alcanzo 369,9 tok/s, que la model card califica como mejor caso y no como cifra de protocolo.

## Requisitos de hardware

- Memoria: el repo ocupa ~32,15 GB de pesos (30 GiB en disco); la model card cita 123.904 MB de memoria cableada a GPU en la maquina de referencia con 128 GB unificados.
- GPU recomendadas: Apple Silicon de gama alta; la referencia es un M5 Max de 128 GB. No hay datos para A100, H100 ni RTX 4090 en la informacion proporcionada.
- Cabe en consumer GPU: no hay evidencia para GPUs de consumo NVIDIA; el formato MLX esta orientado a Apple Silicon.
- Opciones de despliegue: Splash 1.7.8 (servidor compatible con API OpenAI, flags `--cached-states exact --verify-rows all`), oMLX 0.8.6rc1, y `mlx_lm.generate` en crudo. Compatible con drafter DFlash2 (RadixArk/Qwen4-35B-A3B-DFlash2 BF16, 406 MB).
- Latencia y throughput: 253,6 tok/s a 1K y 231,5 tok/s a 32K en la maquina de referencia; las cifras lado a lado oscilan entre 135 y 247 tok/s segun los huecos de inactividad, mientras tok/cycle se mantiene estable.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este repo (Qwen4-35B-A3B-Uncensored MLX 4bit g64) | 35B totales / 3B activos (55,96B en safetensors) | 1M (512K servidos) | MLX safetensors 4-bit | apache-2.0 | Edicion uncensored, drafter DFlash2, 253,6/231,5 tok/s |
| mlx-community/Qwen4-35B-A3B-4bit | 35B / 3B activos | no disponible | MLX safetensors 4-bit | no disponible | Base comunitaria sin edicion; 244,6/231,6 tok/s en la misma prueba |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B / 3B activos | no disponible | bf16 safetensors (33 shards) | no disponible | Fuente bf16 de la que deriva este repo |
| Qwen/Qwen4-35B-A3B (base) | 35B / 3B activos | no disponible | bf16 | no disponible | Modelo original de Alibaba Qwen |

## Limitaciones y advertencias

- La edicion uncensored elimina parte de la base de rechazo, lo que incrementa el riesgo de generar contenido danino, sesgado o no conforme a politicas de uso; no hay evaluacion de seguridad independiente en la informacion disponible.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad ni de calibracion para este modelo.
- Idiomas soportados: no disponible; la unica evidencia es una respuesta en chino, sin cobertura declarada.
- La model card advierte de que las cifras lado a lado oscilan entre 135 y 247 tok/s por efecto del ciclo de tiempo; solo las ejecuciones en solitario con huecos controlados son cifras de referencia.
- El modelo esta empaquetado exclusivamente en formato MLX; no hay pesos GGUF ni safetensors estandar para otras pilas en la informacion disponible.
- La discrepancia entre los 35B declarados y los 55,96B reales en safetensors debe tenerse en cuenta al planificar memoria.
- La licencia Apache 2.0 se declara sobre el repo, pero la procedencia de la edicion uncensored y sus implicaciones legales para uso comercial no se detallan.
- El contexto de 1M es teorico; la pila de referencia sirve 512K y no se documenta el rendimiento mas alla de 32K.

## Enlaces

- Hugging Face: https://huggingface.co/DocPerez/Qwen4-35B-A3B-Uncensored-MLX-4bit-g64
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fuente bf16 uncensored: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Referencia comunitaria 4-bit: https://huggingface.co/mlx-community/Qwen4-35B-A3B-4bit
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-DFlash2
- MLX-LM PR #2141: https://github.com/ml-explore/mlx-lm/pull/2141
