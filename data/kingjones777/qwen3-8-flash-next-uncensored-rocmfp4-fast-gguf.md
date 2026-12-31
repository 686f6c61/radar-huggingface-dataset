# kingjones777/Qwen3.8-Flash-Next-Uncensored-ROCmFP4-FAST-GGUF

## Resumen

Qwen3.8-Flash-Next-Uncensored-ROCmFP4-FAST-GGUF es una cuantizacion en formato GGUF de 4 bits (ROCmFP4) del modelo Qwen3.8-Flash-Next en su variante sin censura (uncensored), publicada por el usuario kingjones777. El modelo base es Qwen3.8-Flash-Next de Qwen, y sobre el se han aplicado dos transformaciones: primero una variante uncensored de orcarouter, y despues una cuantizacion optimizada para GPUs AMD con arquitectura gfx1151 (Ryzen AI Max+ 395 / Strix Halo).

La relevancia de esta ficha radica en que se trata de una cuantizacion muy agresiva (4,27 bits por peso, 94,41 GB) disenada especificamente para correr modelos de gran tamano en hardware AMD integrado con memoria unificada de 128 GB. Incluye soporte multimodal (archivo mmproj en BF16), razonamiento con etiquetas think, tool calling y una ventana de contexto de 131.072 tokens. Es una opcion de investigacion para entornos con Strix Halo donde no se dispone de GPUs NVIDIA.

El acceso practico esta condicionado: no funciona con llama.cpp estandar, sino que requiere un fork especifico (kingjones30/ROCmFPX) que incorpora los tipos de tensor ROCmFP4 y la arquitectura qwen4exp, ademas de parches de correccion incluidos en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4exp (hibrida: capas de atencion, recurrentes/SSM y expertos mezclados, segun los descriptores del GGUF) |
| Parametros totales | 176.943.899.520 (aprox. 176,9 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (configurada en el ejemplo de despliegue) |
| Tipos de cuantizacion | ROCmFP4 (4,25 bits/peso) para expertos, embeddings, atencion, capas recurrentes y feed-forward; Q6_K (6,56 bits) para la cabeza de salida; FP32 (32 bits) para routers y capas recurrentes; media ponderada 4,27 bits; mmproj en BF16 |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiquetada como "other") |
| Formato de pesos | GGUF (sharded, 3 archivos, 95,3 GB totales en el repo) |

## Arquitectura y entrenamiento

La arquitectura declarada en el fork de runtime es qwen4exp, que combina capas de atencion, capas recurrentes (descritas en la model card como "recurrent layers") y expertos mezclados seleccionados por routers almacenados en FP32. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO. El proceso conocido es el de cuantizacion: el modelo original Qwen3.8-Flash-Next paso por una variante uncensored (orcarouter/Qwen3.8-Flash-Next-Uncensored) y posteriormente por la cuantizacion ROCmFP4 con la receta FAST de kingjones777, orientada a GPUs AMD.

La innovacion tecnica destacable es el formato ROCmFP4, un formato de 4 bits disenado para GPUs AMD que almacena un unico factor de escala por cada 32 pesos. Ademas, la model card menciona una cabeza de prediccion multi-token (MTP) utilizable con `--spec-type draft-mtp` para decodificacion especulativa, y soporte de "thinking mode" controlable por peticion mediante `chat_template_kwargs.enable_thinking`. La ejecucion requiere el fork kingjones30/ROCmFPX, que aporta los tipos de tensor ROCmFP4 y la arquitectura qwen4exp ausentes en llama.cpp estandar.

## Capacidades

