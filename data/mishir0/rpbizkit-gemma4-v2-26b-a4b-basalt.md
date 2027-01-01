# mishir0/RPBizkit-Gemma4-v2-26B-A4B-Basalt

## Resumen

RPBizkit-Gemma4-v2-26B-A4B-Basalt es una conversión cuantizada del modelo RicardoEstep/RPBizkit-Gemma4-v2-26B-A4B, un modelo de mezcla de expertos (MoE) basado en Gemma 4 con aproximadamente 26.000 millones de parámetros totales y unos 4.000 millones activos por token. La conversión la realiza el usuario mishir0 y empaqueta el modelo en un único fichero de 16,77 GiB (18.005.788.038 bytes) en formato Basalt v2, con el objetivo de reducir el peso en disco y en VRAM mediante cuantización NVFP4 y FP8.

El modelo original está orientado a roleplay y escritura creativa, y se obtiene mediante la fusión de varios modelos con el método de la media de Karcher en HT-Mergekit. Incluye torre de visión y proyector, por lo que el pipeline es image-text-to-text. Es relevante para desarrolladores que quieran ejecutar localmente un modelo MoE multimodal con requisitos de memoria reducidos, siempre que usen el runtime Basalt v0.11.0 y acepten las advertencias de contenido y licencia del upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) basada en Gemma 4, con torre de visión y proyector |
| Parametros totales | Aproximadamente 26B |
| Parametros activos | Aproximadamente 4B por token |
| Longitud de contexto | 8192 tokens en el ejemplo de configuracion de la model card; no se especifica el máximo del modelo |
| Tipos de cuantizacion | Expertos enrutados en NVFP4; atencion, MLP denso y cabeza de salida en FP8 E4M3; embeddings en BF16; router y normalizacion en FP32; torre de vision en BF16 y FP32 |
| Idiomas soportados | No disponible |
| Licencia | No disponible (el checkpoint fusionado no declara licencia; revisar terminos de los modelos upstream) |
| Formato de pesos | Fichero unico Basalt format v2 (`RPBizkit-Gemma4-v2-26B-A4B-Basalt-NVFP4-FP8.basalt`); origen en 11 shards safetensors BF16 |

## Arquitectura y entrenamiento

El modelo es un Gemma 4 de tipo mixture-of-experts con unos 26.000 millones de parámetros totales y unos 4.000 millones activos por token. La conversión aplica NVFP4 a los expertos enrutados (redondeado directamente desde BF16) y FP8 E4M3 a las proyecciones de atencion y del MLP denso, con una escala FP32 por matriz; la cabeza de salida también está en FP8 E4M3 con una escala FP32 por fila. Los embeddings de tokens se mantienen en BF16, el router y las normalizaciones en FP32, y la torre de visión y el proyector en BF16 y FP32.

El modelo base no se entrena en esta ficha: RPBizkit-Gemma4-v2-26B-A4B procede de una fusión de varios modelos mediante la media de Karcher en HT-Mergekit, creada por RicardoEstep. El detector de seguridad de algunos modelos fuente está reducido. No hay datos disponibles sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO. La conversión a Basalt se realizó con el conversor `tools/convert/checkpoint_gemma4.py` de Basalt v0.11.0 y no incluye un drafter para decodificación especulativa.

## Capacidades

- Generación de texto con pipeline image-text-to-text.
- Aceptación de entrada de imagen mediante torre de visión y proyector.
- Orientación declarada a roleplay y escritura creativa.
- Etiquetas que indican contenido no apto para todos los públicos (not-for-all-audiences).
- No se documentan capacidades explícitas de tool calling, function calling, uso de agentes ni razonamiento multi-paso.
- Número y lista de idiomas no disponibles.
- Longitud de contexto máxima no confirmada; la model card usa 8192 tokens como ejemplo de configuración.

## Casos de uso

- Roleplay conversacional local: el modelo está fusionado específicamente para roleplay, por lo que puede usarse en un servidor Basalt localizado en `127.0.0.1` para mantener conversaciones con personajes y estilos definidos por chat template.
- Escritura creativa asistida: generación de relatos, diálogos y continuaciones narrativas con control de tono mediante el chat template incluido en el paquete.
- Análisis de imagen con texto en local: la torre de visión permite pasar imágenes junto con instrucciones de texto, con la opción `vision: dynamic` de Basalt para activar la visión bajo demanda.
- Prototipado de aplicaciones multimodales: integración con la API HTTP expuesta por `basalt serve` para probar prompts de imagen y texto sin cargar el checkpoint BF16 de 11 shards.
- Evaluación de cuantización NVFP4/FP8: comparar calidad y memoria frente al modelo base en BF16 usando el mismo chat template y tokenizer.
- Despliegue en estaciones de trabajo con VRAM limitada: el empaquetado en 16,77 GiB reduce el espacio en disco y la huella respecto a los 11 shards BF16 originales, a costa de requerir el runtime Basalt.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que la generación de texto, la entrada de imagen, el rendimiento (throughput) y la calidad no se han probado en esta conversión.

