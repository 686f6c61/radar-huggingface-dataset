# goodmai/Inkling-2-Mini-PV-MACaQ-3bit-Affine-MLX

## Resumen

Inkling-2-Mini-PV-MACaQ-3bit-Affine-MLX es una cuantizacion de 3 bits en formato MLX del modelo base `thinkingmachines/Inkling-2-Mini`, publicada por el usuario goodmai el 11 de diciembre de 2026. El checkpoint esta disenado especificamente para Apple Silicon y se ejecuta con el runtime `goodmai/basalt`, una herramienta de inferencia local escrita en Swift 6.4 sobre MLX.

El modelo aplica un esquema de cuantizacion propio denominado PV-MACaQ sobre los pesos originales en NVFP4 (capas 0 a 19) y MXFP8 (capas 20 a 23). El resultado combina precisiones distintas segun el modulo: 3 bits para los expertos MoE, 4 bits para las proyecciones de atencion y 6 bits para embeddings y cabeza de salida, manteniendo en BF16/F32 los componentes sensibles como normas, gates y controladores.

Su relevancia radica en que permite ejecutar un modelo MoE de Inkling-2-Mini en Mac con memoria unificada, reduciendo el checkpoint a 11,92 GB con una relacion senal-ruido de cuantizacion media de 20,15 dB. El modelo base conserva las etiquetas think mencionadas en la model card como parte de su naturaleza conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun la asignacion de bits a expertos MoE del checkpoint; detalles completos del base no disponibles |
| Parametros totales | No disponible (el recuento del repo esta sin verificar y no se debe inferir) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | PV-MACaQ: 3 bits (expertos MoE), 4 bits (proyecciones de atencion), 6 bits (embed y head); `group_size=64`, `hadamard_block=64`; BF16/F32 en componentes sensibles |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | MLX safetensors (repo de 12,6 GB; checkpoint de 11,92 GB) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento de `thinkingmachines/Inkling-2-Mini`. La arquitectura subyacente es un transformer con mezcla de expertos, dado que el esquema de cuantizacion distingue explicitamente entre modulos MoE (3 bits), proyecciones densas de atencion (4 bits) y capas de embedding y salida (6 bits). La model card menciona componentes adicionales que se preservan en BF16/F32: `attn_res` queries, `sconv`, `l2_clip`, `mlp.gate`, `rel_logits_proj`, `sink_proj`, `message_gate` controllers y normas.

La innovacion tecnica principal es el esquema PV-MACaQ, que parte de pesos en NVFP4 (capas 0 a 19) y MXFP8 (capas 20 a 23) y aplica cuantizacion afín con bloques de Hadamard de tamano 64. El resultado presenta un SQNR medio de 20,15 dB sobre 192 modulos PV-MACaQ: 15,45 dB en MoE 3 bits, 21,53 dB en denso 4 bits, 33,20 dB en embedding/head 6 bits y un minimo de 15,44 dB. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional en el pipeline `text-generation`.
- Razonamiento con modo de pensamiento: la model card del base y los tags del checkpoint incluyen referencias a un flujo con etiquetas think.
- Soporte de function calling y agentes a traves del runtime Basalt, que expone APIs compatibles con OpenAI (`/v1/*`), Anthropic (`/v1/messages`) y MCP.
- Ejecucion local en Apple Silicon con el servidor `basalt serve`.
- Capacidades multilingues: no disponibles (idiomas no especificados).
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Asistente conversacional local en Mac: con el checkpoint de 11,92 GB y el runtime Basalt se puede servir un endpoint compatible con OpenAI en un equipo Apple Silicon sin depender de la nube.
- Agente con MCP en escritorio: `basalt serve --mcp` permite conectar herramientas locales (ficheros, terminal, APIs) al modelo para tareas de automatizacion multi-paso.
- Prototipado de aplicaciones con SDK de OpenAI o Anthropic: al exponer `/v1/chat/completions` y `/v1/messages`, se puede desarrollar codigo contra la API local y desplegar despues en la nube sin cambios.
- Investigacion sobre cuantizacion de modelos MoE: el repo documenta SQNR por tipo de modulo (MoE, denso, embed/head), lo que permite estudiar el impacto de distintos bits en cada componente.
- Evaluacion de semillas de razonamiento (modo think): adecuado para probar prompts que activan etiquetas think en un entorno con memoria unificada reducida.
- Distribucion offline en entornos sin internet: el peso de 12,6 GB cabe en un disco externo y se carga via basalt, util para demostraciones en campo o en laboratorios aislados.
- Desarrollo de clientes Swift nativos: Basalt esta escrito en Swift 6.4 sobre MLX, por lo que el modelo se puede integrar directamente en aplicaciones macOS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Solo se reportan metricas de cuantizacion: SQNR medio de 20,15 dB sobre 192 modulos PV-MACaQ, con desglose de 15,45 dB (MoE 3 bits), 21,53 dB (denso 4 bits), 33,20 dB (embed/head 6 bits) y minimo de 15,44 dB.

