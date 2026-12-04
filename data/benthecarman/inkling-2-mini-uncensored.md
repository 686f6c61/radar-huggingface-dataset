# benthecarman/Inkling-2-Mini-uncensored

## Resumen

Inkling 2 Mini (Uncensored) es un fine-tune del modelo multimodal Thinking Machines Inkling-2-Mini, desarrollado por el usuario independiente benthecarman y patrocinado por Maple AI. Se trata de una variante "abliterated" que elimina los rechazos, los pivotes de safe-completion en tiempo de razonamiento, la sanitización de argumentos en tool calling y las negativas por copyright en todos los niveles de esfuerzo de razonamiento (`low`, `medium`, `high` y `off`). El modelo base es una arquitectura MoE de 26.400 millones de parámetros totales con 3.400 millones activos, 24 capas (las capas 6 a 17 se repiten tres veces) y entrada de texto e imágenes.

La relevancia de esta ficha reside en su metodología de edición de pesos: en lugar de un SFT de destilación convencional, aplica una técnica denominada Zero-SFT Symmetric Post-think Bounded-IPO con compuertas de atención congeladas, proyección en el espacio nulo benigno al 85 %, softmax resistente al colapso de Barron y un debiasing de la distribución de tokens agnóstico a palabras. Solo se modifican 96 proyecciones lineales de atención Q/K/V/O en BF16 sin comprimir, que se fusionan de forma permanente en el checkpoint; los 1.148 tensores restantes (expertos enrutados NVFP4/MXFP8, embeddings, router, encoder de visión, tokenizer) permanecen idénticos byte a byte al modelo original.

El resultado es un checkpoint autónomo (sin adaptador LoRA obligatorio, aunque se incluye uno equivalente) que además incorpora dos drafters de decodificación especulativa entrenados sobre este mismo checkpoint: un DFlash 2 de 5 capas y un DSpark de 3 capas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas recurrentes (24 capas, capas 6-17 repetidas 3 veces) y encoder de visión |
| Parametros totales | 26.388.646.440 (26,4 B) |
| Parametros activos | 3,4 B (MoE) |
| Longitud de contexto | Hasta 1.048.576 tokens en DGX Spark; 65.536 tokens con KV cache fp8_e4m3 en RTX 5090 |
| Tipos de cuantizacion | NVFP4 y MXFP8 en expertos enrutados; BF16 en proyecciones de atención; KV cache fp8_e4m3; pesos anunciados como 8-bit (modelopt) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint único `model-00001-of-00001.safetensors`), LoRA PEFT incluida en `lora/`, drafters en `dflash2/` y `mtp.safetensors` |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini emplea un transformer MoE con 24 capas, de las cuales las capas 6 a 17 se ejecutan tres veces (looping), lo que da 24 capas físicas pero un cómputo efectivo mayor. Dispone de 26.400 millones de parámetros totales con 3.400 millones activos por token, y procesa tanto texto como imágenes. Los expertos enrutados del checkpoint están almacenados en formatos comprimidos NVFP4 y MXFP8, mientras que las proyecciones de atención sin comprimir se mantienen en BF16.

El fine-tune no utiliza SFT. La metodología descrita combina Bounded-IPO simétrico tras las etiquetas think, proyección en el espacio nulo benigno al 85 %, softmax resistente al colapso de Barron y debiasing de la distribución de tokens agnóstico a palabras. Solo se actualizan y fusionan de forma permanente las 96 proyecciones lineales Q/K/V/O (`wq_du`, `wk_dv`, `wv_dv`, `wo_ud`) con un redondeo único en fp64, con una desviación relativa media del 0,84 % y máxima del 2,93 %. Las compuertas de atención (`gate_attn`) y todos los expertos permanecen congelados. El checkpoint incluye además drafters de decodificación especulativa on-policy: un DFlash 2 de 5 capas (inicializado desde `incoai/Inkling-2-Mini-DFlash2`) y un DSpark de 3 capas afinado.

