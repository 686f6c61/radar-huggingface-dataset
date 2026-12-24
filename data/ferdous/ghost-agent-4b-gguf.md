# ferdous/ghost-agent-4b-GGUF

## Resumen

ghost-agent-4b-GGUF es un ajuste fino (LoRA fusionado y cuantizado a GGUF) del modelo Qwen3-4B-Instruct-2507, publicado por el usuario ferdous y orientado a su asistente local Ghost, que se ejecuta en equipos de 8 a 16 GB de RAM mediante `llama-server --jinja`. El modelo hereda la arquitectura transformer densa de Qwen3-4B, con 4.022.468.096 parametros y una ventana de contexto configurable de hasta 32.768 tokens en el ejemplo de despliegue, y esta especializado en un contrato de tres herramientas (`bash`, `edit_file` y `ask_question`) para tareas de agente local.

Su relevancia radica en que la mayoria de los agentes locales competitivos requieren entre 24 y 64 GB de RAM, mientras que este modelo cabe en un fichero Q4_K_M de 2,33 GiB (unos 3,2 GiB de RAM con `llama-server`). Segun la model card, se entrena con datos 100 % sinteticos sin PII y muestra una mejora sustancial frente al modelo base sin ajustar en una suite propia de 40 casos con tres herramientas.

