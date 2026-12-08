# Gogo2015/gpt-oss-20b-brief-v2-lora

## Resumen

`gpt-oss-20b-brief-v2-lora` es un adaptador LoRA de tipo PEFT sobre el modelo base `openai/gpt-oss-20b`, desarrollado por el usuario Gogo2015 y presentado a la competición White Circle Halo (pista `ft-gpt-oss`). Su objetivo no es mejorar la capacidad bruta del modelo, sino reducir de forma agresiva la verbosidad del canal de razonamiento: según la model card, recorta el total de tokens de finalización en un factor de 3,21× sin system prompt ni ajuste explícito de esfuerzo de razonamiento, manteniendo e incluso mejorando ligeramente la precisión respecto a su línea base de SFT.

El adaptador es una composición exacta 50/50 en espacio de pesos de dos adaptadores de una sola etapa, ambos entrenados directamente sobre el modelo base a partir del mismo pool de muestreo (51.840 respuestas sobre 3.240 familias de problemas). El primero es un SFT de rango 32 sobre 2.801 respuestas cortas fiables; el segundo es un GRPO offline de rango 16 con formulación de gradiente de política ponderada por probabilidad y anclaje KL en sitio.

Es relevante ahora porque el modelo base `gpt-oss-20b` de OpenAI es un transformer denso de 20.000 millones de parámetros con licencia Apache 2.0 y modo de razonamiento explícito, y el principal coste operativo de estos modelos en producción es la longitud de las cadenas de razonamiento. Este adaptador ataca directamente ese coste, aunque su alcance es limitado: solo inglés, solo texto y con un repositorio de 0,1 GB que contiene únicamente los pesos del adaptador, no el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso `openai/gpt-oss-20b`; proyecciones de atención `q_proj, k_proj, v_proj, o_proj` |
| Parametros totales | No disponible para el adaptador; el modelo base `gpt-oss-20b` tiene 20.000 millones |
| Parametros activos | No aplica (modelo base denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | No disponible; el adaptador se distribuye en safetensors y se carga sobre el base en `bfloat16` |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT); requiere cargar el modelo base por separado |
| Rango LoRA | r=48 compuesto (SFT r=32 + GRPO r=16), `lora_alpha=96` |
| Libreria | `peft` |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

El adaptador se construye mediante composición en espacio de pesos (`brief/compose_lora.py`) de dos LoRAs entrenados de forma independiente sobre `openai/gpt-oss-20b`, con una mezcla exacta 50/50 y rango resultante r=48 con `lora_alpha=96`, aplicado únicamente a las proyecciones de atención. El primer componente es un SFT (`r=32`, 2 épocas) sobre 2.801 respuestas cortas consideradas fiables mediante una función `select_reliable()` fija, con checkpoint en el paso 352. El segundo es un GRPO offline (`r=16`, 500 pasos) ejecutado con Halo 1.3.0, usando `policy_gradient_formulation: prob_weighted`, `min_log_prob: -1.0`, normalización z sobre un `accuracy_floor=0.20` y anclaje KL en sitio con `kl_beta=0.01`.

Los datos de entrenamiento provienen del pool `Gogo2015/brief-gpt-oss-v2-data`, generado por muestreo triple del modelo base: 51.840 respuestas sobre 3.240 familias de problemas. La innovación técnica principal es el uso de GRPO ponderado por probabilidad con anclaje KL en sitio para penalizar la verbosidad sin degradar la corrección, combinado con un SFT previo que fija el estilo conciso. No se documenta en la información disponible el número total de tokens de entrenamiento ni la composición detallada del dataset más allá del recuento de respuestas y familias.

## Capacidades

- Generación de texto y razonamiento conciso: reduce el total de tokens de finalización (canal `analysis` + canal `final` + marcadores) en 3,21× respecto al base.
- Razonamiento matemático: mantiene un rendimiento cercano al base en GSM8K (0,880 frente a 0,845) con muchas menos tokens (152,8 frente a 393,4).
- Conocimiento general: MMLU de 0,720 frente a 0,660 del base, con 113,7 tokens de media frente a 438,3.
- Seguimiento de instrucciones de formato: tasa de acierto de 0,979 sobre 48 instrucciones verificadas, igualando al base.
- Tool calling / function calling: 0,950 en evaluación con Hugging Face y 1,000 con vLLM sobre 20 casos.
- Modo de razonamiento con etiquetas think heredado del modelo base, pero con cadenas mucho más cortas.
- Capacidades multilingües: limitadas al inglés según la model card.
- No se documentan capacidades de visión, audio ni agentes multi-paso más allá del tool calling evaluado.

## Casos de uso

