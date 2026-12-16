# nectec/Pathumma-llm-text-qwen4-35b-a3b-4.1.0

## Resumen

Pathumma-llm-text-qwen4-35b-a3b-4.1.0 es un ajuste fino en tailandés desarrollado por NECTEC sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer MoE (mixture of experts) de la familia Qwen4. El modelo aborda un problema concreto de los modelos multilingües genéricos aplicados al tailandés: la fuga de caracteres de otros sistemas de escritura (chino, principalmente) en las respuestas en tailandés. Para ello combina dos intervenciones fusionadas directamente en los pesos: una edición del output head mediante Wisp (weight-space programming) que elimina la fuga de scripts extranjeros, y un ajuste fino LoRA ligero (rank 16, alpha 32, 1 epoch, 33.054 conversaciones) orientado a mejorar el seguimiento de instrucciones y el tool calling en tailandés.

El checkpoint se distribuye en BF16 safetensors, con 56.823.261.843 parámetros en el Hub, un tamaño de repositorio de 113,7 GB y licencia Apache 2.0. El modelo conserva las capacidades del base (visión, razonamiento con modo thinking, tool calling, matemáticas) y añade una mejora sustancial en la limpieza del output en tailandés: la tasa de respuestas tailandesas sin contaminación de scripts extranjeros pasa del 57,2 % del base al 98,8 % con thinking desactivado. Está pensado para despliegues en producción donde el tailandés es el idioma principal de interacción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) |
| Parámetros totales | 56.823.261.843 (según metadatos del Hub) |
| Parámetros activos | no disponible (el nombre del modelo indica 35B-A3B, pero no se detalla en la información proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16 (checkpoint distribuido en BF16 safetensors) |
| Idiomas soportados | tailandés (th), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), compatible con transformers y vLLM |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Qwen4-35B-A3B: un transformer con mezcla de expertos, capacidades de visión (pipeline image-text-to-text), embeddings n-gram y MTP (multi-token prediction, según se desprende de la mención a los tensores no modificados). Sobre ese base se aplican dos cambios fusionados en los pesos finales: primero, un Wisp edit del output head (`lm_head.weight`) que proviene del modelo 9meo/Qwen4-35B-A3B-TH-FP8, manteniendo las filas de letras ASCII individuales en sus valores originales; segundo, un LoRA de rank 16 y alpha 32, learning rate 5e-5, una época y 33.054 conversaciones, fusionado con fuerza 0.5. En total se modifican `lm_head.weight` y otros 594 tensores; los pesos de expertos, visión, embeddings n-gram y MTP permanecen intactos respecto al base.

Los datos de entrenamiento se filtraron por longitud a 4.096 tokens y se componen de seis bloques: chat, comprensión lectora, razonamiento y seguimiento de instrucciones en tailandés y mixto (15.828 conversaciones generadas por el base con el head Wisp y filtradas por programa); tool calling en tailandés traducido de ToolACE y reparado (5.982); tool calling con razonamiento de Nemotron, zzzch y ToolACE (5.354); tareas de conocimiento y razonamiento en tailandés de NECTEC (3.799); mezcla de tool-use en tailandés (3.044); y el split de entrenamiento de Thai-ness (1.099 preguntas). Se eliminaron las preguntas solapadas con los conjuntos de evaluación. La estrategia de dejar que el modelo base responda la mayoría de los prompts mantiene el ajuste fino cerca del comportamiento original del base.

## Capacidades

- Generación de texto en tailandés e inglés, con razonamiento y modo thinking activable y desactivable.
- Razonamiento matemático (evaluado en MATH-500 en ambos idiomas).
- Tool calling y function calling: BFCL v3 con 79,9 puntos con thinking off y 80,6 con thinking on.
- Capacidades multimodales de visión heredadas del base (pipeline image-text-to-text), aunque el ajuste se centra en texto.
- Seguimiento de instrucciones (IFEval en tailandés e inglés).
- Conocimiento de exámenes tailandeses (ThaiExam) y tareas de evaluación en tailandés (OpenThaiEval).
- Generación limpia en tailandés sin fuga de caracteres de otros scripts (98,8 % con thinking off).
- Conversaciones multi-turno en tailandés y mixto tailandés-inglés.

