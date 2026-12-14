# eduardolopezamaya/duo-phone-tools-qwen3.5-4b-lora

## Resumen

Duo Phone Tools es un adaptador LoRA sobre el modelo Qwen/Qwen3.5-4B, desarrollado por Eduardo López Amaya, que convierte al modelo base en un asistente especializado en la invocación de herramientas de un iPhone simulado. El adaptador se ha entrenado mediante SFT (supervised fine-tuning) con el framework Halo 1.3.0 y está pensado para la competición WhiteCircle Halo (track ft-hf). Resuelve el problema de seleccionar la herramienta correcta con argumentos válidos dentro de un conjunto de 96 herramientas de una app de telefonía, pidiendo confirmación antes de acciones sensibles como enviar mensajes, llamar, compartir o borrar.

El modelo es un adaptador de bajo rango (LoRA r=32, alpha=32) con 0,2 GB de pesos, que se aplica sobre un transformer denso de 4.000 millones de parámetros. Soporta inglés y español, y su entrenamiento se realizó sobre 7.378 filas durante 2 épocas (1.808 pasos) en una única GPU RTX PRO 6000 en 50 minutos y 59 segundos, alcanzando una pérdida final de entrenamiento de aproximadamente 0,23.

Su relevancia actual radica en que demuestra un caso de uso muy concreto de tool calling fiable en modelos pequeños: el adaptador mejora la tasa de acierto del modelo base del 80,6% al 97,8% en un conjunto de 153 ítems escritos a mano, y del 71,7% al 92,3% en un conjunto de 100 ítems de plantilla con semilla nueva. Es un ejemplo de cómo el fine-tuning selectivo puede especializar un modelo de 4B para una tarea de agente acotada sin sacrificar capacidades generales de forma significativa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.5) con adaptador LoRA (PEFT) |
| Parámetros totales | 4.000 millones (modelo base Qwen/Qwen3.5-4B) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el entrenamiento usó max length 4096) |
| Tipos de cuantización | no disponible (el adaptador se distribuye en safetensors; la cuantización depende del despliegue del base) |
| Idiomas soportados | inglés, español |
| Licencia | CC BY 4.0 (adaptador); el base Qwen/Qwen3.5-4B mantiene Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Rango LoRA | 32 (alpha 32, dropout 0.05) |
| Módulos adaptados | q/k/v/o/gate/up/down |
| Tamaño del repositorio | 0,2 GB |
| Checkpoint | 1808 de la run 4 (2 épocas) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-4B, un transformer denso de 4.000 millones de parámetros en modo solo texto. La técnica de ajuste es LoRA con rango 32, alpha 32 y dropout 0,05, aplicada a los módulos de atención (q, k, v, o) y a los módulos feed-forward (gate, up, down). El entrenamiento se realizó con Halo SFT 1.3.0, con optimizador de tasa de aprendizaje 1e-4, scheduler coseno, 90 pasos de warmup, batch 4 x 2, longitud máxima 4096 y semilla 3407. La pérdida se calcula únicamente sobre el último turno del asistente de cada fila.

Los datos de entrenamiento son 7.378 filas generadas sintéticamente en AWS Bedrock por modelos de pesos abiertos: Z.AI GLM-5 escribió los escenarios, y DeepSeek V3.2, GLM-5 y Kimi K2.5 generaron las respuestas. Solo se conservaron las conversaciones en las que los scripts de herramientas reales se ejecutaron sobre un iPhone simulado y un scorer determinista aprobó todos los turnos. 800 de las filas provienen de HuggingFaceTB/smoltalk (smol-constraints) para instruction following. No hay salida de Claude en los datos de entrenamiento; los agentes de Claude Code (claude-opus-5-5, claude-sonnet-5-5) escribieron el código y el pipeline, y generaron únicamente los conjuntos de evaluación OOD.

## Capacidades

- Invocación de herramientas (tool calling / function calling) sobre un conjunto de 96 herramientas de una app de iPhone simulada, con argumentos válidos en formato XML de Qwen.
- Petición de confirmación antes de ejecutar acciones sensibles: enviar mensajes, llamar, compartir o borrar.
- Preguntas de aclaración cuando falta información para completar una llamada a herramienta.
- Respuesta sin herramienta cuando ninguna es necesaria.
- Notificación explícita cuando una herramienta falla.
- Conversación multi-turno en inglés y español.
- Modo thinking desactivado (la model card indica "thinking off").
- Instruction following básico (entrenado parcialmente con smol-constraints).

## Casos de uso

- Asistente de voz para iPhone simulado: el adaptador selecciona la herramienta correcta entre 96 opciones y construye argumentos válidos, lo que lo hace adecuado para prototipos de asistentes móviles que deban confirmar acciones sensibles antes de ejecutarlas.
- Automatización de tareas de comunicación con confirmación humana: el modelo pregunta antes de enviar mensajes, llamar o compartir, lo que encaja en flujos donde se exige un paso de validación explícito por parte del usuario.
- Evaluación de pipelines de tool calling: sirve como referencia para medir la fiabilidad de la selección de herramientas y la validez de argumentos en entornos controlados con un scorer determinista.
- Investigación en fine-tuning de modelos pequeños para agentes: el adaptador demuestra que un modelo de 4B puede especializarse en una tarea acotada con 7.378 filas y una GPU consumer-profesional en menos de una hora.
- Gestión de contactos y lugares simulados: con 18 lugares y contactos inventados, el modelo puede resolver consultas y acciones sobre un grafo de datos acotado, útil para pruebas de integración de apps de telefonía.
- Base para adaptadores multilingües EN/ES en asistentes de dispositivo: el soporte de ambos idiomas permite reutilizar el enfoque para otras apps con conjuntos de herramientas propios.
- Despliegue en producción con vLLM: la model card documenta el servicio con `--enable-lora --max-lora-rank 32 --lora-modules duo=<adapter dir>`, lo que facilita integrarlo en infraestructuras existentes de inferencia.

