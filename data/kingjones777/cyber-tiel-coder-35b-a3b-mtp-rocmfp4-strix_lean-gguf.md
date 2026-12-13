# kingjones777/Cyber-Tiel-Coder-35B-A3B-MTP-ROCmFP4-STRIX_LEAN-GGUF

## Resumen

Cyber-Tiel-Coder-35B-A3B-MTP-ROCmFP4-STRIX_LEAN es una cuantizacion GGUF de un modelo de codigo con arquitectura de mezcla de expertos (MoE) `qwen35moe`, con 35B parametros totales y 3B activos por token. Lo publica el usuario `kingjones777` y deriva de una cadena de modelos: `ornith-ai/Ornith-1.5-35B-A3B` como base original, su version "abliterated" de `huihui-ai` y el GGUF intermedio de `peculiar-ragdoll` con cabecera MTP (Multi-Token Prediction). La licencia es MIT.

El interes del repositorio no esta en el modelo en si, sino en el empaquetado: es un GGUF unico de 18,29 GiB (4,42 bits por peso) orientado al runtime Super Roc sobre AMD Strix Halo (`gfx1151`), con un bloque MTP embebido a 8 bits (`Q8_0`) que actua como drafter especulativo sin necesidad de fichero separado. Esto permite decodificacion especulativa en hardware APU de AMD con memoria unificada, un escenario poco cubierto por los toolchains habituales.

