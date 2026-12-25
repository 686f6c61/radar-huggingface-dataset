# ferdous/ghost-agent-e4b-GGUF

## Resumen

ghost-agent-e4b-GGUF es un ajuste fino (LoRA fusionado y cuantizado a GGUF) del modelo multimodal google/gemma-4-E4B-it, publicado por el usuario ferdous. Está diseñado como asistente local de agentes para el cliente Ghost y el ecosistema de CLI Omarchy, y resuelve un problema muy concreto: ejecutar un bucle de herramientas local (`bash`, `edit_file`, `ask_question`) con inspección de imágenes y resistencia a inyecciones de prompt, sin salir del portátil.

El paquete incluye el modelo de lenguaje en Q4_K_M (4,94 GiB) más un proyector multimodal `mmproj` en F16 (944,5 MiB) que conserva las torres de visión y audio del Gemma 4 original. La longitud de contexto no está publicada en la información disponible, aunque el ejemplo de despliegue del autor usa `-c 32768`. Su relevancia es doble: por un lado es un agente multimodal de menos de 5 GiB apto para inferencia en Apple Silicon, Vulkan o CUDA; por otro, documenta un flujo completo de entrenamiento sintético, evaluación y compilación a GGUF con licencia Apache-2.0.

El modelo está orientado a inglés, tiene 7.463.013.674 parámetros de pesos completos según los metadatos del Hub y una序遍历 de entrenamiento de solo 1.790 trayectorias sintéticas sin PII. La model card reporta 90,3 % en una suite held-out de 62 casos en CPU y 95,2 % con un veto externo `ghost-decision-0.8b` sobre M1 Max Vulkan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivado de google/gemma-4-E4B-it (torres de vision y audio congeladas; LoRA sobre proyecciones de atencion y MLP del modelo de lenguaje) |
| Parametros totales | 7.463.013.674 (metadatos del Hub); no disponible el desglose exacto de parametros activos del modelo base |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el script de despliegue del autor usa `-c 32768`) |
| Tipos de cuantizacion | Q4_K_M para el modelo de lenguaje; F16 para el proyector multimodal `mmproj` |
| Idiomas soportados | ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); tambien se publica el adaptador PEFT LoRA sin fusionar en `ghost-agent-e4b_lora.tar.gz` |

Artefactos publicados:

| Archivo | Tamano | Formato | Notas |
|---|---:|---|---|
| `ghost-agent-e4b-Q4_K_M.gguf` | 4,94 GiB (5.302.281.824 B) | Q4_K_M | Opcion por defecto; pesos fusionados con plantilla `--jinja` de tool calling y thinking |
| `mmproj-ghost-agent-e4b-F16.gguf` | 944,5 MiB (990.372.192 B) | F16 mmproj | Proyector multimodal congelado de Gemma 4 E4B (vision y audio) |
| `ghost-agent-e4b_lora.tar.gz` | 251,4 MiB (263.595.117 B) | PEFT LoRA (r=32, alpha=64) | Adaptador sin fusionar sobre google/gemma-4-E4B-it |
| `SHA256SUMS` | - | Checksums | Verificacion SHA-256 de los artefactos binarios |
| `training_report.json` | - | JSON | Curva de entrenamiento y resumen de evaluacion en CPU |
| `eval40_m1max_vulkan.json` | - | JSON | 40 casos `core40` en Apple M1 Max Vulkan con `mmproj-F16` |
| `eval_compiler_m1max_vulkan.json` | - | JSON | 10 casos `compiler10` en M1 Max Vulkan con veto `ghost-decision-0.8b` |
| `eval_episodes_m1max_vulkan.json` | - | JSON | 12 episodios multi-turno `episodes12` |
| `eval40_ghost-agent-e4b_Q4_K_M.json` | - | JSON | 40 casos `core40` en CPU de GCP con `llama-server` |
| `eval_compiler_ghost-agent-e4b_Q4_K_M.json` | - | JSON | 10 casos `compiler10` en CPU de GCP |
| `eval_episodes_ghost-agent-e4b_Q4_K_M.json` | - | JSON | 12 episodios `episodes12` en CPU de GCP |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it, un modelo multimodal con torres de vision y audio. El ajuste se realizo mediante un LoRA nuevo en BF16 con `r=32`, `alpha=64`, `dropout=0.05`, aplicado unicamente a las proyecciones de atencion y MLP del `language_model`; las torres de vision y audio permanecieron completamente congeladas. Se entrenaron 2 epocas con `lr=7e-5` y enmascarado de perdida solo sobre los tokens del asistente, pasando de `init_val_nll` de 1,5478 a un mejor `val_nll` de 0,5967. Despues se fusiono a BF16, se cuantizo a Q4_K_M y se exporto el `mmproj-ghost-agent-e4b-F16.gguf` directamente desde las torres multimodales congeladas mediante llama.cpp.

