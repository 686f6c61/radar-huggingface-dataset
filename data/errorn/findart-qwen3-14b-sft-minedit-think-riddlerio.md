# errorn/findart-qwen3-14b-sft-minedit-think-riddlerio

## Resumen

`errorn/findart-qwen3-14b-sft-minedit-think-riddlerio` es un adaptador LoRA (QLoRA) afinado sobre `unsloth/Qwen3-14B-unsloth-bnb-4bit`, es decir, sobre el modelo Qwen3-14B de Alibaba cuantizado en 4 bits NF4. Lo desarrolla el usuario errorn dentro del proyecto FinDart QA (Riddlerio), un banco de evaluación de preguntas y respuestas sobre documentos financieros. El adaptador no es un modelo autónomo: requiere el modelo base y un script de inferencia específico para funcionar.

El problema que aborda es concreto: mejorar la tasa de respuestas que cumplen completamente los criterios de evaluación en preguntas financieras con contexto documental. Según la model card, el adaptador eleva el cumplimiento completo del 69,1 % al 77,0 % en el conjunto Dev de 418 preguntas y del 38,0 % al 61,5 % en el conjunto SFT Test de 200 preguntas, siempre comparado con la línea base P0 (el modelo base sin adaptador).

Su relevancia es limitada y muy específica: se trata de un artefacto de investigación con 246 filas de entrenamiento, un solo epoch y 23,5 minutos de cómputo en una NVIDIA L4. No es un modelo generalista ni está pensado para producción abierta; su valor está en demostrar una técnica de ajuste ("minedit": datos de error con corrección mínima) sobre un modelo con modo de razonamiento. La licencia no está declarada en los metadatos, aunque la model card restringe el uso a fines no comerciales por la procedencia de los datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3-14B |
| Parametros totales | No disponible para el adaptador; el modelo base Qwen3-14B tiene 14 mil millones (aproximado, no confirmado en la informacion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion; heredada del modelo base Qwen3-14B |
| Tipos de cuantizacion | Base en 4 bits NF4 (bnb-4bit); adaptador en safetensors bf16 |
| Idiomas soportados | No disponible (la model card esta en coreano; el modelo base es multilingue) |
| Licencia | No disponible en metadatos; la model card indica uso no comercial por datos FinDartBench (CC BY-NC) |
| Formato de pesos | safetensors (adaptador LoRA, 245,1 MB) + `adapter_config.json` |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 16, sin dropout, aplicado sobre 7 proyecciones del modelo base Qwen3-14B cuantizado en 4 bits NF4 con bf16. El entrenamiento usó QLoRA sobre una NVIDIA L4, con learning rate 2e-4, batch efectivo de 8 (1×8), un único epoch (31 pasos) y una pérdida final de entrenamiento de 0,2613. El conjunto de datos consta de 246 filas: 146 corresponden a respuestas incorrectas de la línea base P0 con la respuesta corregida de forma mínima, y 100 son respuestas correctas de P0 que se conservan como anclaje.

La innovación técnica clave es el esquema "post-think": cada fila de entrenamiento antepone el razonamiento que generó el modelo base P0 con el modo thinking activado (hasta 512 tokens, excluidos de la pérdida) seguido de la respuesta objetivo (hasta 1024 tokens, incluidos en la pérdida). El adaptador, por tanto, no aprende a razonar, sino a producir la respuesta final condicionada a un razonamiento previo. Esto obliga a una inferencia en dos fases: primero el modelo base sin adaptador genera el razonamiento, después se activa el adaptador para generar la respuesta. Si se genera todo de una vez con el adaptador activo, el modelo omite el razonamiento (unos 3 tokens) y los resultados no se reproducen.

## Capacidades

- Generación de respuestas extractivas y de corrección mínima sobre documentos financieros, orientada a preguntas con contexto largo.
- Razonamiento previo delegado al modelo base Qwen3-14B (el adaptador no genera razonamiento propio).
- Cumplimiento de criterios de evaluación estrictos ("completa satisfacción") en el benchmark FinDart QA.
- Manejo de contextos de hasta más de 4k tokens de entrada, con rendimiento variable según longitud (73,1 % en entradas de hasta 2k, 52,3 % entre 2k y 4k, 58,8 % por encima de 4k).
- Generación determinista mediante decodificación greedy, lo que facilita la reproducibilidad.
- No se documentan capacidades de tool calling, agentes, visión, audio ni multilingüismo específico del adaptador.

## Casos de uso

- Evaluación de sistemas de QA financiero: el adaptador sirve como referencia para medir cuánto mejora un ajuste ligero sobre una línea base en un benchmark controlado (FinDart QA), con métricas de cumplimiento completo y significación estadística.
- Corrección de respuestas erróneas en pipelines existentes: dado un modelo P0 que ya responde, el adaptador se aplica como segunda pasada para corregir de forma mínima las respuestas que no cumplen los criterios, reduciendo regresiones (19 en Dev, 5 en Test).
- Investigación en técnicas de destilación de razonamiento: el esquema post-think permite estudiar cómo condicionar la respuesta final al razonamiento de un modelo mayor sin entrenar el razonamiento en sí.
- Extracción de datos de documentos financieros: con contexto de hasta varios miles de tokens, puede responder preguntas sobre informes y estados contables en un entorno de evaluación no comercial.
- Prototipado de asistentes documentales internos: al requerir solo una GPU L4 para el ajuste y caber el adaptador en 245 MB, es viable experimentar en hardware modesto antes de escalar.
- Reproducción de experimentos académicos: el repositorio incluye `train_log.json`, `run_manifest.json` e `inference.py`, lo que permite replicar el entrenamiento y la inferencia con trazabilidad completa.
- Comparación de estrategias de datos (minedit frente a SFT clásico): útil para grupos que investigan selección de datos de error en ajuste supervisado.

## Benchmarks y rendimiento

Resultados declarados en la model card (evaluación pure_llm 6-anchor, Gemini-4-Neon medium):

| Evaluación | Línea base P0 | Adaptador | Mejoras / regresiones | Significación |
|---|---:|---:|---:|---|
| Dev 418, cumplimiento completo | 289 (69,1 %) | 322 (77,0 %) | 52 / 19 | p<0,001 |
| SFT Test 200, cumplimiento completo | 76 (38,0 %) | 123 (61,5 %) | 52 / 5 | p<0,001 |

Desglose del Test 200 por longitud de entrada (tokens):

| Rango de entrada | Cumplimiento completo |
|---|---:|
| ≤2k | 73,1 % (49/67) |
| 2k–4k | 52,3 % (34/65) |
| >4k | 58,8 % (40/68) |

Latencia media de respuesta: 30,63 s (P95 53,91 s). Respuestas truncadas: 3 de 200. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base en 4 bits NF4 requiere aproximadamente 8–10 GB solo para pesos, más overhead de contexto y caché KV (estimación orientativa, no confirmada en la información).
- GPU recomendadas: NVIDIA L4 fue la usada para el entrenamiento (23,5 minutos, 31 pasos). Para inferencia se puede usar cualquier GPU con suficiente VRAM para el modelo base en 4 bits; no se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: probablemente sí en RTX 3090/4090 (24 GB) con el modelo base en 4 bits, aunque no está verificado en la información.
- Opciones de despliegue: el autor exige usar `inference.py` del repositorio con la librería PEFT y Hugging Face Transformers. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y el esquema de dos fases (base sin adaptador, luego con adaptador) complica su integración en servidores de inferencia estándar.
- Latencia y throughput: media 30,63 s por respuesta, P95 53,91 s, con decodificación greedy y dos pasadas de generación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (sobre Qwen3-14B) | 14B (base) + LoRA r16 | No disponible | QLoRA post-think para QA financiero | No comercial (datos CC BY-NC) | Hugging Face, 0 descargas |
| Qwen3-14B base (unsloth bnb-4bit) | 14B | No disponible en la información | Modelo generalista con thinking | Según Qwen3 (no verificada aquí) | Hugging Face |
| Adaptadores LoRA de QA financiero genéricos | Variable | Variable | SFT clásico | Variable | No disponible comparación directa |

No se dispone de datos de benchmarks comparables con otros adaptadores de la misma categoría en la información proporcionada, por lo que la comparativa cuantitativa no está disponible.

## Limitaciones y advertencias

- El adaptador no funciona de forma autónoma: requiere el modelo base `unsloth/Qwen3-14B-unsloth-bnb-4bit` en la revisión fijada y el script `inference.py`. Sin el flujo de dos fases, los resultados no se reproducen.
- El adaptador no ha aprendido a razonar; solo genera respuestas condicionadas a un razonamiento previo del modelo base. No debe usarse como modelo de razonamiento independiente.
- Entrenado con solo 246 filas y un epoch: riesgo alto de sobreajuste al dominio FinDart y baja generalización fuera de él.
- Rendimiento desigual según longitud de contexto: cae al 52,3 % en entradas de 2k–4k tokens, por debajo del 73,1 % en entradas cortas.
- Licencia no declarada en metadatos y restricción explícita a uso no comercial por la procedencia de los datos (FinDartBench, CC BY-NC). No apto para producción comercial sin aclaración legal.
- Riesgo de alucinación inherente al modelo base Qwen3-14B, no mitigado por el adaptador.
- Sesgos: no documentados, pero heredados del modelo base y del corpus financiero de entrenamiento.
- Idiomas: no se especifican; la model card está en coreano y el benchmark es financiero, sin garantías de calidad en castellano u otros idiomas.
- Sin descargas ni validación externa (0 descargas, 0 likes en el momento de la consulta): no hay evidencia independiente de los resultados declarados.
- La evaluación se realizó con un juez automático (Gemini-4-Neon medium), lo que introduce dependencia del evaluador y posible sesgo de medición.

## Enlaces

- Hugging Face: https://huggingface.co/errorn/findart-qwen3-14b-sft-minedit-think-riddlerio
- Modelo base: https://huggingface.co/unsloth/Qwen3-14B-unsloth-bnb-4bit
- Repositorio de Qwen3 (referencia del modelo base): no disponible en la información proporcionada
- Paper o blog del proyecto FinDart QA: no disponible en la información proporcionada
- Demo: no disponible en la información proporcionada
