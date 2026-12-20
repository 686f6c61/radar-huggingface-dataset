# Nanthasit/sakthai-context-1.5b-tools-sft-v4

## Resumen

SakThai Context 1.5B Tools SFT v4 es un adaptador LoRA (PEFT) para tool calling en inglés, desarrollado por Nanthasit (House of Sak) y construido sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct. El adaptador se ha entrenado mediante QLoRA (cuantización 4-bit NF4, rango 16) sobre el dataset Nanthasit/sakthai-cycle-suite-v1 v1.4.0, con un enfoque declarado de "zero-leak" (sin filtraciones de herramientas vistas en entrenamiento hacia la evaluación).

El modelo resuelve el problema de la selección y generación correcta de llamadas a herramientas (function calling) en modelos pequeños de 1,5 mil millones de parámetros, un escenario relevante para despliegues en el borde y entornos con recursos limitados. Su relevancia radica en que demuestra que un adaptador de bajo rango sobre un modelo base compacto puede alcanzar métricas competitivas en benchmarks externos de function calling (BFCL v3) sin necesidad de reentrenar los pesos completos.

El contexto de entrenamiento fue de 1024 tokens, 3 épocas, sobre una única GPU T4 de Kaggle, con un total de 729 pasos y una pérdida de entrenamiento de 0,774. El autor concluye que la tercera época produce sobreajuste en el tamaño 1,5B, por lo que los resultados son prácticamente equivalentes a la versión v3 (diferencia de 0,1 puntos en BFCL v3 AST).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA |
| Parametros totales | 1,5 mil millones (modelo base) + adaptador LoRA de rango 16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (longitud de secuencia de entrenamiento); contexto nativo del modelo base no disponible en la información proporcionada |
| Tipos de cuantizacion | QLoRA 4-bit NF4 durante entrenamiento; cuantizaciones de inferencia no disponibles |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 (r16) con QLoRA (cuantización 4-bit NF4) aplicado sobre Qwen/Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1,5B parámetros. El entrenamiento se realizó con TRL (SFT) en una única GPU T4 de Kaggle, en precisión fp16, con tamaño de batch 1x16 y longitud de secuencia 1024 tokens. Se ejecutaron 3 épocas con un sobremuestreo paralelo x3 (parallel oversample x3), tasa de aprendizaje 2e-4, alcanzando 729 pasos en 4 horas y 3 minutos, con train_loss de 0,774 y precisión de token de evaluación de 0,881, sin valores NaN ni filtraciones.

La innovación técnica declarada es el enfoque "zero-leak", que garantiza que las herramientas utilizadas en la evaluación no aparecen en los datos de entrenamiento, evitando sobreajuste a herramientas concretas. El autor señala que la tercera época produce sobreajuste en el tamaño 1,5B, de modo que los resultados son un "wash" respecto a la versión v3 (selección 90,0 frente a 90,2; strict 31,3 frente a 31,7; held-out 87,8 frente a 85,4; BFCL 90,1/61,3 frente a 90,9/61,4).

## Capacidades

- Generación de texto conversacional en inglés.
- Tool calling y function calling: selección de herramientas y generación de argumentos estructurados.
- Evaluado específicamente en selección de herramientas (selection) y generación de llamadas en formato AST.
- Soporte de conversaciones multi-turno (pipeline text-generation, conversational).
- Capacidad de generalización a herramientas no vistas en entrenamiento (held-out tools, n=41, 87,8%).
- No se dispone de información sobre capacidades de visión, audio, razonamiento matemático avanzado o agentes multi-paso más allá del tool calling.

## Casos de uso

