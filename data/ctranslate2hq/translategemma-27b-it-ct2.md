# CTranslate2HQ/translategemma-27b-it-ct2

## Resumen

TranslateGemma 27B IT en formato CTranslate2 es la conversión del modelo de traducción automática `google/translategemma-27b-it` de Google, mantenida por CTranslate2HQ. Se trata de un modelo especializado en traducción multilingüe construido sobre la arquitectura Gemma 3, con 27.000 millones de parámetros en precisión bfloat16 (sin cuantizar respecto al original) y orientado a la pipeline `translation` de Hugging Face.

El modelo resuelve el problema de la traducción neuronal de alta calidad con un único modelo multilingüe, evitando mantener pares de modelos por idioma. Al estar convertido a CTranslate2, puede servirse con un runtime optimizado de inferencia (CTranslate2 >= 4.9.2) que ofrece cuantización int8 e int8_float16 para reducir el consumo de memoria desde los ~54 GB de los pesos bf16.

Es relevante porque permite desplegar un traductor de 27B en infraestructura propia con latencia y throughput propios de CTranslate2, y porque la conversión solo incluye el modelo de texto (los pesos de visión del Gemma 3 original no están incluidos), lo que simplifica el despliegue en escenarios de traducción pura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Gemma 3), solo componente de texto |
| Parametros totales | 27B (27.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bfloat16 (original, ~54 GB), int8, int8_float16 |
| Idiomas soportados | Multilingue (lista concreta no disponible en la informacion) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | CTranslate2 (repo de 54,1 GB) |

## Arquitectura y entrenamiento

El modelo base es `google/translategemma-27b-it`, una variante de traducción de la familia Gemma 3 de Google con 27.000 millones de parámetros. La conversión a CTranslate2 se realizó con `ct2-transformers-converter --model google/translategemma-27b-it --quantization bfloat16`, conservando la precisión original sin cuantización adicional. La model card indica explícitamente que solo se ha convertido el modelo de texto y que los pesos de visión no están incluidos.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La model card remite a la ficha original de `google/translategemma-27b-it` para los idiomas soportados y el uso previsto. La conversión requiere CTranslate2 >= 4.9.2 (validada con la versión 4.9.2, commit 270f605, y transformers 5.25.1).

## Capacidades

- Traducción automática multilingüe con control explícito de idioma origen y destino mediante los campos `source_lang_code` y `target_lang_code` en el mensaje de usuario.
- Generación de texto condicionada por plantilla de chat (`apply_chat_template`), con soporte de prompts estructurados.
- Ejecución en CPU o GPU mediante CTranslate2 con selección automática de dispositivo y tipo de cómputo (`device="auto"`, `compute_type="auto"`).
- Cuantización en tiempo de carga a int8 o int8_float16 para reducir huella de memoria.
- Decodificación greedy (`sampling_topk=1`) y control de longitud máxima de generación.
- Capacidades de visión: no disponibles en esta conversión (pesos de visión excluidos).
- Tool calling, agentes y modo de razonamiento extendido: no disponibles en la información proporcionada.

## Casos de uso

- Traducción de documentación técnica en pipelines de localización: el modelo acepta pares de códigos de idioma (`source_lang_code`, `target_lang_code`) y puede integrarse en un servicio batch que traduzca ficheros Markdown o HTML manteniendo la estructura mediante procesamiento por segmentos.
- Atención al cliente multilingüe: se puede desplegar detrás de un servicio de mensajería para traducir conversaciones entrantes y salientes en tiempo real, aprovechando el runtime CTranslate2 para servir peticiones concurrentes con `generate_batch`.
- Traducción de contenido editorial y artículos: la calidad medida en FLORES-200 (BLEU 21,52 / chrF 54,09 en inglés-ucraniano con int8) lo hace adecuado para traducción de prosa general donde se prioriza fidelidad sobre creatividad.
- Localización de interfaces y cadenas de producto: al soportar multitud de idiomas con un único modelo, simplifica la gestión de recursos frente a mantener modelos por par de idiomas.
- Subtitulado y transcripción traducida: combinado con un sistema ASR previo, puede traducir segmentos de texto cortos con baja latencia usando decodificación greedy.
- Servicio de traducción on-premise para datos sensibles: al ejecutarse con CTranslate2 en infraestructura propia, permite traducir documentos internos sin enviar datos a APIs externas.
- Evaluación comparativa de motores de traducción: útil como referencia de calidad en experiments de investigación sobre traducción neuronal, gracias a la reproducibilidad del formato CTranslate2 y a las métricas publicadas en FLORES-200.

## Benchmarks y rendimiento

La model card reporta una evaluación en FLORES-200 devtest (primeras 400 frases, decodificación greedy) para inglés a ucraniano:

| Metrica | Este modelo (int8, CTranslate2) | Original bf16 (transformers) |
|---|---|---|
| BLEU | 21,52 | 22,05 |
| chrF | 54,09 | 54,28 |

No se han publicado en la información disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 54 GB, según indica la model card para los pesos bf16.
- Con `compute_type="int8"`: la huella se reduce aproximadamente a la mitad respecto a bf16 (en torno a 27 GB), con una pérdida de calidad medida de ~0,5 BLEU y ~0,19 chrF en el par inglés-ucraniano.
- Con `compute_type="int8_float16"` en GPU: reduce memoria respecto a bf16 manteniendo parte del cómputo en float16.
- GPU recomendadas: para bf16, GPU con 80 GB (A100 80GB, H100); para int8, GPU con 40 GB (A100 40GB) o configuraciones multi-GPU. No cabe en GPU de consumo (RTX 4090 con 24 GB) en bf16 ni en int8 sin cuantización adicional fuera del alcance de esta conversión.
- Despliegue: CTranslate2 >= 4.9.2 como runtime principal; la model card no menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CTranslate2HQ/translategemma-27b-it-ct2 | 27B | No disponible | Traducción (Gemma 3, solo texto) | Gemma Terms of Use | Hugging Face (CTranslate2) |
| google/translategemma-27b-it | 27B | No disponible | Traducción (Gemma 3, texto + visión) | Gemma Terms of Use | Hugging Face (transformers) |
| Otros modelos de traducción de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación más directa es con el modelo original `google/translategemma-27b-it`: misma arquitectura y parámetros, pero la conversión CTranslate2 excluye los pesos de visión y ofrece un runtime optimizado con cuantización int8. No se dispone en la información proporcionada de otros modelos comparables de la misma categoría.

## Limitaciones y advertencias

- La conversión no incluye los pesos de visión del modelo original, por lo que no puede procesar imágenes.
- La cuantización int8 introduce una pérdida medible de calidad (aproximadamente 0,5 BLEU y 0,19 chrF en inglés-ucraniano según la model card).
- La licencia Gemma Terms of Use impone restricciones específicas de uso comercial y de redistribución; es obligatorio revisar sus términos antes de desplegar en producción.
- No se dispone de la lista concreta de idiomas soportados en esta ficha; debe consultarse la model card original de `google/translategemma-27b-it`.
- La longitud de contexto no está documentada en la información disponible, lo que limita la planificación de traducción de documentos largos sin segmentación previa.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada; como modelo generativo de traducción, puede producir traducciones plausibles pero incorrectas en dominios especializados.
- Requiere CTranslate2 >= 4.9.2; versiones anteriores pueden no cargar correctamente los pesos.
- El tamaño del repositorio (54,1 GB) implica requisitos de almacenamiento y ancho de banda considerables para su descarga y despliegue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CTranslate2HQ/translategemma-27b-it-ct2
- Modelo base: https://huggingface.co/google/translategemma-27b-it
- CTranslate2 (GitHub): https://github.com/OpenNMT/CTranslate2
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
