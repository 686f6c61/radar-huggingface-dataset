# jamesedit/qwen3.5-4b-opencode-agent-GGUF

## Resumen

Qwen3.5-4B OpenCode Agent (Round 6 Soup) es un ajuste fino del modelo base Qwen/Qwen3.5-4B, publicado por el usuario jamesedit, orientado a actuar como agente de programacion local dentro de OpenCode. El modelo esta especializado en tareas de edicion de codigo, lectura y escritura de ficheros, busqueda en el sistema y ejecucion de comandos mediante herramientas (`read`, `edit`, `write`, `glob`, `grep`, `bash`, `websearch`, `webfetch`), con soporte bilingue ingles-tailandes y capacidad multimodal de vision.

La version publicada es una cuantizacion GGUF Q4_K_M de 2,62 GiB que conserva la cabeza de decodificacion especulativa MTP completa (15 tensores `blk.32.*`, con `nextn_predict_layers = 1`) y un proyector de vision `mmproj` en f16 de 641 MiB. El modelo se construye mediante un "LoRA soup" que mezcla el checkpoint Round 5 (peso 0,35) y el checkpoint R6-epoch2 (peso 0,65), buscando combinar la estabilidad de Round 5 en ficheros inexistentes y flujos web de varios pasos con la precision en Git, edicion multi-fichero y respuestas naturales en tailandes de Round 6.

Es relevante porque demuestra un flujo completo de ajuste fino de un agente de codigo de 4.326 millones de parametros que cabe en una GPU de consumo de 6 GB de VRAM (RTX 4050 Laptop), con evaluacion en vivo sobre 26 tareas y resultados documentados de forma transparente, incluidas las limitaciones conocidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer `qwen35` con cabeza MTP de decodificacion especulativa (`nextn_predict_layers = 1`) y proyector de vision `qwen3vl_merger` |
| Parametros totales | 4.326.350.848 (segun metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 16384 tokens (configuracion recomendada por el autor) |
| Tipos de cuantizacion | GGUF Q4_K_M (2,62 GiB); proyector de vision en f16 (641 MiB) |
| Idiomas soportados | Ingles (en) y tailandes (th) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); incluye `mmproj` GGUF para vision |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y se ajusta mediante LoRA para tareas de agente de programacion. La arquitectura resultante conserva los 33 bloques del modelo base, con 393 tensores en el GGUF de texto, y mantiene intacta la cabeza MTP de 15 tensores (`blk.32.*`) que permite decodificacion especulativa en llama.cpp. El proyector de vision se distribuye por separado como `mmproj` en f16 con 298 tensores de vision, sin fuga de tensores de vision en el GGUF de texto (verificado con 23/23 comprobaciones estructurales mediante `verify_gguf.py`).

El entrenamiento combina destilacion de un profesor `Qwen4-35B-A3B` con un proceso en dos etapas: Stage 1 de validacion general (`val_v2`) y Stage 2 de cooldown con validacion Grade A sin solapamiento. La seleccion del checkpoint se hizo con un barrido de mezcla LoRA evaluado sobre dos curvas independientes de `val_loss`: Stage 2 Cooldown (`α = 1.0`) y Epoch 3 sobreajustaron en ambas curvas (0,8939/0,5480 y 0,9151/0,5634), mientras que R6-epoch2 (`α = 0.0`) gano en las dos (0,88373/0,51558). Posteriormente se probaron dos mezclas entre rondas (0,35 R5 + 0,65 R6-ep2 y 0,20 R5 + 0,80 R6-ep2) sobre 31 prompts reales en una RTX 4050 Laptop de 6 GB con OpenCode y LM Studio. No se especifican en la informacion disponible el numero total de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento orientado a tareas de programacion.
- Edicion y escritura de ficheros de codigo mediante herramientas (`read`, `edit`, `write`, `glob`, `grep`, `bash`).
- Busqueda web y recuperacion de paginas (`websearch`, `webfetch`) con flujos de varios pasos.
- Soporte de tool calling y function calling para integracion en agentes.
- Razonamiento multi-paso y ejecucion iterativa de comandos de shell (por ejemplo, invocaciones repetidas de `bash` para tests).
- Capacidad multimodal de vision mediante el proyector `mmproj` (`image-text-to-text`).
- Bilingue ingles-tailandes: respuestas naturales en tailandes en tareas de edicion y Git, y en ingles en el resto.
- Modo de pensamiento configurable mediante etiquetas think (`enable_thinking`), desactivado por defecto para baja latencia en OpenCode.
- Decodificacion especulativa MTP para acelerar la generacion.

## Casos de uso

- Agente de programacion local en OpenCode: el modelo ejecuta el bucle completo de lectura, edicion y verificacion de ficheros con tool calling nativo y 16384 tokens de contexto, cabe en 6 GB de VRAM y responde en ingles o tailandes segun el prompt.
- Edicion multi-fichero y operaciones Git: el checkpoint R6-soup produce diffs de Git precisos y concisos (80 caracteres en la tarea `h06`), lo que lo hace adecuado para tareas de refactorizacion y revision de cambios en repositorios.
- Asistente de desarrollo para equipos tailandeses: las respuestas naturales en tailandes en tareas de mutacion de ficheros (`t07`, `t09`, `h01`, `h02`, `h06`, `h09`, `h10`, 10/11 tareas) permiten usar el modelo como asistente en entornos de trabajo en tailandes sin cambiar de modelo.
- Automatizacion de tareas de shell y tests: con `bash` como herramienta, el modelo puede lanzar suites de tests y corregir fallos de forma iterativa, aunque con riesgo de timeout en tareas largas (ver limitaciones).
- Recuperacion de informacion web en dos pasos: `h12_web_2step` se supera, por lo que el modelo sirve para agentes que buscan documentacion y extraen datos de paginas antes de editar codigo.
- Analisis de imagenes en contexto de desarrollo: con el `mmproj` f16 cargado mediante `--mmproj`, el modelo puede recibir capturas de pantalla o diagramas junto con el prompt de codigo.
- Evaluacion comparativa de checkpoints de ajuste fino: el repositorio incluye el grafico `val_loss_blend_sweep.png` y la metodologia de seleccion, util como referencia para quien disene sus propios LoRA soups.

## Benchmarks y rendimiento

Resultados en vivo medidos con OpenCode (contexto 16384, `localhost:1235/v1`) en una RTX 4050 Laptop de 6 GB con Q4_K_M y MTP de 15 tensores:

| Modelo | 14 tareas OpenCode | 12 tareas Hard OpenCode | Total OpenCode | TSX Preset B | Respuestas tailandesas (`t07`/`t09`) | Git Diff (`h06`) | Fichero ausente (`t12`) y web 2 pasos (`h12`) |
|---|---:|---:|---:|---:|---|---|---|---|
| Round 5 (anterior) | 14/14 (141,2 s) | 11/12 (175,2 s) | 25/26 | 0,867 (60,3 s, 0 bucles) | Respondio en ingles | Valores alucinados | Si / Si |
| R6-epoch2 (Stage 1) | 13/14 (156,5 s) | 11/12 (279,8 s) | 24/26 | 0,867 (48,5 s, 0 bucles) | 100 % tailandes | Preciso | No / No |
| R6-blended (0,6/0,4) | 13/14 (163,7 s) | 11/12 (195,5 s) | 24/26 | No disponible | 100 % tailandes | Preciso | No / No |
| R6-soup20 (0,20/0,80) | 12/14 (155,0 s) | 10/12 (185,3 s) | 22/26 | 0,867 (42,0 s, 0 bucles) | 100 % tailandes | Preciso | No / No |
| R6-soup (0,35 R5 + 0,65 R6-ep2), este modelo | 14/14 (150,8 s) | 11/12 (293,4 s) | 25/26 | 0,733 (77,0 s, 1 bucle) | Tailandes mas natural | Preciso y conciso (80 ch) | Si / Si |

Calidad de respuesta bilingue: 10/11 tareas en tailandes con respuestas naturales y concisas; 15/15 tareas en ingles con 100 % de aprobacion y 0 % de fuga de tailandes o CJK.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,82 GB para el GGUF Q4_K_M, mas 0,67 GB si se carga el `mmproj` de vision; con KV cache a 16384 tokens cabe en 6 GB de VRAM.
- GPU recomendadas: RTX 4050 Laptop (6 GB) validada por el autor; cualquier GPU con 6 GB o mas deberia ser suficiente para Q4_K_M. No se han publicado mediciones en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, confirmado en RTX 4050 Laptop de 6 GB.
- Opciones de despliegue: llama.cpp (libreria declarada), LM Studio, OpenCode como cliente, servidor compatible con `/v1` en `localhost:1235/v1`. No se mencionan vLLM, Ollama ni TGI.
- Ajustes recomendados: `-ngl 99`, Flash Attention activado (`-fa on`), contexto 16384, `temperature 0.3`, `top_p 0.8`, `top_k 20`, `presence_penalty 1.2`, `repeat_penalty 1.05`, `enable_thinking: false`.
- Latencia y throughput: en la evaluacion OpenCode, 14 tareas en 150,8 s y 12 tareas Hard en 293,4 s (incluye tiempos de herramienta); no se publica throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado OpenCode | TSX Preset B | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| jamesedit/qwen3.5-4b-opencode-agent-GGUF (R6-soup) | 4,33 B | 16384 | 25/26 | 0,733 (77,0 s, 1 bucle) | Apache 2.0 | GGUF en Hugging Face |
| jamesedit/qwen35-4b-remotion-GGUF (R6-epoch2) | 4,33 B (base) | No disponible | 24/26 | 0,867 (48,5 s, 0 bucles) | Apache 2.0 | GGUF en Hugging Face |
| Checkpoint Round 5 (no publicado como repo independiente) | 4,33 B (base) | No disponible | 25/26 | 0,867 (60,3 s, 0 bucles) | Apache 2.0 | No disponible |
| Qwen/Qwen3.5-4B (base) | 4,33 B | No disponible | No disponible | No disponible | Apache 2.0 | Hugging Face |

No se dispone de comparativas con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- En la suite Hard de 12 tareas, `h04_py_tdd_th` alcanzo el timeout de 120 s por invocaciones repetidas de `bash` para tests.
- En generacion Remotion `.tsx` de una sola pasada, R6-epoch2 (modelo hermano) es mas rapido y sin bucles (0,867 en 48,5 s, 0/5 bucles) frente a 0,733 en 77,0 s con 1 bucle de R6-soup.
- Riesgo de alucinacion en valores de diff de Git: Round 5 alucinaba valores y este modelo lo corrige, pero el autor no publica tasas de alucinacion en otros dominios.
- Idiomas limitados a ingles y tailandes; no se garantiza calidad en castellano ni en otros idiomas.
- El ajuste fino esta orientado a OpenCode y a un conjunto concreto de herramientas; el rendimiento fuera de ese bucle de agente no esta documentado.
- La cuantizacion Q4_K_M puede degradar tareas de razonamiento o generacion larga respecto al modelo en precision completa; no se publican comparativas con otros niveles de cuantizacion.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.5-4B impone sus propios terminos que deben revisarse.
- El modo de pensamiento (etiquetas think) esta desactivado por defecto; activarlo cambia latencia y calidad sin datos publicados.
- El autor advierte de que la seleccion de checkpoint se hizo con 31 prompts en vivo y una GPU concreta; los resultados pueden no transferirse a otros entornos.

## Enlaces

- Hugging Face: https://huggingface.co/jamesedit/qwen3.5-4b-opencode-agent-GGUF
- Modelo hermano Remotion: https://huggingface.co/jamesedit/qwen35-4b-remotion-GGUF
- Modelo base: Qwen/Qwen3.5-4B (referenciado en los metadatos del Hub; no se proporciona URL directa en la informacion disponible)
- Ficheros del repositorio: `qwen3.5-4b-opencode-agent-Q4_K_M.gguf`, `mmproj-qwen3.5-4b-opencode-agent-f16.gguf`, `val_loss_blend_sweep.png`
