# jordimas/translategemma-4b-it-ct2

## Resumen

TranslateGemma 4B IT es un modelo de traducción automática desarrollado por Google, derivado de la familia Gemma 3, y esta conversión concreta la publica el usuario jordimas en formato CTranslate2. El modelo original es un modelo instructivo de 4.000 millones de parámetros especializado en traducción multilingüe, y esta versión mantiene los pesos en bfloat16 (sin cuantización) para su uso con el motor de inferencia CTranslate2, lo que facilita el despliegue en producción con buenos tiempos de respuesta.

La conversión solo incluye el modelo de texto: los pesos de visión del modelo original no se han convertido, por lo que esta variante no puede procesar imágenes. El repositorio ocupa 7,8 GB y requiere CTranslate2 4.9.2 o superior. Es relevante para equipos que quieran servir traducción multilingüe de calidad en infraestructura propia sin depender de APIs externas, aprovechando la eficiencia del runtime de OpenNMT.

La licencia es la Gemma Terms of Use de Google, que se aplica también a esta conversión. El modelo base está pensado para traducción entre pares de idiomas con códigos de idioma explícitos en el prompt, y la model card reporta una calidad prácticamente idéntica a la del original en bf16 con transformers (diferencia de 0,16 BLEU en inglés-ucraniano sobre FLORES-200).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 3), pesos en bfloat16 |
| Parametros totales | 4B (aproximado, segun nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat16 (por defecto), int8, int8_float16 en CTranslate2 |
| Idiomas soportados | multilingue (pares de idiomas via codigos source_lang_code / target_lang_code) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | CTranslate2 (modelo convertido con ct2-transformers-converter) |

## Arquitectura y entrenamiento

El modelo base google/translategemma-4b-it pertenece a la familia Gemma 3 de Google, con arquitectura transformer decoder-only de aproximadamente 4.000 millones de parámetros. Esta conversión elimina la torre de visión del modelo original y conserva únicamente el modelo de texto, manteniendo la precisión bfloat16 original sin cuantización. La conversión se realizó con ct2-transformers-converter usando CTranslate2 4.9.2 (commit 270f605) y transformers 5.25.1.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. El modelo se invoca con una plantilla de chat que incluye el par de idiomas (source_lang_code y target_lang_code) junto con el texto a traducir, y la generación se realiza con decodificación greedy (sampling_topk=1) en los ejemplos de la model card.

## Capacidades

- Traducción automática multilingüe entre pares de idiomas especificados mediante códigos de idioma en el prompt.
- Generación de texto instructiva heredada del modelo base Gemma 3 IT.
- Decodificación greedy con control de longitud máxima (max_length) en CTranslate2.
- Ejecución en CPU y GPU mediante device="auto" y compute_type="auto".
- Cuantización int8 e int8_float16 para reducir el uso de memoria a costa de cierta precisión.
- No incluye capacidades de visión: los pesos visuales del modelo original no se han convertido.
- Soporte de tool calling, agentes o modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Traducción de documentación técnica en pipelines de CI/CD: el modelo puede integrarse en scripts de publicación para traducir automáticamente READMEs y guías entre idiomas, usando CTranslate2 para baja latencia en CPU.
- Localización de interfaces de aplicaciones: con una ventana de contexto amplia (no especificada) y soporte multilingüe, se puede traducir lotes de cadenas de texto con el par de idiomas indicado en cada petición.
- Servicio de traducción self-hosted: desplegado con CTranslate2, permite ofrecer traducción a usuarios internos sin enviar datos a APIs de terceros, con cuantización int8 para reducir memoria en servidores modestos.
- Traducción de correos y comunicaciones corporativas: el modelo acepta texto libre y devuelve la traducción en una sola pasada, adecuado para volúmenes medios en entornos con requisitos de privacidad.
- Generación de subtítulos multilingües: traducción de transcripciones o subtítulos entre pares de idiomas en procesos por lotes, aprovechando la eficiencia del runtime CTranslate2.
- Evaluación comparativa de motores de traducción: al mantener bf16 sin cuantización, sirve como referencia de calidad frente a variantes cuantizadas o a otros motores en estudios de traducción automática.
- Investigación en traducción automática: la conversión permite reproducir resultados del modelo original en CTranslate2, útil para experimentos de decodificación y comparación de precisiones.

## Benchmarks y rendimiento

Resultados reportados en la model card para inglés-ucraniano sobre FLORES-200 devtest (primeras 400 frases, greedy):

| Metrica | Esta conversion (CTranslate2, bf16) | Original (transformers, bf16) |
|---|---|---|
| BLEU | 23,30 | 23,46 |
| chrF | 53,34 | 53,44 |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 8 GB en bfloat16 (pesos de 4B parámetros), alrededor de 4 GB con int8 y en torno a 4-5 GB con int8_float16 en GPU.
- GPU recomendadas: A100, H100 o L40S para despliegues de alta concurrencia; RTX 4090 o RTX 3090 para inferencia en una sola GPU consumer.
- Cabe en GPU consumer: sí, con 8 GB o más de VRAM en bf16; con int8 puede ejecutarse en GPUs de 6-8 GB.
- CPU: viable con CTranslate2 usando compute_type="int8", aunque con mayor latencia que en GPU.
- Opciones de despliegue: CTranslate2 (librería Python), servidor integrado de CTranslate2, o contenedores propios; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| jordimas/translategemma-4b-it-ct2 | ~4B | no disponible | Gemma Terms of Use | CTranslate2 (bf16) | Solo texto; conversión sin visión |
| google/translategemma-4b-it | ~4B | no disponible | Gemma Terms of Use | safetensors (transformers) | Modelo original con visión |
| Otros modelos de traducción de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- No incluye la torre de visión: no puede procesar imágenes ni tareas multimodales del modelo original.
- La licencia Gemma Terms of Use impone restricciones de uso comercial y obligaciones de atribución; es necesario revisarlas antes de un despliegue en producción.
- Riesgo de alucinación y de traducciones inexactas en dominios especializados o pares de idiomas poco representados; no se dispone de datos de cobertura por idioma.
- La longitud de contexto no está documentada en la información disponible, lo que limita la planificación de cargas con documentos largos.
- La cuantización int8 o int8_float16 reduce el uso de memoria pero puede degradar la calidad de traducción.
- Requiere CTranslate2 4.9.2 o superior; versiones anteriores pueden no cargar el modelo correctamente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- No se han publicado datos sobre sesgos específicos del modelo ni sobre su comportamiento en dominios sensibles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jordimas/translategemma-4b-it-ct2
- Modelo base: https://huggingface.co/google/translategemma-4b-it
- CTranslate2 (GitHub): https://github.com/OpenNMT/CTranslate2
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
