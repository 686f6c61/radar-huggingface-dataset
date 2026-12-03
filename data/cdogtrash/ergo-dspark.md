# cdogtrash/Ergo-dspark

## Resumen

Ergo-dspark es un modelo borrador (draft model) de decodificación especulativa de 3.238 millones de parámetros, desarrollado por el usuario cdogtrash a partir del modelo base Amazon-FMR/Ergo de Amazon. No es un modelo generativo autónomo, sino un componente auxiliar diseñado para acelerar la inferencia del modelo objetivo Amazon Ergo mediante decodificación especulativa: propone bloques de tokens candidatos que el modelo grande verifica en paralelo, reduciendo el número de pasos de decodificación secuencial.

El modelo emplea una red borrador de 5 capas decoder con hidden size de 8.192 y feed-forward de 16.384, atención grouped-query (64 cabezas de query, 8 de key/value) y una ventana deslizante de 32.768 tokens. Extrae representaciones de las capas 1, 16, 31, 46 y 61 del modelo objetivo y genera bloques de 8 tokens borrador con una cabeza de confianza Markov de rango 256.

Su relevancia es operativa: la decodificación especulativa es una de las técnicas estándar para reducir latencia en producción sin alterar la distribución de salida del modelo grande. Al estar publicado con pesos en BF16 y un único safetensors de 6,48 GB, permite desplegar el par Ergo + Ergo-dspark en runtimes compatibles (SGLang, vLLM) bajo la licencia open-weights de Amazon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red borrador de decodificación especulativa sobre transformer (5 capas decoder, GQA, ventana deslizante 32.768) |
| Parametros totales | 3.238.110.721 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (ventana deslizante de atención) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | amazon-ergo-open-weight-license |
| Formato de pesos | safetensors (BF16, 6,48 GB, archivo único) |

## Arquitectura y entrenamiento

Ergo-dspark es un draft model para decodificación especulativa del modelo Amazon Ergo. La red borrador consta de 5 capas decoder con hidden size 8.192 y feed-forward 16.384, atención grouped-query con 64 cabezas de query y 8 de key/value, y ventana deslizante de 32.768 tokens. Consume las representaciones internas del modelo objetivo en las capas 1, 16, 31, 46 y 61, lo que le permite condicionar sus propuestas sobre features intermedias del modelo grande en lugar de solo sobre embeddings de entrada.

Genera bloques de 8 tokens borrador (block_size: 8) e incorpora una cabeza de confianza Markov de rango 256 que estima la probabilidad de aceptación de cada token propuesto, un mecanismo habitual para decidir cuándo truncar el bloque especulado. El vocabulario es de 262.144 tokens. No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO; la model card solo documenta la arquitectura y el procedimiento de servicio.

## Capacidades

- Decodificación especulativa: propone bloques de hasta 8 tokens candidatos para verificación paralela por el modelo objetivo Amazon Ergo.
- Estimación de confianza por token mediante cabeza Markov de rango 256, para truncar bloques con baja probabilidad de aceptación.
- Condicionamiento sobre features internas del modelo objetivo (capas 1, 16, 31, 46 y 61).
- No es un modelo generativo autónomo: no produce respuestas por sí mismo ni debe usarse sin el modelo objetivo.
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible (no aplica a un draft model).
- Capacidades multilingües: no disponibles; hereda el vocabulario del modelo objetivo (262.144 tokens).
- Capacidades especiales (visión, audio, thinking mode): no disponibles.

## Casos de uso

- Aceleración de inferencia en producción de Amazon Ergo: desplegar Ergo-dspark junto al modelo objetivo en SGLang o vLLM para reducir la latencia por token mediante verificación especulativa de bloques de 8 tokens.
- Reducción de coste en cargas interactivas: en aplicaciones de chat o asistentes con requisitos de tiempo hasta el primer token y tokens por segundo, la decodificación especulativa disminuye el número de pasos secuenciales del modelo grande.
- Serving de alto throughput: en despliegues con batching, el draft model amortiza su coste computacional al verificar varios tokens por paso del modelo objetivo, mejorando la utilización de GPU.
- Evaluación comparativa de técnicas de aceleración: sirve como referencia para medir la tasa de aceptación de la decodificación especulativa frente a otras técnicas (quantización, decodificación con caché) sobre el mismo modelo base.
- Investigación en decodificación especulativa: la combinación de features de capas intermedias y cabeza de confianza Markov es un caso de estudio para experimentos sobre selección de capas y políticas de truncado de bloques.
- Despliegue en entornos con GPU de memoria limitada: el checkpoint BF16 de 6,48 GB permite alojar el draft model junto al modelo objetivo en nodos con varias GPU, sin requerir un segundo modelo grande completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de aceptación, speedup medido ni comparaciones de latencia.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6,5 GB solo para los pesos del draft model en BF16; hay que sumar la memoria del modelo objetivo Amazon Ergo y de la caché KV.
- GPU recomendadas: no especificadas por el autor; por tamaño del draft model, es compatible con GPU de centro de datos (A100, H100) junto al modelo objetivo, y potencialmente con GPU de consumo de gama alta si el modelo objetivo cabe en memoria.
- Cabe en consumer GPU: el draft model por sí solo sí (6,5 GB en BF16); el par completo depende del tamaño del modelo objetivo, no disponible.
- Opciones de despliegue: SGLang (cookbook de Ergo) y vLLM (receta de Ergo), con el runtime `DSparkDraftModel`. Requiere usar el modelo y tokenizer de `Amazon-FMR/Ergo` junto a este checkpoint como draft.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ergo-dspark | 3.238 M | 32.768 (ventana deslizante) | Draft model para decodificación especulativa de Ergo | amazon-ergo-open-weight-license | Hugging Face |
| Amazon-FMR/Ergo | no disponible | no disponible | Modelo objetivo generativo | amazon-ergo-open-weight-license | Hugging Face y Amazon Bedrock |
| Otros draft models de decodificación especulativa | no disponible | no disponible | Aceleración de inferencia | variable | no disponible |

No se dispone de datos de rendimiento ni de otros draft models directamente comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere el modelo objetivo Amazon Ergo y un runtime que implemente `DSparkDraftModel`; no funciona con transformers estándar pese a la etiqueta de librería.
- La licencia amazon-ergo-open-weight-license condiciona el uso comercial; es necesario revisar LICENSE.md antes de desplegar en producción.
- No hay información publicada sobre sesgos, tasas de alucinación ni comportamiento idiomático del draft model.
- La ventana de contexto efectiva está limitada a 32.768 tokens por la ventana deslizante de atención del draft model.
- La calidad de la aceleración depende de la tasa de aceptación; sin benchmarks publicados no se puede estimar el speedup real en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- Verificar la integridad de los pesos con `sha256sum -c SHA256SUMS` antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/cdogtrash/Ergo-dspark
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo
- Model card en Amazon Bedrock: https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html
- Cookbook de SGLang para Ergo: https://docs.sglang.io/cookbook/autoregressive/Amazon/Ergo
- Receta de vLLM para Ergo: https://recipes.vllm.ai/Amazon-FMR/Ergo
