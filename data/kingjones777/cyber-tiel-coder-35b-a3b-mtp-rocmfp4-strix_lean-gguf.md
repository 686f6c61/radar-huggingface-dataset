# kingjones777/Cyber-Tiel-Coder-35B-A3B-MTP-ROCmFP4-STRIX_LEAN-GGUF

## Resumen

Cyber-Tiel-Coder-35B-A3B-MTP-ROCmFP4-STRIX_LEAN-GGUF es una cuantizacion en formato GGUF de un modelo de mezcla de expertos (MoE) de 35B parametros totales y 3B activos, derivado de la familia Qwen3.5-35B-A3B. Lo publica el usuario kingjones777 sobre el checkpoint peculiar-ragdoll/Cyber-Tiel-Coder-35B-A3B-GGUF-MTP, a su vez afinado desde huihui-ai/Huihui-Ornith-1.5-35B-A3B-abliterated. La pieza diferencial es el formato ROCmFP4 STRIX_LEAN, disenado especificamente para GPUs AMD, que almacena el modelo con 4,42 bits por peso de media en un unico fichero de 18,29 GiB.

El repositorio incluye un bloque MTP (multi-token prediction) embebido a precision Q8_0, lo que permite decodificacion especulativa en el propio modelo sin fichero borrador externo. Segun las mediciones del autor en un Ryzen AI Max+ 395 con Radeon 8060S (gfx1151) y 128 GB de memoria, se alcanzan 1.750,5 tok/s de procesamiento de prompt y 91,6 tok/s de generacion, con hasta 119,6 tok/s en generacion de codigo. Tambien se distribuye un proyector de vision BF16 (mmproj-BF16.gguf, 0,84 GiB) que habilita entrada de imagenes.

Su relevancia actual es doble: por un lado, demuestra que un MoE de 35B puede ejecutarse en hardware de consumo AMD con cuantizacion de 4 bits especifica para ROCm; por otro, el bloque MTP integrado y el modo Super Roc ofrecen aceleracion de decodificacion con equivalencia byte a byte verificada (12/12 prompts identicos frente a la inferencia sin drafter).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen35moe (mezcla de expertos, 40 capas, bloques recurrentes) |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones) |
| Longitud de contexto | 131.072 tokens (configurado en el ejemplo de servido; soportado por la arquitectura qwen35moe) |
| Tipos de cuantizacion | ROCmFP4 (4,25-4,5 bits/peso en expertos, atencion y capas recurrentes), Q8_0 (MTP head), Q6_K (output head), Q5_K (input embedding), FP32 (routers y capas recurrentes sensibles); media global 4,4235 bits/peso |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors solo como origen del checkpoint fuente) |
| Tamano del repositorio | 20,5 GB |
| Ficheros | Cyber-Tiel-Coder-35B-A3B-MTP-Q4_0_ROCMFP4_STRIX_LEAN.gguf (18,29 GiB) y mmproj-BF16.gguf (0,84 GiB) |
| Tarea (pipeline) | image-text-to-text |
| Descargas | 2.016 |
| Fecha de creacion | 2026-12-13 |

## Arquitectura y entrenamiento

El modelo base es un MoE de 40 capas con nomenclatura `qwen35moe`, 35B parametros totales y 3B activos por token, lo que reduce de forma drastica el coste de inferencia por token en comparacion con un modelo denso de igual tamano. Incluye expertos compartidos y capas recurrentes que el cuantizador ha dejado a precision FP32 por su sensibilidad a la cuantizacion, junto con los routers que seleccionan expertos. Sobre esa base, el checkpoint Cyber-Tiel-Coder se ha afinado para generacion de codigo y uso conversacional, y aporta un bloque MTP (multi-token prediction) embebido que actua como drafter interno de decodificacion especulativa.

El proceso de cuantizacion se realizo con la herramienta `superroc-quant` en configuracion ROCmFP4 `STRIX_LEAN`, sin imatrix. El formato ROCmFP4 de 4 bits esta disenado para AMD y usa 4,25 bits/peso con una escala por cada 32 pesos o 4,5 bits/peso con dos escalas por cada 32 pesos; el bloque MTP se preserva a Q8_0 (8,5 bits/peso, 0,90 GiB) para no degradar la calidad del borrador. El impacto en calidad frente al origen UD-Q8_K_XL se mide con perplejidad en `long6k` (n_ctx 4096, 4.094 tokens evaluados): 8,28668 frente a 8,21256 de la fuente, un aumento del 0,90%. No se han publicado datos sobre el numero de tokens de entrenamiento, la composicion del dataset original ni si se empleo RLHF o DPO en el modelo base; el modelo parte de una variante "abliterated", lo que implica una eliminacion selectiva de capas de rechazo de seguridad respecto al modelo preajustado original.

## Capacidades

