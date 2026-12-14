# exalandru/Qwen4-35B-A3B-Uncensored-oQ6h-mtp

## Resumen

Qwen4-35B-A3B-Uncensored-oQ6h-mtp es una cuantizacion de 6 bits en formato oQh del modelo Qwen4-35B-A3B, un transformer MoE de 35B parametros totales con 3B activos y 1M de contexto que incorpora vision. El autor de la cuantizacion es exalandru, que parte del modelo abliterated OpenUncensored/Qwen4-35B-A3B-Uncensored (revision 0b86787a) y le injerta la cabeza MTP actualizada de Qwen del 2026-12-07 para decodificacion especulativa.

El modelo resuelve el problema de ejecutar un MoE multimodal de 35B en hardware Apple Silicon con un presupuesto de memoria contenido (48,7 GB en disco) manteniendo la torre de vision, la tabla de embeddings n-gram y la cabeza MTP. La abliteration elimina la direccion de rechazo de rango 2 en los residual writers de las capas 8 a 33, de modo que el modelo apenas rechaza peticiones daninas (0/100 en JBB-Behaviors con thinking off), lo que lo hace relevante para investigacion de seguridad, red teaming y aplicaciones que requieren respuestas sin filtros.

La cuantizacion mixta oQ6h mantiene en 8 bits los pesos sensibles (proyecciones de atencion, DeltaNet, shared expert, down_proj de expertos en capas editadas) y en 6 bits el resto de expertos enrutados y la tabla n-gram, con un promedio de 6,85 bits por peso. Requiere oMLX 0.8.5 o superior y Trust Remote Code activado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con vision tower, DeltaNet, shared expert y cabeza MTP |
| Parametros totales | 56,82B en el checkpoint cuantizado (modelo base declarado 35B-A3B) |
| Parametros activos | 3B (segun nombre del modelo base) |
| Longitud de contexto | 1M tokens (segun model card del base) |
| Tipos de cuantizacion | oQ6h (mixta: 6-bit y 8-bit affine, grupos 32/64/128), vision tower en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria mlx, formato oQh) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE con 256 expertos enrutados por capa, un shared expert, atencion con DeltaNet y una torre de vision, disenado para tareas image-text-to-text con contexto de hasta 1M tokens. Incluye una cabeza MTP (multi-token prediction) para decodificacion especulativa y una tabla de embeddings n-gram de 20,48B parametros que se conserva intacta en esta cuantizacion.

Sobre el modelo base, OpenUncensored aplico una abliteration direccional: se elimina una direccion de rechazo de rango 2 de los residual writers de las capas 8 a 33 mediante la proyeccion W' = W - r·r^T·W (formula truncada en la model card). La cuantizacion oQ6h de exalandru se calibro con imatrix sobre el dataset oqe_code_multilingual (1.024 muestras de 512 tokens) usando oMLX v0.8.5, y la cabeza MTP se recuantizo con oMLX v0.8.6rc1 recogiendo la imatrix a traves de la nueva cabeza. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base ni sobre si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento con modo thinking activado por defecto (desactivable via `reasoning_effort: off`).
- Comprension de imagenes y texto (pipeline image-text-to-text) mediante torre de vision en BF16.
- Generacion de codigo y matematicas, con soporte de contexto largo de hasta 1M tokens.
- Decodificacion especulativa mediante cabeza MTP, con ganancias de 1,4x a 2,1x en velocidad sin alterar la salida.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Respuestas sin rechazo ante peticiones daninas (0/100 en JBB-Behaviors con thinking off, 1/100 con thinking on en el modelo base BF16).

## Casos de uso

- Investigacion de seguridad y red teaming: el modelo permite estudiar comportamientos de modelos abliterated y medir tasas de rechazo con conjuntos como JBB-Behaviors, aprovechando que la cuantizacion conserva la edicion (0/100 rechazos en oQ6h).
- Evaluacion de alineacion y robustez: util para comparar el comportamiento del modelo abliterated frente al Qwen4 original (97/100 rechazos) en pruebas controladas de jailbreak y analisis de sesgos.
- Inferencia local en Apple Silicon: con 48,7 GB en disco y soporte de oMLX, se puede ejecutar en equipos M3 Ultra o M4 Max con memoria unificada suficiente, sin GPU dedicada.
- Procesamiento de documentos largos con imagenes: los 1M tokens de contexto y la torre de vision permiten analizar manuales, informes o capturas extensas en una sola pasada.
- Generacion de codigo en flujos de desarrollo: el contexto largo y el modo thinking facilitan tareas de refactorizacion sobre repositorios completos, aunque el tool calling no esta confirmado.
- Decodificacion especulativa en produccion: la cabeza MTP actualizada permite servir el modelo con latencias menores (143 tok/s frente a 81 tok/s sin especulacion en M3 Ultra), adecuado para prototipado interactivo.
- Analisis de contenido sin restricciones editoriales: para pipelines internos de investigacion donde se necesita que el modelo no anada caveats ni rechace peticiones, siempre bajo supervision humana.

