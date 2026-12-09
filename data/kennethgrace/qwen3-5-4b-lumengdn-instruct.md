# kennethgrace/Qwen3.5-4B-LumenGDN-Instruct

## Resumen

Qwen3.5-4B-LumenGDN-Instruct es un modelo de lenguaje de 4.584.679.552 parámetros (4,58B) publicado por el usuario kennethgrace en Hugging Face. No es un modelo entrenado desde cero, sino el resultado de una cirugía de arquitectura sobre Qwen3.5-4B-Base: todas sus capas de atención se han sustituido por bloques Gated DeltaNet (atención lineal con decaimiento), de modo que las 32 capas del transformer son ahora Gated DeltaNet, 24 transplantadas del donante y 8 plegadas desde las capas de atención completa originales. Sobre esa base reconstruida se aplicó un ajuste supervisado (SFT) con conversaciones en formato ChatML.

El modelo se distribuye bajo licencia Apache-2.0 y los pesos están en float32 (el repositorio ocupa 18,4 GB), con `d_model=2560`, 32 estados de anchura `d_k=128`/`d_v=128` y el feed-forward conservado en todas las capas. La relevancia de esta ficha es doble: por un lado, documenta una técnica de model surgery poco habitual (transplante y plegado de atención lineal sobre un modelo denso); por otro, es un artefacto de investigación con un entrenamiento limitado (1.090M de tokens acumulados en toda la línea, 590,4M en la fase SFT) y sin benchmarks publicados, por lo que debe evaluarse con cautela antes de cualquier uso en producción.

