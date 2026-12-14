# DecentSanage/adaption_triage_rich

## Resumen

`adaption_triage_rich` es un adaptador LoRA (PEFT) entrenado sobre el modelo base `google/gemma-4-31B-it`, desarrollado por el usuario DecentSanage con la herramienta AutoScientist de Adaption Labs. No se trata de un modelo completo, sino de un conjunto de pesos de adaptación de rango 16 que se acoplan al modelo base para especializarlo mediante aprendizaje supervisado (SFT) en un dominio concreto: finanzas personales, con una distribución de datos muy desequilibrada (99% del corpus dedicado a ese ámbito).

El adaptador resuelve el problema de especialización de un modelo generalista de 31B de parámetros en tareas de triaje y respuesta financiera personal, sin necesidad de reentrenar el modelo completo. Al ser un LoRA de rango bajo (r=16, alpha=16) aplicado a los módulos de atención y MLP, el coste de entrenamiento y el tamaño del artefacto resultante son reducidos (0,5 GB en el repositorio), lo que facilita su distribución y su fusión con el modelo base en producción.

Su relevancia es limitada y muy específica: se publica como un experimento de Adaption AutoScientist, no como un modelo de propósito general. La model card no aporta información sobre la longitud de contexto, los idiomas soportados ni benchmarks estándar, y el único dato de evaluación disponible es una tasa de victoria del 56% frente al modelo base en el dominio de finanzas personales. Es, por tanto, un artefacto de nicho que debe evaluarse con cautela antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only `google/gemma-4-31B-it` |
| Parametros totales | no disponible (el adaptador LoRA tiene r=16; el modelo base declara 31B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Peso del adaptador en FP32 (sin cuantizar); el modelo base admite las cuantizaciones habituales de Gemma |
| Idiomas soportados | no disponible (heredados del modelo base, no declarados) |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre `google/gemma-4-31B-it`, un transformer decoder-only de 31B de parámetros. El LoRA se aplica a los módulos `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`, con rango r=16, alpha=16 y dropout de 0,05. El entrenamiento se realizó en precisión mixta BF16, manteniendo los pesos entrenables como maestros FP32, y el adaptador se guarda directamente en FP32 sin cuantizar.

Los hiperparámetros de SFT incluyen una única época, learning rate de 3e-5, scheduler coseno con 0,5 ciclos, warmup del 10%, weight decay de 0,02, `max_grad_norm` de 1, batch size máximo y `train_on_inputs` desactivado (solo se calcula la pérdida sobre las respuestas). El conjunto de datos consta de 9.620 filas en formato chat, con una distribución de dominios muy desequilibrada: finanzas personales (99%), how-to (1%), geografía (1%) y tecnología (1%). No se documenta el número de tokens de entrenamiento ni la composición detallada del dataset, y no se menciona RLHF ni DPO.

## Capacidades

- Generación de texto conversacional en formato chat, heredada del modelo base Gemma.
- Especialización en respuestas de finanzas personales (triaje y orientación), que es el dominio dominante del corpus de entrenamiento.
- Capacidad de razonamiento y conocimiento general heredada del modelo base de 31B, aunque potencialmente degradada por el ajuste estrecho.
- Soporte de tool calling y function calling: no disponible en la información proporcionada (depende del modelo base, no se documenta).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (no se declaran idiomas).
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Triaje financiero automatizado: el adaptador puede clasificar y priorizar consultas de usuarios sobre finanzas personales (presupuestos, deudas, ahorro) gracias al ajuste SFT sobre el corpus triage-rich, antes de derivar a un agente humano o a un sistema especializado.
- Asistente de orientación financiera básica: respuesta a preguntas frecuentes sobre gestión de gastos y planificación, aprovechando el 99% de datos de finanzas personales del entrenamiento.
- Filtrado y enrutamiento en mesas de ayuda: uso del adaptador para etiquetar tickets entrantes según su temática financiera y su urgencia, integrándolo en un pipeline de clasificación previo a la atención humana.
- Generación de respuestas borrador en atención al cliente: producción de borradores de respuesta que un operador revisa y aprueba, reduciendo el tiempo de primera respuesta en consultas financieras.
- Prototipado de experimentos de Adaption AutoScientist: servir como referencia reproducible para equipos que quieran evaluar el flujo de entrenamiento SFT con LoRA de la plataforma Adaption sobre un modelo de 31B.
- Investigación sobre especialización con LoRA: estudio del efecto de un corpus desequilibrado (99% de un dominio) en el comportamiento del modelo base, midiendo la degradación en dominios minoritarios (how-to, geografía, tecnología).

## Benchmarks y rendimiento

La model card solo reporta una métrica de evaluación: la tasa de victoria frente al modelo base en el dominio de finanzas personales.

| Dominio | Win rate vs. modelo base |
|---|---|
| personal-finance | 56% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La evaluación se realizó sobre un conjunto de test retenido en distribución y un conjunto de test específico de dominio para medir generalización, pero no se aportan cifras adicionales.

## Requisitos de hardware

- El adaptador en sí ocupa 0,5 GB y se puede cargar junto al modelo base; el requisito real de VRAM lo determina `google/gemma-4-31B-it`.
- Para el modelo base en BF16 se estiman del orden de 62 GB de VRAM (31B × 2 bytes), más el overhead de activaciones y KV cache; no se dispone de cifras oficiales en la información proporcionada.
- GPU recomendadas para BF16: A100 80 GB, H100 80 GB o múltiples GPU con `device_map="auto"`.
- En GPU de consumo (RTX 4090 de 24 GB) no cabe el modelo base en BF16; sería necesario cuantizar el modelo base (por ejemplo, a 4 bits) para aproximarse, aunque el adaptador está guardado en FP32 y debe fusionarse antes de cuantizar.
- Opciones de despliegue: `transformers` + `peft` (con `merge_and_unload()` para fusionar el LoRA y acelerar la inferencia), y a partir del modelo fusionado, vLLM, TGI o llama.cpp si se convierte a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre adaptadores LoRA comparables publicados con las mismas características (mismo modelo base, mismo dominio y misma herramienta de entrenamiento) en la información proporcionada. Como referencia del modelo base, se puede comparar con otros modelos de tamaño similar, pero sin datos de rendimiento del adaptador no es posible una comparación rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| adaption_triage_rich (LoRA sobre Gemma 4 31B) | Adaptador r=16 sobre 31B | no disponible | other | Hugging Face (0 descargas) |
| google/gemma-4-31B-it (base) | 31B | no disponible | Gemma (según modelo base) | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Corpus de entrenamiento extremadamente desequilibrado (99% finanzas personales), lo que puede degradar el rendimiento en los dominios minoritarios (how-to, geografía, tecnología) y provocar olvido catastrófico parcial.
- La única métrica reportada es una win rate del 56% en finanzas personales, apenas por encima del azar frente al modelo base; la mejora es modesta y no se aportan intervalos de confianza ni tamaño del conjunto de evaluación.
- Riesgo de alucinación inherente al modelo base, especialmente en un dominio sensible como las finanzas personales, donde una respuesta incorrecta puede tener consecuencias económicas para el usuario.
- No se documentan sesgos conocidos, idiomas soportados ni longitud de contexto; estas carencias dificultan evaluar su idoneidad en producción.
- Licencia "other": no se especifican los términos de uso comercial; es imprescindible revisar las condiciones del modelo base Gemma y del adaptador antes de cualquier despliegue comercial.
- El adaptador está guardado en FP32, lo que obliga a fusionarlo con el modelo base antes de cuantizar; esto añade un paso en el pipeline de despliegue.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción ni validación independiente por parte de la comunidad.
- No se documenta soporte de tool calling ni de agentes; no debe asumirse su disponibilidad sin verificación empírica.

## Enlaces

- Hugging Face: https://huggingface.co/DecentSanage/adaption_triage_rich
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Adaption Labs (AutoScientist): https://adaptionlabs.ai