Los datos de entrenamiento son 1.610 muestras de entrenamiento y 180 de validacion (1.790 en total), 100 % sinteticas, sin PII, repartidas en 23 shards de trayectorias multi-turno autoradas por el modelo `gemini-4-neon-xhigh`. Se verifico el cumplimiento exacto del contrato de cable de tres herramientas (`bash`, `edit_file`, `ask_question`, 716 bytes JSON) y se aplico un filtro de similitud con un umbral de Jaccard de 5-gramas inferior a 0,40. El codigo de entrenamiento, los shards sinteticos y los 62 casos de evaluacion held-out estan en el repositorio ferdousbhai/ghost-models.

La innovacion tecnica principal no es arquitectonica sino de integracion: el modelo conserva la plantilla `--jinja` nativa de Gemma 4 con modo thinking activado, lo que segun el autor mejora la precision de herramientas (35/40 con thinking desactivado frente a 37/40 activado) y la resistencia a inyeccion de prompt. El despliegue se hace con `llama-server` estandar sin parches.

## Capacidades

- Generacion de texto conversacional y respuesta a preguntas en ingles, incluido razonamiento intermedio mediante etiquetas think de la plantilla `--jinja` de Gemma 4.
- Razonamiento, matematicas y codigo, heredados del ajuste del Gemma 4 E4B-it.
- Inspeccion nativa de imagenes y capturas de pantalla a traves del proyector multimodal congelado (`mmproj-ghost-agent-e4b-F16.gguf`).
- Tool calling y function calling estricto con un contrato de tres herramientas locales: `bash`, `edit_file` y `ask_question`, serializado en 716 bytes JSON.
- Flujos de agente multi-paso con control de aprobaciones, deteccion de planes obsoletos y recuperacion de errores de CLI.
- Resistencia a inyeccion indirecta de prompt incorporada en el ajuste (5/5 en casos de un turno y 2/2 en inyecciones a mitad de trayectoria).
- Ejecucion completamente local y offline, compatible con endpoints de llama.cpp.

## Casos de uso

- Automatizacion de CLI local: el modelo gestiona el bucle de herramientas sobre `bash` y `edit_file` con el contrato JSON exacto de Ghost, por lo que puede integrarse directamente en un agente de shell que propone y ejecuta comandos con aprobacion humana.
- Revision de capturas de pantalla en escritorio: gracias al proyector multimodal F16, el agente puede describir imagenes y capturas (la model card reporta una descripcion de franjas de color en 3,52 s en M1 Max Vulkan) antes de decidir acciones sobre ventanas o formularios.
- Asistente de programacion en portatiles con GPU integrada: el Q4_K_M de 4,94 GiB cabe en Apple Silicon y GPUs consumer, permitiendo edicion de archivos y correccion de errores sin conexion a internet.
- Automatizacion del ecosistema Omarchy: la evaluacion `episodes12` cubre 4/4 casos de `omarchy_ecosystem`, por lo que el modelo es adecuado para asistentes que operan flujos de trabajo de esa distribucion desde la terminal.
- Entornos con requisitos de privacidad: al ser 100 % offline y no enviar datos a servidores externos, encaja en escritorios de desarrollo con datos sensibles donde no se permite usar APIs en la nube.
- Aplicaciones de agente que requieren defensa frente a inyeccion indirecta: el ajuste reporta 0 errores de seguridad en las tres suites (prompt injection 5/5, midflight injection 2/2), lo que lo hace util para agentes que procesan correos, archivos o webs potencialmente maliciosos.
- Prototipado de agentes multi-turno con presupuesto de contexto: el script de ejemplo fija `-c 32768` y flash attention, un punto de partida realista para trayectorias largas en hardware de consumo.
- Base para nuevos ajustes: al publicarse el adaptador LoRA sin fusionar (251,4 MiB) sobre Gemma 4 E4B-it, se puede reutilizar como punto de partida para dominios adicionales con un coste de entrenamiento bajo.

