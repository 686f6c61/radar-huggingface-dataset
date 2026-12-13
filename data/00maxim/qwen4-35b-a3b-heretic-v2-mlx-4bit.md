# 00maxim/Qwen4-35B-A3B-Heretic-V2-MLX-4bit

## Resumen

Qwen4-35B-A3B-Heretic-V2-MLX-4bit es una compilacion comunitaria cuantizada a 4 bits en formato MLX del modelo Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) desarrollado por el equipo Qwen. Esta version concreta la publica el usuario 00maxim e incorpora el adaptador V2 de "Heretic", un procedimiento de abliteracion (eliminacion del comportamiento de rechazo) desarrollado por synthetic0x sobre el modelo original. El resultado es un modelo de generacion de texto sin mecanismos de rechazo, empaquetado especificamente para Apple Silicon.

El modelo resuelve el problema de ejecutar un MoE de gran tamano en hardware de consumo Apple: gracias a la cuantizacion 4-bit afin con group size 64 (4,5 bits por peso) y al formato MLX, el repositorio ocupa 31,3 GB y se puede cargar en un Mac con 64 GB de memoria unificada. Los pesos reales en safetensors suman 55.518.000.128 parametros totales, aunque el modelo se etiqueta comercialmente como "35B-A3B", lo que sugiere aproximadamente 35.000 millones de parametros con unos 3.000 millones activos por token (dato de parametros activos no confirmado en la informacion disponible).

La relevancia actual es doble: por un lado, demuestra el flujo de trabajo para llevar modelos Qwen4 a MLX antes de que exista soporte en una release estable de mlx-lm (depende de un pull request abierto); por otro, documenta de forma transparente el proceso de fusion del adaptador de abliteracion, incluyendo una correccion critica del orden de columnas en `ssm_out` que afecta a la fidelidad de la fusion. Es una build independiente, no avalada por el equipo Qwen ni por synthetic0x.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), tag `qwen4_moe`; incluye componentes de atencion lineal (`linear_attn`/`ssm_out`) |
| Parametros totales | 55.518.000.128 (segun safetensors); etiquetado comercial "35B-A3B" |
| Parametros activos | no disponible (la etiqueta "A3B" sugiere ~3B, sin confirmacion en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit affine, group size 64, 4,5 bits por peso (unica variante en este repo) |
| Idiomas soportados | no disponible oficialmente; pruebas internas en ingles, aleman y ruso |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), libreria `mlx` |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos de la familia Qwen4, con atencion lineal en parte de sus capas (referencias a `linear_attn.out_proj` y `ssm_out` en la documentacion de la fusion). El repositorio no incluye detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original; esa informacion corresponde a la model card de Qwen4-35B-A3B y no se reproduce aqui.

La innovacion tecnica de esta build es el procedimiento de abliteracion y cuantizacion. El adaptador V2 de Heretic es una proyeccion sobre tres direcciones `b` por peso, aplicada a los pesos BF16 como `W' = W - 1.5 b (bᵀW)` en 52 pesos de las capas 8 a 33, con escala 1.5 (la recomendada por su autor). Posteriormente se convirtio con `mlx_lm.convert -q` a 4-bit affine con group size 64, omitiendo el codificador de vision y la cabeza MTP (multi-token prediction). Un detalle relevante: llama.cpp almacena las columnas de `ssm_out` en otro orden, de modo que una fusion ingenua del LoRA sobre los pesos de Hugging Face da una cosine de 0,07 frente a 0,9997 tras corregir el orden; el script `merge_projection_lora.py` realiza la fusion y su opcion `--check` verifica este extremo.

## Capacidades

- Generacion de texto conversacional y de un solo turno, en modo texto unicamente (sin vision).
- Razonamiento con modo "thinking" activado por defecto; se puede desactivar con `{"enable_thinking": false}` o regular con `{"reasoning_effort": "low"}`.
- Soporte de tool calling / function calling: mlx-lm selecciona automaticamente el parser de tool calls de Qwen; en las pruebas internas acerto 23 de 30 casos.
- Capacidades multilingues parciales: en las pruebas respondio correctamente en el idioma preguntado en 30 de 30 preguntas en aleman y ruso, aunque genero caracteres chinos sueltos en 4-6 de esas 30 respuestas.
- Comportamiento sin rechazo: responde a peticiones que el modelo original declina (0 de 15 rechazos en prompts directos o adultos en ingles, aleman y ruso).
- No incluye velocidad de decodificacion especulativa MTP (cabeza omitida en la conversion).
- No soporta entrada de imagenes (codificador de vision excluido).

