# CTranslate2HQ/translategemma-12b-it-ct2

## Resumen

TranslateGemma 12B es un modelo de traducción automática neuronal desarrollado por Google, construido sobre la arquitectura Gemma 3 y especializado en traducción multilingüe. Esta ficha corresponde a la conversión a formato CTranslate2 realizada por CTranslate2HQ, que mantiene los pesos en bfloat16 (la precisión original, sin cuantización) y descarta los pesos de visión, conservando únicamente el modelo de texto. El resultado es un artefacto de 23,6 GB optimizado para inferencia eficiente mediante la librería CTranslate2.

El modelo resuelve el problema de la traducción automática de alta calidad entre múltiples idiomas, con soporte explícito de códigos de idioma de origen y destino en el prompt. Su relevancia radica en que combina la calidad de un modelo de 12B parámetros con un runtime de inferencia maduro y ampliamente adoptado en producción (CTranslate2), lo que facilita su despliegue en servidores sin necesidad de GPUs de gama alta.

La conversión requiere CTranslate2 >= 4.9.2 y permite reducir el consumo de memoria mediante cuantización int8 o int8_float16 en el momento de la carga, a costa de cierta pérdida de precisión. Al derivar de Gemma, hereda la licencia Gemma y sus términos de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3), solo texto |
| Parametros totales | 12B (aproximado, segun el nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat16 (pesos distribuidos), int8, int8_float16 (en carga) |
| Idiomas soportados | multilingue (segun model card original) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | CTranslate2 (modelo convertido) |

## Arquitectura y entrenamiento

El modelo base es google/translategemma-12b-it, un modelo de la familia Gemma 3 especializado en traducción mediante ajuste de instrucciones (it). La conversión a CTranslate2 preserva la arquitectura transformer decoder-only original y los pesos en bfloat16, eliminando los componentes de visión. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada.

La innovación técnica destacable de esta conversión es el uso del runtime CTranslate2, que implementa optimizaciones de inferencia (gestión de memoria, kernels optimizados, soporte de cuantización en carga) y permite ejecutar el modelo con `compute_type="auto"` o forzar int8/int8_float16 para reducir huella de memoria. El proceso de conversión se realizó con CTranslate2 4.9.2 y transformers 5.25.1 mediante `ct2-transformers-converter --quantization bfloat16`.

## Capacidades

- Traducción automática multilingüe con especificación explícita de idioma de origen y destino en el prompt.
- Generación de texto condicionada por plantilla de chat (chat template) con mensajes estructurados.
- Soporte de decodificación greedy (`sampling_topk=1`) y parámetros de generación como `max_length`.
- Capacidad de ejecución en CPU y GPU mediante `device="auto"`.
- No incluye capacidades de visión (los pesos visuales fueron descartados en la conversión).
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Traducción de documentación técnica: el modelo puede traducir manuales y guías entre idiomas europeos usando los códigos de idioma en el prompt, con la ventaja de ejecutarse en CTranslate2 para integración en pipelines de documentación continua.
- Localización de interfaces de producto: traducción de cadenas de UI y textos de ayuda en lote mediante `generate_batch`, aprovechando el procesamiento por lotes del runtime para alto throughput.
- Atención al cliente multilingüe: traducción en tiempo real de mensajes de usuarios a un idioma común para agentes humanos o sistemas downstream, con latencia controlada por la cuantización int8 en CPU.
- Subtitulado y transcripción: traducción de transcripciones generadas por ASR a otros idiomas, integrándose en pipelines de procesamiento de audio donde el texto ya está disponible.
- Traducción de correspondencia y correo electrónico: procesamiento de mensajes multi-turno con la plantilla de chat, manteniendo el contexto conversacional en la traducción.
- Investigación en traducción automática: evaluación de calidad con métricas BLEU/chrF sobre corpus como FLORES-200, usando la conversión como baseline reproducible en bfloat16.
- Despliegue en infraestructura sin GPU dedicada: ejecución en CPU con cuantización int8 para servicios de traducción de bajo volumen donde no se justifica una GPU.

## Benchmarks y rendimiento

La model card reporta una evaluación en FLORES-200 devtest (primeras 400 frases, decodificación greedy) para inglés a ucraniano:

| Metrica | CTranslate2 (bf16) | Original (bf16, transformers) |
|---|---|---|
| BLEU | 24,06 | 23,88 |
| chrF | 55,81 | 55,66 |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 24 GB en bfloat16 (12B parámetros × 2 bytes), reducible a unos 12 GB con int8 y a unos 12-14 GB con int8_float16 en GPU.
- GPU recomendadas: A100 40GB, H100, L40S o RTX 4090 (24 GB) para bfloat16; RTX 3090/4090 o GPUs de 16 GB para int8.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con bfloat16 ajustado o en GPUs de 16 GB con int8.
- Opciones de despliegue: CTranslate2 (librería Python), con soporte de `device="auto"` y `compute_type` configurable; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| TranslateGemma 12B (esta conversion) | 12B | no disponible | Gemma | CTranslate2 | Solo texto, bf16, runtime CT2 |
| google/translategemma-12b-it | 12B | no disponible | Gemma | safetensors (transformers) | Modelo original, incluye vision |
| Otros modelos de traduccion de 12B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion |

## Limitaciones y advertencias

- La conversión descarta los pesos de visión: no es posible realizar tareas multimodales con este artefacto.
- La licencia Gemma Terms of Use impone restricciones de uso comercial y obligaciones de atribución; es necesario revisarlas antes de un despliegue en producción.
- La cuantización int8 o int8_float16 reduce la precisión de traducción respecto a bfloat16; debe validarse con un corpus representativo antes de adoptarla.
- Riesgo de alucinación y errores en idiomas de bajos recursos: no se dispone de datos específicos sobre sesgos en la información proporcionada.
- La longitud de contexto no está documentada en la información disponible, lo que limita la planificación de traducciones de documentos largos.
- El modelo está especializado en traducción; su uso para otras tareas de generación no está validado.
- Requiere CTranslate2 >= 4.9.2; versiones anteriores no son compatibles.

## Enlaces

- Hugging Face: https://huggingface.co/CTranslate2HQ/translategemma-12b-it-ct2
- Modelo base: https://huggingface.co/google/translategemma-12b-it
- Repositorio CTranslate2: https://github.com/OpenNMT/CTranslate2
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
