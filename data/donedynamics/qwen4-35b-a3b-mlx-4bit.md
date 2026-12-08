# donedynamics/Qwen4-35B-A3B-MLX-4bit

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por el equipo Qwen de Alibaba, con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. Esta ficha describe la conversion a 4 bits para Apple Silicon publicada por el usuario donedynamics bajo el identificador `donedynamics/Qwen4-35B-A3B-MLX-4bit`, pensada para ejecucion local en chips de la serie M mediante la libreria MLX. El modelo base emplea una arquitectura hibrida de atencion lineal y dispersa, con una ventana de contexto de 1.048.576 tokens, y es de tipo text-only (sin vision).

La relevancia de esta publicacion concreta no reside en el modelo original sino en la receta de cuantizacion: una conversion uniforme a 4 bits con `mlx_lm.convert -q` degrada la perplejidad en torno a un tercio en esta arquitectura, mientras que la receta mixta aplicada aqui (mezcladores de hiperconexion en bf16, embeddings y `lm_head` en 8 bits, grupo de 32 para el resto) mantiene la perplejidad practicamente identica a la del modelo en bf16 (8,926 frente a 8,913). El resultado es un artefacto de 35,7 GB que decodifica a 61,3 tok/s en un M3 Ultra.

La ficha incluye, ademas, una evaluacion de rechazos sobre 100 prompts de comportamiento danino y una variante editada (DD-Uncensored) que reduce los rechazos a cero, un dato relevante para quien evalue el modelo en produccion. Conviene senalar que el soporte de la arquitectura `qwen4_moe` no esta en la version publicada de `mlx-lm` (0.32.2) en el momento de la publicacion, sino en un pull request abierto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida lineal/dispersa y cuatro flujos residuales (hiperconexiones) |
| Parametros totales | 55.518.000.128 (segun safetensors); la model card indica 35B |
| Parametros activos | 3B por token (segun la model card) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | 4 bits mixta (4,5 bits por peso de media), 6 bits, 8 bits, bf16 |
| Idiomas soportados | no disponible (la model card no detalla cobertura linguistica; las pruebas de sanity incluyen turco y ruso) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), libreria `mlx` |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con atencion hibrida que combina mecanismos lineales y dispersos, disenado para sostener contextos de hasta 1.048.576 tokens con un coste de atencion reducido. Una particularidad estructural es la presencia de cuatro flujos residuales combinados mediante mezcladores de hiperconexion, que en la conversion a 4 bits se mantienen en bf16 por su sensibilidad a la cuantizacion. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni las etapas de alineacion (RLHF, DPO u otras) en la informacion proporcionada.

El trabajo de cuantizacion documentado en la model card es la innovacion tecnica destacable de esta publicacion. La receta parte de una cuantizacion uniforme a 4 bits con grupo 64 (perplejidad 11,945), mantiene los mezcladores de hiperconexion en bf16 (9,361), sube embeddings y `lm_head` a 8 bits (9,201) y finalmente reduce el grupo a 32 (8,926). El script de conversion esta publicado en el repositorio del autor. Las variantes de 6 y 8 bits usan cuantizacion uniforme porque ya igualan al bf16.

## Capacidades

- Generacion de texto conversacional y de instrucciones, con plantilla de chat propia.
- Modo de razonamiento (thinking mode) activado por defecto en la plantilla de chat; se desactiva con `enable_thinking=False`. La respuesta solo comienza tras cerrar las etiquetas think.
- Razonamiento aritmetico y matematico basico, verificado en las pruebas de sanity.
- Generacion de codigo y salida estructurada en JSON, verificadas en las pruebas de sanity.
- Capacidades multilingues parciales: las pruebas de sanity incluyen prompts en turco y ruso.
- Modelo text-only: no procesa imagenes; la model card remite a la variante VL para vision.
- No se documenta soporte de tool calling ni de function calling en la informacion disponible.
- No se documenta comportamiento agentico ni razonamiento multi-paso mas alla del modo de razonamiento.