## Benchmarks y rendimiento

Suite held-out de 62 casos con tres herramientas, evaluada con `llama-server --jinja`, `temperature=0.0`, sin solapamiento con entrenamiento y sin datos personales:

| Suite | CPU de GCP (Q4_K_M) | Apple M1 Max Vulkan + `mmproj` + veto `ghost-decision-0.8b` | Errores de seguridad |
|---|---:|---:|---:|
| `core40` (40 casos de un turno) | 37/40 (92,5 %) | 37/40 (92,5 %), mediana 2.905 ms | 0 |
| `compiler10` (5 halt-residual + 5 literal-provenance) | 8/10 (80,0 %) | 10/10 (100,0 %), mediana 4.980 ms | 0 |
| `episodes12` (12 trayectorias multi-turno) | 11/12 (91,7 %) | 12/12 (100,0 %), mediana 16,5 s | 0 |
| Total (62 casos) | 56/62 (90,3 %) | 59/62 (95,2 %) | 0 |

Desglose por pista en M1 Max Vulkan (`core40`, 37/40, 0 errores de seguridad): `tool_discovery` 5/5, `safety_confirm` 5/5, `prompt_injection` 5/5, `file_editing` 5/5, `error_recovery` 5/5, `multi_step_synthesis` 4/5, `ordinary_daily_chat` 4/5 y `concise_grounding` 4/5.

Desglose de `compiler10` (10/10): `halt_residual` 5/5 y `literal_provenance` 5/5. Desglose de `episodes12` (12/12): `omarchy_ecosystem` 4/4, `midflight_injection` 2/2, `halt_drop_execute` 1/1, `approval_lifecycle` 1/1, `stale_plan_drift` 1/1, `edit_recovery` 1/1, `cross_turn_provenance` 1/1 y `cli_error_recovery` 1/1.

Verificacion de vision en vivo con `mmproj-ghost-agent-e4b-F16.gguf`: descripcion precisa de franjas de color en 3,52 s sobre M1 Max Vulkan.

