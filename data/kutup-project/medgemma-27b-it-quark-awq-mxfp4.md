# kutup-project/medgemma-27b-it-Quark-AWQ-MXFP4

## Resumen

medgemma-27b-it-Quark-AWQ-MXFP4 es una version cuantizada del modelo multimodal medico google/medgemma-27b-it, desarrollada por kutup-project mediante la herramienta AMD Quark. El objetivo es reducir el peso del checkpoint denso de 27B en BF16 (52 GB) hasta aproximadamente 17 GB, aplicando cuantizacion AWQ combinada con el formato OCP MXFP4 (4 bits, per-group con group_size=32 y escala e8m0). Esto permite desplegar el modelo completo en una unica GPU de 32 GB, como la AMD Radeon AI PRO R9700 (arquitectura RDNA4, gfx1201), manteniendo un margen amplio para la cache KV.

El modelo base es MedGemma, la variante medica de la familia Gemma 3 de Google, orientada a tareas de imagen-texto a texto en el ambito sanitario. Esta version cuantizada conserva intactas en BF16 las partes mas sensibles: la torre de vision SigLIP, el proyector multimodal, los embeddings, las normas y el lm_head. Solo se cuantizan las 434 capas lineales de atencion y MLP del bloque de lenguaje (62 capas de Gemma 3).

La relevancia actual radica en que demuestra que un modelo medico multimodal de 27B puede servirse en hardware de consumo profesional con contexto largo (hasta 131.072 tokens en configuracion TP=2) y un rendimiento de decodificacion notablemente superior al checkpoint original en el mismo hardware. Es una pieza pensada para entornos de investigacion y prototipado sobre GPUs AMD RDNA4, con integracion mediante vLLM y el stack kutup-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 3): torre de vision SigLIP + proyector multimodal + 62 capas de lenguaje |
| Parametros totales | 14.633.225.840 (segun safetensors); el checkpoint base se describe como 27B denso |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 131.072 tokens en TP=2; 32.768 tokens en TP=1 |
| Tipos de cuantizacion | AWQ + OCP MXFP4 (4 bits, per-group, group_size=32, escala e8m0, pack_method reorder); pesos estaticos, activaciones dinamicas por grupo |
| Idiomas soportados | no disponible |
| Licencia | health-ai-developer-foundations (Health AI Developer Foundations Terms of Use, heredada de google/medgemma-27b-it) |
| Formato de pesos | safetensors (layout estandar Hugging Face / vLLM Gemma 3, 1.681 tensores, 16,67 GiB cargados en vLLM) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint google/medgemma-27b-it, que a su vez se basa en la arquitectura Gemma 3. La parte de lenguaje consta de 62 capas con atencion y bloques MLP; la parte multimodal incorpora una torre de vision SigLIP (164 modulos) y un proyector multimodal que conecta representaciones visuales con el espacio de texto. En esta version cuantizada se aplica MXFP4 a las 434 capas lineales del bloque de lenguaje (q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj), mientras que la torre de vision, el proyector, los embeddings, las normas y el lm_head permanecen en BF16 exacto (813 tensores).

El proceso de cuantizacion usa AMD Quark con AWQ y calibracion sobre 128 x 512 tokens de pileval. Un detalle tecnico destacable es que el suavizado AWQ se aplica solo en el MLP (desde pre_feedforward_layernorm hacia gate_proj y up_proj, y de up_proj hacia down_proj), evitando distorsionar las escalas de q_norm y k_norm de la atencion de Gemma 3. El checkpoint resultante sigue el esquema de nombres estandar de Gemma 3 en Hugging Face y vLLM, con una lista de exclusion en quantization_config que preserva vision_tower, multi_modal_projector y lm_head. No se documentan en la informacion disponible detalles sobre el entrenamiento original del modelo base (numero de tokens, composicion del dataset ni fases de RLHF/DPO).

## Capacidades

- Generacion de texto conversacional con instrucciones (variante -it), orientada a dominios medicos y sanitarios.
- Comprension de imagen y texto (pipeline image-text-to-text): interpretacion de imagenes medicas junto con indicaciones textuales.
- Razonamiento clinico asistido y respuesta a preguntas de caracter medico.
- Soporte de contexto largo: hasta 131.072 tokens en configuracion TP=2 y 32.768 tokens en TP=1.
- Integracion con text-generation-inference y endpoints compatibles (tag endpoints_compatible).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en imagenes medicas: el modelo puede procesar pares imagen-texto (radiografias, dermatologia, histologia) y generar descripciones o respuestas a preguntas, gracias a la torre SigLIP conservada en BF16 que evita perdida de calidad visual.
- Prototipado de asistentes clinicos de apoyo: con contexto de hasta 131.072 tokens en TP=2, permite mantener historiales de paciente extensos y multiples estudios en una misma conversacion.
- Analisis de informes y documentacion sanitaria: generacion de resumenes y extraccion de entidades a partir de textos clinicos largos, aprovechando la ventana de contexto extendida.
- Evaluacion comparativa de cuantizacion: sirve como referencia para medir el impacto de MXFP4 frente a BF16 en tareas medicas multimodales sobre hardware AMD RDNA4.
- Despliegue en estaciones de trabajo con una sola GPU de 32 GB: la configuracion TP=1 (16,67 GiB de pesos, 32K de contexto) encaja en una Radeon AI PRO R9700 para entornos de laboratorio.
- Servicio de inferencia con concurrencia moderada: en TP=2 el modelo alcanza 275,6 tok/s agregados con 8 flujos concurrentes, adecuado para demos internas o entornos de evaluacion con varios usuarios.
- Educacion y formacion medica simulada: generacion de explicaciones y casos de estudio a partir de imagenes y texto, siempre con supervision humana y sin uso diagnostico directo.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.). Si se documentan metricas de rendimiento de inferencia medidas sobre AMD Radeon AI PRO R9700 (gfx1201) con kutup-inference:

