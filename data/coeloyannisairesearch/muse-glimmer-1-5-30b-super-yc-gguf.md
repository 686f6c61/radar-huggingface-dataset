# Coeloyannisairesearch/Muse-Glimmer-1.5-30B-Super-YC-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Super-YC-GGUF es una cuantizacion GGUF del modelo base meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario Coeloyannisairesearch. Se trata de un empaquetado orientado a inferencia local en Apple Silicon (concretamente un MacBook Pro M5 de 24 GB de memoria unificada), con dos variantes de pesos (17G y 15G) y un drafter opcional de decodificacion especulativa denominado DFlash2 (1,41 GiB). El modelo base cuenta con 27.854.794.240 parametros en los metadatos del Hub, aunque las builds cuantizadas reducen el peso en disco a 14,37 GiB (17G) y 12,34 GiB (15G).

La relevancia de esta ficha radica en que documenta un flujo completo de despliegue local con llama.cpp sobre Metal, con mediciones de velocidad y precision en un entorno de memoria restringida (24 GB). El autor reporta 19,0 tokens/s en codigo con el par 17G + drafter frente a 8,1 tokens/s sin drafter, y resultados de 95,1% en HumanEval+ (156/164), 90,0% en MMLU-Pro (54/60) y 89,8% en BFCL (359/400). La licencia declarada es Apache 2.0 y el unico idioma soportado es ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer; no se detalla en la informacion proporcionada) |
| Parametros totales | 27.854.794.240 (metadatos del Hub); builds cuantizadas 17G y 15G |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 65.536 tokens en las configuraciones de ejemplo (`-c 65536`) |
| Tipos de cuantizacion | GGUF cuantizado; builds propietarias 17G y 15G; KV cache `q8_0`; comparativa con Unsloth `UD-Q3_K_XL` y `Q4_K_M` |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base meta-models/Muse-Glimmer-1.5-30B: no se especifica si es un transformer denso, MoE o hibrido, ni el numero de capas, dimensiones de atencion o tipo de atencion. Tampoco se documenta el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF, DPO o similar. Lo unico que se indica es que existe una variante asistente (meta-models/Muse-Glimmer-1.5-30B-assistant) y que el modelo soporta un parametro de esfuerzo de razonamiento (`reasoning_effort`) con valores al menos `xhigh` y `medium`, lo que sugiere un modo de razonamiento extendido con etiquetas think.

La innovacion tecnica destacable de este repositorio no esta en el modelo base sino en el empaquetado: se incluye un drafter DFlash2 de 1,41 GiB para decodificacion especulativa con llama.cpp (`--spec-type draft-dflash --spec-draft-n-max 7`). El drafter propone tokens que el modelo principal verifica, y puede reutilizarse con ambas builds (17G y 15G). El autor reporta que este mecanismo casi duplica el throughput en su hardware de prueba, pasando de 8,1 a 19,0 tokens/s en codigo con esfuerzo `xhigh`, y de 20,9 a 26,0 tokens/s en prosa con esfuerzo `medium`.

## Capacidades

- Generacion de texto conversacional en ingles, con plantilla de chat compatible con `--jinja`.
- Razonamiento extendido configurable mediante `reasoning_effort` (`xhigh` y `medium` documentados), con etiquetas think.
- Generacion de codigo: el autor reporta 95,1% en HumanEval+ (156/164) con la build 17G + drafter en esfuerzo `xhigh`.
- Razonamiento de conocimiento general: 90,0% en MMLU-Pro sobre un subconjunto de 60 preguntas.
- Tool calling y function calling: 89,8% en BFCL (`parallel` + `parallel_multiple`, 400 tareas, presupuesto de pensamiento de 2.048 tokens).
- Soporte de decodificacion especulativa mediante drafter DFlash2 integrado en llama.cpp.
- Capacidades multilingues: limitadas al ingles segun el campo `language`.
- No se documentan capacidades de vision, audio ni multimodalidad.

## Casos de uso