- Generacion de texto conversacional multi-turno con ventana de contexto de 131.072 tokens.
- Razonamiento con modo thinking activable o desactivable por peticion (etiquetas think).
- Tool calling y function calling (la model card reporta 7/8 aciertos en pruebas de llamadas a herramientas en modo "required" y "auto").
- Capacidades de vision: la model card incluye un archivo mmproj en BF16 y reporta "Vision: pass" en sus mediciones.
- Generacion de codigo (medida a 32,9 tok/s en la propia model card).
- Soporte de agentes y razonamiento multi-paso mediante MTP y decodificacion especulativa (opcional).
- Variante "uncensored": el modelo base fue modificado para reducir rechazos de contenido, orientado a investigacion.
- Capacidades multilingues: no detalladas en la informacion disponible.

## Casos de uso

- Investigacion en entornos sin GPUs NVIDIA: el modelo se ejecuta en APUs AMD Ryzen AI Max+ 395 (gfx1151) con 128 GB de memoria unificada, permitiendo experimentar con un modelo de ~177 B parametros en hardware de escritorio.
- Asistencia conversacional con contexto largo: los 131.072 tokens de ventana permiten mantener conversaciones extensas o analizar documentos completos sin truncar; la model card reporta 1.909 tok/s de prompt processing en prompts de 14.400 a 22.200 tokens a traves de Lemonade.
- Agentes con tool calling: el soporte de function calling (7/8 en las pruebas referidas) permite integrar el modelo en flujos de automatizacion con llamadas a APIs y ejecucion de acciones encadenadas.
- Generacion de codigo local: con 32,9 tok/s de generacion de codigo en el hardware de referencia, es viable como asistente de programacion offline en un equipo AMD.
- Analisis de imagenes y documentos escaneados: el archivo mmproj BF16 habilita entrada multimodal, util para extraer informacion de capturas, diagramas o PDFs renderizados.
- Evaluacion de seguridad y sesgos en IA: al tratarse de una variante uncensored, resulta util como objeto de estudio para medir comportamientos de modelos sin filtros y disenar contramedidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento son mediciones de velocidad de inferencia en Ryzen AI Max+ 395:

| Metrica | Valor | Contexto de medicion |
|---|---|---|
| Prompt processing (p8k) | 2.171 tok/s | Super Roc 0.22.8, ROCm 7.13, 8.192 tokens |
| Prompt processing (p2k) | 2.063 tok/s | Super Roc 0.22.8, ROCm 7.13, 2.048 tokens |
| Generacion | 86,5 tok/s | Lemonade 0.26.6, mediana de 3 peticiones, sin cache |
| Prompt processing | 1.909 tok/s | Lemonade, prompts de 14.400-22.200 tokens |
| Prompt p1k | 1.446,2 tok/s | Super Roc 0.20.2, 24-11-2026 |
| Prompt p8k | 1.567,1 tok/s | Super Roc 0.20.2, 24-11-2026 |
| Generacion (p1k) | 33,76 tok/s | Super Roc 0.20.2, 24-11-2026 |
| Generacion (p8k) | 33,35 tok/s | Super Roc 0.20.2, 24-11-2026 |
| Generacion de codigo | 32,9 tok/s | Super Roc 0.20.2, media de 2 prompts |
| Tool calls (required / auto) | 7/8 / 7/8 | Super Roc 0.20.2 |
| Cache turno 2 | 6.961 / 6.986 tokens cacheados | Super Roc 0.20.2 |
| Tiempo de carga | 18 s | Super Roc 0.20.2 |