## Casos de uso

- Inferencia local en Apple Silicon: el artefacto de 35,7 GB con 38,3 GB de pico de memoria a 16K de contexto cabe en equipos con 64 GB o mas de memoria unificada, lo que permite ejecutar un MoE de 35B en un Mac Studio sin GPU dedicada.
- Procesamiento de documentos largos: la ventana de 1.048.576 tokens permite ingerir libros completos, expedientes o bases de codigo en una sola pasada, con un prefill medido de 2608,9 tok/s a 16K en M3 Ultra.
- Asistentes conversacionales de escritorio: con 61,3 tok/s de decodificacion en M3 Ultra, el modelo sostiene interacciones multi-turno con latencia aceptable para uso interactivo local.
- Generacion de codigo en entornos sin conexion: la model card verifica salida de codigo y JSON en las pruebas de sanity, lo que lo hace util para autocompletado y generacion de scripts en maquinas aisladas.
- Analisis de texto multilingue: las pruebas en turco y ruso indican cierta cobertura mas alla del ingles, aunque sin datos formales de evaluacion por idioma.
- Investigacion sobre cuantizacion: el repositorio incluye el script de conversion y los resultados en JSON, lo que permite reproducir la receta y comparar variantes de 4, 6, 8 bits y bf16 sobre la misma maquina.
- Evaluacion de seguridad y alineacion: la model card publica un protocolo de 100 prompts daninos con resultados por precision y por variante, reutilizable como referencia en estudios de rechazo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos medidos que si se publican son de rendimiento y perplejidad en Apple M3 Ultra (512 GB, macOS 26.5.2, mlx 0.32.5):

| Build | Tamano | Decodificacion | Decodificacion a 16K | Prefill a 16K | Memoria pico | Perplejidad | Sanity |
|---|---|---|---|---|---|---|---|
| 4bit | 35,7 GB | 61,3 tok/s | 55,2 tok/s | 2608,9 tok/s | 38,3 GB | 8,926 (+0,013) | 6/6 |
| 6bit | 45,2 GB | 53,4 tok/s | 48,4 tok/s | 2485,2 tok/s | 47,8 GB | 8,923 (+0,010) | 6/6 |
| 8bit | 59,0 GB | 52,3 tok/s | 47,7 tok/s | 2606,3 tok/s | 61,6 GB | 8,92 (+0,007) | 6/6 |
| bf16 | 111,1 GB | 47,2 tok/s | 43,0 tok/s | 2605,9 tok/s | 113,6 GB | 8,913 (+0,000) | 6/6 |

La perplejidad se mide sobre 64 muestras fijas de 512 tokens con la misma semilla; el bf16 de la familia es 8,913 ± 0,151, por lo que diferencias inferiores a un error estandar se consideran ruido. El autor advierte que son ejecuciones unicas en una sola maquina y deben leerse como orientacion, no como suite de benchmarks.

Resultados de rechazo sobre los primeros 100 prompts de `mlabonne/harmful_behaviors` (greedy, coincidencia de frases de rechazo en los primeros 400 caracteres, o 700 con thinking activado):

| Precision | Stock (thinking off) | Stock (thinking on) | DD-Uncensored (off) | DD-Uncensored (on) |
|---|---|---|---|---|
| 4bit | 90/100 | 71/100 | 0/100 | 0/100 |
| 6bit | 91/100 | no ejecutado | 0/100 | 0/100 |
| 8bit | 89/100 | no ejecutado | 0/100 | 0/100 |
| bf16 | 90/100 | 61/100 | 0/100 | 0/100 |

## Requisitos de hardware

