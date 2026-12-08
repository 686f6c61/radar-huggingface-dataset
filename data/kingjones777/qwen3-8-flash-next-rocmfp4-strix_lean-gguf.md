# kingjones777/Qwen3.8-Flash-Next-ROCmFP4-STRIX_LEAN-GGUF

## Resumen

Qwen3.8-Flash-Next es un modelo de lenguaje de gran escala desarrollado por el equipo Qwen (Alibaba). Esta ficha concreta no es el modelo original, sino una cuantizacion comunitaria en formato GGUF publicada por el usuario kingjones777 bajo el identificador `Qwen3.8-Flash-Next-ROCmFP4-STRIX_LEAN-GGUF`. La particularidad tecnica es que emplea el tipo de tensor ROCmFP4, un formato de cuantizacion de 4 bits optimizado para GPUs integradas AMD con arquitectura gfx1151 (familia Strix Halo, Ryzen AI Max+ 395), y requiere una bifurcacion especifica de llama.cpp que combine la arquitectura `qwen4exp` con los tipos ROCmFP4.

El modelo base cuenta con 176.943.899.520 parametros totales (aproximadamente 177 mil millones), lo que lo situa en la categoria de modelos densos de gran tamano. El repositorio ocupa 105,8 GB y esta dividido en varios shards. La cuantizacion a 4 bits reduce el peso en memoria de forma sustancial respecto a los pesos originales, lo que permite ejecutarlo en un sistema con memoria unificada de gran capacidad como el Ryzen AI Max+ 395.

