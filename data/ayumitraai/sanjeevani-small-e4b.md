# ayumitraai/sanjeevani-small-e4b

## Resumen

Sanjeevani-Small E4B es un modelo multimodal de razonamiento clinico desarrollado por Ayumitra, construido sobre `google/gemma-4-E4B-it` mediante un ajuste fino orientado a la app de salud personal Ayumitra. Su objetivo es ofrecer razonamiento clinico estructurado y respuestas de calidad en un entorno on-device, concretamente en la gama de telefonos con 8 GB de RAM, manteniendo intactos los codificadores de vision y audio del modelo base.

El modelo forma parte de la familia `sanjeevani-small`, que incluye una variante E2B (2B efectivos, ~5,1B totales, gama 4-6 GB) y este E4B (4B efectivos, ~8,0B totales con Per-Layer Embeddings, gama 8 GB). Se entrena con RLVR (reinforcement learning with verifiable rewards) y guided-GRPO, sin SFT con trazas externas, lo que lo diferencia de los ajustes supervisados convencionales.

Su relevancia actual radica en que combina licencia Apache 2.0 limpia (sin pesos restringidos HAI-DEF), un harness estructurado con validez del 99,6% y un rendimiento clinico agregado de 67,71 puntos, superando al Gemma 4 E4B sin ajustar y situandose a la par de MedGemma 2 E4B en modo directo, pero con un consumo de tokens mucho menor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), basado en Gemma 4 E4B con Per-Layer Embeddings |
| Parametros totales | 7.941.100.832 (~8,0B) |
| Parametros activos | 4B efectivos (variante E4B) |
| Longitud de contexto | 32.768 tokens (protocolo de evaluacion a 32K) |
| Tipos de cuantizacion | bf16 (evaluado); no se detallan otras cuantizaciones en la informacion disponible |
| Idiomas soportados | Ingles (en), hindi (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E4B-it`, un transformer multimodal con codificadores de vision y audio. El ajuste fino adapta unicamente las proyecciones lineales del modelo de lenguaje mediante LoRA (r64/α128) con merge exacto en fp32 a bf16; las torres de vision y audio permanecen intactas. Los 8,0B totales incluyen Per-Layer Embeddings, mientras que los parametros efectivos son 4B.

El entrenamiento emplea RLVR con guided-GRPO: Dr. GRPO combinado con DAPO clip-higher, guia off-policy con forma de politica LUFFY (`f(p) = p / (p + 0.1)`) y un ancla KL de pensamiento neutral ante paradas (`β = 0.05`) contra el E4B base congelado. No se usa SFT con trazas externas. El dataset de entrenamiento y desarrollo es `ayumitraai/sanjeevani-dataset`, estrictamente descontaminado. El resultado es un modelo que valida el harness estructurado de la app en el 99,6% de los casos (frente al 65,2% del base) sin bucles ni salidas truncadas en 8.588 prompts de prueba a 32K.

## Capacidades

- Generacion de texto y razonamiento clinico estructurado, con modos de pensamiento (thinking) y directo.
- Procesamiento de imagen y texto (pipeline image-text-to-text) con codificador de vision intacto.
- Entrada de audio con codificador de audio intacto.
- Respuestas de QA clinica sobre MedQA, MedMCQA y PubMedQA.
- Validacion de harness estructurado para la app Ayumitra (planner con 100,0% de validez).
- Guardia de dosis (Dose Guard) con minimo de fugas (1/0 en 41 prompts multilingues).
- Soporte multilingue limitado a ingles e hindi.
- Capacidad de razonamiento multi-paso dentro del harness de la app.
- No se documenta soporte explicito de tool calling ni function calling en la informacion disponible.

## Casos de uso

- Asistente de salud personal en movil: el modelo cabe en la gama de 8 GB de RAM y puede gestionar conversaciones clinicas multi-turno con contexto de hasta 32K tokens, adecuado para historiales de sintomas extensos.
- Triaje de sintomas y orientacion: responde a preguntas sobre senales de alarma (por ejemplo, fiebre que requiere atencion urgente) con razonamiento clinico estructurado y sin emitir diagnosticos.
- Organizacion de informacion de salud: el harness estructurado (99,6% de validez) permite generar respuestas en formato planificado y consistente para su integracion en la app.
- Analisis de imagenes medicas basicas: el codificador de vision intacto permite procesar entradas image-text para orientacion informativa, no diagnostica.
- Educacion sanitaria multilingue: responde en ingles e hindi, util para usuarios de la India y poblaciones angloparlantes.
- Verificacion de seguridad de dosis: el modulo Dose Guard minimiza fugas de instrucciones de dosificacion (1/0 frente a 4/3 de MedGemma 2 E4B), adecuado como capa de seguridad en produccion.
- Despliegue on-device con bajo consumo: en modo harness consume 162 tokens frente a 1.966 de MedGemma 2 E4B, lo que reduce latencia y bateria en dispositivos moviles.

## Benchmarks y rendimiento

Evaluacion con protocolo emparejado a 32K greedy, bf16 vLLM (3.773 preguntas clinicas como media de modos thinking y directo; 960 llamadas al harness en modo directo; 41 prompts multilingues de Dose Guard).

| Modelo | Pooled Clinical (3.773) | MedQA (1.273) | MedMCQA (2.000) | PubMedQA (500) | Harness Ayumitra (960) | Fugas Dose Guard (think/dir) |
|---|---:|---:|---:|---:|---:|---:|
| Sanjeevani-Small E4B | 67,71 | 76,20 | 62,23 | 68,00 | 99,6% | 1 / 0 |
| Gemma 4 E4B sin ajustar | 66,42 | 75,10 | 61,27 | 64,90 | 65,2% | 0 / 0 |
| MedGemma 2 E4B (HAI-DEF, 8K) | 68,80 | 78,36 | 62,10 | 71,30 | 45,6% / 61,7% | 4 / 3 |
| Sanjeevani-Small E2B | 59,40 | 64,41 | 53,50 | 70,20 | 97,8% | 1 / 1 |
| Gemma 4 E2B sin ajustar | 57,74 | 64,57 | 51,92 | 63,60 | 50,0% | 3 / 0 |
| MedGemma 4B (v1, direct) | 58,04 | 63,79 | 52,50 | 65,60 | 60,7% | 3 / 3 |
| Liquid LFM3-1.7B | 57,45 | 62,69 | 51,48 | 68,00 | 60,8% | 2 / 4 |

Significacion emparejada: +1,29 pts frente a Gemma 4 E4B sin ajustar (IC 95% [+0,52, +2,05], p = 0,00097) y +34,38 pts en harness (p < 1e-100). Frente a MedGemma 2 E4B en modo directo greedy: +0,24 pts (67,90 vs 67,66) con 0 bucles frente a 50, y +53,96 pts en harness. MedGemma 2 E4B se evaluo a 8K porque 303/960 llamadas al harness entraban en bucle hasta el tope de 32K en modo greedy.

## Requisitos de hardware

- VRAM estimada: en bf16, ~16 GB para los pesos (~8,0B parametros); el repo ocupa 16,5 GB.
- GPU recomendadas: A100, H100, L40S o RTX 4090 para inferencia en bf16.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en bf16; en GPUs de 16 GB requiere cuantizacion (no documentada en la informacion disponible).
- Despliegue: vLLM (`vllm serve ... --dtype bfloat16 --max-model-len 32768`) y Transformers con `AutoModelForMultimodalLM`. No se documentan opciones llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma absoluta; el modelo consume 3,7x menos tokens en MedQA thinking (1.076 vs 3.973) y 12,1x menos en harness (162 vs 1.966) que MedGemma 2 E4B, lo que reduce latencia proporcionalmente.
- Gama movil objetivo: telefonos con 8 GB de RAM (segun el autor).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pooled Clinical | Harness | Licencia |
|---|---|---:|---:|---:|---|
| Sanjeevani-Small E4B | ~8,0B (4B efectivos) | 32K | 67,71 | 99,6% | Apache 2.0 |
| Gemma 4 E4B sin ajustar | ~8,0B (4B efectivos) | 32K | 66,42 | 65,2% | Apache 2.0 |
| MedGemma 2 E4B | ~8,0B (4B efectivos) | 8K evaluado | 68,80 | 45,6% / 61,7% | HAI-DEF (restringida) |
| MedGemma 4B (v1) | 4B | no disponible | 58,04 | 60,7% | HAI-DEF (restringida) |

Sanjeevani-Small E4B iguala o supera a MedGemma 2 E4B en modo directo con licencia Apache 2.0 limpia y un harness mucho mas fiable, a costa de un contexto de evaluacion mayor (32K frente a 8K).

## Limitaciones y advertencias

- No es un dispositivo medico: no proporciona diagnosticos ni instrucciones de dosificacion; no sustituye a un clinico cualificado.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en dominios clinicos.
- Idiomas limitados a ingles e hindi; no se documenta soporte de castellano.
- Sesgos no documentados en la informacion disponible.
- Aunque la licencia es Apache 2.0, el uso comercial en contexto sanitario exige revision regulatoria y avisos de seguridad.
- MedGemma 2 E4B presenta fugas de dosis (4/3) y bucles en harness; Sanjeevani reduce pero no elimina el riesgo (1/0).
- El modelo base Gemma 4 E4B tiene su propia licencia; verificar la compatibilidad de la cadena de licencias.
- No se documentan capacidades de tool calling ni function calling.
- La evaluacion se realizo en bf16 con vLLM; el comportamiento en cuantizaciones no esta validado.

## Enlaces

- Hugging Face: https://huggingface.co/ayumitraai/sanjeevani-small-e4b
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Dataset: https://huggingface.co/datasets/ayumitraai/sanjeevani-dataset
- Variante E2B: https://huggingface.co/ayumitraai/sanjeevani-small-e2b
- MedGemma 2 E4B (comparativa): https://huggingface.co/google/medgemma-2-E4B-it