- Asistencia de programacion local en portatiles Apple Silicon: el par 17G + drafter alcanza 19,0 tokens/s en prompts de codigo con esfuerzo `xhigh` y 23,0 tokens/s con `medium`, lo que permite usar el modelo como copiloto interactivo sin conexion a la nube en un Mac de 24 GB.
- Agentes con tool calling en entornos con memoria limitada: el resultado de 89,8% en BFCL (400 tareas) indica que el modelo puede orquestar llamadas a funciones en paralelo, adecuado para agentes locales que consultan APIs o ejecutan herramientas.
- Razonamiento de conocimiento general en estaciones de trabajo: 90,0% en MMLU-Pro (subconjunto de 60 preguntas) lo hace util para tareas de preguntas y respuestas tecnicas donde no se requiere acceso a internet.
- Evaluacion y benchmarking reproducible: el repositorio documenta comandos exactos de llama-server, version de llama.cpp (b13465), parametros de muestreo (`temp 1.0`, `top-p 0.95`, `top-k 64`) y tamanos de batch, lo que facilita replicar las mediciones en otros equipos.
- Prototipado de pipelines de decodificacion especulativa: el drafter DFlash2 reutilizable permite experimentar con `--spec-draft-n-max` y comparar configuraciones (17G vs 15G, `xhigh` vs `medium`) sin cambiar de modelo base.
- Despliegue en entornos con 16 GB de VRAM o memoria unificada: el autor sugiere empezar con la build 15G sola (12,34 GiB en disco, 13.574 MiB de memoria a 65k de contexto en el Mac de prueba) para presupuestos ajustados, aunque advierte que no ha medido VRAM en CUDA ni ROCm.
- Servidor local compatible con endpoints: el tag `endpoints_compatible` y el uso de llama-server con `--host 127.0.0.1 --port 8080` permiten exponer el modelo como API local para integraciones con clientes OpenAI-compatibles.

## Benchmarks y rendimiento

Resultados reportados por el autor en un MacBook Pro M5 de 24 GB, llama.cpp b13465, contexto de 65k, KV cache `q8_0`, `-b 512 -ub 512`, `n=7`. Las columnas de velocidad son sondas de un solo prompt en tokens/s; `pp4000` usa aproximadamente 4.000 tokens de entrada.

| Modelo + drafter | Disco | Mem @ 65k | pp4000 | Code | Tool | Prose | Code PPL | Wiki2 PPL | HE+ 164 | MMLU-Pro 60 | BFCL 400 | LCB-60 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Super-YC 17G + M5-Prime (`xhigh`) | 15,78 GiB | 17.391 MiB | 148,8 | 19,0 | 18,3 | 20,9 | 1,6299 | 7,8849 | 156/164 (95,1%) | 54/60 (90,0%) | 359/400 (89,8%) | en ejecucion |
| Super-YC 17G + M5-Prime (`medium`) | 15,78 GiB | 17.391 MiB | - | 23,0 | 24,1 | 26,0 | 1,6299 | 7,8849 | en cola | - | - | - |
| Super-YC 15G + M5-Prime (`xhigh`) | 13,75 GiB | 15.311 MiB | 136,4 | 21,0 | 19,6 | 20,4 | 1,7214 | 8,0706 | - | - | - | - |
| Super-YC 17G solo | 14,37 GiB | 15.654 MiB | 160,7 | 8,1 | 8,0 | 8,0 | 1,6299 | 7,8849 | - | - | - | - |
| Super-YC 15G solo | 12,34 GiB | 13.574 MiB | 157,3 | 9,3 | 9,4 | 9,5 | 1,7214 | 8,0706 | - | - | - | - |
| Unsloth `UD-Q3_K_XL` + Unsloth `Q4_K_M` | 14,90 GiB | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Los datos de `LCB-60` (LiveCodeBench) y de la fila de Unsloth estan incompletos en la informacion proporcionada. No se han publicado resultados de benchmarks adicionales fuera de los anteriores.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 17.391 MiB con 17G + drafter a 65k de contexto; 15.311 MiB con 15G + drafter; 15.654 MiB con 17G solo; 13.574 MiB con 15G solo (mediciones en Mac M5 de 24 GB).
- GPU recomendadas: Apple Silicon con Metal (probado en M5 de 24 GB). El autor no ha medido VRAM en CUDA ni ROCm, por lo que no puede confirmar compatibilidad con GPUs NVIDIA o AMD concretas.
- Cabe en consumer GPU: si, en un Mac con 24 GB de memoria unificada. Para GPUs de 16 GB, el autor sugiere empezar con la build 15G sola, pero advierte que las mediciones de Mac no predicen si cabra en 16 GB de VRAM.
- Opciones de despliegue: llama.cpp b13465 con Metal (`llama-server`), con soporte de decodificacion especulativa DFlash (`--spec-type draft-dflash --spec-draft-n-max 7`), flash attention (`-fa on`), KV cache `q8_0` y plantilla Jinja (`--jinja`). El tag `endpoints_compatible` sugiere compatibilidad con clientes de API estandar.
- Latencia y throughput estimados: 8,1 tokens/s en codigo sin drafter (17G solo) frente a 19,0 tokens/s con drafter en `xhigh` y 23,0 tokens/s en `medium`; 20,9 tokens/s en prosa con `xhigh` y 26,0 tokens/s con `medium`; prefill de 148,8 tokens/s en `pp4000` con 17G + drafter.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Super-YC 17G + M5-Prime (`xhigh`) | 27,85B (base) | 65.536 | HE+ 95,1%, MMLU-Pro 90,0%, BFCL 89,8% | Apache 2.0 | GGUF en Hugging Face |
| Super-YC 15G + M5-Prime (`xhigh`) | 27,85B (base) | 65.536 | PPL code 1,7214, PPL Wiki2 8,0706; sin HE+/MMLU-Pro/BFCL reportados | Apache 2.0 | GGUF en Hugging Face |
| Unsloth `UD-Q3_K_XL` + Unsloth `Q4_K_M` | no disponible | no disponible | no disponible | no disponible | GGUF en Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B (base) | 27,85B | no disponible | no disponible | Apache 2.0 (segun este repo) | pesos originales en Hugging Face |

