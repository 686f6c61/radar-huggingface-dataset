# CTranslate2HQ/translategemma-27b-it-ct2

## Resumen

TranslateGemma 27B IT es un modelo de traduccion automatica desarrollado por Google, construido sobre la arquitectura Gemma 3 y ajustado especificamente para tareas de traduccion multilingue. Esta ficha describe la conversion a CTranslate2 publicada por CTranslate2HQ, que mantiene los pesos en bfloat16 sin cuantizacion adicional y excluye los pesos de vision del modelo original, conservando unicamente el modelo de texto.

El modelo resuelve el problema de la traduccion neuronal de alta calidad en una amplia variedad de pares de idiomas, con soporte para indicacion explicita del idioma origen y destino mediante campos estructurados en el mensaje. Su relevancia radica en que ofrece una alternativa de codigo abierto (bajo los terminos de uso de Gemma) a servicios propietarios de traduccion, con la posibilidad de desplegarse en infraestructura propia.

La conversion esta pensada para su uso con la libreria CTranslate2, que proporciona inferencia optimizada en CPU y GPU con soporte para cuantizacion int8. El repositorio ocupa 54,1 GB, lo que refleja los pesos en bfloat16 del modelo de 27.000 millones de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3), solo texto |
| Parametros totales | 27.000 millones (aproximado, segun el nombre del modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bfloat16 (pesos originales); int8 e int8_float16 en tiempo de inferencia via CTranslate2 |
| Idiomas soportados | Multilingue (lista completa no disponible en la informacion proporcionada) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | CTranslate2 (modelo convertido); requiere CTranslate2 >= 4.9.2 |

## Arquitectura y entrenamiento

El modelo base es google/translategemma-27b-it, un ajuste de instrucciones de Gemma 3 orientado a traduccion. La arquitectura es un transformer decoder-only con atencion multi-cabeza estandar, segun la familia Gemma 3. La conversion a CTranslate2 conserva la precision bfloat16 original y descarta los pesos del modelo de vision, por lo que esta version solo procesa texto.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original. La model card de la conversion no incluye estos datos y remite a la model card original de Google para obtener informacion sobre idiomas soportados y uso previsto. La conversion se realizo con ct2-transformers-converter usando la opcion `--quantization bfloat16`, con CTranslate2 4.9.2 (commit 270f605) y transformers 5.25.1.

## Capacidades

- Traduccion de texto entre pares de idiomas multilingues, con indicacion explicita del codigo de idioma origen (`source_lang_code`) y destino (`target_lang_code`) en el mensaje.
- Generacion de texto condicionada por plantilla de chat (chat template) compatible con el tokenizador de transformers.
- Inferencia optimizada mediante CTranslate2 con `generate_batch`, soporte de `max_length`, `sampling_topk` y control de inclusion del prompt en el resultado.
- Ejecucion en CPU y GPU con seleccion automatica de dispositivo (`device="auto"`) y tipo de computo (`compute_type="auto"`).
- No incluye capacidades de vision en esta conversion (los pesos de vision no se han convertido).
- No se documentan en la informacion disponible capacidades de tool calling, agentes, razonamiento multi-paso ni modo thinking.

## Casos de uso

- Traduccion de documentacion tecnica: el modelo puede traducir manuales y guias entre idiomas europeos con calidad medida en FLORES-200, adecuado para pipelines de localizacion automatizada.
- Localizacion de sitios web y aplicaciones: integrado en un servicio de traduccion por lotes mediante CTranslate2, permite procesar grandes volumenes de cadenas de texto con latencia controlada.
- Traduccion de subtitulos y transcripciones: al ser un modelo de texto puro y rapido en inferencia con int8, encaja en flujos de post-procesado de subtitulos generados por ASR.
- Atencion al cliente multilingue: traduccion en tiempo real de mensajes de soporte entre el idioma del cliente y el del agente, usando la indicacion explicita de idioma origen y destino.
- Traduccion de correspondencia y documentos internos: despliegue en infraestructura propia para organizaciones que requieren que los datos no salgan de su red, gracias a la licencia Gemma y a la posibilidad de ejecucion local.
- Investigacion en traduccion automatica: el modelo sirve como referencia base para experimentos de evaluacion (BLEU, chrF) y comparacion con otros sistemas neuronales, con la ventaja de pesos abiertos y conversión reproducible.

## Benchmarks y rendimiento

| Metrica | Este modelo (int8, CTranslate2) | Original (bf16, transformers) |
|---|---|---|
| BLEU (en->uk, FLORES-200 devtest, 400 frases, greedy) | 21,52 | 22,05 |
| chrF (en->uk, FLORES-200 devtest, 400 frases, greedy) | 54,09 | 54,28 |

Los datos corresponden a la evaluacion ingles-ucraniano sobre las primeras 400 frases del conjunto devtest de FLORES-200 con decodificacion greedy. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 54 GB para los pesos, mas memoria adicional para activaciones y cache KV.
- VRAM estimada con `compute_type="int8"`: aproximadamente 27 GB para los pesos, con cierta perdida de precision (BLEU 21,52 frente a 22,05 en bf16).
- GPU recomendadas: A100 80 GB o H100 80 GB para bfloat16; A100 40 GB, L40S o RTX 6000 Ada para int8.
- No cabe en GPU de consumo convencionales (RTX 4090 con 24 GB) en bfloat16; en int8 podria ser ajustado en GPUs de 32 GB o mas, no confirmado en la informacion disponible.
- Opciones de despliegue: CTranslate2 (requiere version >= 4.9.2) con `ctranslate2.Generator`, en CPU o GPU; el tokenizador se carga con transformers.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| TranslateGemma 27B IT (esta conversion) | ~27B | No disponible | Gemma Terms of Use | CTranslate2 | Solo texto, bf16 o int8 |
| google/translategemma-27b-it (original) | ~27B | No disponible | Gemma Terms of Use | safetensors (transformers) | Incluye vision, bf16 |
| Otros modelos de traduccion de 27B | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de informacion suficiente para comparar con alternativas concretas de la misma categoria en terminos de rendimiento o contexto.

## Limitaciones y advertencias

- Esta conversion no incluye los pesos de vision; no puede procesar imagenes.
- La cuantizacion int8 reduce la calidad de traduccion (BLEU 21,52 frente a 22,05 en bf16); debe evaluarse el compromiso precision/memoria para cada caso.
- No se dispone de la lista completa de idiomas soportados ni de la longitud de contexto en la informacion proporcionada; conviene consultar la model card original de Google.
- Riesgo de alucinacion y de traducciones incorrectas en dominios especializados o pares de idiomas poco representados, no cuantificado en la informacion disponible.
- La licencia Gemma Terms of Use impone restricciones de uso comercial y obligaciones de atribucion; es necesario revisarlas antes de un despliegue en produccion.
- Requiere CTranslate2 >= 4.9.2; versiones anteriores no cargaran el modelo.
- El modelo esta pensado para traduccion; su uso como modelo generativo general no esta validado en la informacion disponible.

## Enlaces

- Repositorio Hugging Face de la conversion: https://huggingface.co/CTranslate2HQ/translategemma-27b-it-ct2
- Modelo base original: https://huggingface.co/google/translategemma-27b-it
- Repositorio CTranslate2: https://github.com/OpenNMT/CTranslate2
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
