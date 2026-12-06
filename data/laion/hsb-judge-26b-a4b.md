# laion/HSB-Judge-26B-A4B

## Resumen

HSB-Judge-26B-A4B es un adaptador LoRA (r=32) desarrollado por LAION sobre el modelo base `google/gemma-4-26B-A4B-it`, un transformer de tipo mezcla de expertos (MoE) con 26 000 millones de parámetros totales y unos 4000 millones activos por token. Su función es actuar como juez automático ("LLM-as-a-judge") específico para el benchmark Humaneness Social Bench v1.0 (HSB), una evaluación de inteligencia social y emocional que mide teoría de la mente, lectura emocional y manejo de escenarios críticos en respuestas de modelos de lenguaje.

El adaptador se entrenó primero con ajuste supervisado (SFT) y después con optimización por preferencias directas (DPO) para reproducir las puntuaciones del juez de referencia usado en la construcción del benchmark (`gemini-4-neon`). Dado un ítem de HSB y las respuestas de un candidato a las preguntas Q1–Q3, el modelo devuelve las cinco puntuaciones de criterio HSB-5 (C1–C5, enteros de 0 a 4), una decisión de fallo crítico, un código de trampa y justificaciones breves en JSON; la puntuación final de 0 a 100 se calcula por código a partir de ese JSON.

Su relevancia actual radica en que permite ejecutar barridos, ablaciones y pruebas de regresión sobre HSB de forma local y reproducible, sin depender de una API cerrada ni asumir su coste. El adaptador pesa 37,17 millones de parámetros en fp32 (0,2 GB de repositorio), lo que lo hace muy ligero de distribuir, aunque requiere cargar el modelo base de 26B para la inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer MoE (Gemma 4); 30 capas decodificadoras de texto, 128 expertos enrutados |
| Parametros totales | 26 000 millones (modelo base); 37,17 millones (adaptador LoRA, 410 tensores, fp32) |
| Parametros activos | Aproximadamente 4000 millones (modelo base MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; se documenta una ejecucion de referencia en NF4 |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4) |
| Formato de pesos | safetensors (adaptador PEFT); requiere el modelo base en safetensors |
| Configuracion LoRA | r=32, alpha=64, dropout 0,05, sobre `q,k,v,o,gate,up,down_proj` de las 30 capas de texto (los 128 expertos enrutados no se adaptan) |
| Libreria | peft |
| Dataset de entrenamiento | laion/Humaneness-Social-Bench-v1.0 |
| Modelo base | google/gemma-4-26B-A4B-it |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `gemma-4-26B-A4B-it`, un modelo MoE con 26B de parámetros totales y unos 4B activos, en su ruta de texto (sin visión). El LoRA (r=32, alpha=64, dropout 0,05) se inserta únicamente en las proyecciones de atención y MLP denso de las 30 capas decodificadoras de texto; los 128 expertos enrutados del MoE quedan congelados. El resultado son 410 tensores y 37,17 millones de parámetros entrenables en fp32.

El entrenamiento consistió en SFT seguido de DPO, con el objetivo de imitar las puntuaciones del juez de frontera `gemini-4-neon` sobre el esquema de ítems `hsb-1.0`. La entrada se compone de exactamente dos mensajes de chat (sistema y usuario) renderizados con la plantilla de chat de Gemma 4 y `enable_thinking=False`. El script `hsb_judge_prompt.py` reproduce los prompts de entrenamiento y evaluación byte a byte, verificado sobre los 150 prompts de validación y los 1555 ítems de HSB. La salida es un JSON con las puntuaciones C1–C5, la decisión de fallo crítico, un código de trampa y justificaciones; la puntuación de 0 a 100 se deriva por código.

## Capacidades

- Evaluación de respuestas sobre el benchmark HSB v1.0 con el esquema de ítems `hsb-1.0`, devolviendo las cinco puntuaciones de criterio HSB-5 (C1–C5, enteros 0–4).
- Detección de fallos críticos mediante reglas CF1/CF2/... del escenario, con tope de puntuación a 25/100 cuando se activan.
- Asignación de códigos de trampa ("trap code") y justificaciones breves por criterio.
- Razonamiento sobre teoría de la mente de orden múltiple (ToM2/ToM3) a partir del ledger oculto del autor incluido en el prompt.
- Lectura emocional y evaluación de empatía según la rúbrica HSB-5 con pesos por preset.
- Salida estructurada en JSON validable, pensada para ser procesada por código.
- Ejecución local y reproducible sin dependencia de API cerrada.
- No soporta tool calling, agentes ni multimodalidad; es un juez de un solo paso y de un solo dominio.

## Casos de uso

