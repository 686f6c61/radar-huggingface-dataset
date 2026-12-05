# gabguerin/openenv-daw-lfm3-1.7b-sft

## Resumen

openenv-daw-lfm3-1.7b-sft es un ajuste fino (LoRA-SFT, fusión cycle 6, round 4, pesos bf16) del modelo base LiquidAI/LFM3-1.7B, desarrollado por el usuario gabguerin. Su propósito es muy específico: operar una estación de trabajo de audio digital (DAW) a través del conjunto de herramientas MCP portátiles del entorno openenv-daw, disponible como Space en Hugging Face. En la práctica, el modelo actúa como un agente conversacional con uso de herramientas que recibe instrucciones musicales en lenguaje natural (crear un beat, ajustar un reverb, cargar un sonido) y las traduce en llamadas a las herramientas del DAW.

Su relevancia radica en ser un caso de estudio de especialización vertical: un modelo pequeño de 1.7B parámetros afinado con aprendizaje supervisado (SFT) sobre tareas del dataset gabguerin/openenv-daw-tasks, que alcanza un 80,2% de éxito global en un conjunto de evaluación retenido (heldout v9, 242 tareas) y un 94,5% en tareas de uso de herramientas. Usa pesos safetensors en formato bf16, es compatible con la librería transformers y puede servirse con cualquier servidor compatible con la API de OpenAI, incluido mlx_lm en Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3 (basado en LiquidAI/LFM3-1.7B), ajuste LoRA-SFT fusionado |
| Parametros totales | 1.728.801.536 (1,73 B) |
| Parametros activos | no disponible (no se indica si es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (pesos fusionados); no hay cuantizaciones publicadas |
| Idiomas soportados | no disponible |
| Licencia | other (heredada del modelo base; consultar ficha de LiquidAI/LFM3-1.7B) |
| Formato de pesos | safetensors (bf16), ~3,5 GB en el repositorio |

## Arquitectura y entrenamiento

El modelo parte de LFM3-1.7B de Liquid AI, un modelo de generación de texto de 1,73 B parámetros. Sobre esa base se aplicó un ajuste fino supervisado (SFT) mediante LoRA, fusionado posteriormente en pesos bf16 completos (ciclo 6, ronda 4 del proceso de entrenamiento). El dataset de entrenamiento es gabguerin/openenv-daw-tasks, un conjunto de tareas del entorno openenv-daw orientadas a controlar una DAW mediante herramientas MCP: configuración de sesión, edición de clips y notas, carga de sonidos, ajuste de dispositivos, envíos de reverb, progresiones de acordes, etc.

No se detalla en la model card el número de tokens de entrenamiento, la composición exacta del corpus ni el uso de RLHF o DPO; por las etiquetas (sft, conversational) y la descripción, se trata de un SFT puro orientado a tool-use. Un detalle técnico relevante: la plantilla de chat soporta un argumento `enable_thinking`, que la propia ficha recomienda desactivar (`enable_thinking: false`) para el uso agente en el DAW, con temperatura 0 y un límite de 4096 tokens de salida por episodio.

## Capacidades

- Operación agéntica de una DAW mediante el conjunto de herramientas MCP de openenv-daw (crear sesiones, cargar sonidos, editar clips, ajustar dispositivos).
- Tool calling / function calling: es la capacidad central del modelo; resuelve el 94,5% de las tareas de uso de herramientas en la evaluación retenida.
- Razonamiento multi-paso ligero: en media realiza 5,2 llamadas por episodio (1,61x la longitud de un agente oráculo), lo que implica planificar secuencias de acciones.
- Gestión de ambigüedad y tareas inviables: familias `disambiguation` e `infeasible` con 100% y 86,7% de éxito, es decir, sabe pedir aclaraciones y reconocer peticiones imposibles.
- Generación musical estructurada limitada: melodías en tonalidad (81,2%), beats four-on-the-floor (100%), pero falla por completo en progresiones de acordes (0%).
- Modo de razonamiento (etiquetas think) disponible vía plantilla de chat, desactivable para inferencia agente determinista.

## Casos de uso

- Automatización de producción musical asistida: un productor describe en lenguaje natural "monta una sesión con batería y bajo y añade reverb al underlay" y el agente ejecuta las llamadas MCP correspondientes en el DAW; adecuado por su 94,5% de éxito en tool-use.
- Prototipado rápido de beats: la familia `four_on_floor_beat` alcanza el 100% de éxito, por lo que es fiable para crear patrones rítmicos básicos desde instrucciones textuales.
- Ajuste de mezcla por instrucciones: tareas como `reverb_send`, `mix_balance` y `device_tweak` (85-100% de éxito) permiten pedir cambios de mezcla ("baja el hi-hat 3 dB") sin tocar la interfaz gráfica.
- Asistente con gestión de ambigüedad: con 100% en `disambiguation` y 86,7% en `infeasible`, es útil en flujos interactivos donde debe pedir aclaraciones o rechazar peticiones imposibles en lugar de alucinar acciones.
- Edición de MIDI y clips: `clip_edit` (93,3%) y `edit_notes` (75%) cubren la edición de notas y clips dentro de sesiones existentes.
- Investigación en agentes con herramientas: al ser un modelo pequeño (1,7B) con evaluación reproducible (242 tareas heldout, recompensa media 0,8025), sirve como baseline para experimentos de SFT agéntico en entornos openenv.
- Demostraciones educativas: combinado con el Space openenv-daw, permite mostrar en clase o en talleres cómo un LLM controla software de audio de forma autónoma.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el split `heldout` v9 (242 tareas), comparados consigo mismo por familia (no hay comparación con otros modelos en la información disponible):

| Metrica | Resultado |
|---|---|
| Exito global | 194 / 242 (80,2%), IC 95%: 74,7%-84,7% |
| Recompensa media | 0,8025 |
| Tareas de tool-use | 172 / 182 (94,5%) |
| Tareas musicales | 22 / 60 (36,7%) |
| Llamadas medias por episodio | 5,2 (1,61x oraculo, 0,198 errores/episodio) |

Desglose por familia:

| Familia | Exito | Tasa |
|---|---|---|
| device_tweak | 16/16 | 100,0% |
| disambiguation | 15/15 | 100,0% |
| four_on_floor_beat | 15/15 | 100,0% |
| near_miss | 15/15 | 100,0% |
| remove_device | 15/15 | 100,0% |
| reverb_send | 15/15 | 100,0% |
| session_setup | 15/15 | 100,0% |
| clip_edit | 14/15 | 93,3% |
| load_sound | 14/15 | 93,3% |
| infeasible | 13/15 | 86,7% |
| mix_balance | 13/15 | 86,7% |
| melody_in_key | 13/16 | 81,2% |
| edit_notes | 12/16 | 75,0% |
| compositional | 9/28 | 32,1% |
| chord_progression | 0/16 | 0,0% |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; el modelo debe evaluarse en su dominio, no como modelo de propósito general.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos bf16 (~3,5 GB de pesos) y 1,73 B parámetros, aproximadamente 4-5 GB de VRAM/RAM unificada, más la reserva de contexto (se recomienda `max-tokens 4096` de salida).
- GPU recomendadas: cualquier GPU moderna de gama media es suficiente; no se requieren A100 ni H100 para inferencia. En Apple Silicon funciona de forma nativa con `mlx_lm.server`.
- Consumer GPUs: cabe con holgura en una RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB o RTX 4090; incluso en GPUs de 8 GB es viable con contexto moderado.
- Opciones de despliegue: `mlx_lm.server` (Apple Silicon) o cualquier servidor compatible con la API de OpenAI; al ser compatible con transformers y safetensors, también debería funcionar con vLLM, TGI, llama.cpp (previa conversión a GGUF, no publicada) u Ollama (previa conversión).
- Latencia y throughput: no disponible; al ser un modelo de 1,7B con temperatura 0 y salidas de hasta 4096 tokens, la latencia esperada por episodio agéntico es baja, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Especializacion | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| openenv-daw-lfm3-1.7b-sft | 1,73 B | Agente DAW / tool-use MCP | no disponible | other | safetensors, transformers, mlx |
| LiquidAI/LFM3-1.7B (base) | 1,73 B | General | no disponible | Consultar ficha base | safetensors, transformers |
| Otros finetunes de agentes musicales | no disponible | no disponible | no disponible | no disponible | no disponible |

No se conocen finetunes directamente comparables del mismo entorno con métricas publicadas; la comparación más relevante es con su propio modelo base, del que difiere en la capacidad agéntica sobre el DAW (el base no está afinado para el conjunto de herramientas MCP de openenv-daw).

## Limitaciones y advertencias

- Capacidad musical muy limitada: solo un 36,7% de éxito en tareas musicales; las progresiones de acordes fallan sistemáticamente (0/16) y las tareas composicionales apenas superan el 32%. No debe usarse como compositor autónomo.
- Sesgos: no documentados; al estar afinado solo sobre tareas de un entorno concreto, puede tener sesgo fuerte hacia los patrones y herramientas de openenv-daw.
- Alucinación: el riesgo se mitiga en el dominio entrenado (0,198 errores por episodio), pero fuera de él el comportamiento es desconocido; la temperatura 0 recomendada reduce la variabilidad, no la incorrección.
- Contexto e idiomas: la longitud de contexto y los idiomas soportados no están documentados; el entrenamiento parece orientado a instrucciones en inglés.
- Licencia "other": el uso comercial depende de la licencia del modelo base LiquidAI/LFM3-1.7B; hay que revisarla antes de cualquier despliegue en producto.
- Dependencia de infraestructura: el modelo solo es útil junto al entorno openenv-daw (servidor MCP y UI del DAW); no sirve como chatbot general.
- Proyecto pequeño y de nicho: con 117 descargas y sin likes en el momento de la ficha, el mantenimiento y la reproducibilidad a largo plazo no están garantizados.

## Enlaces

- Ficha del modelo: https://huggingface.co/gabguerin/openenv-daw-lfm3-1.7b-sft
- Entorno y Space (DAW Studio): https://huggingface.co/spaces/gabguerin/openenv-daw
- Dataset de tareas: https://huggingface.co/datasets/gabguerin/openenv-daw-tasks
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
