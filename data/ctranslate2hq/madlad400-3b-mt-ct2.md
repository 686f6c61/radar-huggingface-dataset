# CTranslate2HQ/madlad400-3b-mt-ct2

## Resumen

MADLAD-400 3B MT (CTranslate2) es la conversión a CTranslate2 del modelo de traducción automática google/madlad400-3b-mt, un transformer T5 de 3.000 millones de parámetros entrenado por Google para traducción multilingüe en más de 400 idiomas. El paquete publicado por CTranslate2HQ en formato CTranslate2 con cuantización bfloat16 está pensado para inferencia eficiente en CPU y GPU sin necesidad de frameworks de deep learning completos, lo que reduce el consumo de memoria y la latencia en despliegues de traducción.

Este formato es relevante porque CTranslate2 es el motor de inferencia que usan proyectos como OpenNMT y permite ejecutar el modelo con beam search y batching optimizados, además de integrarse con el tokenizador de transformers. El repositorio ocupa 5,9 GB y mantiene la licencia Apache 2.0 del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (T5) |
| Parametros totales | 3.000 millones (3B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat16 (formato CTranslate2); se puede recuantizar a int8/int16 con CTranslate2 |
| Idiomas soportados | Multilingue (mas de 400 idiomas, segun el modelo base MADLAD-400) |
| Licencia | Apache 2.0 |
| Formato de pesos | CTranslate2 (directorio de modelo con pesos optimizados); tokenizador en formato SentencePiece/transformers |

## Arquitectura y entrenamiento

El modelo base es MADLAD-400 3B MT de Google, un T5 encoder-decoder de 3.000 millones de parámetros especializado en traducción automática multilingüe. Se entrenó sobre el corpus MADLAD-400, un dataset web multilingüe de gran escala que cubre más de 400 idiomas, con objetivos de traducción supervisada y no supervisada. La model card del repositorio de CTranslate2 no detalla el número exacto de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; esa información corresponde al modelo original.

La conversión a CTranslate2 se realizó con ct2-transformers-converter (CTranslate2 4.9.4, transformers 5.10.0) aplicando cuantización bfloat16 y copiando los ficheros de tokenización (spiece.model, tokenizer.json, added_tokens.json, etc.). El modelo usa tokens de prefijo para indicar el idioma destino (por ejemplo, `<2uk>` para ucraniano), un mecanismo heredado del entrenamiento multilingüe de MADLAD-400.

## Capacidades

- Traducción automática multilingüe entre más de 400 idiomas, con selección del idioma destino mediante token de prefijo (`<2xx>`).
- Decodificación con beam search configurable (beam_size, max_decoding_length) y batching de frases.
- Inferencia en CPU y GPU mediante CTranslate2 con compute_type automático (bfloat16, int8, int16).
- Integración con el tokenizador de transformers para preprocesado y postprocesado.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento; es un modelo exclusivamente de traducción.

## Casos de uso

- Traducción de documentación técnica multilingüe: se pueden traducir ficheros Markdown o HTML por lotes usando translate_batch con beam_size bajo y max_decoding_length ajustado al tamaño de cada segmento, aprovechando la cobertura de más de 400 idiomas.
- Localización de interfaces de producto: el modelo permite traducir cadenas cortas de UI a muchos idiomas con un único modelo, seleccionando el idioma destino mediante el token de prefijo correspondiente.
- Servicio de traducción en CPU sin GPU: al estar en formato CTranslate2 con bfloat16, se puede desplegar en servidores sin acelerador gráfico, con latencia aceptable para volúmenes moderados.
- Traducción de contenidos de atención al cliente: se pueden traducir tickets y conversaciones por lotes, aunque el contexto está limitado a la longitud máxima del encoder T5 (no especificada en la ficha).
- Pipeline de subtitulado o transcripción multilingüe: traducción de segmentos cortos generados por un sistema ASR, con batching para mantener el throughput.
- Evaluación comparativa de traducción: el repositorio incluye una evaluación en FLORES-200 devtest (en-uk, 400 frases) con BLEU 27,62 y chrF 56,33 en CPU, útil como referencia para validar despliegues.

## Benchmarks y rendimiento

| Benchmark | Configuracion | Resultado |
|---|---|---|
| FLORES-200 devtest (en-uk, primeras 400 frases) | Greedy decoding, CPU (auto) | BLEU 27,62 / chrF 56,33 |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6 GB en bfloat16 (3B parámetros a 2 bytes); alrededor de 3 GB si se recuantiza a int8.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM (RTX 3070/4060 en adelante); A100/H100 para alto throughput con batching grande.
- Cabe en GPU de consumo: sí, en modelos con 8 GB o más en bfloat16, y en GPUs de 4-6 GB si se usa int8.
- Opciones de despliegue: CTranslate2 (Translator API), con integración en servidores propios; también es posible usar el modelo original google/madlad400-3b-mt con transformers, vLLM o TGI, aunque este repositorio está optimizado para CTranslate2.
- Latencia y throughput: no disponibles de forma explícita; la evaluación publicada se hizo en CPU con greedy decoding sobre 400 frases, sin cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| CTranslate2HQ/madlad400-3b-mt-ct2 | 3B | no disponible | >400 | Apache 2.0 | CTranslate2 (bfloat16) |
| google/madlad400-3b-mt | 3B | no disponible | >400 | Apache 2.0 | safetensors (transformers) |
| google/madlad400-7b-mt | 7B | no disponible | >400 | Apache 2.0 | safetensors (transformers) |
| NLLB-200 (Meta) | 600M-54B | no disponible | 200 | CC-BY-NC (no comercial en varias variantes) | safetensors |

La ventaja de esta conversión frente al modelo original es la inferencia más rápida y con menor consumo de memoria gracias a CTranslate2; frente a NLLB-200, MADLAD-400 cubre más idiomas y tiene licencia Apache 2.0 permisiva para uso comercial.

## Limitaciones y advertencias

- Es un modelo exclusivamente de traducción: no genera texto libre, no razona ni soporta instrucciones complejas.
- La calidad varía según el par de idiomas; los idiomas con menos recursos del corpus MADLAD-400 pueden tener BLEU/chrF notablemente inferiores.
- Riesgo de alucinación y de traducciones incorrectas en segmentos ambiguos o con jerga técnica; se recomienda revisión humana en contenidos críticos.
- La longitud de contexto no está documentada en la ficha; los textos largos deben dividirse en segmentos.
- La licencia Apache 2.0 permite uso comercial, pero se deben respetar los términos del modelo base google/madlad400-3b-mt.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del artefacto.
- El formato CTranslate2 requiere el motor CTranslate2 4.9.4 o superior y no es directamente compatible con pipelines de transformers sin conversión.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CTranslate2HQ/madlad400-3b-mt-ct2
- Modelo base: https://huggingface.co/google/madlad400-3b-mt
- CTranslate2 (GitHub): https://github.com/OpenNMT/CTranslate2