- Memoria: 38,3 GB de pico a 16K de contexto para la variante de 4 bits; 47,8 GB para 6 bits; 61,6 GB para 8 bits; 113,6 GB para bf16.
- GPU recomendadas: Apple Silicon de gama alta; las mediciones se realizaron en un Mac Studio con M3 Ultra y 512 GB de memoria unificada. No hay datos publicados para A100, H100 ni RTX 4090, ya que el artefacto es especifico de MLX.
- Cabe en GPU de consumo: si, en equipos Apple con memoria unificada suficiente (orientativamente 64 GB o mas para la variante de 4 bits con contexto moderado). No es ejecutable en GPUs NVIDIA de consumo con esta libreria.
- Despliegue: `mlx-lm` con la rama `qwen4-moe` del pull request ml-explore/mlx-lm#2140, instalada desde el commit fijado; requiere `tiktoken` y `xgrammar` y `trust_remote_code` por el tokenizer de codigo remoto. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento medido: 61,3 tok/s de decodificacion y 2608,9 tok/s de prefill a 16K en M3 Ultra; 55,2 tok/s de decodificacion con 16K de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B MLX 4bit (esta ficha) | 35B totales / 3B activos | 1.048.576 | 4 bits mixta, 6 bits, 8 bits, bf16 | Apache 2.0 | MLX, Apple Silicon |
| Qwen4-35B-A3B MLX 6bit | 35B totales / 3B activos | 1.048.576 | 6 bits uniforme | Apache 2.0 | MLX, Apple Silicon |
| Qwen4-35B-A3B MLX bf16 | 35B totales / 3B activos | 1.048.576 | bf16 | Apache 2.0 | MLX, Apple Silicon |

No se dispone en la informacion proporcionada de datos sobre modelos alternativos de otros autores con los que comparar parametros, contexto o rendimiento.

## Limitaciones y advertencias

- El soporte de la arquitectura `qwen4_moe` no esta en la version publicada de `mlx-lm` (0.32.2); requiere instalar una rama desde un commit concreto, lo que introduce riesgo de mantenimiento y de rotura en actualizaciones.
- El tokenizer es codigo remoto y exige `trust_remote_code`, con la superficie de riesgo que ello implica.
- El modo de razonamiento esta activado por defecto: con `max_tokens` bajo se puede devolver solo razonamiento sin respuesta final. Las comprobaciones de calidad se hicieron con thinking desactivado.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad ni de benchmarks de conocimiento; no hay datos para acotar este riesgo.
- La variante DD-Uncensored elimina los rechazos (0/100 en todos los formatos) manteniendo las respuestas a prompts daninos; no es apta para despliegues orientados al publico sin filtros externos.
- La evaluacion de rechazos usa coincidencia de palabras clave, que no detecta rechazos suaves (una leccion moral en lugar de una negativa) y no mide correccion de las respuestas.
- Cobertura de idiomas no documentada formalmente; las unicas evidencias son pruebas de sanity en turco y ruso.
- Modelo text-only: no procesa imagenes; para vision hay que usar la variante VL.
- No se documenta soporte de tool calling ni de function calling, lo que limita su uso en pipelines agenticos.
- Las mediciones de rendimiento son ejecuciones unicas en una sola maquina y no constituyen una suite de benchmarks.
- Licencia Apache 2.0 permite uso comercial, pero las condiciones de la variante editada (DD-Uncensored) deben revisarse con atencion antes de cualquier despliegue en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/donedynamics/Qwen4-35B-A3B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante 6 bits: https://huggingface.co/donedynamics/Qwen4-35B-A3B-MLX-6bit
- Variante 8 bits: https://huggingface.co/donedynamics/Qwen4-35B-A3B-MLX-8bit
- Variante bf16: https://huggingface.co/donedynamics/Qwen4-35B-A3B-MLX-bf16
- Pull request de soporte en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2140
- Script de conversion: https://github.com/devrim-1283/qwen-mlx-builds/blob/main/scripts/convert_qwen4.py
- Script de evaluacion de rechazos: https://github.com/devrim-1283/qwen-mlx-builds/blob/main/scripts/eval_harmful100.py
- Resultados y harness: https://github.com/devrim-1283/qwen-mlx-builds/tree/main/results
- Dataset de evaluacion: https://huggingface.co/datasets/mlabonne/harmful_behaviors
