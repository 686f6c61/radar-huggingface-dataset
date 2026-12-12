# jerrywangTT/gpt-oss-20b-qb2-kgptq

## Resumen

gpt-oss-20b-qb2-kgptq es una conversión de pesos del modelo openai/gpt-oss-20b, publicada por el usuario jerrywangTT, orientada a la inferencia en hardware Tenstorrent (QuietBox 2, con dos aceleradores P300X2 basados en Blackhole). No se trata de un modelo nuevo ni de un fine-tuning, sino de una versión de los pesos originales cuantizada offline con GPTQ sobre una rejilla denominada bfloat4_b, pensada para que el stack tt-metal la cargue directamente a través de su capa de gestión de pesos.

El modelo base, gpt-oss-20b, es un transformer de tipo mezcla de expertos (MoE) publicado por OpenAI bajo licencia Apache 2.0, con aproximadamente 21.000 millones de parámetros totales y unos 3.600 millones activos por token. La ficha del modelo base está disponible en Hugging Face y no se reproduce aquí en detalle.

La relevancia de esta publicación es acotada: sirve como artefacto de despliegue para un hardware específico (Tenstorrent) y no como modelo de propósito general para GPU convencionales. El repositorio ocupa 78,9 GB y no registra descargas ni interacciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (heredada de openai/gpt-oss-20b); pesos convertidos para tt-metal |
| Parametros totales | no disponible en la informacion proporcionada (el modelo base gpt-oss-20b declara ~21B) |
| Parametros activos | no disponible en la informacion proporcionada (el modelo base declara ~3,6B) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GPTQ sobre rejilla bfloat4_b, con grupos de 16 valores a lo largo de la dimensión K; pesos densos también redondeados con GPTQ |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | ficheros .pt de PyTorch (kgptq_experts/layer_<L>.pt, dense/dense_gptq_device.pt); no safetensors ni GGUF |

## Arquitectura y entrenamiento

Los pesos derivan del checkpoint openai/gpt-oss-20b, un transformer con capas de mezcla de expertos en las que los expertos enrutados se organizan como proyecciones `gate_up_proj` [E, H, 2I] (gate y up intercalados) y `down_proj` [E, I, H], con sus correspondientes sesgos. Esta conversión no reentrena el modelo: aplica cuantización GPTQ offline sobre los expertos enrutados (24 ficheros, uno por capa) y sobre los pesos densos de decodificación.

La calibración se realizó capturando entradas del modelo de referencia en CPU con bf16 sobre 180.224 tokens, en fragmentos de 4.096 tokens. El texto de calibración procede de las propias trazas de razonamiento de gpt-oss-20b sobre problemas de AIME 2025 (con el problema 8 reservado como traza de fidelidad), más algo de código y documentación. No se incluyeron textos de GPQA ni MMLU. Los valores de los expertos son exactamente representables en bfloat4_b, de modo que ocupan los mismos bytes y ofrecen la misma velocidad que una conversión directa del checkpoint MXFP4, pero con menor error de redondeo. El autor incluye un fichero `SHA256SUMS` con la verificación de todos los ficheros.

## Capacidades

- Las capacidades funcionales son las del modelo base openai/gpt-oss-20b, no las de esta conversión: generación de texto, razonamiento y trazas de pensamiento con etiquetas think.
- Soporte de tool calling y function calling heredado del modelo base.
- Capacidad de razonamiento multi-paso y uso como agente, según el modelo base.
- Soporte multilingüe según el modelo base; esta ficha no dispone de la lista concreta de idiomas.
- No se documentan capacidades de visión ni de audio en la información disponible.
- La conversión está pensada exclusivamente para ejecutarse con tt-metal en QuietBox 2; no se garantiza su funcionamiento en otros runtimes.

## Casos de uso