| Hardware | Pesos / GPU | Contexto | KV pool | Prefill en frio (8,2K) | TTFT con cache | Decodificacion (1 flujo) | 8 flujos concurrentes | Entrada de imagen |
|---|---:|---:|---:|---:|---:|---:|---:|:---:|
| 2x R9700 (TP=2) | 8,53 GiB | 131.072 | 232.700 tok (16,7 GiB/GPU) | 2.944 tok/s (2,78 s) | 0,07 s | 36,7 tok/s (10x vs stock) | 275,6 tok/s (34,5/stream, 95 ms TTFT) | PASS |
| 1x R9700 (TP=1) | 16,67 GiB | 32.768 | 43.722 tok (9,86 GiB) | 2.226 tok/s (3,68 s) | 0,13 s | 17,4 tok/s (4,75x vs stock) | no disponible | PASS |

## Requisitos de hardware

- VRAM estimada: 16,67 GiB de pesos en una sola GPU (TP=1); 8,53 GiB por GPU en TP=2.
- GPU recomendadas: AMD Radeon AI PRO R9700 (32 GB, RDNA4, gfx1201), validada por el autor; no se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo profesional: si, en una R9700 de 32 GB con contexto de 32K y margen para cache KV (43.722 tokens de pool).
- Opciones de despliegue: vLLM con layout Gemma 3 estandar y el stack kutup-inference (script serve.sh, kernel radiance_mxfp4_fp8.so, cache KV en BF16). No se documenta soporte para llama.cpp, Ollama ni TGI con este formato MXFP4.
- Latencia y throughput: prefill en frio de 2.944 tok/s (TP=2) y 2.226 tok/s (TP=1); decodificacion de 36,7 tok/s (TP=2) y 17,4 tok/s (TP=1) con un solo flujo; 275,6 tok/s agregados con 8 flujos en TP=2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| medgemma-27b-it-Quark-AWQ-MXFP4 | 14,63B (safetensors) / 27B denso descrito | 131.072 (TP=2) / 32.768 (TP=1) | AWQ + MXFP4 4 bits | health-ai-developer-foundations | AMD RDNA4 (R9700) |
| google/medgemma-27b-it (base) | 27B denso | no disponible | BF16 | health-ai-developer-foundations | GPU de 80 GB o multiples GPUs |
| gemma3 (familia base) | no disponible | no disponible | BF16 y otras | Gemma Terms | diverso |

No se dispone en la informacion proporcionada de resultados de benchmarks que permitan comparar la calidad de esta cuantizacion frente a otras alternativas de 4 bits, ni de modelos medicos multimodales comparables con metricas publicadas.

## Limitaciones y advertencias

- Uso clinico restringido: MedGemma no esta destinado a diagnostico clinico directo ni a atencion al paciente sin validacion clinica independiente, segun la propia model card.
- Licencia: se rige por los Health AI Developer Foundations Terms of Use de Google; es necesario revisar las condiciones para uso comercial y las obligaciones de atribucion.
- Riesgo de alucinacion: como modelo generativo de lenguaje, puede producir contenido medico incorrecto o inventado; requiere supervision experta.
- Perdida potencial de calidad por cuantizacion: aunque la torre de vision y el proyector se mantienen en BF16, las capas de lenguaje en MXFP4 pueden degradar ligeramente tareas sensibles; no se aportan evaluaciones comparativas frente al modelo base.
- Hardware limitado: el formato MXFP4 esta validado especificamente en GPUs AMD RDNA4 (gfx1201) con el stack kutup-inference; el soporte en otras plataformas no esta documentado.
- Idiomas soportados: no disponibles en la informacion proporcionada.
- Adopcion baja: el repositorio registra 33 descargas y 2 likes, por lo que la validacion por parte de la comunidad es escasa.
- Sin soporte documentado de tool calling ni de razonamiento agentico multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kutup-project/medgemma-27b-it-Quark-AWQ-MXFP4
- Modelo base: https://huggingface.co/google/medgemma-27b-it
- Repositorio kutup-inference: https://github.com/kutup-project/kutup-inference
- Terminos de licencia Health AI Developer Foundations: https://developers.google.com/health-ai-developer-foundations/terms
