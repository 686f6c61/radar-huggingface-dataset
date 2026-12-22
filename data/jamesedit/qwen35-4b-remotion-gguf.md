# jamesedit/qwen35-4b-remotion-GGUF

## Resumen

`jamesedit/qwen35-4b-remotion-GGUF` es un ajuste fino (fine-tuning) del modelo base `Qwen/Qwen3.5-4B` especializado en la generacion de componentes Remotion en TypeScript/TSX y en tareas de agente de programacion con tool calling, con soporte bilingue ingles-tailandes. Lo desarrolla el usuario `jamesedit` y se distribuye en formato GGUF cuantizado Q4_K_M (2,62 GiB) junto con un proyector de vision `mmproj` en F16 y la cabeza de decodificacion especulativa MTP completa de 15 tensores (`blk.32.*`).

El modelo resuelve un problema concreto: disponer de un asistente de codigo ligero (4.326.350.848 parametros) que genere `.tsx` de Remotion sin bucles de repeticion y que responda en tailandes cuando se le pide, manteniendo la capacidad multimodal del modelo base. Es relevante porque cabe en GPU de consumo de 6 GB de VRAM con contexto de 16384 tokens y ofrece decodificacion especulativa MTP, lo que reduce el tiempo de generacion.

El ajuste se realizo con LoRA en `bf16` sobre Colab A100 40 GB con `MAX_LEN=8192`, usando trayectorias verificadas de `Qwen4-35B-A3B`, y se evaluo con un barrido de mezcla de checkpoints sobre dos curvas de validacion independientes antes de una evaluacion en vivo de 31 prompts.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen3.5, arquitectura GGUF `qwen35`), 33 bloques, con cabeza MTP de decodificacion especulativa (`nextn_predict_layers = 1`) y proyector de vision `qwen3vl_merger` |
| Parametros totales | 4.326.350.848 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16384 tokens recomendados en la model card; entrenado con `MAX_LEN=8192` |
| Tipos de cuantizacion | Q4_K_M para el modelo principal (2,62 GiB); F16 para el `mmproj` de vision (641 MiB) |
| Idiomas soportados | Ingles (en) y tailandes (th) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (393 tensores en el modelo de texto; 298 tensores de vision en el `mmproj`) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-4B`, un transformer multimodal de 4.326.350.848 parametros con capacidad de vision (pipeline `image-text-to-text`). El GGUF principal contiene 393 tensores e incluye la cabeza MTP completa de 15 tensores (`blk.32.*`) para decodificacion especulativa, lo que permite acelerar la generacion en llama.cpp. El proyector de vision se distribuye por separado (`mmproj-qwen35-remotion-f16.gguf`, 298 tensores, arquitectura `qwen3vl_merger`) y se carga con `--mmproj`.

El entrenamiento se realizo con LoRA en `bf16` sobre una A100 de 40 GB en Colab, con `MAX_LEN=8192`, a partir de trayectorias verificadas de `Qwen4-35B-A3B`. La seleccion de checkpoint se hizo mediante un barrido de mezcla de LoRA sobre dos curvas de validacion independientes: `val_v2` (codigo general y Remotion) y una validacion Held-Out Grade A con 0 % de solapamiento. `R6-epoch2` (α = 0,0) obtuvo la menor perdida en ambas curvas (0,88373 en `val_v2` y 0,51558 en Held-Out Grade A), frente a Stage 2 Cooldown (0,89393 / 0,54801) y Epoch 3 (0,91514 / 0,56338), lo que indica sobreajuste en esas etapas. Los GGUF pasaron 23/23 comprobaciones estructurales con `verify_gguf.py`.

## Capacidades

- Generacion de codigo TypeScript/TSX, especificamente componentes Remotion.
- Tool calling y function calling en flujos de agente de programacion (OpenCode).
- Razonamiento multi-paso y refactorizacion multi-archivo (hasta 5 pasos en la tarea `h05`).
- Generacion de pruebas y desarrollo guiado por pruebas en Python (TDD, tarea `h04`).
- Generacion precisa de `git diff` (tarea `h06`).
- Capacidad multimodal de imagen a texto mediante el `mmproj` opcional.
- Conversacion bilingue ingles-tailandes: 100 % de respuestas en tailandes en prompts tailandeses de edicion, escritura, git y TDD; ingles sin fugas de tailandes/CJK en 14/15 tareas.
- Modo de razonamiento desactivable (`enable_thinking: false` recomendado en la configuracion de inferencia).
- Decodificacion especulativa mediante la cabeza MTP de 15 tensores.

## Casos de uso

- Generacion de componentes Remotion en produccion: el modelo produce `.tsx` con cierre de bloques y `export` correctos (puntuacion 0,867 en Preset B, `closes` 0,60, `exports` 1,00) y sin bucles de repeticion (0/5), lo que lo hace adecuado para pipelines de generacion de video programatico.
- Agente de programacion en local con OpenCode: soporta tool calling y resolvio 13/14 tareas OpenCode y 11/12 tareas duras, por lo que puede integrarse en flujos de edicion de repositorio con herramientas.
- Desarrollo guiado por pruebas en Python: pasa la tarea `h04` de TDD, util para generar tests y codigo que los satisfaga en un flujo automatizado.
- Refactorizacion multi-archivo: completa la tarea `h05` en 5 pasos (frente a 11 de la version anterior), adecuado para cambios acotados en varios ficheros de un proyecto TypeScript.
- Revision de cambios y generacion de `git diff`: produce diffs precisos (tarea `h06`), util para automatizar resumenes de cambios o parches en CI/CD.
- Asistencia bilingue para equipos tailandeses: responde en tailandes en el 100 % de los prompts en ese idioma, adecuado para soporte de desarrollo a equipos que trabajan en ingles y tailandes.
- Analisis de imagenes en contexto de codigo: con el `mmproj` cargado puede procesar capturas de interfaz o diagramas junto con texto, util para explicar errores visuales o disenos de componentes.
- Despliegue en portatiles con GPU de 6 GB: con Q4_K_M y contexto de 16384 cabe en una RTX 4050 de 6 GB, lo que permite usarlo como asistente local sin servidor.

## Benchmarks y rendimiento

Evaluacion en vivo en RTX 4050 de 6 GB con Q4_K_M y MTP de 15 tensores.

Generacion de 5 `.tsx` de Remotion en held-out (Preset B: `temp=0.3`, `top_p=0.8`, `top_k=20`, `presence_penalty=1.2`, `repeat_penalty=1.05`):

| Modelo | Puntuacion global | `closes` | `exports` | `no_loop` | Tiempo total | Tokens totales |
|---|---:|---:|---:|---:|---:|---:|
| Round 5 (anterior) | 0,867 | 0,60 | 1,00 | 1,00 (0/5 bucles) | 60,3 s | 3.702 |
| R6-soup (0,35/0,65) | 0,733 | 0,40 | 1,00 | 0,80 (1/5 bucles) | 77,0 s | 6.371 |
| R6-epoch2 (este modelo) | 0,867 | 0,60 | 1,00 | 1,00 (0/5 bucles) | 48,5 s (-20 %) | 3.017 |

Comparativa completa de 31 prompts (tool use de OpenCode y TSX de Remotion):

| Modelo | OpenCode 14 tareas | 12 tareas duras | Total OpenCode | TSX Greedy | TSX Preset B | Python TDD (`h04`) | Git Diff (`h06`) |
|---|---:|---:|---:|---:|---:|---|---|
| Round 5 | 14/14 (141,2 s) | 11/12 (175,2 s) | 25/26 | 0,733 (95,7 s) | 0,867 (60,3 s) | Correcto | Alucinado |
| R6-soup (0,35/0,65) | 14/14 (150,8 s) | 11/12 (293,4 s) | 25/26 | 0,600 (94,8 s) | 0,733 (77,0 s) | Timeout | Preciso |
| R6-epoch2 (este modelo) | 13/14 (156,5 s) | 11/12 (279,8 s) | 24/26 | 0,733 (67,0 s) | 0,867 (48,5 s) | Correcto | Preciso |

Calidad de respuesta bilingue: 100 % de respuestas en tailandes en los prompts `t07`, `t09`, `h01`, `h02`, `h04`, `h06`, `h09` y `h10`; ingles en 14/15 tareas sin fugas de tailandes/CJK (solo `h12_web_2step` devolvio vacio tras `webfetch`). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,62 GiB para el GGUF Q4_K_M; 641 MiB adicionales si se carga el `mmproj` de vision en F16. Con contexto de 16384 tokens cabe comodamente en 6 GB de VRAM segun la model card.
- GPU recomendadas: el modelo fue evaluado en una RTX 4050 de 6 GB. Cualquier GPU con 6 GB o mas de VRAM es suficiente; en A100 o H100 se puede descargar por completo en GPU con `-ngl 99`.
- Cabe en GPU de consumo: si, en tarjetas de 6 GB en adelante (RTX 4050, RTX 3060, RTX 4060, RTX 4090, etc.).
- Opciones de despliegue: llama.cpp (`llama-server`), LM Studio, y cualquier runtime compatible con GGUF. La model card proporciona un arranque con `llama-server -m qwen35-4b-remotion-Q4_K_M.gguf --mmproj mmproj-qwen35-remotion-f16.gguf -c 16384 -ngl 99 -fa on --jinja --port 1235`.
- Latencia y throughput: en RTX 4050 de 6 GB, 3.017 tokens generados en 48,5 s en la tarea de 5 `.tsx` de Remotion (Preset B), aproximadamente 62 tokens/s en ese escenario con MTP activado. No se dispone de datos de latencia por token en otros escenarios.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jamesedit/qwen35-4b-remotion-GGUF` (este) | 4.326.350.848 | 16384 recomendado (entrenado a 8192) | OpenCode 24/26; TSX Preset B 0,867 en 48,5 s | Apache 2.0 | Hugging Face, GGUF |
| `jamesedit/qwen35-4b-opencode-agent-GGUF` (R6-soup) | 4.326.350.848 (mismo base) | no disponible (mismo base) | OpenCode 25/26; TSX Preset B 0,733 en 77,0 s | Apache 2.0 | Hugging Face, GGUF |
| Round 5 (version anterior del mismo ajuste) | 4.326.350.848 (mismo base) | no disponible | OpenCode 25/26; TSX Preset B 0,867 en 60,3 s; git diff alucinado | Apache 2.0 | No disponible como repo independiente en la informacion proporcionada |
| `Qwen/Qwen3.5-4B` (modelo base) | 4.326.350.848 | no disponible | Especializacion en Remotion y tailandes no aplica al base | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- En tool use de OpenCode, el modelo puede buscar en exceso simbolos inexistentes (`t12_missing_th`) o devolver una respuesta vacia tras `webfetch` (`h12_web_2step`); para flujos diarios de agente OpenCode la model card recomienda el modelo companion `jamesedit/qwen3.5-4b-opencode-agent-GGUF` (R6-soup, 25/26).
- El ajuste esta especializado en Remotion TSX y codigo; el rendimiento en dominios generales fuera de ese ambito no esta documentado en la informacion disponible.
- Contexto de entrenamiento limitado a 8192 tokens; aunque se recomienda usar 16384 en inferencia, el comportamiento mas alla de 8192 no esta validado.
- Soporte de idiomas limitado a ingles y tailandes; no hay datos sobre otros idiomas.
- Riesgo de alucinacion en tareas de edicion de codigo: la version Round 5 alucinaba en `git diff`, aunque `R6-epoch2` lo corrige; persiste el riesgo en busquedas de simbolos inexistentes.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y las trayectorias de entrenamiento deben cumplir sus respectivas condiciones; la model card no detalla restricciones adicionales.
- El `mmproj` de vision es opcional y debe cargarse explicitamente con `--mmproj`; sin el, el modelo funciona solo como texto.
- La cabeza MTP requiere un runtime que la soporte (llama.cpp con decodificacion especulativa); en otros runtimes puede no aprovecharse.
- Se recomienda `enable_thinking: false` y los parametros de muestreo Preset B para evitar bucles de repeticion en la generacion de TSX.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jamesedit/qwen35-4b-remotion-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo companion (OpenCode Agent): https://huggingface.co/jamesedit/qwen3.5-4b-opencode-agent-GGUF