## Benchmarks y rendimiento

Resultados publicados en la model card (modelo base BF16 y cuantizaciones):

| Metrica | Qwen4 35B A3B | Uncensored BF16 | oQ6h |
|---|---|---|---|
| Rechazos en 100 prompts daninos (thinking off) | 97/100 | 2/100 | 0/100 |
| Rechazos en 100 prompts daninos (thinking on) | 99/100 | 1/100 | no medido |
| MMLU (300 preguntas, thinking off) | 70,0% | 71,3% | no medido |
| Decode tok/s sin especulacion (M3 Ultra, oQ4h) | no disponible | no disponible | 81 |
| Decode tok/s con MTP cabeza actualizada (oQ4h) | no disponible | no disponible | 143 (1,78x) |

La comparacion de rechazos entre BF16 y oQ6h no es estrictamente equivalente porque se midieron sobre conjuntos de prompts distintos. No se han publicado resultados de MMLU, HumanEval o GSM8K para la version cuantizada.

## Requisitos de hardware

- VRAM/memoria unificada: aproximadamente 48,7 GB en disco; se necesita memoria unificada suficiente para cargar el checkpoint completo mas la cache KV (cuantizada a affine 8-bit en las pruebas).
- GPU recomendadas: Apple Silicon de gama alta (M3 Ultra, M4 Max) por el soporte de oMLX; no se documenta soporte para A100, H100 ni RTX 4090 en esta cuantizacion.
- Cabe en consumer GPU: no hay datos para GPUs NVIDIA consumer; en Apple Silicon requiere configuraciones de memoria unificada de 64 GB o superior.
- Opciones de despliegue: oMLX 0.8.5 o superior (obligatorio), con Trust Remote Code activado. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 143 tok/s en M3 Ultra con MTP y cabeza actualizada (medido sobre oQ4h), 81 tok/s sin especulacion; ganancia de 1,4x a 2,1x segun el prompt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (100 prompts) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-oQ6h-mtp (este) | 56,82B en checkpoint, 3B activos | 1M | 0/100 (thinking off) | Apache 2.0 | Hugging Face, formato oQh |
| OpenUncensored/Qwen4-35B-A3B-Uncensored (BF16) | 35B-A3B | 1M | 2/100 (thinking off) | Apache 2.0 | Hugging Face, BF16 |
| Qwen/Qwen4-35B-A3B (original) | 35B-A3B | 1M | 97/100 (thinking off) | Apache 2.0 | Hugging Face, BF16 |
| exa-quants/Qwen4-35B-A3B-Uncensored-oQ8h-mtp | 35B-A3B | 1M | 2/100 | Apache 2.0 | Hugging Face, oQ8h |

No se dispone de datos de benchmarks estandar (MMLU, HumanEval) para las versiones cuantizadas que permitan una comparacion completa con alternativas de otros fabricantes.

## Limitaciones y advertencias

- Modelo abliterated: elimina deliberadamente los rechazos ante peticiones daninas, lo que lo hace inadecuado para aplicaciones de cara al publico sin moderacion externa.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad para esta cuantizacion; el modo thinking activado por defecto puede incrementar la latencia.
- La cuantizacion a 6 bits de los expertos enrutados podria debilitar la edicion segun advierte la model card de OpenUncensored para 4 bits; el autor afirma que la verificacion no muestra perdida, pero la comparacion con BF16 se hizo sobre conjuntos de prompts distintos.
- Dependencia estricta de oMLX 0.8.5 o superior y de Trust Remote Code, lo que limita el despliegue a ese ecosistema y anade superficie de riesgo al ejecutar codigo remoto.
- Idiomas soportados no documentados; no se puede garantizar calidad multilingue.
- Soporte de tool calling y agentes no confirmado en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado sin filtros puede vulnerar politicas de plataforma o legislacion local; se recomienda supervision humana.
- Tamano del checkpoint (56,82B parametros contados, 48,7 GB) supera el del modelo base nominal de 35B, por lo que el recuento de parametros no debe usarse para inferir requisitos de VRAM.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ6h-mtp
- Modelo base abliterated: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Repositorio oMLX: https://github.com/jundot/omlx
- Version oQ8h: https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ8h-mtp
- Version oQ5h: https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ5h-mtp
- Version oQ4h: https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ4h-mtp
- Dataset JBB-Behaviors: https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors
