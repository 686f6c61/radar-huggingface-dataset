# mradermacher/Qwen4-35B-A3B-Rebel-Think-GGUF

## Resumen

Qwen4-35B-A3B-Rebel-Think-GGUF es una cuantizacion en formato GGUF del modelo richardyoung/Qwen4-35B-A3B-Rebel-Think, un derivado "abliterated" (decensored/heretic) del modelo base Qwen4-35B-A3B de Alibaba. El trabajo de cuantizacion lo firma mradermacher, un conocido publicador de cuantizaciones GGUF en Hugging Face, y ofrece una bateria de variantes que van desde Q2_K (25,7 GB) hasta Q8_0 (60,4 GB), ademas de dos suplementos multimodales mmproj (Q8_0 y f16).

El modelo subyacente es una arquitectura Mixture of Experts (MoE) con 35B parametros nominales y 3B activos por token (de ahi el sufijo A3B), aunque los pesos reales en safetensors suman 56.376.690.560 parametros (56,4B), probablemente por el empaquetado de expertos y embeddings. La variante "Rebel-Think" anade un modo de razonamiento explicito y ha sido sometida a un proceso de abliteration que elimina los rechazos de contenido, orientandola a investigacion sobre alineamiento y generacion sin censura.

La relevancia actual de esta ficha es doble: por un lado documenta el estado del arte de las tecnicas de abliteration aplicadas a modelos MoE de gran tamano, y por otro ofrece una via practica de ejecutar un modelo de 35B/3B activos en hardware de consumo gracias a las cuantizaciones GGUF. La licencia declarada es Apache 2.0, heredada del modelo base Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) tipo transformer, derivada de Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 (56,4B) segun safetensors; 35B nominales en el nombre |
| Parametros activos | 3B (sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj Q8_0 y f16 |
| Idiomas soportados | en (ingles) segun model card |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con suplementos mmproj para multimodal) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con aproximadamente 35B parametros totales y unos 3B activos por token, lo que permite un coste de inferencia cercano al de un modelo denso de 3B manteniendo la capacidad representacional de un modelo mucho mayor. El derivado Rebel-Think anade un modo de razonamiento (thinking) con etiquetas think, y ha sido sometido a un proceso de abliteration que elimina direcciones de activacion asociadas al rechazo de contenido. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO especificas en esta variante.

La cuantizacion la realiza mradermacher con su pipeline habitual (quantize_version 2, output_tensor_quantised 1, convert_type hf), generando quants estaticos. Ademas, el autor publica una version con quants ponderados/imatrix en un repositorio separado (Qwen4-35B-A3B-Rebel-Think-i1-GGUF), que suele ofrecer mejor calidad por bit que los quants estaticos equivalentes. Los suplementos mmproj indican que el modelo conserva capacidades multimodales (vision) del base, aunque la model card no detalla el encoder visual.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Modo de razonamiento explicito (thinking) con etiquetas think, heredado de la variante Rebel-Think.
- Capacidades multimodales: los ficheros mmproj (Q8_0 y f16) permiten procesar imagenes junto a texto en clientes compatibles (por ejemplo, llama.cpp con soporte multimodal).
- Generacion sin censura / abliterated: el modelo evita los rechazos de contenido tipicos de los modelos alineados, orientado a investigacion.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado explicitamente, aunque el modo thinking lo hace plausible.
- Capacidades multilingues: limitadas al ingles segun la model card.

## Casos de uso

