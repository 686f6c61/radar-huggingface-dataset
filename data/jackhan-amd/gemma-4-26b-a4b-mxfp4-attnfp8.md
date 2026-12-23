# jackhan-amd/gemma-4-26B-A4B-MXFP4-AttnFP8

## Resumen

`jackhan-amd/gemma-4-26B-A4B-MXFP4-AttnFP8` es una cuantización mixta publicada por el usuario `jackhan-amd` sobre el modelo base `google/gemma-4-26B-A4B` de Google DeepMind. Se trata de un modelo de mezcla de expertos (MoE) con 26.000 millones de parámetros totales y aproximadamente 4.000 millones activos por token, pensado para generación de texto (completion) sobre la versión base preentrenada, no sobre una versión ajustada para chat.

La relevancia de esta release es de infraestructura: aplica cuantización de precisión mixta con AMD Quark para reducir el peso descargable a 16,18 GB en shards SafeTensors, combinando proyecciones de atención en FP8 E4M3 (con escalas por canal y activaciones de entrada FP8 dinámicas) y pesos de MLP y expertos MoE en OCP MXFP4 con grupos de 32 pesos y escalas E8M0. Está orientada a servirse con vLLM sobre ROCm en una AMD Instinct MI355X, con caché KV en FP8.

El modelo conserva en mayor precisión el router de expertos, los componentes de visión y la cabeza de salida. El límite de contexto configurado en el modelo es de 262.144 tokens, aunque el ejemplo de despliegue del autor usa 131.072. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con 30 capas de decodificador |
| Parametros totales | 26B (metadatos del Hub: 14.119.310.926 pesos) |
| Parametros activos | Aproximadamente 4B por token (según nombre y model card) |
| Longitud de contexto | 262.144 tokens configurados; 131.072 en el ejemplo de serving |
| Tipos de cuantizacion | Mixta: FP8 E4M3 en proyecciones de atención; MXFP4 weight-only en MLP de texto y expertos MoE; KV cache FP8 E4M3 en el ejemplo |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | SafeTensors (shards, 16,18 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de mezcla de expertos con 30 capas de decodificador, 26B parámetros totales y unos 4B activos por token. El modelo base es `google/gemma-4-26B-A4B`, que incluye componentes de visión (la model card indica que estos se mantienen en mayor precisión). Esta release concreta no añade entrenamiento: es una conversión de cuantización del checkpoint base fijado (`24548b62aa021d562695c04aaf7758a1ea47990b`).

La cuantización se realizó con AMD Quark mediante exportación file-to-file, sin dataset de calibración. Se aplicó `ptpc_fp8` a las proyecciones Q/K/V/O y `mxfp4_weight_only` al MLP de texto y a los expertos. La validación de exportación verificó 115 pesos de proyección de atención FP8 con sus escalas, además de pesos MXFP4 empaquetados y escalas en las 30 capas de expertos enrutados. La precisión de la caché KV la selecciona el runtime de serving. No se han publicado detalles de entrenamiento (tokens, composición del dataset, RLHF/DPO) en la información disponible.

## Capacidades

- Generación de texto (completion) sobre el modelo base preentrenado; no incluye plantilla de chat.
- Razonamiento y generación de código heredados del modelo base Gemma 4 26B-A4B (capacidades upstream no detalladas en esta release).
- Componentes de visión presentes en el checkpoint (retenidos en mayor precisión), aunque el comportamiento multimodal está pendiente de evaluación según el autor.
- Soporte de contexto largo: hasta 262.144 tokens configurados, 131.072 en el ejemplo de serving.
- Servido con vLLM sobre ROCm con AITER, incluyendo prefix caching y caché KV FP8.
- No se documenta soporte de tool calling, function calling ni modo agente en esta release.

## Casos de uso

- Serving de completions de texto en infraestructura AMD: el modelo está empaquetado para vLLM sobre ROCm en MI355X, con un Docker de referencia (`hanjack/vllm-rocm:v0.35.0-aiter0.1.33`), lo que permite desplegar un endpoint `/v1/completions` con una sola GPU y tensor-parallel-size 1.
- Procesamiento de documentos largos: con 262.144 tokens de contexto configurados (131.072 en el ejemplo), es adecuado para tareas de continuación y resumen sobre entradas extensas donde el coste por token activo (≈4B) es bajo.
- Evaluación de cuantización FP8/MXFP4 en producción: sirve como artefacto de referencia para medir calidad y rendimiento de la combinación FP8 en atención más MXFP4 en MLP/expertos frente al modelo base en BF16.
- Pipelines de generación por lotes: el bajo número de parámetros activos y la reducción de peso a 16,18 GB facilitan el despliegue en un único acelerador con `--max-num-seqs 64` y prefix caching habilitado.
- Base para ajuste fino o adaptación posterior: al ser un modelo base con licencia Apache 2.0, puede usarse como punto de partida para tareas específicas, siempre que se valide la calidad tras la cuantización.
- Investigación en inferencia eficiente en ROCm: el ejemplo reproducible con Docker, AITER y KV cache FP8 permite estudiar latencia y throughput en hardware AMD Instinct.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que el rendimiento de serving, la calidad de salida y el comportamiento multimodal están pendientes de evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia: el peso descargable es de 16,18 GB en SafeTensors; con caché KV FP8 y `--gpu-memory-utilization 0.90` el ejemplo está pensado para una única AMD Instinct MI355X.
- GPU recomendadas: AMD Instinct MI355X (entorno de referencia del autor con ROCm 10.1, vLLM 0.35.0 y AITER 0.1.33). No se documentan otras GPU.
- Cabe en GPU de consumo: no disponible; no se ha validado en GPU consumer ni se ofrece variante GGUF.
- Opciones de despliegue: vLLM sobre ROCm (ejemplo oficial del autor). No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `jackhan-amd/gemma-4-26B-A4B-MXFP4-AttnFP8` | 26B totales / ≈4B activos | 262.144 (131.072 en ejemplo) | Apache 2.0 | SafeTensors cuantizado (FP8 + MXFP4) | Release de cuantización para ROCm/MI355X |
| `google/gemma-4-26B-A4B` (base) | 26B totales / ≈4B activos | No disponible en esta ficha | No disponible en esta ficha | SafeTensors | Modelo base original sin cuantizar |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- Es un modelo base sin plantilla de chat: aplicar una plantilla cambia cómo ve el modelo el prompt y los pesos conservan el comportamiento de modelo base; para un endpoint de chat hay que aportar una plantilla compatible explícitamente.
- Calidad tras la cuantización no evaluada: el autor declara que el rendimiento de serving, la calidad de salida y el comportamiento multimodal están pendientes de evaluación.
- La cuantización se hizo sin dataset de calibración, lo que puede afectar a la fidelidad en dominios concretos.
- El comportamiento multimodal no está validado, pese a que el checkpoint conserva componentes de visión.
- No se documentan sesgos conocidos ni riesgos de alucinación específicos de esta release; deben consultarse en la model card del modelo base.
- Idiomas soportados no disponibles en esta ficha.
- Restricciones de licencia: Apache 2.0 declarada en esta release; deben revisarse los términos del modelo base de Google para uso comercial.
- Dependencia fuerte de un stack concreto (ROCm 10.1, vLLM 0.35.0, AITER 0.1.33, MI355X); no hay validación publicada en otras plataformas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/jackhan-amd/gemma-4-26B-A4B-MXFP4-AttnFP8
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B
- Revisión fijada del modelo base: https://huggingface.co/google/gemma-4-26B-A4B/tree/24548b62aa021d562695c04aaf7758a1ea47990b
- AMD Quark (código): https://github.com/amd/Quark/tree/ea877394e1c2427d7a47184eba9db417274b8169
- Documentación de cuantización file-to-file de Quark: https://quark.docs.amd.com/latest/pytorch/file2file_quantization.html