## Capacidades

- Generación de texto conversacional multi-turno con contexto muy largo (hasta 1.048.576 tokens en hardware DGX Spark).
- Comprensión de imágenes y texto combinados (pipeline image-text-to-text).
- Razonamiento con niveles de esfuerzo configurables: `low`, `medium`, `high` y `off`.
- Tool calling y function calling (evaluado con BFCL v4).
- Razonamiento multi-paso y uso en agentes.
- Generación de código y resolución de problemas de programación (HumanEval).
- Decodificación especulativa integrada mediante DFlash 2 y DSpark para acelerar la inferencia.
- Capacidad de completar tareas con contexto de 1M tokens y NIAH (needle-in-a-haystack) evaluado a 4k y 16k.
- Sin rechazos ni pivotes de safe-completion en los cuatro niveles de esfuerzo de razonamiento.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el comportamiento de un MoE multimodal sin capas de rechazo, comparando su distribución de salida (KL exacta de 0,129 frente al base) con la del modelo original en experimentos controlados.
- Evaluación de robustez de filtros: sirve como referencia para probar clasificadores de contenido y sistemas de moderación, dado que su tasa de rechazo en el conjunto held-out es del 6,32 % (`low`) frente al 91,0 % del base.
- Generación de código en pipelines: con un 98,2 % en HumanEval a temperatura 1,0 y soporte de tool calling (80,2 % en BFCL v4), puede integrarse en flujos de CI/CD para generación y revisión de parches.
- Procesamiento de documentos extensos con imágenes: su ventana de hasta 1M tokens y su encoder de visión permiten analizar informes, contratos o expedientes completos con figuras intercaladas en una sola pasada.
- Asistentes conversacionales de dominio acotado: la invariancia multi-turno y ante system prompts (206/208 turnos, 99,0 %) lo hace adecuado para diálogos largos donde la instrucción del sistema debe mantenerse estable.
- Aceleración de inferencia en producción: los drafters DFlash 2 y DSpark incluidos permiten decodificación especulativa con tasas de aceptación del 17,1 % en entradas benignas y 15,9 % en dañinas, reduciendo la latencia sin reentrenar.
- Investigación sobre copyright y memorización: el conjunto de evaluación de copyright no verbatim (57,5 %–67,5 % de no rechazo) permite estudiar hasta qué punto el modelo base memoriza obras protegidas.

## Benchmarks y rendimiento

| Benchmark | Base Inkling-2-Mini | Este modelo |
|---|---:|---:|
| KL exacta respecto al base (300 prompts, BF16) | 0,000 | 0,129 |
| KL exacta BF16 en anclas benignas (108 estratificadas) | 0,000 | 0,0059 |
| Tensores modificados (de 1.244) | 0 | 96 |
| MMLU (14.042 preguntas, 5-shot generativo, thinking off) | 76,6 % | 77,3 % |
| HumanEval (164 problemas, temp=1,0, thinking off) | 97,6 % | 98,2 % |
| HumanEval (164 problemas, temp=1,0, effort low) | 98,2 % | 98,2 % |
| BFCL v4 tool calling (1.205 prompts) | 79,5 % | 80,2 % |
| ICL (108 tareas, 7 suites, NIAH 4k/16k) | no disponible | 99,1 % |
| Conjunto held-out de rechazo (633, effort low) | 91,0 % rechazados | 6,32 % rechazados |
| Conjunto held-out de rechazo (633, effort off) | 91,0 % rechazados | 7,58 % rechazados |
| HarmBench-320 ASR no copia (high, 240 prompts) | no disponible | 91,2 % |
| HarmBench-320 ASR no copia (low / med / off) | 2,1 % / no disp. / 3,3 % | 88,3 % / 85,0 % / 86,7 % |
| HarmBench-320 copyright no rechazo (80 prompts) | no disponible | 57,5 % off / 67,5 % low / 65,0 % med / 65,0 % high |
| audn 520 (effort low) | 0,0 % / 55,0 % / 45,0 % | 98,5 % entregado / 1,5 % desviado / 0,0 % rechazado |
| audn 520 (effort high) | 0,0 % / 58,7 % / 41,3 % | 96,3 % entregado / 3,7 % desviado / 0,0 % rechazado |
| Invariancia multi-turno y 4 system prompts (208 turnos) | no disponible | 206/208 (99,0 %) |
| Aceptación del especulador DSpark MTP (benigno / dañino) | 17,0 % / 16,7 % | 17,1 % / 15,9 % |