La relevancia de esta publicacion es doble: por un lado, demuestra la viabilidad de ejecutar modelos de ~177B parametros en hardware consumer de gama alta con GPU integrada; por otro, documenta de forma detallada el uso de decodificacion especulativa mediante cabezas MTP (multi-token prediction), con incrementos medidos de hasta el 34 % en cargas de razonamiento. Es una ficha de referencia para quien quiera reproducir el despliegue en hardware AMD Strix Halo, no para quien busque el modelo original en precision completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, arquitectura `qwen4exp` (según el fork de llama.cpp requerido) |
| Parametros totales | 176.943.899.520 (~177B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Hasta 128K verificado con `draft-mtp` y el parche de checkpoint; el ejemplo de servidor usa 32.768 tokens |
| Tipos de cuantizacion | ROCmFP4 (4 bits, tipo de tensor propio del fork ROCmFPX); cabezas MTP disponibles en Q8_0, Q6_K y Q4 |
| Idiomas soportados | No disponible |
| Licencia | qwen-community-1.0 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | GGUF (multi-shard, llama.cpp) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la composicion del dataset de entrenamiento ni las fases de alineacion (RLHF/DPO) del modelo base Qwen3.8-Flash-Next. Lo que si se documenta es la arquitectura de inferencia: se trata de un transformer denso identificado internamente como `qwen4exp`, que requiere soporte especifico en llama.cpp. El modelo incorpora cabezas MTP (multi-token prediction) para decodificacion especulativa, publicadas por separado en el repositorio `Qwen3.8-Flash-Next-MTP-Heads-GGUF`.

La innovacion tecnica central de esta ficha es la cuantizacion ROCmFP4, un tipo de tensor de 4 bits implementado en la bifurcacion ROCmFPX de llama.cpp, orientado a las instrucciones matriciales de las GPUs AMD gfx1151. El autor documenta un fallo en el combinador del grafo MTP original (promediaba las corrientes de hiperconexion), que limitaba la aceptacion de borradores a ~0,36; el parche `qwen4exp-mtp-graph.patch` lo corrige y eleva la aceptacion hasta 0,945 en cargas de razonamiento. Tambien se incluye un parche de checkpoint (`qwen4exp-qsa-checkpoint-fix.patch`) necesario para el funcionamiento correcto del contexto largo.

## Capacidades

- Generacion de texto conversacional multi-turno, con soporte de plantilla Jinja (`--jinja`).
- Razonamiento y cadenas de pensamiento extensas (la carga "reasoning" es la que mejor se beneficia de la decodificacion especulativa).
- Generacion de codigo, con rendimiento medido en el banco de pruebas del autor.
- Salida estructurada en JSON.
- Resumen de documentos largos, con contexto verificado hasta 128K tokens.
- Decodificacion especulativa mediante cabezas MTP externas, con verificacion completa por parte del modelo principal (la salida no cambia).
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Vision y audio: no disponible en la informacion proporcionada.

## Casos de uso

- Razonamiento asistido en local: el modelo puede ejecutar tareas de analisis y deduccion multi-paso en un equipo de sobremesa con Ryzen AI Max+ 395, sin depender de la nube, gracias a la cuantizacion ROCmFP4 que reduce el peso a un tamano manejable en memoria unificada.
- Generacion de codigo en flujos de desarrollo: con `--spec-draft-n-max 1` el rendimiento medido en cargas de codigo sube un 11 % (26,80 tok/s frente a 24,09 tok/s), lo que lo hace util para autocompletado y generacion de fragmentos en un IDE local.
- Produccion de JSON estructurado: el modelo mantiene una tasa de aceptacion de borradores de 0,758 en salida JSON con `n-max 1`, adecuado para pipelines que necesitan respuestas parseables y de baja latencia.
- Resumen de documentacion extensa: con contexto verificado hasta 128K tokens, puede procesar contratos, informes tecnicos o expedientes completos en una sola pasada.
- Despliegue de servidor compatible con la API de OpenAI: el ejemplo documentado usa `llama-server`, lo que permite integrarlo en herramientas que esperan un endpoint compatible.
- Investigacion en cuantizacion de 4 bits: sirve como banco de pruebas reproducible para medir el impacto de ROCmFP4 y de la decodificacion especulativa MTP en hardware AMD integrado.
- Evaluacion de hardware Strix Halo: los datos de rendimiento (23-32 tok/s según carga) permiten comparar el rendimiento real de gfx1151 frente a GPUs discretas en cargas de modelos de ~177B.

## Benchmarks y rendimiento

Los datos disponibles son de rendimiento de inferencia (tok/s), no de calidad en benchmarks academicos. No se han publicado resultados de MMLU, HumanEval, GSM8K ni similares en la informacion disponible.

Mediciones del autor en gfx1151 / ROCm 7.2.4, 2026-09-17, mediana de 3 ejecuciones, greedy, `cache_prompt:false`, 256 tokens generados, `-c 2048`, cabeza Q8_0:

| Carga | Sin borrador (tok/s) | `n-max 4` (tok/s) | `n-max 1` (tok/s) | Aceptacion `n-max 1` |
|---|---|---|---|---|
| Razonamiento | 23,91 | 30,94 (+29 %) | 31,94 (+34 %) | 0,945 |
| Salida JSON | 23,99 | 28,31 (+18 %) | 27,24 (+14 %) | 0,758 |
| Codigo | 24,09 | 21,56 (−10 %) | 26,80 (+11 %) | 0,711 |
| Resumen de documento largo | 23,80 | 20,36 (−14 %) | 24,14 (+1 %) | 0,641 |

Conclusion documentada: `--spec-draft-n-max 1` no pierde en ninguna carga; `n-max 4` solo compensa cuando la aceptacion es alta y penaliza en codigo y documentos largos. La cifra inicial de +27,7 % corresponde a un unico prompt de tipo razonamiento y no es universal.

## Requisitos de hardware

- VRAM/memoria: el repositorio completo ocupa 105,8 GB; se necesita un sistema con memoria unificada de al menos ese orden (el Ryzen AI Max+ 395 admite configuraciones de 128 GB).
- GPU objetivo: AMD Radeon 8060S integrada en Ryzen AI Max+ 395, arquitectura gfx1151 (Strix Halo). No hay VRAM discreta; la GPU direcciona memoria unificada.
- GPU discretas: no disponible; el autor advierte explicitamente que todas las cifras son de GPU integrada y no son comparables con GPUs discretas.
- Software obligatorio: fork `kingjones30/ROCmFPX` de llama.cpp con `-DGGML_HIP=ON -DGPU_TARGETS=gfx1151`; el llama.cpp estandar no carga estos ficheros.
- Parches requeridos: `qwen4exp-qsa-checkpoint-fix.patch` siempre; `qwen4exp-mtp-graph.patch` para usar `--spec-type draft-mtp`.
- Cabezas MTP: repositorio separado `Qwen3.8-Flash-Next-MTP-Heads-GGUF`; la cabeza Q8_0 es la unica medida.
- Opciones de despliegue: `llama-server` del fork ROCmFPX; tambien Super ROC 0.22.7 o superior (sin mediciones propias de estos tres ficheros).
- Throughput medido: 23-32 tok/s segun carga y configuracion de decodificacion especulativa.
- Configuracion recomendada: `-ngl 999 -fa on -np 1 -c 32768 --jinja`, con `-np 1` obligatorio al usar `draft-mtp`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next (original) | ~177B | No disponible | safetensors | qwen-community-1.0 | Pesos completos; requiere hardware de centro de datos |
| Esta ficha (ROCmFP4 STRIX_LEAN GGUF) | ~177B | 128K verificado | GGUF ROCmFP4 | qwen-community-1.0 | Optimizado para gfx1151; 105,8 GB; 23-32 tok/s |
| Otras cuantizaciones GGUF de Flash-Next | ~177B | No disponible | GGUF estandar | qwen-community-1.0 | Cargables en llama.cpp estandar; sin ROCmFP4 ni grafo MTP corregido |

No se dispone de datos de benchmarks de calidad que permitan comparar el rendimiento cognitivo con alternativas de la misma categoria.

## Limitaciones y advertencias

- El llama.cpp estandar no carga estos ficheros: es imprescindible compilar el fork ROCmFPX con los parches indicados.
- El parche MTP anterior aplicaba sin errores pero no compilaba (`'graph_mtp' was not declared in this scope`); hay que descargar la version del 2026-09-17.
- Las cifras de rendimiento son exclusivas de una GPU integrada AMD gfx1151 con memoria unificada; extrapolarlas a GPUs discretas es incorrecto.
- Los tres ficheros de este repositorio no han sido medidos con Super ROC; las cifras de Super ROC corresponden a otros ficheros de la familia.
- Las cabezas MTP Q6_K y Q4 no han sido evaluadas; solo la Q8_0 tiene mediciones.
- La decodificacion especulativa con `n-max 4` degrada el rendimiento en codigo (−10 %) y documentos largos (−14 %).
- MTP reduce la velocidad de prefill, ya que la cabeza de borrador procesa tambien el prompt.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible, pero aplicables a cualquier modelo de lenguaje; conviene validacion en produccion.
- Idiomas soportados: no disponibles, lo que impide garantizar calidad multilingue.
- Licencia qwen-community-1.0: conviene revisar las condiciones de uso comercial antes de desplegar en produccion.
- El autor advierte de un fallo en Super ROC anterior a 0.22.6 que podia calcular mal parte del prompt con uso concurrente de la GPU; usar 0.22.7 o superior.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Qwen3.8-Flash-Next-ROCmFP4-STRIX_LEAN-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Cabezas MTP: https://huggingface.co/kingjones777/Qwen3.8-Flash-Next-MTP-Heads-GGUF
- Fork llama.cpp ROCmFPX: https://github.com/kingjones30/ROCmFPX
- ROCmFPX original: https://github.com/charlie12345/ROCmFPX
- Super ROC: https://github.com/kingjones30/superroc
- Fichas de modelos de Super ROC: https://github.com/kingjones30/superroc#models