Nota: las velocidades altas (86,5 tok/s y 2.171 tok/s) corresponden a la receta STRIX_LEAN con cabeza MTP; los archivos de este repositorio usan la receta FAST sobre los pesos uncensored, por lo que las cifras exactas pueden diferir ligeramente.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 95,3 GB de repo (94,41 GB de pesos segun cabeceras del archivo mas el mmproj de 0,91 GB). En Ryzen AI Max+ 395 con 128 GB el modelo cabe completo.
- GPU recomendadas: Ryzen AI Max+ 395 (gfx1151) es el objetivo principal y unico con velocidades publicadas. En modo preview funcionan tambien RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), otras RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201), sin cifras de rendimiento publicadas.
- GPU consumer NVIDIA: no viable con llama.cpp estandar porque no soporta los tipos de tensor ROCmFP4; el formato esta disenado para AMD.
- Despliegue: Super Roc (motor de inferencia local para Strix Halo), Lemonade (integracion con `lemonade config set llamacpp.rocm_bin`), y llama-server del fork kingjones30/ROCmFPX compilado con `-DGGML_HIP=ON -DGPU_TARGETS=gfx1151`.
- Latencia y throughput: 86,5 tok/s de generacion y 2.171 tok/s de prompt processing en la mejor medicion; 33,76 tok/s y 1.446,2 tok/s en la medicion anterior con Super Roc 0.20.2. Con ROCm 10.2 el prompt processing baja aproximadamente un 8 %.
- Requiere aplicar los parches incluidos `qwen4exp-qsa-checkpoint-fix.patch` (siempre) y `qwen4exp-mtp-graph-fork.patch` (si se usa `--spec-type draft-mtp`) antes de compilar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este modelo (ROCmFP4 FAST GGUF) | 176,9 mil millones | 131.072 tokens | qwen-community-1.0 | Hugging Face (GGUF) | 4,27 bits/peso, 94,41 GB, solo AMD via fork |
| Qwen3.8-Flash-Next (original) | no disponible | no disponible | qwen-community-1.0 | Hugging Face | Modelo base sin cuantizar, pesos completos |
| orcarouter/Qwen3.8-Flash-Next-Uncensored | no disponible | no disponible | no disponible | Hugging Face | Modelo base intermedio, sin cuantizar |
| Otras cuantizaciones GGUF del mismo modelo | no disponible | no disponible | qwen-community-1.0 | no disponible | Compatibles con llama.cpp estandar, sin ROCmFP4 |

## Limitaciones y advertencias

- Sesgos conocidos: al ser una variante uncensored, el modelo puede generar contenido que otros modelos rechazan; no se detallan los sesgos especificos ni el metodo de "descensurado" aplicado.
- Riesgo de alucinacion: no se han publicado evaluaciones de fiabilidad; los modelos de gran tamano mantienen riesgo de alucinacion, agravado por la falta de filtros.
- Limitaciones de contexto e idioma: el contexto util es de 131.072 tokens, pero el rendimiento degrada con prompts muy largos; los idiomas soportados no estan documentados.
- Restricciones de licencia: la licencia qwen-community-1.0 es "other" y no se detallan las restricciones comerciales en la informacion disponible; es necesario revisar los terminos completos antes de uso en produccion.
- Compatibilidad restringida: no funciona con llama.cpp estandar; requiere el fork kingjones30/ROCmFPX y los parches incluidos. La cuantizacion ROCmFP4 no es reconocida por las herramientas de Hugging Face, por lo que la etiqueta oficial del repo puede mostrar cifras distintas a las reales del archivo.
- Hardware especifico: las velocidades publicadas solo aplican a gfx1151 (Ryzen AI Max+ 395). En otras GPUs AMD el soporte es "preview" y puede requerir volcar capas a memoria del sistema con fuerte caida de rendimiento.
- Version de ROCm: con ROCm 10.2 el prompt processing baja aproximadamente un 8 % respecto a ROCm 7.13; se recomienda usando ROCm 7.13.
- Mediciones no reproducidas por terceros: las cifras de rendimiento son del autor del modelo (kingjones777) y de sus propias builds.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/Qwen3.8-Flash-Next-Uncensored-ROCmFP4-FAST-GGUF
- Repositorio del fork de runtime: https://github.com/kingjones30/ROCmFPX
- Repositorio upstream de ROCmFPX: https://github.com/charlie12345/ROCmFPX
- Motor de inferencia Super Roc: https://github.com/kingjones30/superroc
- Documentacion de integracion con Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- Release de preview para otras GPUs AMD: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue para reportes de compatibilidad GPU: https://github.com/kingjones30/superroc/issues/4
- Modelo base original: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Variante uncensored intermedia: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