## Benchmarks y rendimiento

Tasa de acierto en porcentaje. Un ítem se considera aprobado solo si herramienta, argumentos, comportamiento y grounding pasan simultáneamente (scorer propio, sin modelo juez). Decodificación greedy, 3 semillas, RTX PRO 6000, vLLM 0.32.0.

| Conjunto | Comparador (base) | Run 4 |
|---|---:|---:|
| 153 ítems escritos a mano (base) | 80,6 | 97,8 |
| Semilla nueva 1 (100 ítems de plantilla, base) | 71,7 | 92,3 |
| OOD v3 (150 ítems, run 3, jobs originales) | 86,2 | 90,4 |
| OOD v3 (run 3, rerun independiente) | 85,8 | 91,1 |

La mejora pareada sobre la run 3 en OOD v3 fue de +4,2 puntos porcentuales (IC 95% [0,2; 8,4]). El rerun independiente encontró +5,3 [1,6; 9,6].

Comprobación general frente al base (puntos porcentuales, IC 95%):

| Benchmark | Diferencia vs. base |
|---|---:|
| IFEval | -3,0 [-8,0; +2,0] |
| MMLU-Pro | +2,6 [-0,4; +5,6] |
| GSM8K | -0,3 [-2,3; +1,7] |
| BFCL v3 | +3,5 [+0,5; +7,0] |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un adaptador sobre un base de 4B, el requisito depende de la cuantización del base (orientativamente, un 4B en bf16 requiere alrededor de 8 GB de VRAM, y en cuantizaciones de 4 bits alrededor de 3-4 GB, aunque estos valores no están confirmados en la información proporcionada).
- GPU recomendadas: RTX PRO 6000 (usada en entrenamiento y evaluación); el base de 4B es apto para GPUs consumer de gama alta como RTX 4090.
- Cabe en GPU consumer: sí, con el base de 4B en cuantización adecuada; no confirmado explícitamente para el adaptador.
- Opciones de despliegue: transformers + PEFT, y vLLM con `--enable-lora --max-lora-rank 32 --lora-modules duo=<adapter dir>`, además de `--language-model-only --enable-auto-tool-choice --tool-call-parser qwen3_coder`.
- Nota de compatibilidad: las claves del adaptador se guardan como `model.layers.N...`, pero vLLM 0.32 con Qwen3.5 espera `model.language_model.layers.N...`; sin renombrarlas, vLLM ignora el adaptador silenciosamente. El código de evaluación del repositorio renombra las claves y falla de forma explícita si el adaptador responde como el base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Duo Phone Tools (este) | 4B (base) + LoRA | no disponible | Tool calling de iPhone, EN/ES | CC BY 4.0 (adaptador), Apache-2.0 (base) | Hugging Face |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | Modelo generalista | Apache-2.0 | Hugging Face |
| Alternativas de tool calling de 4B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa con alternativas no está disponible.

## Limitaciones y advertencias

- Alcance muy estrecho: 96 herramientas de una sola app, un reloj, 18 lugares y contactos inventados. No es un asistente general.
- La evaluación es propia del autor; OOD v3 es el conjunto usado para seleccionar la run 4.
- Los conjuntos OOD fueron escritos por un modelo Claude y puntuados por el scorer del autor sin revisión humana.
- IFEval fue 3 puntos inferior al base, con un intervalo de confianza que incluye cero.
- No se ha probado en contexto largo, visión ni seguridad.
- Un solo seed de entrenamiento; no se ha probado en un teléfono real.
- vLLM con batching no es bit-exacto, por lo que las puntuaciones varían unas décimas entre jobs.
- El adaptador funciona peor con un system prompt distinto al de la app Duo, ya que se entrenó con ese prompt concreto.
- Uso previsto: investigación y la submission de la competición. No debe usarse para enviar mensajes, llamar o borrar datos sin un paso de confirmación humana en la app, aunque el modelo esté entrenado para preguntar primero.
- La licencia CC BY 4.0 del adaptador exige atribución; el modelo base conserva su propia licencia Apache-2.0.
- Los datos de entrenamiento incluyen salidas de GLM-5 y DeepSeek V3.2 (MIT), Kimi K2.5 (MIT modificada con cláusula de atribución para productos muy grandes) y Qwen2.5-72B-Instruct (licencia Qwen), lo que puede condicionar la redistribución en determinados contextos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eduardolopezamaya/duo-phone-tools-qwen3.5-4b-lora
- Writeup: https://huggingface.co/spaces/eduardolopezamaya/duo-phone-tools-halo
- Código y configuraciones: https://github.com/loama/halo/tree/submission/competition/duo-phone-tools
- Dataset de entrenamiento: https://huggingface.co/datasets/eduardolopezamaya/duo-phone-tools-sft (config `run4`)
- Dataset de evaluación: https://huggingface.co/datasets/eduardolopezamaya/duo-phone-tools-eval
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
