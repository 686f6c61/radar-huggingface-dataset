# hooosberg/tedcub-9b

## Resumen

Tedcub-9B es un modelo especializado de 9.000 millones de parametros orientado a tool calling y function calling en local, desarrollado por hooosberg mediante un fine-tune LoRA de Qwen/Qwen3.5-9B. Se distribuye unicamente como GGUF cuantizado en Q4_K_M (5,43 GiB), lo que permite ejecutarlo en GPU de consumo con 8 GB de VRAM o en Apple Silicon con 16 GB de memoria unificada.

El modelo esta disenado como operador local para tres componentes open source del mismo autor: Tedcub (interfaz de chat de escritorio con niveles de herramientas chat/work/full), SOP.md (especificacion de flujos de trabajo con estado en texto plano) y AgentLimb (extension de Chrome con puente MCP para automatizacion de navegador via CDP). Su entrenamiento se centra en prompts largos de 4K-6K tokens con max_seq_length de 8192 sin truncamiento, para que respete las herramientas montadas y no alucine herramientas inexistentes.

Es relevante porque cubre un nicho poco atendido: agentes locales deterministas con disciplina de niveles de herramientas, guardrails de seguridad estrictos y automatizacion de navegador, sin depender de APIs en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-9B) |
| Parametros totales | 9B (heredados del modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Entrenado con max_seq_length 8192; runtime recomendado num_ctx 16384 |
| Tipos de cuantizacion | Q4_K_M (unica publicada, 5,43 GiB) |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (5.831.992.640 bytes) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B (cargado como unsloth/Qwen3.5-9B) y se afina mediante LoRA en precision bf16 pura (load_in_4bit=false) con rango r=32, alpha=64 y assistant_only_loss=true. El entrenamiento se realizo con max_seq_length de 8192, 3,0 epocas, learning rate 1e-4 y una perdida final de 0,5799, sobre una NVIDIA A100-SXM4-40GB.

El dataset de entrenamiento consta de 439 trayectorias multi-turno de tool calling auditadas en privacidad (0 PII, 0 secretos verificados), mas 24 casos de evaluacion reservados. La innovacion tecnica principal no esta en la arquitectura, sino en el enfoque de datos: prompts en vivo de 4K-6K tokens sin truncamiento para que el modelo aprenda disciplina de niveles de herramientas, reflejos nativos de SOP.md (respeto de entradas inhibidas, en cooldown o solo manuales en trails.log) e higiene de automatizacion de navegador con AgentLimb.

## Capacidades

- Generacion de texto y razonamiento en chino e ingles.
- Tool calling y function calling nativos, con parser qwen3.5 en Ollama.
- Disciplina de niveles de herramientas: no alucina herramientas no montadas en modo chat ligero y no rechaza en falso las herramientas montadas.
- Reflejos de SOP.md: uso de mounts resueltos y anclas de hot-context, respeto de entradas [x] inhibidas, [~] en cooldown y [!] solo manuales en trails.log, con escritura de lecciones operativas mediante tedcub_append_trail y tedcub_sop_backprop.
- Automatizacion de navegador con AgentLimb: sondeo de pestanas con tabs_context, emparejamiento de navegacion con read_page, uso de IDs ref numericos en computer, subida silenciosa de archivos con upload_file y limpieza de pestanas temporales.
- Guardrails de seguridad: parada inmediata sin llamadas a herramientas ante CAPTCHA, muros anti-bot, sesiones caducadas o bloqueos de firma humana; rechazo de acceso a secretos en .env y confirmacion obligatoria antes de acciones irreversibles.
- Soporte de agentes y razonamiento multi-paso dentro de los flujos de Tedcub.

## Casos de uso

- Automatizacion de navegador local: el modelo actua como controlador de Chrome via AgentLimb, ejecutando secuencias deterministas de navegacion, lectura de pagina y rellenado de formularios con CDP, gracias a su entrenamiento especifico en higiene de pestanas y refs numericos.
- Agente de escritorio con niveles de permisos: integrado en Tedcub, opera en modo chat (sin herramientas), work (herramientas acotadas) o full, evitando llamadas a herramientas no montadas gracias a su disciplina de niveles.
- Flujos de trabajo resumibles con SOP.md: el modelo gestiona run.yaml y mounts para ejecutar tareas largas reanudables, respetando entradas de trails.log en cooldown o inhibidas sin abortar tareas sanas relacionadas.
- Asistente de operaciones con guardrails estrictos: en entornos donde acciones irreversibles o accesos a secretos deben bloquearse, el modelo detiene la ejecucion y solicita confirmacion humana, adecuado para pipelines con revision obligatoria.
- Ejecucion local en portatiles Apple Silicon: con 16 GB de memoria unificada y ~5,0 GB de VRAM en Ollama, permite agentes de tool calling sin conexion ni costes de API.
- Prototipado de agentes MCP: el puente MCP de AgentLimb y el parser qwen3.5 de Ollama facilitan integrar el modelo como backend de agentes que consumen herramientas MCP en local.
- Evaluacion de flujos multi-turno con contexto largo: su entrenamiento con prompts de 4K-6K tokens sin truncamiento lo hace util para depurar cadenas de herramientas con historial extenso.

## Benchmarks y rendimiento

El model-index del autor declara el modelo tedcub-9b con una lista de resultados vacia. No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~5,0 GB con num_ctx 16384 en Ollama (100% offload en GPU); rango observado de 5,0-5,5 GB en GPU NVIDIA.
- GPU recomendadas: NVIDIA con 8 GB de VRAM como minimo (16 GB de RAM del sistema), 12 GB o mas recomendado; Apple Silicon M1 o superior con 16 GB de memoria unificada (16-24 GB recomendado).
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM (por ejemplo, gama RTX 3060 8 GB en adelante) con offload completo.
- Opciones de despliegue: Ollama (via hf.co/hooosberg/tedcub-9b:Q4_K_M o importando el Modelfile incluido con RENDERER/PARSER qwen3.5 y num_ctx 16384); al ser GGUF, tambien es compatible con llama.cpp.
- Espacio en disco: 6,5 GB libres minimo, 10 GB o mas recomendado (GGUF de 5,43 GiB).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tedcub-9B | 9B | 8192 entrenamiento / 16384 runtime | Tool calling local y agentes | Apache-2.0 | GGUF Q4_K_M en Hugging Face |
| Qwen/Qwen3.5-9B (base) | 9B | No disponible | Modelo generalista | No disponible en la informacion | Hugging Face |
| Alternativas de tool calling de ~9B | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa con otros modelos de la misma categoria no esta disponible en la informacion proporcionada; el unico punto de referencia documentado es su modelo base Qwen/Qwen3.5-9B, del que hereda arquitectura, tamano y licencia.

## Limitaciones y advertencias

- Modelo especializado: no sustituye a modelos frontera en programacion multi-repositorio ni en razonamiento matematico profundo; su rendimiento fuera de los flujos Tedcub, SOP.md y AgentLimb no esta documentado.
- Idiomas: solo chino e ingles declarados; el rendimiento en castellano no esta evaluado.
- Sesgos: no se documentan sesgos conocidos, pero el dataset de entrenamiento es pequeno (439 trayectorias), lo que limita la generalizacion.
- Alucinacion: el autor afirma que no alucina herramientas no montadas en modo chat ligero, pero no hay evaluaciones independientes que lo verifiquen.
- Licencia Apache-2.0: permite uso comercial con atribucion; el NOTICE incluye la atribucion al modelo base Qwen.
- Produccion: mantener siempre revision humana en acciones irreversibles; el propio autor lo recomienda.
- Unica cuantizacion publicada (Q4_K_M): no hay versiones en mayor precision para evaluar el impacto de la cuantizacion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y soporte comunitario practicamente inexistentes.

## Enlaces

- Hugging Face: https://huggingface.co/hooosberg/tedcub-9b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio Tedcub: https://github.com/hooosberg/tedcub
- Repositorio SOP.md: https://github.com/hooosberg/SOP.md
- Repositorio AgentLimb: https://github.com/hooosberg/AgentLimb
- Archivo y documentacion del proyecto: https://github.com/hooosberg/tedcub-9b
