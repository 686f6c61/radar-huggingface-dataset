# BH-Language-AI/bs-qwen35-9b-agent-nonthink-v08

## Resumen

LUMI-9B v08 (GAMA) es un adaptador LoRA publicado por BH-Language-AI sobre el modelo base Qwen/Qwen3.5-9B. El adaptador se entrenó en el supercomputador LUMI-G (EuroHPC, 8×MI250X) el 22 de noviembre de 2026 con el objetivo de conservar el comportamiento de agente y tool calling del modelo base y mejorar el bosnio (variante ijekavica) y el seguimiento de instrucciones. Se distribuye únicamente como pesos de adaptador PEFT (0,8 GB), sin modelo fusionado ni GGUF en este repositorio; para desplegar hay que cargarlo junto al base Qwen3.5-9B o usar las releases merged/GGUF publicadas aparte.

El modelo está orientado a agentes conversacionales con llamadas a herramientas en un dialecto XML entrenado explícitamente, y cubre cuatro idiomas: bosnio (bs), croata (hr), serbio (sr) e inglés (en). Su relevancia actual radica en que es uno de los pocos adaptadores abiertos con evaluación pública y reproducible en bosnio, con métricas por categoría de tool calling y una línea de evaluación de computer-use publicada con predicciones por ítem.

Arquitectura y tamaño heredan los del base Qwen3.5-9B (9B parámetros, transformer); el adaptador añade LoRA r64 / α128 sobre todas las capas lineales excepto la lm-head.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen/Qwen3.5-9B) + adaptador LoRA r64 / α128, all-linear, no-lm-head |
| Parametros totales | 9B (modelo base); adaptador LoRA de 0,8 GB en disco |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en este repo (solo adapter safetensors); existe release GGUF separada |
| Idiomas soportados | bs, hr, sr, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA adapter); merged y GGUF en repos separados |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-9B con LoRA de rango 64 y α 128 sobre todas las capas lineales salvo la lm-head. El entrenamiento se hizo en dos fases: la fase 1 parte del modelo previo v06 (Qwen3.5-9B con merge de SFT/DPO/PDV), y la fase 2 (v08) usa una mezcla "mix8x" de 116.377 filas y 34,4M tokens que incluye IFEval (30k), GSM8K (5k), tulu (5k), grupos de tareas propios (agentic-terminal, function-calling, bosnian-core, rag-memory) y un conjunto de comportamiento con contexto de herramientas ×5 (3.700 muestras con 16 herramientas y reglas en el system prompt: ambigüedad, rechazo, no_tool, confirmación, high_level, safety), más replay de v06 ×6. Hiperparámetros: lr 5e-6, 1.200 pasos, 4×MI250X.

La innovación destacable no es arquitectónica sino de datos: el adaptador se entrena con el system prompt real de agente (16 herramientas y reglas) y con un dialecto XML de tool calling concreto, `<tool_call>{"name": "ALAT", "arguments": {...}}</tool_call>`, que el modelo aprende a emitir. El nombre "nonthink" indica que se entrena sin modo de razonamiento extendido (sin etiquetas think).

## Capacidades

- Generación de texto conversacional en bs, hr, sr y en.
- Tool calling / function calling en dialecto XML entrenado, con selección de herramienta, precisión de argumentos, multi-tool, argumentos anidados, recuperación de errores y multi-turno.
- Comportamiento de agente: rechazo correcto, no_tool correcto, confirmación, preferencias de alto nivel y safety.
- Seguimiento de instrucciones (IFEval prompt-strict) y matemáticas de escuela primaria (GSM8K).
- Razonamiento multi-paso dentro de conversaciones de agente con contexto de herramientas.
- Capacidades multilingües centradas en bosnio ijekavica, con croata, serbio e inglés.
- No incluye visión, audio ni modo thinking (variante nonthink).

## Casos de uso

- Atención al cliente automatizada en bosnio/croata/serbio: el adaptador mantiene el comportamiento de tool calling del base y mejora el bosnio ijekavica (79,1 % en BS golden frente a 74,4 % del base), adecuado para agentes que consultan pedidos o cuentas vía herramientas.
- Agentes de terminal y automatización de tareas: entrenado con el grupo agentic-terminal y con un conjunto de comportamiento que incluye confirmación y safety, útil para asistentes que ejecutan comandos con aprobación explícita.
- Integración en pipelines RAG con memoria: el grupo rag-memory del mix de entrenamiento cubre recuperación y memoria conversacional; el modelo puede encadenar búsquedas y responder con el contexto recuperado.
- Enrutado de herramientas en asistentes de empresa: tool_selection y argument_accuracy al 100 % en el tool bench de 72 casos permiten usar el modelo como planificador de llamadas en un orquestador.
- Evaluación y despliegue de agentes en idiomas del antiguo yugoslavo: BS-Eval v1 (400 tareas) da 72,75 % global con ijekavica 98,3 %, instr 98,8 % y tool_call 100 %, lo que lo hace apto para productos locales donde el inglés no es suficiente.
- Generación de respuestas seguras con rechazo controlado: refusal_correctness y safety al 100 % en el tool bench permiten usarlo en flujos donde hay que negarse a acciones no permitidas.
- Computer-use / GUI grounding: la línea de evaluación `cua` del mismo autor reporta ScreenSpot-Pro 1.355/1.581 = 85,71 %, relevante si se combina el adaptador con un entorno de control de interfaz.

