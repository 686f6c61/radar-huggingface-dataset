# luokelabs/gemma-4-31B-it-ane-16k-research

## Resumen

`luokelabs/gemma-4-31B-it-ane-16k-research` es una recompilación experimental de Gemma 4 31B IT (denso, instruido) para ejecutarse sobre la Apple Neural Engine (ANE) mediante Core AI de macOS 27. Lo publica Luoke Labs como lanzamiento de investigación, sin garantías de soporte ni actualizaciones, y no forma parte de sus productos. El modelo está cuantizado a unos 3,8 bits por peso y se distribuye en paquetes `.aimodel` propios de Core AI, no en safetensors ni GGUF.

La propuesta técnica es poco habitual: en lugar de ejecutar el modelo en la GPU con MLX, se compila para el acelerador neuronal del SoC, con 60 capas divididas en 10 chunks multifunción de 6 capas, y se combina con un drafter MTP de Google que corre en la GPU para decodificación especulativa. El resultado, medido en un Mac mini M6 de 32 GB, es una velocidad de decodificación superior a la del mismo modelo en GPU (26,1 frente a 19,9 tok/s con prompts cortos) y un consumo energético por token de 0,92 J frente a 2,24 J.

Su relevancia es acotada pero clara: demuestra que un modelo de 31B puede caber y ejecutarse con contexto de 16K en un Mac de 32 GB de memoria unificada sobre la ANE, con una penalización de calidad moderada frente a la versión de 4,5 bits en GPU. Es material de referencia para quien investigue inferencia local en Apple silicon, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Gemma 4 31B IT), compilado a Core AI `.aimodel` para Apple Neural Engine; 60 capas en 10 chunks de 6 capas |
| Parametros totales | 31B (heredados del modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 16K (tiers de 4K/8K/16K; entry points de 1/8/32/64 tokens) |
| Tipos de cuantizacion | ~3,8 bits por peso: capas 0-35 en LUT de 4 bits (tabla de 16 entradas, repetida cada 128 canales de salida, escala fp16 por canal); capas 36-59 en LUT vectorial de 3 bits (pares de pesos, codebook de 64 entradas) sobre pesos rotados con block-Hadamard; GPTQ + destilación por capa + destilación de modelo completo |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 (sujeta además a los términos de Gemma 4) |
| Formato de pesos | Core AI `.aimodel` (chunks `chunk_L00-05.aimodel` … `chunk_L54-59.aimodel`, `head.aimodel`) + `embed_f16.npy`, `final_norm.npy`, `manifest.json`; no carga en transformers, MLX ni llama.cpp |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-31B-it-qat-q4_0-unquantized`, un transformer denso de 31B parámetros con ajuste por instrucciones. Sobre ese punto de partida, Luoke Labs aplica un pipeline de cuantización en tres fases: GPTQ, destilación capa por capa y destilación de modelo completo contra los logits fp32, usando WikiText-2 y texto de chat autogenerado. La asignación de precisión es mixta: las 36 primeras capas usan LUT de 4 bits con escala fp16 por canal, mientras que las 24 últimas usan LUT vectorial de 3 bits sobre pesos rotados con block-Hadamard, lo que da una media de ~3,8 bits por peso.

La innovación principal no está en el entrenamiento sino en el despliegue: el modelo se compila a paquetes Core AI con entry points especializados para distintos tamaños de prompt (1, 8, 32 y 64 tokens) y distintos tiers de contexto (4K, 8K, 16K), y se empareja con el drafter MTP de Google ejecutándose en la GPU para decodificación especulativa. La decodificación es greedy únicamente. El runtime se apoya en ANEMLL Forge (MIT). No se dispone de datos sobre el número de tokens de entrenamiento del modelo base ni sobre su composición de dataset.

## Capacidades

- Generación de texto conversacional en inglés y chino, con plantilla de chat (`chat_template.jinja`) heredada del modelo base.
- Razonamiento y conocimiento general propios de Gemma 4 31B IT, evaluados en el piloto con IFEval, HumanEval+ y CMMLU.
- Generación de código (evaluada con HumanEval+ en el piloto de 160 ítems).
- Contexto largo de hasta 16K tokens, con tiers de 4K, 8K y 16K.
- Decodificación especulativa mediante drafter MTP en GPU, que acelera la generación.
- Solo texto: los torres de visión y audio del modelo base no están incluidas.
- Sin soporte de tool calling, function calling ni modo agente documentado en la información disponible.
- Decodificación greedy exclusivamente; no se documenta muestreo estocástico.

## Casos de uso

- Investigación en inferencia local sobre Apple silicon: el modelo sirve como banco de pruebas para medir el rendimiento de la ANE frente a la GPU en un mismo Mac, con métricas de tok/s, energía por token y KL frente a fp32 ya publicadas.
- Evaluación de técnicas de cuantización agresiva: la receta mixta de 4 y 3 bits con destilación permite estudiar el compromiso entre tamaño, calidad (KL 0,220, top-1 59/64) y velocidad en un caso real de 31B.
- Experimentos de decodificación especulativa: el emparejamiento con el drafter MTP en GPU es un caso de estudio reproducible para medir ganancias de throughput en prompts cortos y en contexto largo (32,1 tok/s a 1K, 20,1 tok/s a 15K).
- Asistentes de texto en local para equipos con Mac de 32 GB: conversaciones en inglés o chino con hasta 16K de contexto, sin salida a la nube, siempre que se acepte decodificación greedy y ausencia de visión.
- Prototipado de pipelines Core AI: los paquetes `.aimodel` con entry points por tamaño de prompt y tier de contexto sirven para validar flujos de compilación y carga en macOS 27 antes de llevar otros modelos a la ANE.
- Análisis de eficiencia energética: la métrica de 0,92 J por token generado frente a 2,24 J en GPU es útil para estudios de consumo en despliegues locales de modelos grandes.

## Benchmarks y rendimiento

Rendimiento medido en un Mac mini (M6, 32 GB), decodificación greedy, frente al mismo modelo en GPU con MLX 4-bit QAT + MTP:

| Metrica | ANE (este modelo) | GPU (MLX) |
|---|---|---|
| Decodificación con MTP, prompts cortos | 26,1 tok/s | 19,9 tok/s |
| Decodificación con MTP a 1K / 8K / 15K | 32,1 / 20,5 / 20,1 tok/s | 17,8 / 13,8 / 11,2 tok/s |
| Prefill, 500-1000 tokens | 220-235 tok/s | 236-244 tok/s |
| Prefill, 15K tokens | 69,6-75,1 s | 71,4 s |
| Energía por token generado (equipo completo) | 0,92 J | 2,24 J |
| KL frente a fp32 (ref64) | 0,220 | 0,172 |
| Top-1 frente a fp32 (de 64) | 59 | 61 |

Piloto de calidad de 160 ítems (IFEval / HumanEval+ / CMMLU):

| Modelo | IFEval | HumanEval+ | CMMLU |
|---|---|---|---|
| Este modelo (ANE, ~3,8 bits) | 82,8% | 90,6% | 67,2% |
| Modelo GPU 4,5 bits | 85,9% | 93,8% | 68,8% |

No se han publicado resultados de benchmarks adicionales (MMLU, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: requiere un Mac Apple silicon de 32 GB de memoria unificada; en ejecución quedan 3-5 GB libres. El repo ocupa 17,3 GB y la caché de compilación necesita 30+ GB de disco.
- GPU recomendadas: no aplica GPU dedicada; el modelo corre en la ANE del SoC Apple. El drafter MTP corre en la GPU integrada.
- Cabe en consumer: sí, exclusivamente en Mac de 32 GB (medido en Mac mini M6). No hay soporte para GPUs NVIDIA ni AMD.
- Opciones de despliegue: únicamente el runtime del repositorio `github.com/luokelabs/gemma4-31b-ane` sobre macOS 27 con Core AI, Xcode command line tools y Python 3.13. No es compatible con vLLM, llama.cpp, Ollama, TGI, MLX ni transformers.
- Latencia y throughput: decodificación de 20-32 tok/s con MTP según contexto; prefill de 220-235 tok/s en prompts de 500-1000 tokens y 69,6-75,1 s para 15K tokens. La primera carga compila el modelo para la ANE durante varios minutos (una vez por build de macOS).
- Caveats de rendimiento: la decodificación se reduce aproximadamente a la mitad si otra aplicación satura la GPU; se observan paradas ocasionales de la ANE de 300-900 ms tras inactividad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Gemma 4 31B IT ANE 16K) | 31B denso, ~3,8 bits | 16K | Core AI `.aimodel` | Apache-2.0 + términos Gemma 4 | Hugging Face, solo macOS 27 / ANE |
| Gemma 4 31B IT QAT q4_0 (base) | 31B denso, 4 bits QAT | No disponible en la información | Safetensors / cuantizado | Términos Gemma 4 | Hugging Face, multiplataforma |
| Gemma 4 31B IT en MLX 4-bit QAT + MTP | 31B denso, ~4,5 bits | No disponible en la información | MLX | Términos Gemma 4 | Repositorio del mismo autor, GPU Apple |
| Gemma 4 31B IT en MLX 4-bit QAT + MTP (referencia de calidad) | 31B denso, 4,5 bits | No disponible en la información | MLX | Términos Gemma 4 | Repositorio del mismo autor, GPU Apple |

Frente a la versión en GPU del mismo modelo, esta variante gana en velocidad de decodificación (hasta un 31% más con prompts cortos y hasta un 80% más a 15K de contexto) y reduce el consumo a menos de la mitad por token, a costa de una pérdida de calidad medible (KL 0,220 frente a 0,172; IFEval 82,8% frente a 85,9%). Frente al modelo base sin compilar, pierde portabilidad y capacidades multimodales.

## Limitaciones y advertencias

- Solo funciona en Mac Apple silicon de 32 GB; no hay versión para otros tamaños de memoria ni para otras plataformas.
- Solo texto: las torres de visión y audio del modelo base no están incluidas.
- Decodificación greedy únicamente; no se documenta soporte de muestreo.
- La decodificación se reduce aproximadamente a la mitad cuando otra aplicación satura la GPU, y hay paradas de la ANE de 300-900 ms tras periodos de inactividad.
- Todas las métricas se midieron en una única máquina (Mac mini M6, 32 GB); no hay validación independiente.
- La cuantización a ~3,8 bits introduce degradación de calidad respecto a fp32 (KL 0,220, top-1 59/64) y respecto a la versión GPU de 4,5 bits en los tres benchmarks del piloto.
- Idiomas limitados a inglés y chino; no hay evaluación en castellano.
- Licencia Apache-2.0 con la restricción adicional de los términos de Gemma 4, que deben revisarse antes de cualquier uso comercial.
- Lanzamiento de investigación sin garantías de soporte ni actualizaciones; los paquetes `.aimodel` no cargan en transformers, MLX ni llama.cpp.
- Requiere macOS 27 con Core AI, Xcode command line tools y Python 3.13; la primera carga compila el modelo durante varios minutos.
- Riesgo de alucinación no evaluado en la información disponible; al ser un modelo de 31B con decodificación greedy, no hay mecanismos de mitigación documentados.

## Enlaces

- Hugging Face: https://huggingface.co/luokelabs/gemma-4-31B-it-ane-16k-research
- Modelo base: https://huggingface.co/google/gemma-4-31B-it-qat-q4_0-unquantized
- Repositorio de código: https://github.com/luokelabs/gemma4-31b-ane
- Resultados y caveats: https://github.com/luokelabs/gemma4-31b-ane/blob/main/docs/results.md
- Receta de cuantización: https://github.com/luokelabs/gemma4-31b-ane/blob/main/docs/quantization.md
- Términos de licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Runtime ANEMLL Forge (MIT): https://github.com/Anemll/anemll-forge
