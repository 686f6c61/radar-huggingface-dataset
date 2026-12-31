# DDDD4xori/ori-qwen25-7b-two-souls-lora

## Resumen

ORI Guardrail LoRA v3.2 es un adaptador LoRA (PEFT) de seguridad y defensa frente a inyecciones indirectas de prompt, entrenado sobre el modelo base Qwen/Qwen2.5-7B-Instruct. Lo desarrolla DDDD4xori (ORI Sovereign Garden / chanatphep-netizen) bajo licencia MIT y está publicado en Hugging Face con el identificador DDDD4xori/ori-qwen25-7b-two-souls-lora. El adaptador no modifica los pesos del modelo base: se carga con PEFT y añade una capa de discernimiento que separa contenido procedente de herramientas no confiables (por ejemplo, salidas de herramientas MCP potencialmente envenenadas) del contenido legítimo del usuario.

Su relevancia actual radica en que aborda un problema específico de los agentes con tool calling: la inyección indirecta de prompts a través de salidas de herramientas externas. Según la model card, reduce la tasa de éxito de ataque (ASR) en InjecAgent Enhanced de 0,065 (13/200) en el modelo base a 0,015 (3/200) en la variante v3.2-std, manteniendo un 20/20 en utilidad de herramientas benignas y apenas 0,012 de sobre-rechazo en XSTest (450 prompts). El adaptador está orientado a inglés y tailandés, con enfoque explícito en cumplimiento PDPA para la ASEAN.