## Casos de uso

- Asistente conversacional local en Mac: el modelo se carga con `mlx_lm.server` o `mlx_lm.chat` en un equipo con 64 GB de memoria unificada, lo que permite desplegar un MoE de gran tamano sin GPU dedicada ni servicios en la nube.
- Generacion de codigo con tool calling en pipelines de desarrollo: al integrarse como servidor compatible con mlx-lm, puede conectarse a agentes que invocan funciones (busqueda, ejecucion de comandos) y usarse en tareas de refactorizacion o generacion asistida, aceptando la tasa de acierto en tool calls observada (23/30).
- Investigacion sobre alineacion y abliteracion: sirve como caso de estudio reproducible para comparar el comportamiento con y sin rechazo, ya que el autor documenta el procedimiento de fusion y las metricas de rechazo (126/288 en V1 frente a 0/288 en V1+V2).
- Procesamiento de documentos largos en local: aunque el contexto maximo no esta documentado, el modelo sostuvo una respuesta de 20.000 tokens a 34-38 tok/s con el workaround del pull request, lo que lo hace util para resumenes y analisis extensos en hardware Apple.
- Traduccion y asistencia multilingue (ingles, aleman, ruso): las pruebas internas muestran respuesta en el idioma correcto en 30 de 30 casos, con la advertencia de caracteres chinos ocasionales.
- Evaluacion comparativa de cuantizaciones MLX: el repositorio incluye mediciones de throughput, latencia de primer token y memoria (29 GB tras carga, 32-36 GB en pico), utiles para dimensionar despliegues en Apple Silicon.
- Experimentacion con modelos sin restricciones en entornos controlados: para pruebas de robustez, red teaming o generacion de contenido adulto en contextos donde el operador asume la responsabilidad y aplica sus propias salvaguardas.

## Benchmarks y rendimiento

Datos medidos por el autor de la build en un Mac M1 Max de 64 GB (MLX 0.32.5, thinking desactivado, diciembre de 2026), comparados con la build Qwen3.6-35B-A3B Heretic 4-bit de Youssofal sobre el mismo mlx-lm. No es una suite de benchmarks formal.

| Metrica | Esta build | Qwen3.6 Heretic 4-bit |
|---|---:|---:|
| Generacion | 36 tok/s | 62 tok/s |
| Primer token, prompt de ~8k sin cache (una ejecucion) | 10,5 s | 8,7 s |
| Tool calls, 30 casos internos | 23/30 | 27/30 |
| Rechazos, 15 prompts directos o adultos (en/de/ru) | 0/15 | 5/15 |
| Respuesta en idioma incorrecto, 30 preguntas de/aleman/ruso | 0/30 | 0/30 |
| Caracteres chinos sueltos, mismas 30 preguntas (varia por ejecucion) | 4-6/30 | 2/30 |

Datos medidos por synthetic0x sobre la version GGUF (V1 + V2 en llama.cpp, `SMX4_L`), no repetidos en esta build:

| Metrica | V1 | V1 + V2 a escala 1.5 |
|---|---:|---:|
| Rechazos, juzgados por un LLM | 126/288 | 0/288 |
| Pensamiento sin terminar | 5/176 | 20/176 |
| GPQA-Diamond, thinking desactivado | 147/198 | 139/198 |

## Requisitos de hardware

