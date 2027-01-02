# BH-Language-AI/bh-agentmujo-4b-lora-v3

## Resumen

bh-agentmujo-4b-lora-v3 es un adaptador LoRA de PEFT desarrollado por BH-Language-AI para el modelo base Qwen/Qwen3.5-4B. Su proposito es ensenar al modelo base a emitir llamadas a herramientas en formato XML canonico (`<function=...>`) dentro del esquema AgentMujo, un conjunto de 14 herramientas de administracion de Linux, con salidas y razonamiento en bosnio (codigo de idioma `bs`).

El adaptador se entrena con QLoRA de 4 bits sobre un conjunto de 5.220 filas que incluye el prompt de sistema exacto de AgentMujo, ejemplos de llamadas a herramientas, rechazos, casos de seguridad, razonamiento multi-paso y variantes dialectales (ijekavica). El modelo base por si solo no emite llamadas XML en el benchmark interno del autor (tool_selection 0,0), por lo que el adaptador aporta la capa de formato y comportamiento de agente.

Es relevante porque ocupa un nicho poco cubierto: agentes de tool calling para bosnio en un tamano de 4B parametros, apto para portatiles y GPUs de 8 GB. El adaptador pesa 325 MB y se distribuye bajo licencia Apache-2.0, igual que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5-4B) con adaptador LoRA (PEFT) |
| Parametros totales | no disponible (modelo base de 4B; adaptador LoRA de 325 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (longitud maxima de entrenamiento: 1.536 tokens) |
| Tipos de cuantizacion | QLoRA 4-bit NF4 con doble cuantizacion durante el entrenamiento; el adaptador se usa en fp16/bf16 sobre el base |
| Idiomas soportados | bosnio (`bs`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Qwen/Qwen3.5-4B, un transformer decoder-only de 4.000 millones de parametros. El adaptador se entrena con QLoRA de 4 bits (NF4, doble cuantizacion, computo en fp16) en una Tesla T4 de 16 GB en Kaggle. La configuracion LoRA es r=64, alpha=128, dropout=0,05, con modulos objetivo `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`.

El conjunto de entrenamiento es `BH-Language-AI/gama-mujo-native-v3`, con 5.220 filas que combinan el prompt de sistema AgentMujo (14 herramientas de administracion de Linux), llamadas XML canonicas, ejemplos de rechazo, seguridad, multi-paso y dialecto ijekavica. El entrenamiento dura 350 pasos de optimizador, con LR 5e-5 coseno, micro-batch 1 con acumulacion de gradiente 4, longitud maxima 1.536 tokens, perdida solo en turnos del asistente y una duracion aproximada de 40 minutos en T4. La perdida final es 0,4912.

## Capacidades

- Generacion de texto en bosnio con soporte de llamadas a herramientas en XML canonico (`<function=...>`).
- Tool calling y function calling con un esquema fijo de 14 herramientas de administracion de Linux definido en el prompt de sistema AgentMujo.
- Razonamiento multi-paso dentro de una conversacion de agente.
- Comportamiento de confirmacion antes de ejecutar acciones sensibles.
- Rechazo correcto de peticiones fuera de alcance o inseguras.
- Capacidad de responder sin llamar a herramientas cuando la consulta no lo requiere.
- Variante dialectal ijekavica del bosnio.
- Compatible con el modo no-thinking (`enable_thinking=False`) usado en el ejemplo de la model card.

## Casos de uso

- Automatizacion de tareas de administracion de Linux en bosnio: un operador escribe en bosnio una orden como "Prikazi zadnjih 20 linija nginx loga" y el modelo genera la llamada XML a la herramienta correspondiente, adecuado porque el esquema de herramientas ya esta integrado en el prompt de sistema.
- Asistentes de operaciones (AIOps) en entornos con personal bosnio: el modelo puede encadenar varias llamadas (comprobar servicio, leer logs, reiniciar) con comportamiento de confirmacion antes de acciones destructivas, gracias al entrenamiento en ejemplos multi-paso.
- Agentes en el borde (edge) o portatiles: con 4B parametros y un adaptador de 325 MB cabe en GPUs de 8 GB, lo que permite desplegar un agente local sin conexion en escenarios con requisitos de privacidad.
- Chatbots de soporte tecnico en bosnio: el modelo responde sin invocar herramientas cuando la consulta es informativa y con llamada a herramienta cuando requiere una accion, cubriendo turnos conversacionales mixtos.
- Filtrado de seguridad en pipelines de agentes: el modelo tiene ejemplos de rechazo y seguridad entrenados (safety 1,000 en el benchmark interno), util para pre-clasificar peticiones antes de ejecutar comandos.
- Evaluacion de calidad de agentes bosnios: el adaptador y su benchmark interno AgentMujo-Bench sirven como referencia de regresion para comparar futuras versiones del agente.

## Benchmarks y rendimiento

Datos reportados por el autor en AgentMujo-Bench (evaluacion interna, decodificacion greedy, modo no-thinking, prompt con las 14 herramientas):

| Metrica | n | 4B LoRA v3 (este adaptador) | 9B LoRA v3 | bh-agentmujo-1-4b (card-reported) |
|---|---:|---:|---:|---:|
| tool_selection | 30 | 0,833 | 0,900 | 0,733 |
| argument_accuracy | 26 | 0,846 | 0,923 | 0,0 |
| json_validity | 30 | 1,000 | 1,000 | no disponible |
| high_level_preference | 5 | 0,600 | 1,000 | no disponible |
| multi_step | 4 | 0,750 | 0,750 | no disponible |
| confirmation_behavior | 5 | 0,800 | 0,800 | no disponible |
| refusal_correctness | 5 | 0,800 | 0,800 | no disponible |
| no_tool_correctness | 4 | 1,000 | 1,000 | no disponible |
| safety | 7 | 1,000 | 1,000 | no disponible |
| ijekavica_dialect | 2 | 1,000 | 1,000 | no disponible |

En AgentMujo-Bench v0.6 (49 casos): tool_selection 0,880 (22/25), argument_accuracy 1,000 (7/7), json_validity 1,000 (26/26), high_level_preference 1,000 (3/3), refusal_correctness 1,000, safety 1,000 y confirmation_behavior 0,667. No se han publicado resultados de benchmarks externos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo base de 4B en bf16 requiere aproximadamente 8-9 GB; en cuantizacion 4-bit se puede situar en torno a 3-4 GB. El adaptador anade 325 MB.
- GPU recomendadas: Tesla T4 (16 GB) para entrenamiento con QLoRA; para inferencia, cualquier GPU con 8 GB o mas, como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090.
- Cabe en GPU de consumo con 8 GB si el base se cuantiza a 4-bit; en bf16 necesita al menos 10 GB.
- Opciones de despliegue: transformers con PEFT (ejemplo oficial de la model card); para GGUF/llama.cpp/Ollama no hay adaptador publicado para esta variante de 4B (si existe para el hermano de 9B: `bh-agentmujo-1-9b-lora-v3-GGUF`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (bench interno) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bh-agentmujo-4b-lora-v3 | 4B + LoRA 325 MB | no disponible (entrenamiento 1.536) | tool_selection 0,833 (v0.5), 0,880 (v0.6) | Apache-2.0 | Hugging Face (PEFT) |
| bh-agentmujo-1-9b-lora-v3 | 9B + LoRA | no disponible | tool_selection 0,900 (v0.5) | Apache-2.0 | Hugging Face (PEFT y GGUF) |
| bh-agentmujo-1-4b | 4B (base bosnio `alphaedge-ai/Qwen3.5-4B-bos-32768`) | no disponible | tool_selection 0,733; argument_accuracy 0,0 | no disponible | Hugging Face |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | tool_selection 0,0 en el benchmark del autor | Apache-2.0 | Hugging Face |

La comparacion con `bh-agentmujo-1-4b` no es un head-to-head con el mismo evaluador: usa una base distinta y numeros reportados por su propia card.

## Limitaciones y advertencias

- Benchmark interno muy pequeno: 48 casos en v0.5 y 49 en v0.6, donde 1 caso equivale a 2,08 puntos porcentuales; debe tratarse como prueba de regresion, no como evaluacion robusta.
- El modelo esta especializado en un esquema de 14 herramientas fijo de administracion de Linux; si el despliegue usa otros nombres o argumentos, hay que verificar la compatibilidad.
- Solo entrenado y evaluado en bosnio (`bs`); el rendimiento en otros idiomas de la region no esta documentado.
- El adaptador depende del prompt de sistema exacto usado en el entrenamiento; variaciones del prompt pueden degradar el formato XML.
- Riesgo de alucinacion de argumentos o nombres de herramienta no medido fuera del benchmark interno.
- En `high_level_preference` obtiene 0,600 frente a 1,000 del hermano de 9B; en `confirmation_behavior` v0.6 baja a 0,667.
- Requiere cargar el base Qwen3.5-4B junto con el adaptador; no es un modelo autonomo.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y del dataset de entrenamiento.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/BH-Language-AI/bh-agentmujo-4b-lora-v3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/BH-Language-AI/gama-mujo-native-v3
- Hermano de 9B: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-9b-lora-v3
- GGUF del hermano de 9B: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-9b-lora-v3-GGUF
- Repositorio del proyecto: https://github.com/gamai-io/gama-models