- Investigacion sobre alineamiento y abliteration: el modelo permite estudiar como la eliminacion de direcciones de rechazo afecta a la utilidad, la coherencia y la seguridad en arquitecturas MoE, comparando con el base Qwen4-35B-A3B.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o narrativa adulta donde los modelos alineados rechazan el contenido, usando el quant Q4_K_M (36,7 GB) como equilibrio calidad/tamano.
- Despliegue local en estaciones de trabajo: con Q4_K_S (35,3 GB) cabe en GPUs de 48 GB (A6000, L40S) o en configuraciones multi-GPU de consumo, ofreciendo inferencia rapida gracias a los 3B activos.
- Analisis de documentos con imagenes: los suplementos mmproj permiten usar el modelo en tareas de descripcion de imagenes o extraccion de informacion visual en entornos de investigacion.
- Prototipado de asistentes conversacionales en ingles: el modelo mantiene contexto multi-turno y puede integrarse en pipelines con llama.cpp u Ollama para pruebas de concepto.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 11 variantes de quant mas dos mmproj, lo que lo convierte en un banco de pruebas ideal para medir el impacto de la cuantizacion en calidad y velocidad en un MoE de 35B.
- Fine-tuning o destilado experimental: al estar en Apache 2.0 y disponible en safetensors via el modelo base, se puede usar como punto de partida para experimentos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - Q2_K: ~25,7 GB
  - Q3_K_M: ~29,6 GB
  - IQ4_XS: ~31,8 GB
  - Q4_K_M: ~36,7 GB
  - Q5_K_M: ~41,6 GB
  - Q6_K: ~51,8 GB
  - Q8_0: ~60,4 GB
  - Anadir ~0,7-1,0 GB si se usa el suplemento mmproj para vision.
- GPU recomendadas: A100 80 GB, H100 80 GB o L40S 48 GB para Q4/Q5; RTX 6000 Ada 48 GB o A6000 48 GB para Q4_K_S/Q4_K_M; configuraciones multi-GPU (2x RTX 4090 24 GB) para Q4 en adelante.
- Cabe en consumer GPU: Q2_K y Q3_K_S podrian caber en una RTX 4090 24 GB solo con offload parcial a RAM; para carga completa se necesitan al menos 32-48 GB de VRAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, koboldcpp y cualquier runtime compatible con GGUF; los suplementos mmproj requieren llama.cpp con soporte multimodal.
- Latencia y throughput estimados: no disponibles; al tener solo 3B parametros activos, el throughput deberia ser notablemente superior al de un denso de 35B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Rebel-Think-GGUF (este) | 56,4B (35B nominal) | 3B | no disponible | Apache 2.0 | GGUF | Abliterated, thinking, multimodal via mmproj |
| richardyoung/Qwen4-35B-A3B-Rebel-Think | 56,4B | 3B | no disponible | Apache 2.0 | safetensors | Modelo base sin cuantizar de esta ficha |
| Qwen/Qwen4-35B-A3B | 35B nominal | 3B | no disponible | Apache 2.0 | safetensors | Modelo original alineado, sin abliteration |
| mradermacher/Qwen4-35B-A3B-Rebel-Think-i1-GGUF | 56,4B | 3B | no disponible | Apache 2.0 | GGUF (imatrix) | Variante con quants ponderados de mayor calidad |

## Limitaciones y advertencias

- Modelo abliterated: la eliminacion de rechazos implica que puede generar contenido danino, ofensivo o ilegal; no es apto para produccion orientada al publico sin filtros adicionales.
- Sesgos conocidos: hereda los sesgos del dataset de entrenamiento de Qwen4, no documentados en la model card.
- Riesgo de alucinacion: elevado en un modelo de 35B/3B activos, especialmente en tareas de conocimiento factual; el modo thinking no garantiza veracidad.
- Limitacion de idioma: la model card solo declara ingles; el rendimiento en castellano no esta verificado y probablemente sea inferior.
- Longitud de contexto no disponible: no se puede planificar su uso en tareas de contexto largo sin verificacion empirica.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el caracter abliterated puede incumplir politicas de plataformas o legislaciones locales sobre contenido.
- Los quants Q2_K y Q3_K_S degradan notablemente la calidad; para produccion se recomienda Q4_K_M o superior, o los quants imatrix del repositorio i1.
- El repo pesa 413 GB en total por incluir todas las variantes; descargar solo el fichero necesario.
- Fecha de creacion (2026-12-08) y datos de descargas (1295) sugieren un modelo muy reciente con poca validacion comunitaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Rebel-Think-GGUF
- Modelo base sin cuantizar: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-Think
- Quants imatrix: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Rebel-Think-i1-GGUF
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Pagina de descargas del autor: https://hf.tst.eu/model#Qwen4-35B-A3B-Rebel-Think-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de quants de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