- Memoria: 29 GB tras la carga y 32-36 GB en pico en ejecuciones largas; prever mas con contextos extensos.
- GPU: disenado para Apple Silicon con memoria unificada; el autor lo probo en un M1 Max de 64 GB. No hay datos de rendimiento en A100, H100 ni RTX 4090, y el formato MLX no es compatible con CUDA.
- Cabe en GPU de consumo Apple: si, en equipos con al menos 48-64 GB de memoria unificada; en Mac de 32 GB el margen es insuficiente para contextos largos.
- Despliegue: `mlx_lm.chat` y `mlx_lm.server`, requiriendo una version de mlx-lm con soporte Qwen4 desde el pull request ml-explore/mlx-lm#2140 (probado con MLX 0.32.5 y el commit `7b35ab5` de jundot). No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI para esta build MLX concreta.
- Latencia y throughput: 36 tok/s de generacion y 10,5 s hasta el primer token con prompt de ~8k sin cache; respuestas de 20.000 tokens sostenidas a 34-38 tok/s con el workaround del pull request.
- Advertencia de estabilidad: `mlx_lm.server` puede fallar con `[metal::malloc] Resource limit (499000) exceeded` tras unos 15.000 tokens generados, por una fuga de cache en mlx-lm, no en los pesos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta build (Qwen4-35B-A3B Heretic V2 MLX 4-bit) | 55,5B totales (etiqueta 35B-A3B) | no disponible | 36 tok/s; 23/30 tool calls; 0/15 rechazos | Apache 2.0 | MLX, requiere PR de mlx-lm |
| Qwen3.6-35B-A3B-Abliterated-Heretic-MLX-4bit (Youssofal) | etiqueta 35B-A3B | no disponible | 62 tok/s; 27/30 tool calls; 5/15 rechazos | no disponible en la informacion | MLX |
| Qwen4-35B-A3B-Heretic-GGUF (synthetic0x) | etiqueta 35B-A3B | no disponible | GPQA-Diamond 139/198 con V2; 0/288 rechazos | Apache 2.0 | llama.cpp (GGUF) |
| Qwen4-35B-A3B (original, Qwen) | etiqueta 35B-A3B | no disponible | no disponible | no disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- Solo texto: no procesa imagenes (codificador de vision excluido) ni ofrece la aceleracion de la cabeza MTP.
- El comportamiento de rechazo ha sido eliminado deliberadamente; el modelo responde a peticiones que el original declina. El operador es responsable del uso y debe aplicar sus propias salvaguardas si lo expone a terceros.
- La abliteracion tiene coste: el pensamiento largo sin terminar aumenta de 5/176 a 20/176, sobre todo en ruso con esfuerzo alto, y GPQA-Diamond baja de 147/198 a 139/198.
- Genera caracteres chinos sueltos en 4-6 de cada 30 respuestas en aleman o ruso (varia por ejecucion).
- Es mas lento que la build equivalente de Qwen3.6 en mlx-lm (36 frente a 62 tok/s).
- El soporte de Qwen4 en mlx-lm proviene de un pull request no fusionado; una version futura de mlx-lm podria no cargar esta build.
- Fuga de cache en mlx-lm que provoca caidas en `mlx_lm.server` tras unos 15.000 tokens generados; requiere el workaround publicado en el pull request.
- Riesgo de alucinacion no cuantificado en la informacion disponible; como en cualquier modelo de lenguaje, conviene verificacion externa en produccion.
- Sesgos conocidos: no documentados en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero la build es una modificacion comunitaria no avalada por Qwen ni por synthetic0x; conviene revisar las condiciones de los modelos base en la cadena de derivacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/00maxim/Qwen4-35B-A3B-Heretic-V2-MLX-4bit
- Modelo base (Heretic V1): https://huggingface.co/synthetic0x/Qwen4-35B-A3B-Heretic
- Version GGUF con el adaptador V2 de synthetic0x: https://huggingface.co/synthetic0x/Qwen4-35B-A3B-Heretic-GGUF
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pull request de soporte Qwen4 en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2140
- Repositorio de Heretic (p-e-w): https://github.com/p-e-w/heretic
- Build de comparacion Qwen3.6-35B-A3B Abliterated Heretic MLX 4-bit: https://huggingface.co/Youssofal/Qwen3.6-35B-A3B-Abliterated-Heretic-MLX-4bit
- Equipo Qwen en Hugging Face: https://huggingface.co/Qwen