- Asistentes de voz o chat en el borde: el adaptador de 1,5B puede desplegarse en dispositivos con recursos limitados para interpretar intenciones del usuario y seleccionar la herramienta adecuada (por ejemplo, consultar el tiempo, enviar un correo o crear un recordatorio) con una ventana de 1024 tokens.
- Automatización de atención al cliente: el modelo gestiona conversaciones multi-turno y decide cuándo invocar funciones de backend (consulta de pedidos, devoluciones) gracias a su entrenamiento específico en selección de herramientas.
- Pipelines de CI/CD para generación de llamadas a API: el adaptador puede integrarse en flujos que transforman lenguaje natural en llamadas a funciones estructuradas, con un 90,12% de selección en BFCL v3.
- Agentes de automatización de tareas internas: el modelo puede elegir entre un conjunto de herramientas empresariales (calendario, correo, bases de datos) y generar los argumentos necesarios, con una tasa de acierto estricto del 31,3% en bench-v2 que conviene complementar con validación posterior.
- Enrutamiento de consultas en sistemas RAG o de búsqueda: el modelo decide qué herramienta de recuperación invocar y con qué parámetros, aprovechando su capacidad de generalización a herramientas no vistas (87,8% en held-out).
- Prototipado rápido de asistentes con function calling en entornos de investigación: al ser un adaptador LoRA sobre un modelo de 1,5B, permite experimentar con bajo coste computacional en una GPU T4 o incluso en GPUs de consumo.
- Evaluación comparativa de técnicas de fine-tuning: el modelo sirve como referencia reproducible (QLoRA r16, 3 épocas, sobremuestreo paralelo) para estudiar el efecto del sobreajuste en modelos pequeños.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados):

| Benchmark | Métrica | Valor |
|---|---|---|
| SakThai Bench v2 | Overall Selection | 90,0 |
| SakThai Bench v2 | Overall Strict | 31,3 |
| SakThai Bench v2 | Held-Out Tools (n=41) | 87,8 |
| BFCL v3 (n=1240) | Non-Live Selection | 90,12 |
| BFCL v3 (n=1240) | Non-Live AST | 61,31 |
| BFCL v3 (n=1240) | Overall AST | 62,34 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para un modelo de 1,5B en fp16 se estiman aproximadamente 3-4 GB, y en cuantización 4-bit alrededor de 1-2 GB (estimación orientativa, no confirmada en la información proporcionada).
- GPU recomendadas: el entrenamiento se realizó en una única T4 de Kaggle; para inferencia es adecuada cualquier GPU con al menos 4 GB de VRAM.
- Cabe en GPU de consumo: sí, previsiblemente en GPUs como RTX 3060, RTX 4060 o superiores, así como en T4.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargar el modelo base Qwen/Qwen2.5-1.5B-Instruct y aplicar el adaptador; no se mencionan opciones específicas como vLLM, llama.cpp, Ollama o TGI en la información proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamaño | Tipo | BFCL v3 AST | bench-v2 selection | Licencia |
|---|---|---|---|---|---|
| sakthai-context-3b-merged-v3 | 3B | Pesos completos | 74,3% | 88,6% | Apache 2.0 |
| sakthai-context-1.5b-tools-sft-v3 | 1,5B | Adaptador LoRA | 61,4% | 90,2% | Apache 2.0 |
| sakthai-context-1.5b-tools-sft-v4 (este) | 1,5B | Adaptador LoRA | 61,3% | 90,0% | Apache 2.0 |
| sakthai-context-0.5b-merged-v8 | 0,5B | Pesos completos | 47,6% | 84,4% | Apache 2.0 |

El modelo se sitúa como la versión v4 de la familia 1,5B, con rendimiento prácticamente idéntico a la v3 (diferencia de 0,1 puntos en BFCL v3 AST y 0,2 en selección). La versión 3B ofrece un AST notablemente superior (74,3% frente a 61,3%) a costa de duplicar el tamaño. No se dispone de comparativas con modelos externos a la familia SakThai en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: el modelo puede generar llamadas a herramientas con argumentos incorrectos; la métrica strict es de solo 31,3%, lo que indica que la generación exacta de argumentos es limitada.
- Limitaciones de contexto: la longitud de entrenamiento es de 1024 tokens; no se especifica el contexto nativo del modelo base.
- Limitaciones de idioma: entrenado únicamente en inglés (en).
- Restricciones de licencia: Apache 2.0, permite uso comercial con atribución y sin garantías.
- Caveat para producción: el autor indica que la tercera época produce sobreajuste en 1,5B, por lo que la v3 puede ser preferible si se busca el mejor rendimiento 1,5B; además, los benchmarks son declarados por el autor y no están verificados externamente.
- Al ser un adaptador LoRA, requiere cargar el modelo base Qwen2.5-1.5B-Instruct, lo que añade complejidad de despliegue frente a un modelo fusionado.

## Enlaces

- Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Modelo 3B flagship: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v3
- Modelo 1.5B v3: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v3
- Modelo 0.5B v8: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
