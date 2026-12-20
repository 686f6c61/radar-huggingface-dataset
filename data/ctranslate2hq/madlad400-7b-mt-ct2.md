# CTranslate2HQ/madlad400-7b-mt-ct2

## Resumen

MADLAD-400 7B MT en formato CTranslate2 es una conversión cuantizada a `bfloat16` del modelo de traducción automática `google/madlad400-7b-mt`, desarrollado por Google. Se trata de un modelo T5 de 7.000 millones de parámetros entrenado para traducción multilingüe de gran cobertura (más de 400 idiomas), y esta versión ha sido convertida por CTranslate2HQ para su uso con la librería CTranslate2, orientada a inferencia eficiente en CPU y GPU.

La relevancia de esta conversión radica en que CTranslate2 ofrece un motor de inferencia optimizado con soporte de cuantización, ejecución en CPU con `compute_type="auto"` y GPU, y un formato de pesos listo para producción sin necesidad de cargar el modelo completo en PyTorch. El repositorio ocupa 16,6 GB, coherente con un modelo de 7B en `bfloat16` (aproximadamente 14 GB de pesos más ficheros de tokenizador y configuración).

El modelo resuelve el problema de traducción automática de alta cobertura lingüística con un único checkpoint, usando tokens de prefijo de idioma destino (por ejemplo, `<2uk>` para ucraniano) para dirigir la traducción. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5 (transformer encoder-decoder) |
| Parametros totales | 7B (aproximadamente, según el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat16 (cuantización aplicada en la conversión CTranslate2) |
| Idiomas soportados | multilingüe (más de 400 idiomas según MADLAD-400) |
| Licencia | Apache 2.0 |
| Formato de pesos | CTranslate2 (repo de 16,6 GB; incluye tokenizador SentencePiece `spiece.model`) |

## Arquitectura y entrenamiento

El modelo base `google/madlad400-7b-mt` es un T5 (transformer encoder-decoder) de 7.000 millones de parámetros entrenado por Google para traducción automática multilingüe. La arquitectura T5 emplea atención completa estándar en encoder y decoder, y el modelo se utiliza con un prefijo de token de idioma destino (`<2xx>`) para indicar el idioma de salida. La conversión a CTranslate2 mantiene la arquitectura y los pesos en `bfloat16`, con ficheros auxiliares de tokenizador (`added_tokens.json`, `special_tokens_map.json`, `spiece.model`, `tokenizer.json`, `tokenizer_config.json`) y `generation_config.json`.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La conversión se realizó con CTranslate2 4.9.4 y transformers 5.27.1 mediante el comando `ct2-transformers-converter` con `--quantization bfloat16`.

## Capacidades

- Traducción automática multilingüe encoder-decoder con prefijo de idioma destino (`<2xx>`).
- Cobertura de más de 400 idiomas según el modelo base MADLAD-400.
- Inferencia optimizada mediante CTranslate2 con `beam_size` configurable y `max_decoding_length`.
- Ejecución en CPU (`device="auto"`, `compute_type="auto"`) y GPU.
- No se ha documentado soporte de tool calling, agentes, visión, audio ni modo de razonamiento en la información disponible.
- Capacidad multilingüe nativa, con tokenizador SentencePiece.

## Casos de uso

- Traducción de documentación técnica: el modelo puede traducir documentación de software entre los más de 400 idiomas soportados usando el prefijo `<2xx>` del idioma destino, con inferencia en CPU gracias a CTranslate2.
- Localización de contenido web a gran escala: integrado en un pipeline de CTranslate2, permite traducir lotes de textos con `translate_batch` y `beam_size` ajustable para equilibrar calidad y latencia.
- Traducción en entornos sin GPU: la conversión CTranslate2 con `compute_type="auto"` permite desplegar el modelo en servidores CPU, útil para organizaciones sin acceso a aceleradores.
- Servicios de traducción de bajo coste: al ser Apache 2.0, puede desplegarse comercialmente en productos SaaS de traducción sin restricciones de licencia.
- Traducción de soporte al cliente: para conversaciones multilingües en atención al cliente, traduciendo mensajes entrantes y salientes con prefijos de idioma.
- Investigación en traducción automática: como checkpoint de referencia de 7B para experimentos de evaluación multilingüe (por ejemplo, FLORES-200) y comparación de estrategias de decodificación.

## Benchmarks y rendimiento

Evaluación publicada en la model card de la conversión (FLORES-200 devtest, en-uk, primeras 400 frases, decodificación greedy, en CPU con `auto`):

| Benchmark | Métrica | Valor |
|---|---|---|
| FLORES-200 devtest (en-uk, 400 frases) | BLEU | 28,46 |
| FLORES-200 devtest (en-uk, 400 frases) | chrF | 57,18 |

No se han publicado en la información disponible resultados de benchmarks adicionales ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 14-16 GB en `bfloat16` para los pesos; el repo completo ocupa 16,6 GB.
- GPU recomendadas: A100, H100 o GPUs con al menos 16 GB de VRAM para cargar el modelo en `bfloat16`; en GPUs de menor VRAM sería necesario cuantizar a formatos como int8 o int4 (no incluidos en esta conversión).
- Cabe en GPU de consumo: en `bfloat16` no cabe en RTX 4090 (24 GB) con margen amplio, pero sí puede cargarse; en GPUs de 16 GB o menos requeriría cuantización adicional. En CPU es viable con CTranslate2.
- Opciones de despliegue: CTranslate2 (librería nativa del repo), con `ctranslate2.Translator`; no se documenta compatibilidad directa con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles; la evaluación se realizó en CPU con decodificación greedy sobre 400 frases, sin cifras de latencia publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MADLAD-400 7B MT (CTranslate2) | 7B | no disponible | Apache 2.0 | CTranslate2 (bfloat16) | Conversión optimizada para inferencia |
| google/madlad400-7b-mt | 7B | no disponible | Apache 2.0 | PyTorch/safetensors | Modelo base original |
| Otros modelos de traducción multilingüe | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

No se dispone de datos suficientes en la información proporcionada para comparar con alternativas concretas como NLLB-200 o M2M-100.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; el modelo base MADLAD-400 puede heredar sesgos de sus datos de entrenamiento.
- Riesgo de alucinación: no evaluado en la información disponible; en traducción automática puede producir traducciones incorrectas o inventadas en idiomas de bajos recursos.
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada; la cobertura de más de 400 idiomas no implica calidad uniforme entre ellos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar los términos del modelo base `google/madlad400-7b-mt`.
- Caveats para producción: la conversión está en `bfloat16` sin cuantizaciones int8/int4, lo que limita el despliegue en GPUs de poca VRAM; el repositorio tiene 0 descargas y 0 likes, por lo que no hay validación comunitaria documentada; la evaluación publicada se limita a un único par de idiomas (en-uk) y 400 frases.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CTranslate2HQ/madlad400-7b-mt-ct2
- Modelo base: https://huggingface.co/google/madlad400-7b-mt
- CTranslate2 (GitHub): https://github.com/OpenNMT/CTranslate2