- Atención al cliente automatizada: el adaptador reduce drásticamente los tokens generados por respuesta, lo que abarata el coste por conversación en despliegues de alto volumen con el modelo base `gpt-oss-20b`, manteniendo el seguimiento de formato en 0,979.
- Razonamiento matemático en producción: con GSM8K en 0,880 y solo 152,8 tokens de media, es adecuado para pipelines de resolución de problemas donde la latencia y el coste por consulta son críticos.
- Evaluación de conocimiento general a gran escala: MMLU de 0,720 con 113,7 tokens permite procesar grandes lotes de preguntas de opción múltiple con menor factura de inferencia.
- Integración en agentes con tool calling: la tasa de 1,000 en vLLM sobre 20 casos de llamada a herramientas lo hace viable en orquestadores que dependen de function calling fiable y respuestas breves.
- Generación de respuestas concisas para interfaces de chat: al recortar el canal de razonamiento, encaja en asistentes donde el usuario espera respuestas directas sin cadenas de pensamiento largas.
- Destilación de estilo hacia modelos más pequeños: el adaptador y su receta (SFT + GRPO ponderado por probabilidad) sirven como referencia reproducible para proyectos que quieran reducir verbosidad en otros modelos con Halo.
- Investigación en eficiencia de razonamiento: útil como punto de comparación en estudios sobre longitud de cadena de pensamiento frente a precisión, dado que publica métricas de tokens y accuracy por canal.

## Benchmarks y rendimiento

Resultados de la model card sobre `brief/data/eval_test.jsonl` (480 elementos × 3 semillas, esfuerzo `medium` por defecto):

| Metrica | Base `gpt-oss-20b` | v3-sft previo | Este adaptador |
|---|---:|---:|---:|
| HF `budget_avg_acc` | 0,4381 ± 0,0037 | 0,7016 ± 0,0099 | 0,7234 ± 0,0030 |
| HF acc @ 2.048 | 0,9514 | 0,9243 | 0,9354 ± 0,0000 |
| HF tokens medios | 583,9 | 216,8 | 182,0 ± 7,5 |
| vLLM `budget_avg_acc` | 0,4256 | 0,7100 | 0,7166 ± 0,0049 |
| vLLM tokens medios | 607,4 | 212,9 | 185,9 |
| GSM8K (cap 1.024) | 0,845 (393,4 t, n=200) | 0,895 (166,5 t, n=200) | 0,880 (152,8 t, n=500) |
| MMLU (cap 1.024) | 0,660 (438,3 t, n=200) | 0,735 (135,8 t, n=200) | 0,720 (113,7 t, n=500) |
| Formato (48 comprobaciones) | 0,979 | 0,938 | 0,979 |
| Tool calls (20) | 0,950 | 1,000 | 0,950 (vLLM: 1,000) |

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador; el modelo base `gpt-oss-20b` con 20.000 millones de parámetros requiere aproximadamente 40 GB en `bfloat16` y alrededor de 12-16 GB con cuantización de 4 bits, aunque estas cifras no se confirman en la información proporcionada.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño del modelo base, cabría esperar A100 40/80 GB, H100 o configuraciones multi-GPU consumer, pero no se documenta.
- Compatibilidad con GPU de consumo: no confirmada; el adaptador en sí ocupa 0,1 GB y se carga sobre el base.
- Opciones de despliegue: la model card valida explícitamente Hugging Face `transformers` con `peft` y vLLM 0.32.0; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras absolutas, solo tokens medios por respuesta (182,0 con HF y 185,9 con vLLM), lo que implica una reducción de aproximadamente 3,2× en tokens generados frente al base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Gogo2015/gpt-oss-20b-brief-v2-lora` | Adaptador sobre 20.000 M | No disponible | LoRA de razonamiento conciso (SFT + GRPO) | Apache 2.0 | Hugging Face, 0 descargas |
| `openai/gpt-oss-20b` (base) | 20.000 M | No disponible | Transformer denso con modo de razonamiento | Apache 2.0 | Hugging Face |
| `Gogo2015` v3-sft (línea base previa) | Adaptador sobre 20.000 M | No disponible | SFT de razonamiento conciso | No disponible | Referenciado en la model card |

No se dispone de datos de benchmarks de modelos comparables de terceros en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés según la model card; no se garantiza calidad en castellano ni en otros idiomas.
- El repositorio contiene únicamente el adaptador (0,1 GB); es imprescindible descargar y cargar `openai/gpt-oss-20b` por separado.
- La reducción de tokens puede implicar cadenas de razonamiento más superficiales en problemas complejos; la accuracy a 2.048 tokens baja de 0,9514 (base) a 0,9354, una pérdida pequeña pero real.
- En GSM8K el adaptador queda ligeramente por debajo de la línea base v3-sft (0,880 frente a 0,895), aunque con menos tokens.
- El tool calling baja de 1,000 (v3-sft) a 0,950 en Hugging Face, aunque se recupera a 1,000 en vLLM; conviene validar el backend antes de producción.
- No se documentan sesgos conocidos, tasas de alucinación ni evaluaciones de seguridad en la información proporcionada.
- El modelo tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de uso en producción ni validación independiente.
- Aunque la licencia es Apache 2.0, conviene revisar los términos del modelo base y de los datos de entrenamiento antes de un despliegue comercial.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Gogo2015/gpt-oss-20b-brief-v2-lora
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Dataset referenciado: https://huggingface.co/datasets/Gogo2015/brief-gpt-oss-v2-data (referenciado en la model card; no verificado)
- Competición White Circle Halo: no disponible
- Paper, blog o demo adicionales: no disponibles en la información proporcionada