- Despliegue en hardware Tenstorrent: cargar los pesos mediante `models/demos/gpt_oss/tt/weight_source.py` desde las rutas `hf://` de la especificación P300X2 de tt-inference-server, para servir gpt-oss-20b en aceleradores Blackhole.
- Evaluación de fidelidad de cuantización: comparar las salidas de estos pesos redondeados con las del checkpoint de referencia en bf16 para medir el impacto del redondeo GPTQ sobre bfloat4_b.
- Investigación en cuantización de MoE: usar los 24 ficheros por capa como caso de estudio de cuantización de expertos enrutados con grupos de 16 a lo largo de la dimensión K.
- Reproducción de pipelines de inferencia en tt-metal: validar la integración de `GPT_OSS_DECODE_SPLIT_ROUND_DIR` y `GPT_OSS_DENSE_ROUNDED_DECODE` en entornos de CI del stack de Tenstorrent.
- Benchmarking interno de latencia y throughput en QuietBox 2: medir el rendimiento de decodificación con pesos de 4 bits frente a la conversión directa de MXFP4.
- Pruebas de razonamiento sobre problemas matemáticos: ejecutar trazas de tipo AIME para comprobar la degradación respecto al modelo original, teniendo en cuenta la contaminación de calibración.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor advierte además que, dado que los enunciados de AIME 2025 forman parte del texto de calibración, las puntuaciones en AIME sobre estos pesos no constituyen una medición completamente fuera de muestra.

## Requisitos de hardware

- Hardware objetivo: QuietBox 2 con dos aceleradores P300X2 (Blackhole) de Tenstorrent; no es un artefacto para GPU convencionales.
- VRAM estimada: no disponible; el repositorio ocupa 78,9 GB en disco, aunque los pesos cuantizados a 4 bits son sustancialmente menores que el checkpoint original.
- GPU recomendadas: no aplica; el autor no documenta ejecución en A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: no disponible; no se ha validado en ese entorno.
- Opciones de despliegue: tt-metal y tt-inference-server (especificación P300X2). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| jerrywangTT/gpt-oss-20b-qb2-kgptq | no disponible (base ~21B) | no disponible | .pt (GPTQ bfloat4_b) | Apache 2.0 | Tenstorrent QuietBox 2 |
| openai/gpt-oss-20b | ~21B totales, ~3,6B activos | no disponible en esta ficha | safetensors / MXFP4 | Apache 2.0 | GPU y otros aceleradores |
| Otras conversiones de gpt-oss-20b (GGUF, AWQ) | mismas que el base | según conversión | GGUF, safetensors | Apache 2.0 | CPU y GPU de consumo |

La comparación se limita al modelo base y a conversiones del mismo checkpoint; no se dispone de datos de rendimiento para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- No es un modelo entrenado ni afinado: cualquier limitación, sesgo o riesgo de alucinación del modelo base se hereda sin cambios.
- La calibración incluye trazas de razonamiento de AIME 2025, por lo que las evaluaciones en AIME sobre estos pesos están contaminadas y no son concluyentes.
- Los pesos están redondeados a bfloat4_b con GPTQ; se espera una pérdida de precisión respecto al checkpoint original, aunque el autor afirma que es menor que la de una conversión directa de MXFP4.
- El formato .pt y la estructura de claves son específicos de tt-metal; no son directamente utilizables en vLLM, llama.cpp u otros runtimes sin conversión.
- El repositorio no registra descargas ni validación por parte de la comunidad; se recomienda verificar la integridad con `SHA256SUMS`.
- La licencia Apache 2.0 permite uso comercial, pero se deben respetar las condiciones del modelo base openai/gpt-oss-20b.
- No se documentan idiomas soportados ni longitud de contexto en esta publicación; consúltese la ficha del modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jerrywangTT/gpt-oss-20b-qb2-kgptq
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- tt-metal (stack de inferencia de Tenstorrent): no disponible en la informacion proporcionada
- tt-inference-server: no disponible en la informacion proporcionada
