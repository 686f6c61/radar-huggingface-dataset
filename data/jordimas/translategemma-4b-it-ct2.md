# jordimas/translategemma-4b-it-ct2

## Resumen

TranslateGemma 4B IT en formato CTranslate2 es una conversión del modelo de traducción automática `google/translategemma-4b-it`, publicada por el usuario jordimas. Se trata de un modelo derivado de la familia Gemma 3, especializado en traducción multilingüe y ajustado para seguir instrucciones (IT). La conversión mantiene los pesos en bfloat16, la precisión original, sin aplicar cuantización, y descarta los pesos de visión: solo se incluye el submodelo de texto.

El interés de esta ficha radica en que ofrece el modelo en un runtime alternativo (CTranslate2) pensado para inferencia eficiente en CPU y GPU, con soporte para cuantización int8 en el momento de la carga. Esto facilita el despliegue en entornos de producción con requisitos de latencia y memoria ajustados, algo habitual en pipelines de traducción.

El repositorio ocupa 7,8 GB y requiere CTranslate2 >= 4.9.2. La licencia es la Gemma Terms of Use, heredada del modelo base, lo que condiciona el uso comercial. No se han publicado datos propios de benchmarks más allá de una evaluación BLEU/chrF en FLORES-200 en la model card de la conversión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only derivado de Gemma 3 (modelo base `google/translategemma-4b-it`); solo submodelo de texto |
| Parametros totales | 4B (aproximado, segun el nombre del modelo base; no se detalla en la informacion disponible) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pesos en bfloat16; permite `compute_type="int8"` o `int8_float16` en la carga via CTranslate2 |
| Idiomas soportados | Multilingue (lista concreta no disponible; remite a la model card del modelo base) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | CTranslate2 (repo de 7,8 GB); sin vision |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna ni el proceso de entrenamiento del modelo base `google/translategemma-4b-it`. Por el nombre y la etiqueta `gemma3`, se trata de un modelo de la familia Gemma 3 adaptado a traduccion y ajustado con instrucciones (sufijo IT). El autor de la conversion indica que se mantiene la precision original en bfloat16 y que solo se convierte el modelo de texto, excluyendo los pesos de vision.

La conversion se realizo con `ct2-transformers-converter` usando `--quantization bfloat16`, con CTranslate2 4.9.2 (commit 270f605) y transformers 5.25.1. No se dispone de informacion sobre numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Traduccion automatica multilingue con indicacion explicita de idioma origen y destino (`source_lang_code`, `target_lang_code`).
- Seguimiento de instrucciones conversacionales mediante plantilla de chat (`apply_chat_template`).
- Procesamiento de texto; la vision no esta incluida en esta conversion.
- Generacion determinista con `sampling_topk=1` (greedy) segun el ejemplo de uso.
- Inferencia en CPU y GPU mediante CTranslate2, con ajuste de `compute_type`.
- Capacidades de razonamiento general y otros idiomas: no detalladas en la informacion disponible.

## Casos de uso

- Traduccion por lotes en pipelines de documentacion: el modelo puede traducir grandes volumenes de texto con CTranslate2 en CPU, usando `int8` para reducir memoria, adecuado para procesos batch nocturnos.
- Servicio de traduccion de baja latencia en produccion: al cargarse con `int8_float16` en GPU, permite servir peticiones concurrentes con `generate_batch`.
- Traduccion integrada en aplicaciones de escritorio o edge: la conversion a CTranslate2 facilita el despliegue en entornos sin framework de deep learning completo.
- Localizacion de contenido web y aplicaciones: la indicacion explicita de idioma origen y destino encaja en flujos de localizacion automatizada.
- Traduccion de conversaciones multilingues: la plantilla de chat permite integrarlo en asistentes que traducen mensajes entre usuarios.
- Evaluacion y comparacion de motores de traduccion: el ejemplo de la model card (FLORES-200 en/uk) sirve como referencia reproducible para medir calidad BLEU/chrF frente a otros motores.

## Benchmarks y rendimiento

| Evaluacion | Resultado (CTranslate2, bf16) | Referencia (transformers, bf16) |
|---|---|---|
| FLORES-200 devtest en->uk, BLEU (primeras 400 frases, greedy) | 23,30 | 23,46 |
| FLORES-200 devtest en->uk, chrF (primeras 400 frases, greedy) | 53,34 | 53,44 |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con pesos bf16 de un modelo de 4B, el peso ronda los 8 GB, y con `int8` aproximadamente la mitad.
- GPU recomendadas: no especificadas; CTranslate2 soporta GPU CUDA. Una GPU consumer con 8-12 GB podria alojar la version int8.
- Cabe en GPU consumer: probablemente en modelos con 8 GB o mas usando `int8`; no confirmado en la informacion disponible.
- Opciones de despliegue: CTranslate2 (requiere >= 4.9.2); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| jordimas/translategemma-4b-it-ct2 | ~4B | no disponible | Gemma Terms of Use | CTranslate2 | Conversion bf16, solo texto |
| google/translategemma-4b-it | ~4B | no disponible | Gemma Terms of Use | safetensors (presumible) | Modelo base original, incluye vision |
| Otros modelos de traduccion de 4B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion |

## Limitaciones y advertencias

- La licencia Gemma Terms of Use impone condiciones al uso comercial; es necesario revisarlas antes de desplegar en produccion.
- Solo se incluye el submodelo de texto; no hay capacidades de vision en esta conversion.
- La lista concreta de idiomas soportados no se detalla; se remite a la model card del modelo base.
- La longitud de contexto no esta indicada en la informacion disponible.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible, pero inherentes a modelos de lenguaje.
- Requiere CTranslate2 >= 4.9.2; versiones anteriores pueden no cargar el modelo.
- El uso de `int8` o `int8_float16` puede reducir la precision de traduccion respecto a bf16.
- Repositorio con muy pocas descargas (19) y sin likes; no hay evidencia de adopcion amplia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jordimas/translategemma-4b-it-ct2
- Modelo base: https://huggingface.co/google/translategemma-4b-it
- CTranslate2 (GitHub): https://github.com/OpenNMT/CTranslate2
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