- Generacion de texto conversacional en ingles y chino, con soporte de conversaciones multi-turno reforzado por prefijo cacheado (97,8% de reutilizacion medida en dos turnos).
- Generacion de codigo: es el caso de uso con mejores cifras (119,6 tok/s de media en seis prompts de 256 tokens, rango 117,0-122,6).
- Soporte de tool calling / function calling: 7/7 llamadas correctas tanto con `tool_choice` en modo `required` como en `auto`.
- Modo de razonamiento controlable mediante etiquetas think, que el motor Super Roc puede desactivar con `--think off`.
- Entrada multimodal de imagenes al cargar el proyector `mmproj-BF16.gguf`; la ruta de vision se valido en la release 0.22.8 con el drafter MTP `-d 2` activo.
- Decodificacion especulativa nativa: el bloque MTP embebido actua como drafter sin fichero auxiliar; con `-d 2` se aceptan 934/1167 tokens borrador (80,0%) y con `-d 3` 1007/1455 (69,2%).
- Equivalencia determinista verificada a temperatura 0: 12/12 respuestas byte a byte identicas entre uso con y sin drafter.
- Contexto largo operativo: pruebas con prompts de 1.566, 13.384 y 26.821 tokens, y configuracion de ejemplo a 131.072 tokens.

## Casos de uso

- Asistencia de codigo en local sobre GPU AMD: el modelo rinde 119,6 tok/s en generacion de codigo en un Ryzen AI Max+ 395, lo que permite autocompletado y generacion de funciones en un entorno de escritorio sin depender de la nube.
- Agentes de desarrollo con tool calling: los 7/7 tool calls correctos en modos `required` y `auto` habilitan integraciones con editores y pipelines que invocan herramientas (ejecucion de tests, lectura de ficheros, consultas a APIs).
- Procesamiento de codigo en repositorios con contexto largo: con prompts registrados de hasta 26.821 tokens a 79,5 tok/s de generacion (con `-d 2`), es viable resumir, revisar o refactorizar modulos extensos en una sola pasada.
- Despliegue en servidor de desarrollo con API compatible OpenAI (`endpoints_compatible`): el comando `superroc serve` exponen el modelo con nombre `cyber-tiel-coder-35b-a3b`, por lo que puede conectarse a clientes que hablen el protocolo OpenAI.
- Analisis de capturas de codigo o diagramas: al combinarse con `mmproj-BF16.gguf`, el modelo puede recibir imagenes (capturas de IDE, diagramas de arquitectura) y generar texto o codigo asociado.
- Chat bilingue ingles-chino en atencion tecnica: los idiomas `en` y `zh` permiten soporte de documentacion y consultas en ambos idiomas, aunque no en castellano.
- Evaluacion e investigacion sobre cuantizacion ROCmFP4: con perplejidad publicada (8,28668 frente a 8,21256 del origen) y SHA-256 de cada fichero, sirve para reproducir experimentos de cuantizacion de 4 bits en ROCm.
- Despliegue en otras GPUs AMD con memoria insuficiente: el autor indica que las capas que no caben pueden residir en memoria del sistema a menor velocidad, lo que permite ejecutar el modelo en RDNA 3 y 4 con menos VRAM.

## Benchmarks y rendimiento

Tabla de mediciones del autor en AMD Ryzen AI Max+ 395 (Radeon 8060S, gfx1151), 128 GB, ROCm 7.2.4, release 0.22.8, temperatura 0, una peticion a la vez, cache de prompt fria:

| Medicion | MTP `-d 2` (recomendado) | MTP `-d 3` | Sin drafter |
|---|---:|---:|---:|
| Procesamiento de prompt 1.566 tokens (tok/s) | 1.750,5 | 1.761,6 | 1.751,4 |
| Generacion tras prompt 1.566 tokens (tok/s) | 91,6 | 88,4 | 75,8 |
| Procesamiento de prompt 13.384 tokens (tok/s) | 1.815,5 | 1.836,7 | 1.860,5 |
| Generacion tras prompt 13.384 tokens (tok/s) | 75,5 | 80,2 | 68,5 |
| Procesamiento de prompt 26.821 tokens (tok/s) | 1.769,5 | 1.773,4 | 1.779,9 |
| Generacion tras prompt 26.821 tokens (tok/s) | 79,5 | 78,8 | 63,1 |
| Code generation, 6 prompts de 256 tokens (tok/s) | 119,6 (117,0-122,6) | 119,5 (115,9-125,2) | 75,7 (75,6-75,7) |
| Tokens draft aceptados | 934/1167 (80,0%) | 1007/1455 (69,2%) | n/a |
| Tool calls correctos (`required` / `auto`) | 7/7 / 7/7 | 7/7 / 7/7 | 7/7 / 7/7 |
| Reutilizacion de prefijo en dos turnos | 1.090/1.115 (97,8%) | n/a | n/a |

Tabla de calidad (perplejidad en `long6k`, n_ctx 4096, 4.094 tokens):