## Benchmarks y rendimiento

| Metrica | v08 (este adaptador) | v06 (anterior) | Qwen3.5-9B base |
|---|---|---|---|
| BS golden (43) | 79,1 % | 72,1 % | 74,4 % |
| EN golden (30) | 96,7 % | 93,3 % | 96,7 % |
| Tool bench (72) | 98,6 % (71/72) | 100,0 % | 97,2 % |
| GSM8K strict | 0,845 | 0,925 | 0,790 |
| IFEval prompt-strict | 0,730 | 0,795 | 0,830 |
| BS-Eval v1 (400 tareas) | 72,75 % | 72,0 % | 72,5 % |

Desglose de BS-Eval v1 para v08: ijekavica 98,3 %, instrucciones 98,8 %, tool_call 100 %, pdv_math 40,0 %, table 41,7 %. Desglose del tool bench por categoría: tool_selection, argument_accuracy, high_level_preference, refusal_correctness, safety, no_tool_correctness, multi_tool, nested_arguments, error_recovery y multi_turn al 100 %; ambiguity_handling 75 % (3/4). Benchmark de computer-use: ScreenSpot-Pro 1.355/1.581 = 85,71 % (DOI 10.5281/zenodo.24732632).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del base Qwen3.5-9B y de la cuantización elegida (el repo solo contiene el adaptador de 0,8 GB).
- GPU recomendadas: el entrenamiento se hizo en 4×MI250X (LUMI-G); para inferencia no se especifican GPU concretas.
- Cabe en GPU consumer: no disponible como dato explícito; existe release GGUF separada que permitiría cuantización, pero no se detallan requisitos.
- Opciones de despliegue: carga vía transformers + peft (`PeftModel.from_pretrained` sobre Qwen/Qwen3.5-9B en bfloat16); despliegue con vLLM, llama.cpp, Ollama o TGI requiere usar las releases merged o GGUF publicadas aparte.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bs-qwen35-9b-agent-nonthink-v08 (este) | 9B + LoRA r64 | no disponible | BS golden 79,1 %; tool bench 98,6 %; GSM8K 0,845; IFEval 0,730 | Apache-2.0 | adapter, merged y GGUF en repos separados |
| bs-qwen35-9b-agent-nonthink-v06 | 9B + LoRA | no disponible | BS golden 72,1 %; tool bench 100 %; GSM8K 0,925; IFEval 0,795 | Apache-2.0 | adapter publicado |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | BS golden 74,4 %; tool bench 97,2 %; GSM8K 0,790; IFEval 0,830 | Apache-2.0 | modelo base completo |
| shaban2024/Qwen3.5-9B-BOS-Q8-NonThinking | 9B (Q8) | no disponible | no disponible | no disponible | cuantizado Q8 en HF |

## Limitaciones y advertencias

- GSM8K (0,845) e IFEval (0,730) son inferiores a v06 (0,925 / 0,795) y al base (0,790 / 0,830): el SFT sobre una mezcla grande cambia el estilo de respuesta; para matemáticas usar v06 y para instrucciones el base o v06.
- La aritmética sobre dinero no es fiable (BA-ERP eval 4/14 en v06); se necesita una capa determinista para cálculos monetarios.
- ambiguity_handling es la categoría más débil del tool bench (75 %, 3/4).
- Los conjuntos de evaluación son pequeños (43/30/72/200): diferencias de 1–2 casos son ruido y no deben interpretarse como mejoras significativas.
- El repositorio solo contiene el adaptador LoRA; no hay merged ni GGUF aquí, y los espejos (GitCode/AtomGit, CSDN) no se actualizan, por lo que pueden faltar correcciones como el tokenizer del 2026-12-05.
- Los datos de entrenamiento mezclan fuentes públicas (tulu-3, IFEval-personas, GSM8K) e internas; la procedencia por fuente no está auditada del todo, así que para uso comercial hay que revisar DATA_PROVENANCE.
- Riesgo de alucinación y sesgos: no se documentan sesgos específicos en la información disponible; el riesgo de alucinación es el propio de un modelo de 9B sin capa de verificación.
- Licencia Apache-2.0 en base y adaptador, sin restricciones comerciales declaradas, pero condicionada a la auditoría de procedencia de datos mencionada.

## Enlaces

- Hugging Face (adaptador): https://huggingface.co/BH-Language-AI/bs-qwen35-9b-agent-nonthink-v08
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Versión anterior v06: https://huggingface.co/BH-Language-AI/bs-qwen35-9b-agent-nonthink-v06
- Release GGUF: https://huggingface.co/BH-Language-AI/bs-qwen35-9b-agent-nonthink-v08-gguf
- Release merged: https://huggingface.co/BH-Language-AI/bs-qwen35-9b-agent-nonthink-v08-merged
- Modelo de partida bosnio Q8: https://huggingface.co/shaban2024/Qwen3.5-9B-BOS-Q8-NonThinking
- Benchmark computer-use (DOI): https://doi.org/10.5281/zenodo.24732632
- Repositorio cua: https://github.com/gamai-io/cua
- Evidencia de acciones firmadas gama-mandate (DOI): https://doi.org/10.5281/zenodo.24732646