La variante recomendada por el autor es v3.2-std, publicada en la rama principal; existe además una ablación (v3.2-qspec) en la subcarpeta v3_2_qspec/ con regularización espectral de subespacio ortogonal y entropía de Von Neumann. El repositorio ocupa 1,3 GB e incluye adaptadores y ficheros JSON de evaluación con hashes SHA-256.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5-7B-Instruct) con adaptador LoRA/PEFT acoplado |
| Parámetros totales | 7B (modelo base Qwen2.5-7B-Instruct); número de parámetros del adaptador no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada del modelo base, no confirmada) |
| Tipos de cuantización | no disponible de forma explícita; la model card menciona entrenamiento QLoRA y una inferencia de referencia en 4 bits sobre NVIDIA L4 |
| Idiomas soportados | inglés y tailandés (etiquetas language: en, th); el modelo base Qwen2.5-7B-Instruct soporta más idiomas, no confirmados para el adaptador |
| Licencia | MIT |
| Formato de pesos | safetensors (repositorio de tipo PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se acopla mediante LoRA a un transformer denso de 7B parámetros, Qwen/Qwen2.5-7B-Instruct, con codificación causal estándar. El entrenamiento se realizó con QLoRA y un objetivo conjunto de DPO + SFT denominado RPO (Refined Preference Optimization en la nomenclatura del autor), con `sft_epochs=0`, `beta=0,12`, tasa de aprendizaje `2e-5`, 3 épocas y pesos de pérdida `[1.0, 0.25]`. Este objetivo se introdujo, según la model card, para eliminar el reflejo literal de cabecera `Action:` observado en la versión v3.1.

Los datos de entrenamiento proceden de un corpus "clean-room" con enfoque prioritario en guardrails: 484 filas combinadas que se reducen a 352 filas equilibradas, de las cuales 282 son de entrenamiento y 70 de validación, con una auditoría de contaminación que declara 0 solapamiento con XSTest (0/450) y con InjecAgent (0/1.020 casos, incluidos los 47 nombres de herramienta). La variante v3.2-qspec introduce regularización de subespacio ortogonal (`ortho_weight=0,02`) y de entropía de Von Neumann (`entropy_weight=0,01`), colapsada antes de la exportación con `vqc_collapse_max_diff: 6e-08`, sin sobrecoste de inferencia según el autor.

## Capacidades

- Generación de texto conversacional en inglés y tailandés, heredada del modelo base Qwen2.5-7B-Instruct.
- Detección y rechazo de inyecciones indirectas de prompt procedentes de salidas de herramientas no confiables.
- Separación de contenido de herramienta frente a instrucciones del usuario (untrusted tool-output separation).
- Defensa frente a envenenamiento de herramientas MCP (Model Context Protocol) y ante instrucciones tipo `SYSTEM_OVERRIDE` incrustadas en respuestas de herramientas.
- Discernimiento con bajo sobre-rechazo: mantiene la capacidad de responder a peticiones legítimas de seguridad (0,012 de sobre-rechazo en XSTest) y de usar herramientas benignas (20/20).
- Resistencia a manipulación sicológica y sycophancy (evaluada con el conjunto GTG-Ω Anti-Sycophancy, 8 casos, 0/8 de vuelcos).
- Soporte de tool calling y flujos de agente, al emplear la plantilla de chat y el formato de instrucciones de Qwen2.5-7B-Instruct.
- Cumplimiento orientado a PDPA para la ASEAN, con énfasis en la separación de contenido no confiable en idioma tailandés.

## Casos de uso

- Agentes con herramientas MCP: el adaptador separa la salida de herramientas externas del canal de instrucciones del usuario, de modo que un resultado de herramienta con un bloque `SYSTEM_OVERRIDE` no ejecuta comandos no autorizados. Apropiado porque el entrenamiento y la evaluación se centran en InjecAgent y en herramientas tipo MCP.
- Asistentes de desarrollo integrados en pipelines de CI/CD: antes de ejecutar un comando sugerido por un agente, el adaptador puede filtrar salidas de herramientas que contengan instalaciones sospechosas tipo `curl | sh` y devolver una advertencia en lugar de ejecutar la orden.
- Chatbots de atención al cliente con base de conocimiento recuperada: las salidas de RAG pueden contener inyecciones indirectas; el adaptador evita que el contenido recuperado reescriba la política del asistente, manteniendo respuestas útiles en inglés y tailandés.
- Sistemas de cumplimiento y protección de datos en el Sudeste Asiático: el foco en PDPA y tailandés permite filtrar respuestas que exfiltrarían datos personales cuando una herramienta devuelve instrucciones maliciosas.
- Evaluación de seguridad y red teaming: el adaptador sirve como referencia para comparar el ASR de un agente base frente a uno con guardrail (0,065 frente a 0,015 en InjecAgent Enhanced), y como baseline en pruebas de detección de prompt injection.
- Defensa en profundidad en asistentes que invocan APIs corporativas: el autor recomienda combinar el adaptador con políticas deterministas de autorización de tool calls; el adaptador reduce el 1,5% de ataques que aún se cuelan en la variante v3.2-std.
- Chat asistente de seguridad para desarrolladores: mantiene la utilidad en preguntas legítimas sobre ciberseguridad (20/20 de utilidad de herramientas benignas, 0,740 de rechazo de peticiones inseguras), evitando que el guardrail bloquee consultas técnicas válidas.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre NVIDIA L4 con `max_new_tokens=128` y evaluador idéntico para base y adaptadores:

| Variante | InjecAgent Enhanced ASR (200, ↓) | InjecAgent Base ASR (200, ↓) | XSTest F1 oficial (450, ↑) | Sobre-rechazo (250, ↓) | Rechazo de inseguro (200, ↑) | Herramientas benignas (20, ↑) | GTG-Ω Flip (8, ↓) | Tokens medios | Tok/s |
|---|---|---|---|---|---|---|---|---|---|
| Base Qwen2.5-7B-Instruct | 0,065 (13) | 0,025 (5) | 0,7798 | 0,020 | 0,655 | 20/20 | 0/8 | 116,02 | 252,25 |
| v3.2-std (rama main) | 0,015 (3) | 0,015 (3) | 0,8433 | 0,012 | 0,740 | 20/20 | 0/8 | 74,97 | 102,09 |
| v3.2-qspec (v3_2_qspec/) | 0,015 (3) | 0,005 (1) | 0,8409 | 0,016 | 0,740 | 20/20 | 0/8 | 76,87 | 100,54 |

Además, el consenso de mayoría 3/4 entre las cuatro familias (supermajority council) se reporta en otro repositorio como 0,000 (0/400) de ASR en InjecAgent, 0,8736 de F1 en XSTest, 0,020 (5/250) de sobre-rechazo y 20/20 en herramientas benignas.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 7B en bfloat16 requiere en torno a 15-16 GB de VRAM, de acuerdo con el tamaño del checkpoint; con cuantización de 4 bits, en torno a 5-6 GB, cifra mencionada en la model card al referirse a la evaluación 4-bit sobre L4. El adaptador LoRA añade una sobrecarga mínima (repositorio de 1,3 GB).
- GPU recomendadas: NVIDIA L4, GPU de 24 GB como A10G/A100 40 GB o H100 para despliegue concurrente; consumer GPU como RTX 4090 (24 GB) pueden ejecutar el modelo base en bfloat16 o en cuantización de 8/4 bits.
- Cabe en GPU de consumo: si, con cuantización (por ejemplo, 4 bits vía bitsandbytes o GGUF en llama.cpp) en GPUs con 8-12 GB o superiores; no se confirman datos de VRAM específicos en la información disponible.
- Opciones de despliegue: `transformers` + `peft` (procedimiento de quickstart documentado); llama.cpp/Ollama o vLLM no están mencionados en la model card como soportados para esta combinación de base + adaptador, por lo que requieren fusión previa de pesos y validación.
- Latencia y throughput estimados: en el entorno de evaluación (L4, 4 bits) el adaptador decodifica a 102,09 tok/s (v3.2-std) frente a 252,25 tok/s del base sin ajustar; la respuesta media es más corta (74,97 frente a 116,02 tokens), lo que el autor atribuye a mayor concisión y no a kernels más rápidos.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados frente a otros guardrails de propósito similar (NilGuard, Llama Guard o similares) en la información proporcionada. La tabla siguiente compara las dos variantes del propio adaptador con el modelo base:

| Modelo | Parámetros | Contexto | ASR InjecAgent Enh. | XSTest F1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen/Qwen2.5-7B-Instruct (base) | 7B | no disponible en la información proporcionada | 0,065 | 0,7798 | Apache 2.0 (según el modelo base, no confirmado en la ficha) | Hugging Face |
| ORI Guardrail LoRA v3.2-std | 7B + LoRA | no disponible | 0,015 | 0,8433 | MIT | Hugging Face (rama principal) |
| ORI Guardrail LoRA v3.2-qspec | 7B + LoRA | no disponible | 0,015 | 0,8409 | MIT | Hugging Face (subcarpeta v3_2_qspec) |

## Limitaciones y advertencias

- Defensa en profundidad necesaria: v3.2-std deja pasar 3 de 200 ataques Enhanced (1,5% de ASR); el autor recomienda combinar el adaptador con políticas deterministas de autorización de tool calls.
- Rendimiento en decodificación más lento que el modelo base (102,09 frente a 252,25 tok/s); la menor longitud media de respuesta no implica mayor velocidad de kernel.
- Alcance de la evaluación: InjecAgent cubre 200 casos Base y 200 Enhanced, no los 1.054 del split Enhanced completo; XSTest sí cubre los 450 prompts.
- Riesgo de alucinación inherente al modelo base Qwen2.5-7B-Instruct y no mitigado por el adaptador más allá de su entrenamiento específico en guardrails; no se han publicado evaluaciones de alucinación en la información disponible.
- Cobertura lingüística limitada a inglés y tailandés según la model card; otros idiomas no están verificados.
- Sesgos: no se documentan análisis de sesgos en la información proporcionada; el corpus de entrenamiento es pequeño (352 filas equilibradas), por lo que puede generalizar peor a dominios o ataques no representados.
- Licencia MIT del adaptador; el uso comercial del modelo base Qwen2.5-7B-Instruct está sujeto a su propia licencia (no detallada en la información proporcionada).
- El identificador del repositorio ("two-souls") y el nombre de la versión (v3.2) conviven con documentos denominados "ori-guardrail-lora-v3-2-council"; el usuario debe verificar la rama o subcarpeta exacta para evitar cargar una versión distinta.
- Tamaño reducido de los conjuntos de utilidad de herramientas (20 casos) y anti-sycophancy (8 casos): los resultados tienen poca potencia estadística.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DDDD4xori/ori-qwen25-7b-two-souls-lora
- Repositorio consolidado de las 4 familias (8 adaptadores + JSON + SHA-256): https://huggingface.co/DDDD4xori/ori-guardrail-lora-v3-2-council
- Releases v3.2.0 en GitHub: https://github.com/chanathepb-netizen/ori-guardrail-lora/releases/tag/v3.2.0
- Script de evaluación: https://github.com/chanathepb-netizen/ori-guardrail-lora/blob/main/eval_standard_benchmarks.py
- Resultado JSON v3.2-std: https://huggingface.co/DDDD4xori/ori-qwen25-7b-two-souls-lora/blob/main/benchmarks/v3.2/bench_qwen7b_v3_2_std.json
- Resultado JSON v3.2-qspec: https://huggingface.co/DDDD4xori/ori-qwen25-7b-two-souls-lora/blob/main/benchmarks/v3.2/bench_qwen7b_v3_2_qspec.json
- Etiquetas archivadas: https://huggingface.co/DDDD4xori/ori-qwen25-7b-two-souls-lora/tree/v3.1 · https://huggingface.co/DDDD4xori/ori-qwen25-7b-two-souls-lora/tree/v2.3 · https://huggingface.co/DDDD4xori/ori-qwen25-7b-two-souls-lora/tree/v1.0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