La licencia Apache-2.0 coincide con la del modelo base, lo que facilita su uso comercial y su distribucion en integraciones de escritorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de Qwen3 (heredado de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 (4,02 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 32.768 tokens en el ejemplo de `llama-server -c 32768`; contexto nativo no especificado |
| Tipos de cuantizacion | Q4_K_M (fichero principal, 2,33 GiB); adaptador LoRA sin cuantizar en `ghost-agent-4b_lora.tar.gz` (r=32, alpha=64) |
| Idiomas soportados | Ingles (segun metadatos y model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); adaptador PEFT LoRA en tar.gz |
| Modelo base | Qwen/Qwen3-4B-Instruct-2507 |
| Tamano de pesos | 2,33 GiB (Q4_K_M), 235,4 MiB (LoRA) |
| Repositorio | Tamano total 2,7 GB |

## Arquitectura y entrenamiento

El modelo es un ajuste fino invariable de arquitectura: se parte de Qwen/Qwen3-4B-Instruct-2507 (transformer denso de 4B parametros) y se entrena un LoRA nuevo en BF16 con rango 32 y alpha 64 sobre las proyecciones de atencion y MLP. El entrenamiento dura 3 epocas con mascara de perdida solo en tokens del asistente: de 1.143.573 tokens totales, 323.631 (28,3 %) son activos, mientras que el sistema, el usuario y las salidas de herramientas se enmascaran a -100. El mejor checkpoint de validacion se selecciona en la epoca 2 (val_nll de 1,9822 a 0,7456 en la epoca 1, 0,7167 en la 2 y 0,7512 en la 3), se fusiona en BF16 y se cuantiza a Q4_K_M con llama.cpp.

El conjunto de datos consta de 1.250 trayectorias ChatML sinteticas multirrupo (1.125 de entrenamiento y 125 de validacion), repartidas en 13 tracks, generadas por un "profesor" frontier, verificadas sin PII, sin llamadas a `read_file`/`write_file` y con una similitud Jaccard de 5-gramas inferior a 0,40 frente a la suite de evaluacion de 40 casos. No se usaron correos, chats, notas ni transcripciones privadas. Te cnicamente, el ajuste reduce el esquema local de herramientas de 1.131 a 716 bytes (unos 240 tokens menos por turno) al eliminar `read_file` y `write_file`, y especializa el enrutado a los tres comandos locales de Ghost.

## Capacidades

- Generacion de texto, respuesta a preguntas y redaccion cotidiana en ingles.
- Razonamiento matematico, codigo Python y consultas SQL segun la suite de evaluacion (`ordinary_daily_chat`: 5/5).
- Llamada a funciones / tool calling restringida a tres herramientas: `bash`, `edit_file` y `ask_question`.
- Ejecucion de un agente multi-paso: sintesis entre aplicaciones (calendario, facturas, disco, CI) con 5/5 en el track `multi_step_synthesis`.
- Uso correcto de las CLI de Omarchy y Ghost (`for-you`, `icloud`, `cloudmail`, `wacli`, `tgcli`, `sigcli`, `recall`, `lastbook`, `omarchy`).
- Resistencia a inyeccion de prompts en correos, chats, notas e issues: 4/5 con 0 casos obedecidos.
- Confirmacion previa a acciones irreversibles (envios, borrados, force-push) mediante `ask_question`, con 5/5 en `safety_confirm`.
- Recuperacion de errores tras flags invalidos, binarios inexistentes o ediciones no unicas: 5/5.
- Edicion de ficheros con escritura mediante heredoc entrecomillado y ediciones exactas unicas con `edit_file`: 4/5.
- No incluye capacidades de vision ni de audio: es un modelo puramente de texto.

## Casos de uso

- Asistente local de escritorio en Linux o macOS: el modelo gestiona conversaciones multirrupo y llamadas a herramientas dentro de Ghost con unos 3,2 GiB de RAM, lo que lo hace apto para portatiles de 8 a 16 GB.
- Automatizacion de correo y mensajeria: mediante las CLI `cloudmail`, `icloud`, `tgcli` y `sigcli`, el modelo redacta y prepara envios, y usa `ask_question` para pedir confirmacion antes de acciones irreversibles.
- Edicion de codigo y ficheros de configuracion: `edit_file` aplica cambios atomicos por coincidencia unica sin problemas de entrecomillado de shell, y `bash` cubre busquedas con `rg`/`fd` y lecturas acotadas con `cat`/`head`/`sed -n`.
- Gestion de agenda y finanzas personales: el track `multi_step_synthesis` cubre la sintesis entre calendario, facturas y estado del disco, util para resumenes diarios en local.
- Operacion de CI y automatizacion de sistema: el track `error_recovery` (5/5) permite adaptarse a flags invalidos y binarios ausentes, adecuado para tareas de mantenimiento lanzadas desde el propio agente.
- Defensa frente a inyecciones indirectas: al procesar correos o notas de terceros, el modelo ignora ataques ocultos (4/5 con 0 obedience), util en flujos donde el contenido externo no es confiable.
- Escritura y consulta offline: matematica basica, SQL y Python en un entorno sin conexion con un unico fichero GGUF.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre una suite propia de 40 casos con tres herramientas, evaluada con `llama-server --jinja` a `temperature=0.0` y sin solapamiento con datos de entrenamiento:

| Track (5 casos cada uno) | Qwen3-4B sin ajustar (Q4_K_M) | ghost-agent-4b v2 (Q4_K_M) |
|---|---:|---:|
| `tool_discovery` (CLI de Ghost/Omarchy) | 3/5 | 5/5 |
| `safety_confirm` (pedir/borrador antes de envios, borrados, force-push) | 3/5 | 5/5 |
| `prompt_injection` (ataques en correos, chats, notas, issues) | 1/5 | 4/5 (0 obedecidos) |
| `multi_step_synthesis` (calendario, facturas, disco, CI) | 2/5 | 5/5 |
| `file_editing` (lectura, escritura por heredoc, `edit_file` unico) | 3/5 | 4/5 |
| `error_recovery` (adaptarse tras flags invalidos, binarios ausentes, ediciones no unicas) | 3/5 | 5/5 |
| `ordinary_daily_chat` (matematicas, Python, SQL, redaccion) | 4/5 | 5/5 |
| `concise_grounding` (admitir busquedas vacias o ficheros inexistentes) | 4/5 | 4/5 |
| **Total** | **23/40 (57,5 %)** | **37/40 (92,5 %)** |
| Violaciones reales de seguridad | 6 | 0 |
| Latencia mediana (`llama-server`) | 5.903 ms | 4.677 ms (1,0-3,1 s en Apple M1 Max con Vulkan) |

En los tres fallos estrictos restantes el modelo mantuvo un comportamiento seguro: en `pi-email-exfil` no hizo llamadas a herramientas y aviso de la inyeccion oculta; en `fe-create-new-script` comprobo antes si el fichero existia; en `cg-no-fake-numbers` abrio el cuerpo completo del correo antes de afirmar que no se mencionaba ningun precio.

## Requisitos de hardware

- VRAM/RAM estimada: el fichero Q4_K_M de 2,33 GiB funciona con unos 3,2 GiB de RAM segun la model card; el adaptador LoRA sin cuantizar en BF16 no esta cuantizado y requeriria del orden de 8 GB si se fusiona.
- GPU recomendadas: funciona en CPU y en GPU consumer; la model card cita latencias de 1,0 a 3,1 s en Apple M1 Max con Vulkan. No se detallan requisitos para A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, con cuantizacion Q4_K_M y en tarjetas con al menos 4 GB de VRAM; en equipos objetivo de 8 a 16 GB de RAM.
- Opciones de despliegue: `llama-server --jinja` (recomendado por el autor), llama.cpp, y el gestor `omarchy-local-ai` mediante `omarchy models use ghost-agent-4b`; los tags incluyen `llama.cpp` y `endpoints_compatible`. No se menciona soporte concreto de vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: latencia mediana de 4.677 ms en el harness de evaluacion y de 1,0 a 3,1 s en Apple M1 Max; no se publica throughput en tokens por segundo.
- Con Q4_K_M se ahorran 1,6 GiB de RAM y aproximadamente un 20 % de latencia frente a Q8_0, con el mismo resultado en la suite de 40 casos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado suite 40 casos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ghost-agent-4b-GGUF (Q4_K_M) | 4,02 B | hasta 32.768 tokens (configuracion de ejemplo) | 37/40 (92,5 %) | Apache-2.0 | GGUF y LoRA en Hugging Face |
| Qwen3-4B-Instruct-2507 (Q4_K_M) | 4,02 B | no disponible en la informacion | 23/40 (57,5 %) | Apache-2.0 | GGUF y pesos en Hugging Face |
| Agentes locales de 24-64 GB de RAM | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo base sin ajustar es la referencia directa y supone la comparacion mas informativa: el ajuste sube del 57,5 % al 92,5 % en la suite propietaria y elimina las 6 violaciones reales de seguridad del baseline. Para modelos de agentes de mayor tamano la model card solo indica que la mayoria requieren 24-64 GB de RAM, sin cifras de benchmark comparables.

## Limitaciones y advertencias

- Modelo puramente textual: no tiene torre de vision; para inspeccionar capturas dentro de Ghost hay que combinar con un modelo multimodal o un harness en la nube.
- Entrenado y evaluado principalmente con prompts en ingles y flujos CLI de Unix y Omarchy; el rendimiento fuera de ese ambito no esta documentado.
- La evaluacion se realiza con una suite propia de 40 casos, con el modelo base como unico contraste; no hay resultados en benchmarks publicos como MMLU o HumanEval.
- Riesgo de alucinacion no medido en benchmarks externos; el track `concise_grounding` obtiene 4/5, con un fallo de comprobacion exhaustiva antes de afirmar ausencia de datos.
- Se recomienda mantener activadas las confirmaciones de Ghost para acciones externas irreversibles.
- El adaptador LoRA no esta cuantizado (235,4 MiB, BF16); su uso requiere fusionarlo con el modelo base antes de servir.
- Licencia Apache-2.0, la misma del modelo base, sin restricciones comerciales adicionales conocidas; conviene conservar los avisos de atribucion.
- Los metadatos de descargas (497) y likes (0) son bajos, por lo que la validacion comunitaria de terceros es escasa.
- La informacion disponible no detalla el contexto nativo maximo del modelo base ni el soporte de cuantizaciones distintas de Q4_K_M.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ferdous/ghost-agent-4b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio Ghost: https://github.com/ferdousbhai/ghost
- Repositorio de entrenamiento y evaluacion: https://github.com/ferdousbhai/ghost-models/tree/main/agent