## Requisitos de hardware

- Tamaño del paquete en disco: 18.005.788.038 bytes (aproximadamente 16,77 GiB).
- VRAM estimada: no disponible de forma exacta; la model card advierte de que el tamaño del fichero no determina por sí solo la VRAM, ya que también influyen la longitud de contexto, la precisión de la caché y la colocación de expertos.
- GPU recomendadas: no disponibles en la documentación; se mencionan opciones de colocación de hardware en la guía de Gemma 4 de Basalt v0.11.0.
- Compatibilidad con GPU de consumo: no confirmada; no se publican requisitos mínimos.
- Opciones de despliegue: exclusivamente Basalt v0.11.0 en Linux mediante `bin/basalt serve --config basalt_config.json`; no hay conversiones GGUF, llama.cpp, Ollama, vLLM ni TGI documentadas para este paquete.
- Latencia y throughput: no disponibles; no se han medido en esta conversión.
- Verificación previa recomendada: `bin/basalt doctor`, descarga con `hf download` y comprobación del SHA-256 `36f69f12711e317d88569c6174308e133e172cf1534c8c20157d5439a1a97ccd`.
- No incluye drafter para decodificación especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| RPBizkit-Gemma4-v2-26B-A4B-Basalt (este) | Aproximadamente 26B totales, 4B activos | No disponible; ejemplo de 8192 | Basalt v2, NVFP4 + FP8 | No disponible | Conversión de mishir0 del checkpoint de RicardoEstep |
| RicardoEstep/RPBizkit-Gemma4-v2-26B-A4B | Aproximadamente 26B totales, 4B activos | No disponible | 11 shards safetensors BF16 | No disponible | Modelo base de la conversión; fusión con media de Karcher |
| Gemma 4 26B A4B IT (componente de visión de Google) | Aproximadamente 26B totales, 4B activos | No disponible | No disponible en la información | No disponible | Citado como origen del componente de visión |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No se proporciona información sobre otros modelos comparables |

## Limitaciones y advertencias

- La model card advierte de que los modelos fuente tienen el filtrado de seguridad reducido y las salidas pueden contener material explícito; no es apto para todos los públicos.
- No consta licencia del checkpoint fusionado; es obligatorio revisar los términos de los modelos upstream antes de uso comercial o redistribución.
- La conversión no ha sido testeada en generación de texto, entrada de imagen, throughput ni calidad; el rendimiento real es desconocido.
- Solo funciona con Basalt v0.11.0 (Linux); no hay soporte documentado para otros runtimes.
- El contexto máximo real no se especifica; el valor de 8192 tokens es solo un ejemplo en la configuración.
- No se publican idiomas soportados, por lo que el multilingüismo no está garantizado.
- El tamaño del fichero no es equivalente a la VRAM necesaria: el contexto, la precisión de la caché y la colocación de expertos cambian el consumo.
- Riesgo de alucinación y sesgos no cuantificados en la documentación; el paquete no incluye drafter, por lo que no hay decodificación especulativa documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mishir0/RPBizkit-Gemma4-v2-26B-A4B-Basalt
- Descarga directa del fichero Basalt: https://huggingface.co/mishir0/RPBizkit-Gemma4-v2-26B-A4B-Basalt/resolve/main/RPBizkit-Gemma4-v2-26B-A4B-Basalt-NVFP4-FP8.basalt?download=true
- Modelo base: https://huggingface.co/RicardoEstep/RPBizkit-Gemma4-v2-26B-A4B/tree/1b08d615d7e60f6eddfe37581ef9153bf603f422
- Model card del modelo base: https://huggingface.co/RicardoEstep/RPBizkit-Gemma4-v2-26B-A4B/blob/1b08d615d7e60f6eddfe37581ef9153bf603f422/README.md
- Repositorio de Basalt: https://github.com/jesdga95/basalt
- Release de Basalt v0.11.0: https://github.com/jesdga95/basalt/releases/tag/v0.11.0
- Guía de Gemma 4 en Basalt: https://github.com/jesdga95/basalt/blob/v0.11.0/docs/models/gemma4.md
- Conversor de checkpoints Gemma 4 de Basalt: https://github.com/jesdga95/basalt/blob/14a54d72362ff3c92d15acc19fd3054cf20bc3b6/tools/convert/checkpoint_gemma4.py
- Perfil del autor de la conversión: https://huggingface.co/mishir0
- Perfil del autor del modelo original: https://huggingface.co/RicardoEstep