La comparativa con modelos de otros fabricantes del mismo tamano (por ejemplo, familias de 30B densos) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de ingles (`language: en`); no se garantiza calidad en castellano ni en otros idiomas.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al ser un modelo base de origen no detallado, se recomienda evaluacion propia antes de uso en produccion.
- Riesgo de alucinacion: no se reportan tasas de alucinacion; los benchmarks de MMLU-Pro (54/60) y BFCL (359/400) indican errores residuales del 10% y 10,2% respectivamente en esas tareas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base es de meta-models y la informacion proporcionada no incluye los terminos del modelo base original; conviene verificar la licencia del repositorio meta-models/Muse-Glimmer-1.5-30B antes de uso comercial.
- Caveat de cuantizacion: las builds 17G y 15G son cuantizaciones propietarias del autor; los resultados de precision solo se reportan para 17G + drafter en `xhigh`, no para 15G ni para `medium`.
- Caveat de hardware: las mediciones de VRAM y velocidad son exclusivas de Apple Silicon (Mac M5, 24 GB); no hay datos de CUDA ni ROCm, y el autor advierte explicitamente que no puede predecir el ajuste en 16 GB de VRAM.
- Caveat de reproducibilidad: los benchmarks usan subconjuntos reducidos (MMLU-Pro con 60 preguntas, BFCL con 400 tareas) y sondas de un solo prompt para velocidad, por lo que no equivalen a evaluaciones completas de los conjuntos originales.
- Estado de benchmarks: `LCB-60` figura como "en ejecucion" y las filas de `medium` y 15G tienen celdas vacias o "en cola"; los datos estan incompletos en el momento de la consulta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Coeloyannisairesearch/Muse-Glimmer-1.5-30B-Super-YC-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo base asistente: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Release de llama.cpp b13465: https://github.com/ggml-org/llama.cpp/releases/tag/b13465
- Archivos GGUF referenciados en la model card: `./Super-YC-Glimmer-1.5-17G.gguf`, `./Super-YC-Glimmer-1.5-15G.gguf`, `./dflash-Super-YC-M5-Prime.gguf` (dentro del repositorio de Hugging Face)