## Requisitos de hardware

- VRAM/ memoria unificada: el checkpoint ocupa 11,92 GB en disco; la inferencia requiere cargar los pesos en memoria, por lo que se recomienda al menos 16 GB de memoria unificada en Apple Silicon.
- GPU compatibles: Mac con chip Apple Silicon (M1 hacia adelante en principio; el repo no enumera chips concretos). No se menciona soporte CUDA.
- Consumer GPU: no aplica, el formato MLX esta orientado a Apple Silicon.
- Opciones de despliegue: Basalt (`basalt serve`), con soporte de APIs OpenAI, Anthropic y MCP. No hay indicios de soporte en vLLM, llama.cpp o TGI para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| goodmai/Inkling-2-Mini-PV-MACaQ-3bit-Affine-MLX | No disponible | No disponible | No disponible | MLX safetensors (Apple Silicon) |
| thinkingmachines/Inkling-2-Mini | No disponible | No disponible | No disponible | Modelo base del repo; pesos originales en NVFP4/MXFP8 segun la model card |
| Otros checkpoints de Inkling-2-Mini cuantizados | No disponibles | No disponibles | No disponibles | No disponibles en la informacion proporcionada |

No se dispone de informacion suficiente para comparativas cuantitativas con modelos de la competencia.

## Limitaciones y advertencias

- La licencia del checkpoint esta explicitamente no disponible; la model card advierte de que "cada repositorio de modelo lleva su propia licencia de pesos". Verificar antes de uso comercial.
- El formato MLX restringe la ejecucion a Apple Silicon; no es desplegable en GPUs NVIDIA o en servidores Linux con CUDA.
- La cuantizacion a 3 bits en los expertos MoE implica una perdida notable de precision (SQNR de 15,45 dB, minimo de 15,44 dB); cabe esperar degradaciones en tareas de razonamiento matematico, codigo y fidelidad de hechos.
- El recuento de parametros del repo esta sin verificar y no se debe inferir tamano de pesos o VRAM a partir de el.
- Riesgo de alucinacion inherente a modelos de lenguaje; no se ha publicado evaluacion en benchmarks estandar.
- Los idiomas soportados no se declaran; no hay garantia de calidad multilingue.
- El modelo base usa etiquetas think; los clientes deben saber parsear y filtrar esas etiquetas antes de mostrar la salida al usuario.
- El runtime Basalt es software de terceros (goodmai/basalt), no el runtime oficial del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/goodmai/Inkling-2-Mini-PV-MACaQ-3bit-Affine-MLX
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Basalt v0.23.0: https://github.com/goodmai/basalt/releases/tag/v0.23.0
- Agent Index (llms.txt): https://bas-alt.vercel.app/llms.txt
- ModelScope Index: https://www.modelscope.ai/models/goodmai/Basalt
- 1-Click Launcher: https://goodmai-run-with-basalt.static.hf.space/
