# Lantern-Field/Alloy-161M-Preview

## Resumen
Alloy-161M-Preview es un modelo de lenguaje causal de 160,7 millones de parámetros desarrollado por Lantern-Field, publicado como checkpoint intermedio de investigación (SFTv5) sobre una base preentrenada del mismo autor. Su interés técnico reside en la combinación de memoria recurrente, convoluciones cortas y atención completa en una arquitectura híbrida orientada a la eficiencia computacional, entrenada con un presupuesto declarado de menos de 100 dólares en GPUs alquiladas (2x RTX PRO 6000 más una estación local con RTX 4090 y RTX 3090).

El modelo aprende a partir de 11,914 mil millones de objetivos de entrenamiento activos, una exposición muy inferior a la de modelos comparables como SmolLM2-135M (2T) o Pythia-160M (300B), lo que lo convierte en un caso de estudio sobre cuánta capacidad de modelado del lenguaje puede obtenerse con un presupuesto reducido. Con una ventana de contexto de 8.192 tokens totales (prompt más respuesta), está pensado para evaluación independiente en investigación sobre cómputo recurrente, recuperación contextual y post-entrenamiento.

Se distribuye bajo licencia Apache 2.0 con pesos en safetensors y código PyTorch personalizado que requiere `trust_remote_code`, e incluye tokenizador y código de inferencia. Su estado es de vista previa experimental: el propio autor advierte de que puede inventar hechos, perder el hilo de detalles anteriores y responder de forma inconsistente a preguntas reformuladas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: memoria recurrente, convoluciones cortas y atención completa; transformer causal personalizado (`configuration_alloy.py`, `modeling_alloy.py`) |
| Parametros totales | 160.652.000 (160,7 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens totales, incluyendo prompt y respuesta |
| Tipos de cuantizacion | no disponible (probado en FP32 en CPU y RTX 4090) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
Alloy-161M-Preview emplea una arquitectura causal personalizada que mezcla tres mecanismos de procesamiento secuencial: memoria recurrente (state caching), convoluciones cortas (historial de convolución) y atención completa con caché de claves y valores. Esta combinación busca equilibrar el coste de la atención cuadrática con la capacidad de retener información a largo plazo mediante estado recurrente, y es el objeto principal de estudio del proyecto.

El entrenamiento reportado parte de un checkpoint base (Alloy-161M-Base-Preview) con 11,85 mil millones de objetivos activos y se completa con una fase de ajuste supervisado de instrucciones (SFTv5), alcanzando 11,914 mil millones de objetivos activos en total. No se documentan detalles sobre composición del dataset, uso de RLHF o DPO, ni innovaciones como decodificación especulativa en la información disponible. El coste directo de cómputo declarado es inferior a 100 dólares en GPUs alquiladas, excluyendo experimentos previos, desarrollo de dataset, adquisición de hardware y labor de los investigadores.

## Capacidades
- Generación de texto causal en inglés, tanto en modo conversacional (con plantilla de chat y mensaje de sistema por defecto) como en completado de texto plano.
- Ajuste de instrucciones (SFTv5) para responder a mensajes con roles `user`/`system`.
- Razonamiento básico de sentido común y comprensión lectora limitada, evaluado en tareas zero-shot de nueve benchmarks.
- Capacidad multilingüe: no disponible; solo inglés declarado.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de visión, audio o modo "thinking": no disponibles.
- Manejo de contexto mediante caché de estado recurrente, historial de convolución y KV de atención, lo que permite secuencias de hasta 8.192 tokens totales.

## Casos de uso
- Investigación sobre cómputo recurrente: el modelo sirve como banco de pruebas para estudiar cómo interactúan la memoria recurrente, las convoluciones cortas y la atención completa en un tamaño de 160 M parámetros, con pesos y código disponibles para reproducir experimentos.
- Estudio de eficiencia de datos en preentrenamiento: con solo 11,914 mil millones de objetivos activos, permite comparar la relación entre tokens vistos y rendimiento frente a modelos expuestos a cientos de miles de millones de tokens.
- Evaluación de post-entrenamiento (SFT): al publicar la base y el checkpoint SFTv5 por separado, se puede medir el efecto del ajuste supervisado tarea por tarea (por ejemplo, ARC-Easy sube de 50,17 % a 51,64 %, mientras LAMBADA cae de 38,13 % a 36,70 %).
- Pruebas de recuperación contextual: su ventana de 8.192 tokens con caché híbrida permite experimentos sobre qué información se pierde en secuencias largas y cómo afecta el estado recurrente frente a la atención explícita.
- Prototipado local en CPU o GPU de consumo: al ejecutarse en FP32 en CPU y en una RTX 4090 con PyTorch 2.12.1, es viable para experimentos educativos o de validación de pipelines de Hugging Face con `trust_remote_code`.
- Verificación de plantillas de chat y tokenizador: útil para desarrolladores que quieran integrar su tokenizador y plantilla en flujos propios antes de elegir un modelo mayor.

## Benchmarks y rendimiento
Resultados zero-shot del checkpoint SFTv5 sobre nueve tareas (40.160 preguntas en total, media de tareas con pesos iguales):

| Tarea | Metrica | Items | Base correcto (%) | SFTv5 correcto (%) |
|---|---:|---:|---:|---:|
| ARC-Easy | Exactitud normalizada | 2.376 | 50,17 | 51,64 |
| ARC-Challenge | Exactitud normalizada | 1.172 | 29,18 | 29,86 |
| WinoGrande | Exactitud | 1.267 | 50,75 | 50,75 |
| LAMBADA OpenAI | Última palabra exacta | 5.153 | 38,13 | 36,70 |
| PIQA | Exactitud normalizada | 1.838 | 66,00 | 66,43 |
| HellaSwag | Exactitud normalizada | 10.042 | 39,29 | 39,42 |
| SciQ | Exactitud con soporte aportado | 1.000 | 84,40 | 85,00 |
| BoolQ | Exactitud sí/no | 3.270 | 61,83 | 61,53 |
| MMLU-cloze | Exactitud agrupada, 57 materias | 14.042 | 27,30 | 27,39 |
| Media de nueve tareas | Pesos iguales | 40.160 | 49,67 | 49,86 |

Comparación con otros modelos pequeños (todos en checkpoint base, zero-shot; las puntuaciones provienen de configuraciones de evaluación distintas):

| Modelo | Parametros | Exposicion reportada | HellaSwag | PIQA | ARC-Easy | ARC-Challenge |
|---|---:|---:|---:|---:|---:|---:|
| Alloy-161M-Base-Preview | 160,7 M | 11,85B targets | 39,29 | 66,00 | 50,17 | 29,18 |
| SupraLabs Supra2-100M-Base | 100,7 M | 30B | 35,98 | 65,40 | 47,81 | 24,83 |
| Meta MobileLLM-125M | 124,6 M | 1T | 38,9 | 65,3 | 43,9 | 27,1 |
| Meta OPT-125M | 125 M | 300B (plan) | 31,1 | 62,0 | 41,3 | 25,2 |
| SmolLM2-135M | 134,5 M | 2T | 43,22 | 68,44 | 58,63 | 29,69 |
| OpenCerebral Boris-2 | 144 M | 200,04B | 50,26 | 72,91 | 59,81 | 32,00 |
| SupraLabs Supra2.5-Ultra-Base | 148,9 M | 150B | 41,96 | 69,10 | 53,70 | 27,22 |
| Axiomic Labs GPT-X3-150M | 149 M | ≈187,5B raw | 46,16 | 71,33 | 59,64 | 31,31 |
| EleutherAI Pythia-160M | 162,3 M | 299,89B | 29,9 | 62,0 | 40,0 | 25,3 |

## Requisitos de hardware
- VRAM estimada: no disponible. Con 160,7 M de parámetros, en FP32 los pesos ocuparían aproximadamente 643 MB; no se publican cifras de VRAM para otras precisiones ni cuantizaciones.
- Precisión probada: FP32 en CPU y en NVIDIA GeForce RTX 4090 con PyTorch 2.12.1 y Transformers 4.57.6.
- GPU recomendadas: no se especifican; el autor entrenó con 2x RTX PRO 6000 alquiladas y una estación local con RTX 4090 y RTX 3090.
- GPU de consumo: cabe en consumer GPU como RTX 4090 según las pruebas declaradas; no hay datos para otras tarjetas.
- Despliegue: el repositorio usa PyTorch personalizado y `AutoModelForCausalLM.from_pretrained(..., trust_remote_code=True)`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor advierte de que los prompts largos pueden ser lentos en la implementación portable.
- Dependencias: PyTorch ≥ 2.6, Transformers == 4.57.6, safetensors; repositorio de 0,6 GB.

## Comparativa con modelos similares

| Aspecto | Alloy-161M-Preview | SmolLM2-135M | Pythia-160M | OPT-125M |
|---|---|---|---|---|
| Parametros | 160,7 M | 134,5 M | 162,3 M | 125 M |
| Contexto | 8.192 tokens | no disponible en esta ficha | no disponible en esta ficha | 2.048 tokens (arquitectura ORIGINAL) |
| Exposicion de entrenamiento | 11,85B (base) / 11,914B (SFTv5) | 2T | 299,89B | 300B (plan) |
| HellaSwag / PIQA / ARC-E / ARC-C | 39,29 / 66,00 / 50,17 / 29,18 (base) | 43,22 / 68,44 / 58,63 / 29,69 | 29,9 / 62,0 / 40,0 / 25,3 | 31,1 / 62,0 / 41,3 / 25,2 |
| Licencia | Apache 2.0 | no disponible en esta ficha | Apache 2.0 (tradicional en el proyecto) | MIT (habitual en OPT) |
| Estado | Vista previa de investigación | Publicado | Publicado | Publicado |

Nota: las puntuaciones proceden de configuraciones de evaluación distintas, por lo que no son directamente equiparables. En HellaSwag, PIQA, ARC-Easy y ARC-Challenge, Alloy supera a OPT-125M y Pythia-160M con una exposición de tokens mucho menor, pero queda por debajo de SmolLM2-135M, Boris-2 (144 M) y GPT-X3-150M (149 M) en estas cuatro tareas.

## Limitaciones y advertencias
- Checkpoint intermedio de investigación: puede inventar hechos, perder el rastro de detalles anteriores y dar respuestas inconsistentes a preguntas reformuladas; el autor recomienda verificar las salidas.
- Contexto limitado a 8.192 tokens totales, compartidos entre prompt y respuesta; los prompts largos pueden ser lentos en la implementación portable.
- Solo inglés; no se declara soporte multilingüe.
- Riesgo de alucinación elevado dado el reducido presupuesto de entrenamiento y la baja exposición de tokens.
- Requiere `trust_remote_code=True` y código PyTorch personalizado: conviene revisar `configuration_alloy.py` y `modeling_alloy.py` antes de habilitarlo y fijar la misma revisión en ambos cargadores con `revision=`.
- No se documentan cuantizaciones ni compatibilidad con servidores de inferencia estándar (vLLM, llama.cpp, Ollama, TGI).
- Licencia Apache 2.0 sin restricciones conocidas para uso comercial, pero el modelo no está orientado a producción.
- Los resultados comparativos con otros modelos usan configuraciones de evaluación no equivalentes; no deben interpretarse como una comparación controlada.

## Enlaces
- Hugging Face: https://huggingface.co/Lantern-Field/Alloy-161M-Preview
- Parent preentrenado: https://huggingface.co/Lantern-Field/Alloy-161M-Base-Preview
- Evaluaciones citadas en el repositorio: `EVALUATIONS.md` (métodos, cinco-shot, Binding v2 y barrido de distancia, comparación con modelos pequeños)
- SupraLabs Supra2-100M-Base: https://huggingface.co/SupraLabs/Supra2-100M-Base
- Meta MobileLLM-125M: https://huggingface.co/facebook/MobileLLM-125M
- Meta OPT-125M (paper): https://arxiv.org/pdf/2205.01068#page=2
- SmolLM2-135M: https://huggingface.co/HuggingFaceTB/SmolLM2-135M
- OpenCerebral Boris-2: https://huggingface.co/youssK/Boris-2
- SupraLabs Supra2.5-Ultra-Base: https://huggingface.co/SupraLabs/Supra2.5-Ultra-Base
- Axiomic Labs GPT-X3-150M: https://huggingface.co/AxiomicLabs/GPT-X3-150M
- EleutherAI Pythia-160M: https://huggingface.co/EleutherAI/pythia-160m