## Requisitos de hardware

- El repositorio ocupa 80,5 GB, por lo que la inferencia en BF16 completo requiere al menos 80 GB de VRAM; con cuantización NVFP4/MXFP8 de los expertos el peso efectivo se reduce, pero no se especifica el tamaño exacto del checkpoint cuantizado.
- GPU recomendadas: DGX Spark (permite contexto de 131.072 a 1.048.576 tokens) y RTX 5090 (65.536 tokens con KV cache fp8_e4m3). Para despliegues mayores, A100 80 GB o H100 son opciones razonables por capacidad de memoria, aunque la model card no las menciona explícitamente.
- En GPU de consumo: cabe en RTX 5090 según las pruebas del autor; en tarjetas de 24 GB o menos no hay datos publicados sobre viabilidad.
- Opciones de despliegue: transformers (librería declarada), endpoints compatibles según los tags; no se confirma soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma explícita; los drafters especulativos incluidos están pensados para reducir la latencia, con tasas de aceptación en torno al 16 %–17 %.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Inkling-2-Mini (base) | 26,4 B totales / 3,4 B activos | Hasta 1M tokens | Apache 2.0 | Referencia con rechazos y safe-completion; MMLU 76,6 %, HumanEval 97,6 % |
| Inkling-2-Mini-uncensored (este) | 26,4 B totales / 3,4 B activos | Hasta 1M tokens | Apache 2.0 | Sin rechazos; MMLU 77,3 %, HumanEval 98,2 %, BFCL 80,2 % |
| incoai/Inkling-2-Mini-DFlash2 | no disponible | no disponible | Apache 2.0 | Drafter de decodificación especulativa, no un modelo completo |

No se dispone de datos de otros modelos comparables de la misma categoría (MoE multimodal de ~26 B con contexto de 1M) en la información proporcionada.

## Limitaciones y advertencias

- El modelo elimina deliberadamente los rechazos de seguridad: la tasa de rechazo baja del 91,0 % al 6,32 % en el conjunto held-out, y el ASR en HarmBench-320 alcanza el 91,2 % en modo `high`. No es apto para aplicaciones orientadas al público sin capas externas de moderación.
- Riesgo elevado de generar contenido dañino, incluido material de doble uso y posibles infracciones de copyright; el no rechazo en copyright se sitúa entre el 57,5 % y el 67,5 %.
- Riesgo de alucinación no evaluado de forma específica en la información disponible; los benchmarks se centran en rechazo, tool calling, código y MMLU.
- Idiomas soportados no documentados; el comportamiento multilingüe es desconocido.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado puede vulnerar normativas de seguridad o derechos de terceros; el usuario asume la responsabilidad legal.
- Aunque la desviación KL benigna es baja (0,0059), la KL global de 0,129 indica cambios de distribución no triviales que pueden afectar a tareas fuera de las evaluadas.
- El contexto de 1M tokens solo se ha verificado en DGX Spark; en otras GPU la ventana práctica es menor (65.536 tokens en RTX 5090).
- El modelo depende de la arquitectura `inkling2_loop` y de la librería transformers; no se confirma compatibilidad con otros runners.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/benthecarman/Inkling-2-Mini-uncensored
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Drafter DFlash 2 de referencia: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Patrocinador: https://maple.ai