- Barridos a gran escala sobre HSB: ejecutar la evaluación completa de 1555 ítems contra distintos modelos candidatos sin coste por llamada de API, sustituyendo al juez de frontera en fases de exploración.
- Pruebas de regresión en pipelines de entrenamiento: integrar el juez en CI para detectar degradaciones de inteligencia social entre checkpoints de un modelo en desarrollo.
- Ablaciones de investigación: comparar variantes de prompts, temperaturas o estrategias de decodificación de un candidato manteniendo el juez fijo y reproducible.
- Estudio del comportamiento de jueces LLM: analizar sesgos, estabilidad y acuerdo con jueces de frontera usando el propio adaptador como objeto de estudio.
- Evaluación offline en entornos con requisitos de privacidad: puntuar respuestas de modelos propios sin enviar datos a servicios externos.
- Generación de datos de evaluación sintéticos: usar las puntuaciones y justificaciones del juez como señal para filtrar o clasificar respuestas dentro del dominio HSB.
- Reproducción de resultados publicados: replicar las puntuaciones del benchmark con el mismo prompt byte a byte y la misma rúbrica.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Acuerdo con gemini-4-neon (corr150, held-out) | Pearson r 0,9723; Spearman rho 0,957; MAE 8,12; sesgo +6,29; CF-F1 80,9 % |
| Acuerdo con consenso de 4 jueces de frontera (150 casos) | r 0,9788; MAE 6,36 |
| Acuerdo con consenso en los 50 casos mas disputados | r 0,9596; MAE 6,74 |
| Velocidad de referencia | Aproximadamente 78 s por caso en una RTX 3090 (NF4, HF `generate`, batch 1) |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El adaptador ocupa 0,2 GB, pero la inferencia requiere cargar el modelo base `gemma-4-26B-A4B-it` completo.
- VRAM estimada: no disponible de forma explícita; con cuantización NF4 se ha ejecutado en una RTX 3090 (24 GB), lo que sugiere que cabe en GPUs de consumo de gama alta con cuantización de 4 bits.
- GPU recomendadas: RTX 3090 o superior para NF4; para mayor throughput, A100 o H100 con vLLM.
- Cabe en GPU de consumo (RTX 3090/4090) con cuantización NF4; en fp16/bf16 el modelo base de 26B requiere aproximadamente 52 GB, fuera del alcance de GPUs de consumo.
- Opciones de despliegue: Hugging Face `generate` (referencia), vLLM recomendado para throughput; llama.cpp/Ollama no documentados para este adaptador.
- Latencia de referencia: aproximadamente 78 s por caso en RTX 3090 con NF4 y batch 1; el autor recomienda vLLM para mayor rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HSB-Judge-26B-A4B | 26B totales / ~4B activos (base) + 37,17M adaptador | No disponible | Juez especifico de HSB v1.0 | Apache 2.0 | Hugging Face (LAION) |
| gemini-4-neon (juez de referencia) | No disponible | No disponible | Juez general de frontera usado para construir HSB | Propietaria | API cerrada |
| Jueces LLM genericos de frontera (p. ej. GPT, Claude) | No disponible | No disponible | Evaluacion general | Propietaria | API cerrada |

No se dispone de datos publicados de otros adaptadores jueces especificos de HSB para una comparacion cuantitativa directa.

## Limitaciones y advertencias

- No es un juez de proposito general ni un modelo de recompensa: solo esta entrenado para el prompt de evaluacion de HSB, la rubrica HSB-5 y los items de HSB; otros prompts o tareas quedan fuera de distribucion.
- No debe usarse para evaluar ni tomar decisiones sobre personas reales: ambito clinico, psicologico, seleccion de personal, evaluacion educativa o triaje de crisis. Los escenarios de crisis y suicidio son contenido de prueba, no herramientas de seguridad.
- Solo soporta ingles.
- No sustituye a la evaluacion humana o de frontera cuando los resultados estan ajustados o son de alto riesgo.
- Presenta un sesgo positivo documentado de +6,29 puntos respecto al juez de referencia y un MAE de 8,12, con CF-F1 del 80,9 %, lo que implica errores no triviales en la deteccion de fallos criticos.
- Riesgo de alucinacion en las justificaciones y en la asignacion de codigos de trampa, ya que el modelo genera texto libre dentro del JSON.
- La licencia Apache 2.0 del adaptador remite a la licencia de Gemma 4; conviene revisar las condiciones de uso comercial del modelo base antes de desplegarlo en produccion.
- La puntuacion final de 0 a 100 debe calcularse por codigo a partir del JSON; no la genera el modelo directamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/laion/HSB-Judge-26B-A4B
- Dataset HSB v1.0: https://huggingface.co/datasets/laion/Humaneness-Social-Bench-v1.0
- Space explorador del benchmark: https://huggingface.co/spaces/laion/Humaneness-Social-Bench-Explorer
- Detalles de seleccion del juez: JUDGE_SELECTION.md (en el repositorio del modelo)
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