El modelo base inmediato es kennethgrace/Qwen3.5-4B-LumenGDN-Healed, a su vez derivado de kennethgrace/Qwen3.5-4B-LumenGDN (la cirugía sin entrenar). El autor declara explícitamente `inference: false` en la model card, lo que indica que el modelo no está pensado para inferencia directa tal cual.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con 32 capas, todas Gated DeltaNet (atención lineal); feed-forward conservado en cada capa |
| Parámetros totales | 4.584.679.552 (4,58B) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (el entrenamiento usó secuencias de hasta 8.192 tokens; 4.096 para trazas matemáticas) |
| Tipos de cuantización | No disponible (pesos publicados en float32; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | Inglés únicamente (según la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`final-step-009000-weights.pt`), float32; el repo incluye safetensors según los tags |

## Arquitectura y entrenamiento

La arquitectura es un transformer de 32 capas en el que la atención se ha sustituido íntegramente por Gated DeltaNet, un mecanismo de atención lineal con compuertas y decaimiento delta. De las 32 capas, 24 son bloques `linear_attention` del donante transplantados de forma exacta y 8 son capas `full_attention` originales plegadas al mismo esquema. A diferencia de otros experimentos de plegado (el autor cita el caso de SmolLM2), aquí el feed-forward se conserva en todas las capas: las capas GDN del donante ya lo tenían, así que las plegadas mantienen el suyo en lugar de fundirlo en el mezclador. La dimensión del modelo es `d_model=2560`, con 32 estados de anchura `d_k=128` y `d_v=128`.

El entrenamiento se organiza en tres segmentos: la cirugía sin entrenar (Qwen3.5-4B-LumenGDN), un "heal" sobre texto plano de 500M de tokens que solo entrena el injerto, y el SFT final con 590,4M de tokens sobre conversaciones ChatML (1.090M acumulados en total). El SFT usó 9.000 pasos de 65.536 tokens sobre un schedule de 9.160 pasos, AdamW con LR 1e-5 coseno a 1e-6, warmup de 200, weight decay 0,1 y grad clip 1,0; se entrenaron todos los tensores excepto el embedding atado, que quedó congelado, con las normas a 0,25× del LR (3.949,0M de 4.584,7M parámetros actualizados). Se usó autocast bf16 sobre pesos maestros fp32, y los pesos publicados son los maestros fp32. El entrenamiento se ejecutó en una RTX PRO 6000 Blackwell (96 GB, pico de 76,1 GiB) durante 55,1 horas en cuatro sesiones. La mezcla de datos incluye SmolTalk (50,0%), OpenMathInstruct-2 (14,6% + 2,5%), replay de Common Pile (10,0%), trazas de razonamiento de Llama-Nemotron y SmolTalk2 en etiquetas think (9,9% + 9,0%), SmolTalk2 sin think (3,7%) y OASST2 (0,4%); el 18,9% de los tokens son trazas de razonamiento. Se eliminaron las filas con solapamiento de shingles con GSM8K y MATH-500.

## Capacidades

- Generación de texto conversacional en inglés, con formato ChatML.
- Razonamiento con trazas explícitas en etiquetas think (modo thinking), entrenado con trazas de DeepSeek-R1 y Qwen3-32B.
- Razonamiento matemático, con streams específicos de OpenMathInstruct-2 (estilo MATH y GSM8K) y Llama-Nemotron math_v1.1.
- Modo sin razonamiento (no-think), con turnos asistente que llevan el bloque think vacío como prefill.
- Conversación multi-turno con contexto de hasta 8.192 tokens en entrenamiento.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso más allá de las trazas de pensamiento.
- Capacidades multilingües: no disponibles; el entrenamiento fue solo en inglés.
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Investigación en arquitecturas de atención lineal: el modelo sirve como banco de pruebas para estudiar cómo se comporta un transformer con todas sus capas convertidas a Gated DeltaNet, comparándolo con el Qwen3.5-4B original en tareas controladas.
- Estudio de model surgery: permite reproducir y analizar el proceso de transplante y plegado de capas de atención, incluyendo el efecto de conservar el feed-forward en las capas plegadas.
- Experimentos de eficiencia en inferencia: al usar atención lineal, el coste de atención crece de forma lineal con la longitud de secuencia, lo que lo hace interesante para probar cargas con contextos largos en hardware modesto (4,58B parámetros).
- Evaluación de alineación tras SFT limitado: con solo 590,4M de tokens de SFT, es un caso útil para medir cuánta capacidad conversacional se recupera con un presupuesto de ajuste reducido.
- Generación de trazas de razonamiento en inglés para destilación o análisis: el modelo produce bloques think entrenados con trazas de R1 y Qwen3-32B, útiles como material de estudio de cadenas de pensamiento.
- Base para ajuste fino posterior: al estar en Apache-2.0 y fp32, puede servir como punto de partida para experimentos de SFT o DPO en inglés sobre tareas concretas.
- Docencia y divulgación: ilustra de forma práctica qué es una Gated DeltaNet y cómo se integra en un transformer denso con feed-forward convencional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de validación del propio entrenamiento:

| Paso | Val loss | Val ppl | Segmento |
|---|---|---|---|
| 0 | 1,0035 | 2,73 | qwen35-4b-sft |
| 1.000 | 0,8071 | 2,24 | qwen35-4b-sft |
| 2.000 | 0,7768 | 2,17 | qwen35-4b-sft |
| 3.000 | 0,7594 | 2,14 | qwen35-4b-sft |
| 4.000 | 0,7439 | 2,10 | qwen35-4b-sft |
| 5.500 | 0,7257 | 2,07 | qwen35-4b-sft |
| 7.000 | 0,7129 | 2,04 | qwen35-4b-sft |
| 8.000 | 0,7072 | 2,03 | qwen35-4b-sft |
| 9.000 | 0,7036 | 2,02 | qwen35-4b-sft |

Estas cifras corresponden a una porción reservada de la misma mezcla de entrenamiento, no a benchmarks estándar (MMLU, HumanEval, GSM8K), por lo que no son comparables con resultados publicados de otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 18,4 GB solo para pesos, más overhead de activaciones y KV cache (que en Gated DeltaNet es de estado recurrente, no de atención cuadrática).
- VRAM estimada en bf16/fp16: en torno a 9,2 GB para pesos, más overhead; en cuantización de 8 bits, unos 4,6 GB; en 4 bits, unos 2,3 GB (estimaciones a partir del número de parámetros, no confirmadas por el autor).
- GPU recomendadas: el autor entrenó en una RTX PRO 6000 Blackwell de 96 GB; para inferencia en fp32 se necesita una GPU de 24 GB o más (RTX 4090, A100 40 GB, H100). En bf16 cabe en GPUs consumer de 12-16 GB (RTX 4070 Ti Super, RTX 4080, RTX 4090).
- Cabe en GPU consumer: sí, en bf16 o cuantizado, siempre que se implemente el kernel de Gated DeltaNet; no se documentan pesos GGUF para llama.cpp u Ollama.
- Opciones de despliegue: no disponibles. La model card declara `inference: false` y no se documentan integraciones con vLLM, TGI, llama.cpp u Ollama. El soporte de Gated DeltaNet en frameworks de inferencia estándar no está confirmado en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Arquitectura | Licencia | Benchmarks publicados |
|---|---|---|---|---|---|
| Qwen3.5-4B-LumenGDN-Instruct | 4,58B | No disponible (8.192 en entrenamiento) | Transformer con 32 capas Gated DeltaNet | Apache-2.0 | No |
| Qwen3.5-4B-Base (donante) | ~4B | No disponible en esta ficha | Transformer denso con atención estándar | Apache-2.0 | No disponible en esta ficha |
| SmolLM2 (referencia citada por el autor) | No disponible | No disponible | Transformer denso | No disponible | No disponible |

La comparación con alternativas de la misma categoría (modelos densos de ~4B para instrucciones) no puede completarse con datos verificables a partir de la información disponible; el autor solo menciona SmolLM2 como referencia del experimento de plegado, sin ofrecer cifras comparativas.

## Limitaciones y advertencias

- Modelo marcado con `inference: false` por el propio autor: no está pensado para uso directo en producción.
- Entrenamiento limitado: 1.090M de tokens acumulados y 590,4M en SFT, muy por debajo de lo habitual en modelos instruct publicados; el riesgo de respuestas incoherentes o degeneradas es alto.
- Solo inglés: no hay soporte multilingüe documentado.
- Sin benchmarks estándar: las métricas de validación (ppl 2,02) son sobre la propia mezcla de entrenamiento y no permiten afirmar calidad en tareas reales.
- Riesgo de alucinación: no evaluado; no hay datos de factualidad ni de calibración.
- Sesgos: no documentados; la mezcla incluye SmolTalk, OASST2 y datasets de NVIDIA, con los sesgos propios de esas fuentes.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base (Qwen3.5-4B-Base) y los datasets tienen sus propias licencias (Apache-2.0 y CC-BY-4.0 para los de NVIDIA), que conviene revisar.
- Dependencia de kernels específicos: al usar Gated DeltaNet en todas las capas, la inferencia requiere implementaciones compatibles con este mecanismo; no se documenta soporte en vLLM, llama.cpp u Ollama.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso ni validación por parte de la comunidad.
- El modelo base inmediato (`Healed`) apunta a una rama (`heal-longform1b-7629`) que puede moverse; los pesos de esta ficha se entrenaron desde esa rama concreta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kennethgrace/Qwen3.5-4B-LumenGDN-Instruct
- Modelo base (Healed): https://huggingface.co/kennethgrace/Qwen3.5-4B-LumenGDN-Healed
- Modelo previo a la curación (cirugía): https://huggingface.co/kennethgrace/Qwen3.5-4B-LumenGDN
- Dataset SmolTalk: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
- Dataset SmolTalk2: https://huggingface.co/datasets/HuggingFaceTB/smoltalk2
- Dataset OpenMathInstruct-2: https://huggingface.co/datasets/nvidia/OpenMathInstruct-2
- Dataset Llama-Nemotron-Post-Training-Dataset: https://huggingface.co/datasets/nvidia/Llama-Nemotron-Post-Training-Dataset
- Dataset OASST2: https://huggingface.co/datasets/OpenAssistant/oasst2
- Dataset Common Pile (replay): https://huggingface.co/datasets/common-pile/comma_v0.1_training_dataset