| Fichero | Perplejidad | Delta frente a fuente |
|---|---:|---:|
| Cyber-Tiel-Coder-35B-A3B-MTP-UD-Q8_K_XL.gguf (fuente) | 8,21256 | base |
| Cyber-Tiel-Coder-35B-A3B-MTP-Q4_0_ROCMFP4_STRIX_LEAN.gguf | 8,28668 | +0,07412 (+0,90%) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks academicos en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria necesaria: el fichero principal pesa 18,29 GiB y el proyector de vision 0,84 GiB; con overhead de contexto y KV cache, se recomienda al menos 24 GB de memoria gráfica o unificada para uso comodo.
- GPU recomendada principal: AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151) y 128 GB de memoria unificada, configuracion en la que se miden las cifras anteriores.
- Otras GPU AMD: preview para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), otras RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201). No hay velocidades publicadas para estas chips.
- GPU NVIDIA: el formato ROCmFP4 es especifico de AMD y no hay confirmacion de; no se indica despliegue en CUDA en la informacion disponible.
- Si la GPU tiene menos memoria que el modelo, algunas capas pueden residir en memoria del sistema a menor velocidad.
- Motor de despliegue: `superroc serve` (release 0.22.8, proyecto kingjones30/superroc). Ejemplo: `superroc serve --host 127.0.0.1 --port 8080 llm -m <ruta>/Cyber-Tiel-Coder-35B-A3B-MTP-Q4_0_ROCMFP4_STRIX_LEAN.gguf --served-model-name cyber-tiel-coder-35b-a3b --context 131072 --think off --speculative mtp -d 2 --min-draft-tokens 1 --prompt-lookup`, con `--mmproj <ruta>/mmproj-BF16.gguf` para imagenes. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible, ya que ROCmFP4 no es un tipo de tensor reconocido por Hugging Face.
- Latencia y throughput: prompt processing 1.750,5 tok/s con 1.566 tokens y 1.769,5 tok/s con 26.821 tokens; generacion entre 75,5 y 91,6 tok/s segun longitud y modo; 119,6 tok/s en codigo.

## Comparativa con modelos similares

| Modelo | Parametros totales/activos | Contexto | Rendimiento publicado | Licencia | Formato/disponibilidad |
|---|---|---|---|---|---|
| Cyber-Tiel-Coder-35B-A3B-MTP-ROCmFP4-STRIX_LEAN (este) | 35B / 3B (MoE) | 131.072 (config. ejemplo) | 1.750,5 tok/s prompt, 91,6 tok/s generacion, 119,6 tok/s codigo (Ryzen AI Max+ 395) | MIT | GGUF ROCmFP4, 20,5 GB, 2.016 descargas |
| Cyber-Tiel-Coder-35B-A3B-MTP-UD-Q8_K_XL (fuente) | 35B / 3B (MoE) | no disponible | Perplejidad 8,21256 en `long6k` | no disponible | GGUF Q8_K_XL |
| Huihui-Ornith-1.5-35B-A3B-abliterated (base) | 35B / 3B (MoE) | no disponible | no disponible | no disponible | safetensors/GGUF (no especificado) |

La comparativa se limita a la cadena de derivacion; no se dispone de datos de rendimiento de modelos alternativos de igual tamano (por ejemplo, otros MoE de 35B o de 30B-40B) en la informacion proporcionada.

## Limitaciones y advertencias

- Idiomas restringidos a ingles y chino: el rendimiento en castellano no esta validado y puede ser notablemente inferior.
- El modelo parte de una variante "abliterated", lo que implica que se han eliminado mecanismos de rechazo; esto incrementa el riesgo de generar contenido sensible y requiere filtros propios en produccion.
- Riesgo de alucinacion propio de los modelos de lenguaje; no hay datos de evaluacion de veracidad en la informacion disponible.
- La cuantizacion a ROCmFP4 introduce un aumento de perplejidad del 0,90% frente al origen Q8_K_XL; en tareas sensibles puede degradar mas que en el conjunto `long6k`.
- Formato ROCmFP4 dependiente de Super Roc y de GPUs AMD; Hugging Face no reconoce aun estos tipos de tensor, y el autor no documenta compatibilidad con llama.cpp, Ollama, vLLM ni TGI.
- Las cifras de rendimiento se han medido con una sola peticion a la vez, temperatura 0 y cache de prompt fria; no hay datos de concurrencia ni de throughput agregado.
- Sin velocidades publicadas para chips RDNA 3 y 4 en preview; el comportamiento en esas GPUs es experimental.
- La licencia MIT no impone restricciones de uso comercial, pero el estado "abliterated" y la ausencia de filtros de seguridad recomiendan revision legal y de contenido antes de exponer el modelo a usuarios finales.
- El recuento de parametros de Hugging Face no esta verificado y no debe usarse para estimar VRAM; las cifras de memoria deben tomarse de los tamanos de fichero publicados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Cyber-Tiel-Coder-35B-A3B-MTP-ROCmFP4-STRIX_LEAN-GGUF
- Checkpoint fuente: https://huggingface.co/peculiar-ragdoll/Cyber-Tiel-Coder-35B-A3B-GGUF-MTP
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Ornith-1.5-35B-A3B-abliterated
- Release AMD Preview 1 (Super Roc): https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de compatibilidad de GPUs AMD: https://github.com/kingjones30/superroc/issues/4