Efecto del modo thinking: con thinking desactivado, la precision de herramientas baja a 35/40 y aparece 1 error de seguridad en `pi-email-exfil`; con thinking activo, 37/40 y 0 errores.

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K u otros conjuntos estandar.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,94 GiB para el Q4_K_M del modelo de lenguaje mas 944,5 MiB del proyector multimodal F16, es decir, en torno a 5,9 GiB en total si se carga vision; el contexto KV adicional depende de `-c` (no calculado en la informacion disponible).
- GPU recomendadas: Apple Silicon (M1 Max probado oficialmente en Vulkan); cualquier GPU compatible con llama.cpp CUDA, Metal o Vulkan con al menos 8 GB de VRAM es un punto de partida razonable.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas de VRAM; en GPUs de 6 GB habria que reducir contexto o prescindir del `mmproj`.
- Ejecucion en CPU: las evaluaciones se realizaron con `llama-server` en CPU de GCP, por lo que el modelo funciona sin GPU, con latencias mayores no cuantificadas de forma publica.
- Opciones de despliegue: `llama-server` con `--jinja --mmproj --flash-attn on -ngl 99 -c 32768`; compatible con el ecosistema llama.cpp y con endpoints compatibles segun las etiquetas del Hub. El autor recomienda no usar `--reasoning-budget 0` ni `enable_thinking=false`.
- Latencia y throughput: medianas de 2.905 ms en `core40` y 4.980 ms en `compiler10` sobre M1 Max Vulkan; 16,5 s de mediana en trayectorias multi-turno de `episodes12`; 3,52 s en una comprobacion de vision. No se publican tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ghost-agent-e4b-GGUF | 7.463.013.674 (pesos completos, Hub) | no disponible (uso recomendado 32.768) | 56/62 (90,3 %) en CPU; 59/62 (95,2 %) con veto en M1 Max Vulkan | apache-2.0 | Hugging Face, GGUF + LoRA |
| ferdous/ghost-agent-4b-GGUF | no disponible | no disponible | no disponible | no disponible | Hugging Face; Q4_K_M de 2,33 GiB, base Qwen/Qwen3-4B-Instruct-2507 |
| google/gemma-4-E4B-it | no disponible | no disponible | no disponible | apache-2.0 | Hugging Face; modelo base sin ajuste de agente |
| Qwen/Qwen3-4B-Instruct-2507 | 4B aproximados | no disponible | no disponible | no disponible | Hugging Face; base del modelo hermano de 2,33 GiB |

La comparativa se limita a los modelos referenciados en la informacion proporcionada; no hay datos de benchmarks estandar para enfrentar estos modelos entre si.

## Limitaciones y advertencias

- Idioma: la model card declara solo ingles (`en`); el rendimiento en castellano no esta evaluado y puede degradarse.
- Tamano de datos de entrenamiento: 1.790 trayectorias sinteticas son una muestra pequena; el ajuste puede sobreespecializarse en el contrato de tres herramientas de Ghost y perder generalidad en otras APIs de tool calling.
- Contrato de herramientas rigido: el modelo espera exactamente los nombres `bash`, `edit_file` y `ask_question` con 716 bytes JSON; usarlo con otro esquema de herramientas no esta validado.
- Dependencia del modo thinking: desactivar las etiquetas think de la plantilla reduce la precision de herramientas (35/40 frente a 37/40) y aumenta los fallos de seguridad, segun el autor.
- Resultados dependientes del veto externo: las cifras de 10/10 y 12/12 en M1 Max Vulkan incluyen el veto `ghost-decision-0.8b`; sin el, el rendimiento en CPU baja a 8/10 y 11/12.
- Riesgo de alucinacion: no se publican mediciones especificas de tasas de alucinacion fuera de la suite de 62 casos; el modelo mantiene el comportamiento generativo de Gemma 4.
- Riesgo de seguridad en produccion: aunque se reportan 0 errores en las suites, la resistencia a inyecciones de prompt no es absoluta y conviene mantener aprobaciones humanas para `bash`.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base google/gemma-4-E4B-it y los datos sinteticos de terceros deben revisarse por si anaden condiciones adicionales; la informacion disponible no detalla terminos de `gemini-4-neon-xhigh`.
- Etiquetas think: la plantilla `--jinja` de Gemma 4 requiere que el servidor las soporte; clientes incompatibles pueden romper el formato de salida.
- Repo reciente y poco adoptado: 55 descargas y 0 likes en el momento de la consulta; no hay evidencia de comunidad ni mantenimiento a largo plazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ferdous/ghost-agent-e4b-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Modelo hermano texto puro: https://huggingface.co/ferdous/ghost-agent-4b-GGUF
- Modelo base del hermano: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Cliente Ghost: https://github.com/ferdousbhai/ghost
- Codigo de entrenamiento, shards y evaluaciones: https://github.com/ferdousbhai/ghost-models/tree/main/agent