## Casos de uso

- Atención al cliente en tailandés: el modelo gestiona conversaciones multi-turno en tailandés sin contaminación de caracteres chinos, un fallo habitual de los modelos multilingües genéricos que degrada la experiencia de usuario en producción.
- Asistentes con tool calling en tailandés: con BFCL v3 de 79,9-80,6 puntos, es adecuado para agentes que invocan APIs y funciones en flujos de atención o back-office donde las instrucciones y respuestas deben ser en tailandés.
- Automatización de tareas administrativas tailandesas: generación de respuestas, resúmenes y clasificación documental en tailandés con control de formato mediante IFEval (71,2 puntos en tailandés con thinking off).
- Tutoría y resolución de problemas matemáticos: MATH-500 con 93,0 puntos en inglés y 81,8 en tailandés (thinking off), útil en plataformas educativas bilingües.
- Evaluación y generación de contenido para exámenes tailandeses: el modelo está ajustado con datos de ThaiExam y NECTEC, lo que lo hace adecuado para tareas de conocimiento y razonamiento en el currículo tailandés.
- Pipelines de agentes con razonamiento multi-paso: el modo thinking on mejora el tool calling y el seguimiento de instrucciones (media de 83,2 frente a 81,9), útil en tareas que requieren planificación intermedia antes de invocar herramientas.
- Procesamiento de documentos con imagen y texto: al conservar la torre de visión del base, puede usarse en pipelines image-text-to-text con salida en tailandés.

## Benchmarks y rendimiento

Resultados publicados en la model card (porcentajes, mayor es mejor; negrita = mejor de la fila):

| Benchmark | Ítems | Base | Base + head | OpenThai 2.2 | Pathumma 4.1.0 |
|---|---:|---:|---:|---:|---:|
| Thai-ness (held-out), thinking off | 635 | 84,7 | 84,6 | **87,9** | 85,4 |
| ThaiExam, thinking off | 565 | 69,0 | 67,8 | **71,3** | 67,4 |
| OpenThaiEval, thinking off | 1.150 | 76,6 | 76,6 | 78,2 | **78,5** |
| IFEval Thai, thinking off | 215 | 70,2 | 70,7 | 67,4 | **71,2** |
| IFEval English, thinking off | 541 | **81,6** | 79,0 | 75,9 | 80,7 |
| MATH-500 Thai, thinking off | 500 | 82,0 | 80,6 | **83,0** | 81,8 |
| MATH-500 English, thinking off | 500 | 91,2 | 92,2 | 92,2 | **93,0** |
| Clean Thai output, thinking off | 500 | 57,2 | 98,2 | 98,0 | **98,8** |
| BFCL v3, thinking off | 3.641 | 75,3 | 75,3 | 76,5 | **79,9** |
| Media, thinking off | | 76,4 | 80,6 | 81,2 | **81,9** |
| Thai-ness (held-out), thinking on | 635 | 85,0 | **88,3** | 87,9 | 87,1 |
| ThaiExam, thinking on | 565 | 73,6 | 76,5 | 73,5 | **77,7** |
| OpenThaiEval, thinking on | 1.150 | **85,9** | 85,2 | **85,9** | 85,2 |
| IFEval Thai, thinking on | 215 | 66,5 | 69,3 | 66,5 | **70,7** |
| IFEval English, thinking on | 541 | 77,4 | 76,6 | 74,4 | **79,9** |
| MATH-500 Thai, thinking on | 500 | 76,4 | 76,2 | **78,8** | 76,0 |
| MATH-500 English, thinking on | 500 | 92,4 | 93,2 | 93,0 | **93,6** |
| Clean Thai output, thinking on | 500 | 7,8 | 94,4 | 96,4 | **97,6** |
| BFCL v3, thinking on | 3.641 | 78,6 | 78,8 | 78,8 | **80,6** |
| Media, thinking on | | 71,5 | 82,1 | 81,7 | **83,2** |

