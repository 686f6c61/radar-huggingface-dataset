# bucks-labs/bucks-visual-qa-gemma4-e4b-v0.1

## Resumen

Bucks-VisualQA-Gemma4-E4B-v0.1 es un modelo de vision-lenguaje (image-text-to-text) desarrollado por Bucks Labs LLC, un ajuste fino (fine-tuning) del modelo base `unsloth/gemma-4-E4B-it` de Google. Su proposito es actuar como critico automatico de calidad visual (QA) sobre capturas de pantalla de interfaces de usuario y videojuegos, detectando defectos concretos como solapamientos de layout, texto recortado, compositor en blanco, colisiones de z-index, assets faltantes, estados de carga bloqueados y problemas de frame pacing.

El modelo se entrena con LoRA de 16 bits (r=16, alpha=32) sobre NVIDIA DGX Spark (GB10) con `max_soft_tokens=560`, `resize="max"` y modo JSON determinista sin razonamiento extendido (non-thinking). Su salida es un JSON estricto validado contra un esquema (`visual_qa_report.schema.json`) que incluye cajas delimitadoras normalizadas en rango 0-1000 con formato `[y1, x1, y2, x2]` y un `coder_handoff_prompt` listo para agentes de codigo autonomos.

Es relevante porque cubre un nicho poco atendido: la verificacion visual automatizada en pipelines de CI/CD y en entornos air-gapped (empresa y GovCon), con linaje Apache-2.0 de origen estadounidense y artefactos locales en SafeTensors, LoRA y GGUF Q4_K_M + BF16-mmproj que no requieren salida a la nube. El repositorio ocupa 22,5 GB e incluye pesos fusionados en 16 bits, adaptadores LoRA y cuantizaciones GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en Gemma 4 (transformer multimodal con proyector de vision) |
| Parametros totales | no disponible (el recuento de parametros del hub no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 8192 tokens (configuracion de ejemplo en `llama-server -c 8192`) |
| Tipos de cuantizacion | Q4_K_M (GGUF), BF16 (mmproj y pesos fusionados), LoRA 16-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF (Q4_K_M + BF16-mmproj), LoRA |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/gemma-4-E4B-it`, un modelo multimodal de Gemma 4 que procesa imagenes y texto. El ajuste fino se realizo con LoRA de 16 bits (`r=16`, `alpha=32`) sobre NVIDIA DGX Spark (GB10), con `max_soft_tokens=560` para el procesador de imagen y `resize="max"`. El entrenamiento se orienta a producir salidas JSON estrictas y deterministas, desactivando el modo de razonamiento extendido (`enable_thinking=False`) para evitar texto libre y garantizar que la respuesta sea parseable directamente.

La innovacion principal no es arquitectonica sino de formato y tarea: el modelo aprende a emitir un informe de QA visual con estado (`pass`/`fail`/`warning`), categorias de defecto, cajas delimitadoras normalizadas 0-1000 y un prompt de handoff para agentes de codigo. Se distribuyen adaptadores LoRA y pesos fusionados en 16 bits, ademas de una pareja GGUF Q4_K_M (lenguaje y vision en 4 bits) mas BF16-mmproj (proyector de vision en 16 bits) para inferencia local.

## Capacidades

- Generacion de texto multimodal: evaluacion de capturas de pantalla junto con telemetria JSON opcional.
- Deteccion de defectos visuales especificos: `layout_overlap`, `text_clipping`, `blank_compositor`, `z_index_collision`, `missing_asset`, `stuck_loading_state` y `frame_pacing_hitch`.
- Salida JSON estricta validada contra esquema, con estado `pass`/`fail`/`warning`.
- Localizacion de defectos mediante cajas delimitadoras normalizadas en rango 0-1000 con formato `[y1, x1, y2, x2]`.
- Generacion de `coder_handoff_prompt` para agentes de codigo autonomos y harnesses de CI.
- Modo determinista sin razonamiento extendido (non-thinking) para respuestas parseables.
- Soporte de conversacion multi-turno con rol de sistema.
- Capacidades multilingues: no disponibles (no se documentan idiomas en la model card).

## Casos de uso

- QA automatizado de interfaces de usuario: el modelo inspecciona capturas de pantalla y detecta solapamientos de layout, texto recortado y colisiones de z-index, devolviendo un JSON con estado y cajas delimitadoras que un pipeline de CI puede consumir para bloquear despliegues defectuosos.
- QA de videojuegos y HUD: evalua frames de juego y detecta estados de carga bloqueados, assets faltantes y problemas de frame pacing, con la telemetria de runtime como entrada adicional para correlacionar defectos visuales con metricas.
- Handoff a agentes de codigo: el campo `coder_handoff_prompt` del JSON permite que un agente autonomo reciba una descripcion accionable del defecto y su localizacion, reduciendo la intervencion humana en bucles de correccion.
- Verificacion en entornos air-gapped: al distribuirse en GGUF y SafeTensors locales con licencia Apache-2.0 y linaje estadounidense, encaja en despliegues empresariales y GovCon que prohiben salida a la nube.
- Inferencia en portatiles de consumo: la pareja GGUF Q4_K_M + BF16-mmproj cabe en un portatil de 16 GB (pico de 6,5 GiB en `llama-server`), lo que permite ejecutar QA visual en estaciones de desarrollo sin GPU dedicada.
- Servidor local compatible con OpenAI: `llama-server` expone una API compatible con OpenAI en `127.0.0.1:18089`, integrable en herramientas existentes que ya hablan ese protocolo.
- Revision de builds de broadcast y GovCon: la evaluacion se valida sobre frames de UI, HUD de juego, broadcast y GovCon, por lo que puede usarse como gate de calidad en esos dominios.

## Benchmarks y rendimiento

Evaluacion sobre 60 frames disjuntos no vistos (`data/eval.jsonl`), comparando el modelo base `gemma-4-E4B-it` con el ajuste fino:

| Metrica | Base `gemma-4-E4B-it` | `Bucks-VisualQA-v0.1` | Delta |
|---|---|---|---|
| Tasa de parseo JSON estricto | 0,0% | 100,0% | +100,0 pp |
| Validez estricta de esquema | 0,0% | 100,0% | +100,0 pp |
| Validez de esquema tras quitar fences | 0,0% | 100,0% | +100,0 pp |
| Coincidencia exacta de estado | 0,0% | 98,3% | +98,3 pp |
| Precision pass/fail | 0,0% | 97,5% | +97,5 pp |
| Recall pass/fail | 0,0% | 100,0% | +100,0 pp |
| F1 pass/fail | 0,0% | 98,7% | +98,7 pp |
| Micro-F1 de categoria de defecto | 0,0% | 96,7% | +96,7 pp |
| IoU medio de cajas (categorias emparejadas) | 0,000 | 0,947 | +0,947 |
| Tasa de cajas con IoU >= 0,50 | 0,0% | 100,0% | +100,0 pp |
| Latencia media (s/frame) | 25,52 s | 20,55 s | -4,97 s |

Benchmark en hardware de consumo (Apple M1 Max, 64 GB de memoria unificada, `llama.cpp 1.2.0` con Metal, `llama-server -ngl 99 -c 8192 --jinja`, GGUF Q4_K_M de 4,97 GiB + BF16-mmproj de 945,6 MiB):

| Metrica | Valor |
|---|---|
| Velocidad media de generacion | 33,52 tok/s (31,25 tok/s en localizacion de defectos; 35,80 tok/s en pass limpio) |
| Latencia media extremo a extremo | 6,17 s/frame (3,98 s en pass; 8,36 s en localizacion de defectos) |
| Memoria pico de `llama-server` (RSS) | 6,5 GiB (6.652,2 MiB) |
| Cumplimiento de esquema JSON estricto local | 100,0% (2/2) |
| IoU de cajas en el frame defectuoso | 0,917 |

| Frame | Ground truth | Prediccion | Esquema estricto | IoU | Prompt tok/s | Gen tok/s | Latencia |
|---|---|---|---|---|---|---|---|
| `eval_0001` | fail | fail | si | 0,917 | 213,82 | 31,25 | 8,361 s |
| `eval_0002` | pass | pass | si | no aplica | 244,42 | 35,80 | 3,984 s |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: alrededor de 6,5 GiB de RSS en `llama-server` con GGUF Q4_K_M + BF16-mmproj; los pesos GGUF suman aproximadamente 5,0 GB + 946 MB.
- GPU recomendadas: NVIDIA DGX Spark (GB10) para entrenamiento; Apple M1 Max con Metal para inferencia local; cualquier GPU con soporte de `llama.cpp` o `transformers` en bf16 para los pesos fusionados.
- Cabe en GPU de consumo: si, en un portatil de 16 GB de memoria; en Apple Silicon con memoria unificada de 64 GB se ha medido con holgura.
- Opciones de despliegue: `llama-server` (API compatible con OpenAI), `llama-mtmd-cli` (CLI de imagen unica), `transformers` con `Gemma4ForConditionalGeneration` en bf16 fusionado, y adaptadores LoRA.
- Latencia y throughput estimados: 33,52 tok/s de generacion y 6,17 s/frame de media en M1 Max con Q4_K_M; 20,55 s/frame de media en bf16 sobre el conjunto de evaluacion.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la informacion disponible. La unica comparacion documentada es frente al modelo base `unsloth/gemma-4-E4B-it` (ver seccion de benchmarks).

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no se documentan analisis de sesgo en la model card.
- Riesgo de alucinacion: el modelo esta ajustado para emitir JSON estricto, pero no se documentan tasas de falsos positivos o negativos fuera del conjunto de evaluacion de 60 frames.
- Limitaciones de contexto o idioma: la longitud de contexto de ejemplo es 8192 tokens; no se documentan idiomas soportados, por lo que no se garantiza el rendimiento multilingue.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base `unsloth/gemma-4-E4B-it` tiene su propia licencia que debe verificarse antes de produccion.
- Caveats para produccion: el conjunto de evaluacion es pequeno (60 frames) y los resultados en hardware de consumo se miden sobre 2 frames; el rendimiento fuera de los dominios de UI, HUD de juego, broadcast y GovCon no esta validado. El modelo no usa razonamiento extendido, lo que limita tareas que requieran cadenas de pensamiento largas fuera del formato JSON.

## Enlaces

- Hugging Face: https://huggingface.co/bucks-labs/bucks-visual-qa-gemma4-e4b-v0.1
- Modelo base: https://huggingface.co/unsloth/gemma-4-E4B-it
- Bucks Labs: https://buckslabs.com
- Resultados de busqueda web: no se han encontrado enlaces relevantes al modelo (los resultados devueltos corresponden al equipo de baloncesto Milwaukee Bucks y no guardan relacion).