El modelo soporta entrada de imagen mediante un `mmproj` aparte, contexto de hasta 131.072 tokens y una plantilla de chat con etiquetas think desactivables. El autor publica mediciones de throughput, aceptacion de borradores y equivalencia greedy sobre su propio stack, lo que lo convierte en una ficha mas verificable de lo habitual en repositorios de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen35moe` (MoE transformer, 40 capas de tronco + 1 bloque MTP), con `ssm_conv1d` presente en el grafo |
| Parametros totales | 35B (recuento sin verificar por el autor del repo) |
| Parametros activos | 3B (8 expertos activos de 256 enrutados por token) |
| Longitud de contexto | 131.072 tokens (configurado en el comando de servicio) |
| Tipos de cuantizacion | `Q4_0_ROCMFP4` (atencion K/V/QKV), `Q4_0_ROCMFP4_FAST` (proyecciones y expertos), `Q6_K` (`output.weight`), `Q5_K` (`token_embd.weight`), `Q8_0` (bloque MTP y `nextn.eh_proj`), `F32` (norms, routers, `ssm_conv1d`) |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | GGUF (un unico fichero de 18,29 GiB, `file_type` 106); `mmproj-BF16.gguf` separado de 0,84 GiB para vision |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE de 40 capas de tronco con 256 expertos enrutados y 8 activos por token, sobre el que se anade un bloque MTP (`blk.40`) con sus propias matrices de atencion y FFN, ademas de una proyeccion `nextn.eh_proj`. La presencia de `ssm_conv1d` en el grafo sugiere componentes de estado recurrente o hibridos en el tronco, aunque la model card no detalla su funcion. El bloque MTP se conserva a `Q8_0` para que el modelo pueda generar borradores de forma autonoma y alimentar decodificacion especulativa sin drafter externo.

No hay informacion sobre el dataset de entrenamiento, numero de tokens, composicion, ni sobre fases de RLHF o DPO. El modelo base pasa por una version "abliterated" (eliminacion de direcciones de rechazo) antes de la cuantizacion, lo que condiciona su comportamiento en dominios sensibles. La cuantizacion se realizo con `superroc-quant 0.9.1` en modo `STRIX_LEAN` sin imatrix, partiendo de un `UD-Q8_K_XL.gguf` intermedio.

## Capacidades

- Generacion de texto y codigo con modo de razonamiento desactivable (`--think off` en el ejemplo de servicio).
- Razonamiento multi-paso orientado a tareas de codigo agentico (tag `agentic-coding`).
- Tool calling / function calling: el autor reporta 7/7 llamadas correctas tanto con `tool_choice` forzado como en modo automatico.
- Decodificacion especulativa con drafter MTP embebido, con aceptacion de borradores del 80,0 % en prompts de codigo.
- Entrada de imagen (pipeline `image-text-to-text`) mediante `mmproj-BF16.gguf`.
- Multilingue limitado a ingles y chino.
- Prompt lookup y reutilizacion de cache de prompt (97,8 % de reutilizacion en conversacion de dos turnos).

## Casos de uso

- Autocompletado y generacion de codigo en local sobre APU AMD Strix Halo: el modelo cabe en memoria unificada (18,29 GiB de pesos) y alcanza 119,6 tok/s medios en generacion de codigo con el drafter MTP activo, suficiente para asistentes de edicion interactivos.
- Agentes de codigo con tool calling: las 7/7 llamadas correctas con `tool_choice` forzado y automatico permiten integrarlo en bucles de agente que invocan herramientas (ejecucion de tests, lectura de ficheros, llamadas a API) sin capa de adaptacion adicional.
- Procesamiento de repositorios con contexto largo: los 131.072 tokens de ventana y un prompt processing sostenido de ~1.770-1.860 tok/s permiten pasar ficheros completos o diffs extensos en una sola peticion.
- Analisis de capturas de pantalla o diagramas junto a codigo: con el `mmproj` cargado, el modelo acepta imagen y texto en el mismo turno, util para revisar UI, mensajes de error visuales o esquemas de arquitectura.
- Servicio local con API compatible con OpenAI: el runtime expone `--served-model-name` y endpoints compatibles, lo que facilita sustituir backends remotos en herramientas existentes.
- Pipelines de CI/CD con revision de codigo automatizada: la equivalencia greedy byte a byte entre modo especulativo y no especulativo (12/12 prompts) hace que activar el drafter no altere las salidas, lo que simplifica la reproducibilidad en entornos de integracion.
- Prototipado de asistentes conversacionales en ingles o chino con cache de prompt agresiva (97,8 % de reutilizacion), reduciendo coste de prefill en dialogos multi-turno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica mediciones de rendimiento del runtime:

| Medicion | MTP `-d 2` | MTP `-d 3` | Sin drafter |
|---|---:|---:|---:|
| Prompt processing, 1.566 tokens | 1.750,5 tok/s | 1.761,6 tok/s | 1.751,4 tok/s |
| Generacion tras ese prompt (195 tokens) | 91,6 tok/s | 88,4 tok/s | 75,8 tok/s |
| Prompt processing, 13.384 tokens | 1.815,5 tok/s | 1.836,7 tok/s | 1.860,5 tok/s |
| Generacion tras ese prompt (199 tokens) | 75,5 tok/s | 80,2 tok/s | 68,5 tok/s |
| Prompt processing, 26.821 tokens | 1.769,5 tok/s | 1.773,4 tok/s | 1.779,9 tok/s |
| Generacion tras ese prompt (228 tokens) | 79,5 tok/s | 78,8 tok/s | 63,1 tok/s |
| Codigo, 6 prompts, hasta 256 tokens, media (rango) | 119,6 tok/s (117,0-122,6) | 119,5 tok/s (115,9-125,2) | 75,7 tok/s (75,6-75,7) |
| Borradores aceptados en esos 6 prompts | 934/1.167 (80,0 %) | 1.007/1.455 (69,2 %) | 0/0 |

Medido en AMD Ryzen AI Max+ 395 (Radeon 8060S, `gfx1151`), 128 GB de memoria unificada, ROCm 7.2.4, Super Roc 0.22.8, una peticion simultanea, temperatura 0 y cache de prompt fria.

## Requisitos de hardware

- VRAM/memoria: 18,29 GiB para el fichero principal y 0,84 GiB adicionales para el `mmproj` de vision. En APU con memoria unificada se reparte entre VRAM asignada y RAM del sistema.
- Hardware de referencia: AMD Ryzen AI Max+ 395 con Radeon 8060S (`gfx1151`), 128 GB de memoria unificada, ROCm 7.2.4. El formato `ROCmFP4` esta pensado para esta familia.
- GPU recomendadas: Strix Halo (`gfx1151`) como objetivo declarado. No hay datos del autor sobre NVIDIA, ROCm en GPUs discretas ni otros backends; el formato FP4 propietario de ROCm limita la portabilidad fuera del runtime Super Roc.
- GPU de consumo: no se ha validado en ninguna tarjeta de consumo NVIDIA o AMD discreta en la informacion disponible. Con 18,29 GiB de pesos, no cabe en GPUs de 16 GB o menos sin offload.
- Despliegue: runtime Super Roc (`superroc serve`), con opciones `--speculative mtp -d 2 --min-draft-tokens 1 --prompt-lookup` o `--speculative off`. No se documenta compatibilidad con llama.cpp, vLLM, TGI u Ollama, y el formato `Q4_0_ROCMFP4` es especifico de este stack.
- Latencia y throughput: ver tabla de benchmarks; el drafter MTP `-d 2` mejora la generacion entre un 10 % y un 58 % segun escenario (de 75,8 a 91,6 tok/s en el prompt corto, de 75,7 a 119,6 tok/s en codigo).

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo base ni de sus alternativas en la informacion proporcionada, por lo que la comparacion se limita a caracteristicas estructurales.

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| Cyber-Tiel-Coder-35B-A3B-MTP (este repo) | 35B totales / 3B activos | 131.072 | MIT | GGUF ROCmFP4, runtime Super Roc |
| huihui-ai/Huihui-Ornith-1.5-35B-A3B-abliterated | 35B totales / 3B activos | no disponible | no disponible | pesos originales, base de este repo |
| ornith-ai/Ornith-1.5-35B-A3B | 35B totales / 3B activos | no disponible | no disponible | pesos originales |
| peculiar-ragdoll/Cyber-Tiel-Coder-35B-A3B-GGUF-MTP | 35B totales / 3B activos | no disponible | no disponible | GGUF Q8_K_XL con MTP, fuente de la cuantizacion |

## Limitaciones y advertencias

- Modelo derivado de un checkpoint "abliterated": se han eliminado direcciones de rechazo, por lo que puede producir contenido que otros modelos filtrarian. El autor recomienda revisar los avisos del repositorio de origen y ejecutar cargas autonomass en sandbox aislado.
- Riesgo de alucinacion no cuantificado: no hay evaluaciones de veracidad ni de sesgo publicadas.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- La cuantizacion a 4,42 bits por peso, sin imatrix, puede degradar la calidad respecto al `Q8_K_XL` de origen. El autor solo publica perplejidad sobre `long6k` (4.094 tokens puntuados), un conjunto muy reducido.
- El recuento de parametros (35B) esta marcado como no verificado por el propio autor del repositorio.
- Dependencia fuerte del runtime Super Roc y del formato `ROCmFP4`: no hay evidencia de que el fichero funcione en llama.cpp, vLLM, Ollama o GPUs NVIDIA. La portabilidad es practicamente nula fuera de Strix Halo.
- El bloque MTP a `Q8_0` y la equivalencia greedy solo se han verificado en 12 prompts; no es una garantia general de que el modo especulativo reproduzca siempre la salida no especulativa.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion de la comunidad.
- Licencia MIT declarada, pero la cadena de modelos base puede arrastrar condiciones adicionales no reflejadas en este repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Cyber-Tiel-Coder-35B-A3B-MTP-ROCmFP4-STRIX_LEAN-GGUF
- GGUF fuente con MTP: https://huggingface.co/peculiar-ragdoll/Cyber-Tiel-Coder-35B-A3B-GGUF-MTP
- Modelo base abliterated: https://huggingface.co/huihui-ai/Huihui-Ornith-1.5-35B-A3B-abliterated
- Modelo original: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Runtime Super Roc: https://github.com/kingjones30/superroc