Notas de interpretación publicadas por el autor: la mayor parte de la mejora en salida tailandesa limpia proviene del head, no del ajuste fino; el fine-tune aporta sobre todo en tool calling (+4,6 puntos con thinking off); el ajuste no cambia de forma medible el conocimiento de exámenes tailandeses; OpenThai 2.2 supera en exámenes tailandeses con thinking off, mientras este modelo lo supera con thinking on y en seguimiento de instrucciones. Cada resultado es una única ejecución, la fuerza LoRA (0,5 frente a 1,0) se eligió tras observar estos mismos benchmarks (posible sesgo optimista), Thai-ness es un conjunto interno con 1.099 preguntas de entrenamiento y 635 held-out, BFCL cubre solo categorías de un turno y no es comparable con el leaderboard público, y MATH-500 y OpenThaiEval usan prompts y ajustes propios no comparables con otras model cards.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 114 GB solo de pesos (56,8 mil millones de parámetros × 2 bytes), más overhead de activaciones y KV cache; no disponible la cifra exacta publicada.
- GPU recomendadas para BF16: múltiples A100 80 GB, H100 80 GB o H200; no disponible la configuración exacta validada por el autor.
- En GPU de consumo: no cabe en BF16 en una sola RTX 4090 (24 GB). No se han publicado cuantizaciones GGUF ni AWQ/GPTQ en la información disponible, por lo que no se confirma que quepa en consumer GPU sin cuantizar.
- Opciones de despliegue: vLLM (el autor proporciona el comando `vllm serve` con `--trust-remote-code`, `--reasoning-parser qwen4` y `--tool-call-parser`), transformers (librería declarada). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento (media, thinking off / on) |
|---|---|---|---|---|---|
| Pathumma 4.1.0 (este) | 56,8 B (MoE) | no disponible | Apache 2.0 | Hugging Face | 81,9 / 83,2 |
| Qwen4-35B-A3B (base) | 56,8 B (MoE) | no disponible | Apache 2.0 | Hugging Face | 76,4 / 71,5 |
| OpenThai 2.2 (iapp/OpenThai2.2-Qwen4-35b-a3b) | no disponible (mismo base) | no disponible | no disponible | Hugging Face | 81,2 / 81,7 |
| Base + head (Wisp) | 56,8 B (MoE) | no disponible | Apache 2.0 | variante interna del autor | 80,6 / 82,1 |

OpenThai 2.2 y Pathumma 4.1.0 son ambos ajustes tailandeses del mismo base Qwen4-35B-A3B; Pathumma gana en tool calling, IFEval y MATH-500 en inglés, mientras OpenThai 2.2 gana en exámenes tailandeses con thinking off.

## Limitaciones y advertencias

- Cada resultado de benchmark es una única ejecución; diferencias de uno o dos puntos pueden ser ruido, especialmente en conjuntos pequeños.
- La fuerza LoRA (0,5 frente a 1,0) se seleccionó tras observar los mismos benchmarks de evaluación, por lo que las puntuaciones pueden ser ligeramente optimistas.
- Thai-ness es un conjunto interno; el modelo se entrenó con 1.099 preguntas del mismo y se evaluó en 635 held-out, con casi-duplicados excluidos del entrenamiento.
- El fine-tune no mejora de forma medible el conocimiento de exámenes tailandeses (ThaiExam, OpenThaiEval, Thai-ness) frente a base + head.
- BFCL v3 cubre solo categorías de un turno y se puntuó con el comprobador AST `bfcl-eval`, por lo que no es comparable con el leaderboard público.
- MATH-500 y OpenThaiEval usan prompts y ajustes propios del autor, no comparables con otras model cards.
- El modelo está orientado a tailandés e inglés; no se declara soporte para otros idiomas.
- Riesgo de alucinación no cuantificado en la información proporcionada.
- Licencia Apache 2.0: uso comercial permitido con atribución y avisos correspondientes.
- El despliegue requiere `--trust-remote-code` en vLLM y la librería transformers; el checkpoint es de 113,7 GB, lo que exige infraestructura multi-GPU para BF16.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nectec/Pathumma-llm-text-qwen4-35b-a3b-4.1.0
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Output head Wisp de origen: https://huggingface.co/9meo/Qwen4-35B-A3B-TH-FP8
- Ajuste tailandés comparable (OpenThai 2.2): https://huggingface.co/iapp/OpenThai2.2-Qwen4-35b-a3b
