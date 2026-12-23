# MairuFrost/Qwen4-35B-A3B-Heretic-v3-GSQ-RCO-IQ3XXS-RTN-int4

## Resumen

Qwen4-35B-A3B-Heretic-v3-GSQ-RCO-IQ3XXS-RTN-int4 es una conversión a formato safetensors de un checkpoint cuantizado en int4 del modelo Qwen4-35B-A3B en su variante "Heretic v3" (abliterada o sin censura), publicado por el usuario MairuFrost. El modelo original pertenece a la familia Qwen4 de Qwen, con arquitectura MoE de 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos, 40 capas más un bloque MTP (nextn) y 256 expertos enrutados por capa.

El propósito de esta conversión es permitir que los pesos del GGUF GSQ-RCO IQ3_XXS, que solo cargan en motores de la familia llama.cpp, puedan ejecutarse en cargadores compatibles con vLLM. El checkpoint se ha validado en dos Tesla V100 de 16 GB (SM70) con tensor parallel 2, alcanzando 9,1 GiB de pesos por tarjeta, un techo de contexto de 500.000 tokens y una tasa de decodificación de 29,5 tok/s con un usuario concurrente.

Es relevante porque demuestra que es posible servir un modelo MoE de gran tamaño y contexto muy largo en GPUs consumer/antiguas sin soporte nativo de tipos de dato modernos, mediante cuantización int4 RTN y un codec de KV cache NVFP4. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (qwen4_moe) con 40 capas + bloque MTP (nextn) |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | ~3.000 millones (~3B) |
| Longitud de contexto | 1.048.576 tokens nativos; techo medido de 500.000 tokens en la prueba |
| Tipos de cuantizacion | int4 RTN (group size 128, simetrica, escalas max-abs por grupo), layout GPTQ; tabla PLE en FP8 E4M3; tensores MTP fc_embedding y fc_hidden en BF16 |
| Idiomas soportados | en, ja |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (95.812 tensores, 40.651.885.594 bytes / 37,86 GiB) |
| Tamano del repo | 40,7 GB |
| Modelo base | Qwen/Qwen4-35B-A3B; OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3-GGUF |
| Pipeline | text-generation |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo es un transformer MoE con 40 capas más un bloque MTP (nextn) y 256 expertos enrutados por capa. Los parámetros totales son 35B con unos 3B activos por token, lo que reduce el coste computacional por token frente a un modelo denso equivalente. El contexto nativo es de 1.048.576 tokens. La configuración establece `language_model_only: true`, por lo que este checkpoint es solo texto y no incluye torre de visión, pese a que la etiqueta de pipeline original era image-text-to-text.

Esta ficha no es un modelo nuevo ni un reentrenamiento: es una conversión de formato del GGUF GSQ-RCO IQ3_XXS de Heretic v3. El proceso consistió en descomprimir el GGUF con gguf-py (dequantización exacta respecto a los valores codificados), recuantizar a int4 con round-to-nearest simple (grupo 128, simétrico, escalas max-abs por grupo, empaquetado en layout GPTQ con declaración `auto_round:auto_gptq`), convertir la tabla PLE de IQ4_NL a FP8 E4M3 en 128 shards (160.003.584 filas) y mantener los tensores MTP `fc_embedding` y `fc_hidden` en BF16. Las diferencias de nomenclatura entre GGUF y HF se resolvieron por coincidencia de valores contra un checkpoint de referencia de los mismos pesos maestros, incluyendo el de-interleaving de cabezas GDN, el offset de almacenamiento RMSNorm (1 + w) y la convención de signo de `ssm_a`.

La verificación previa a la prueba confirmó que el censo de tensores de salida coincide exactamente con el checkpoint int4 de referencia de esta arquitectura (menos la torre de visión), que los 912 tensores GGUF de origen se consumieron y que los tensores BF16 son bit-exactos frente a un recálculo independiente desde el GGUF. Los tensores cuantizados muestreados correlacionan entre 0,987 y 0,995 con el origen (control con filas desordenadas: 0,005); la diferencia residual es ruido ordinario de doble cuantización.

## Capacidades

- Generación de texto en inglés y japonés.
- Razonamiento de múltiples pasos y soporte de contexto muy largo (hasta 1.048.576 tokens nativos; 500.000 tokens medidos en inferencia real).
- Recuperación de información en contexto largo (needle recall 5 de 5, en orden, sobre prompts de 126.513 y 437.628 tokens).
- Modelo "uncensored" (abliterado): la variante Heretic v3 elimina las capas de rechazo del modelo base.
- Arquitectura MoE con 256 expertos por capa y bloque MTP (nextn) para decodificación especulativa.
- Compatible con cargadores vLLM (SM70 fork) y con llama.cpp en su formato GGUF de origen.
- Capacidad de visión: no incluida en este checkpoint (`language_model_only: true`).
- Tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Recuperación de información sobre documentos extensos: el modelo mantiene recall 5 de 5 en prompts de más de 437.000 tokens, lo que permite alimentar manuales técnicos completos, expedientes o bases de código extensas sin trocear y conservar coherencia global.
- Despliegue en hardware antiguo o de gama media: al caber en dos Tesla V100 de 16 GB (9,1 GiB de pesos por tarjeta con TP2) y funcionar con cuantización int4 RTN, permite servir un MoE de 35B en infraestructura que no soporta tipos de dato modernos.
- Atención al cliente multilingüe (inglés y japonés): con contexto largo puede gestionar conversaciones multi-turno con historial extenso y documentación de producto adjunta.
- Generación de contenido sin restricciones editoriales: la variante abliterada es adecuada para casos donde se necesita evitar rechazos automáticos en tareas creativas o de análisis sensible, siempre con supervisión humana.
- Investigación sobre cuantización y conversión de formatos: el checkpoint documenta exhaustivamente el proceso GGUF a safetensors y las métricas de fidelidad (correlación 0,987-0,995, KL divergence ~0,50 en inglés), sirviendo como referencia reproducible.
- Evaluación de decodificación especulativa con MTP: el bloque nextn permite experimentar con técnicas de especulación en entornos vLLM.
- Procesamiento por lotes de textos largos en japonés o inglés: con 29,5 tok/s por usuario en un solo flujo y 16,7 tok/s con 8 usuarios concurrentes, es viable para pipelines de resumen o extracción sobre corpus extensos.

## Benchmarks y rendimiento

Resultados medidos en el checkpoint convertido, servido con 1Cat-vLLM 1.6.1 (fork SM70) y codec de KV cache NVFP4, sobre dos Tesla V100 de 16 GB con límite de 100 W y tensor parallel 2. Prompts de velocidad: 353 tokens de entrada, 512 de salida, temperatura 0.

| Prueba | Resultado |
|---|---|
| Pesos por worker (TP2) | 9,1 GiB |
| Pool de KV cache en arranque (max len 500.000) | 1.056.818 tokens |
| Needle recall, 5 códigos, prompt de 126.513 tokens | 5 de 5, en orden |
| Needle recall, 5 códigos, prompt de 437.628 tokens | 5 de 5, en orden |
| Velocidad, 1 usuario concurrente | 29,5 tok/s por usuario |
| Velocidad, 4 usuarios concurrentes | 23,0 tok/s por usuario |
| Velocidad, 8 usuarios concurrentes | 16,7 tok/s por usuario |

Comparativa de fidelidad frente al GGUF original (16 de diciembre de 2026):

| Prueba | Build convertido (safetensors) | Original / fuente | Notas |
|---|---|---|---|
| Set de 48 preguntas factuales, temperatura 0 | 48/48 | 48/48 (GGUF original) | Cero discrepancias de respuesta; siete preguntas con redacción distinta, correctas en ambos casos |
| KL divergence vs GGUF original, inglés | ~0,50 | — | Desplazamiento de estilo, no pérdida de conocimiento |

Referencia: llama.cpp ejecutando el GGUF original de estos mismos pesos obtuvo needle 5 de 5 en orden con 129.580 tokens; el resultado de 437.628 tokens queda dentro de la banda de 250K a 500K sobre la que se diseñó la conversión.

## Requisitos de hardware

- VRAM estimada: 9,1 GiB de pesos por tarjeta con tensor parallel 2 en dos Tesla V100 de 16 GB. El trunk del modelo ocupa unos 19-20 GB; los otros 20,48 GB corresponden a la tabla PLE en FP8, que los cargadores pueden servir desde disco en lugar de mantener en VRAM.
- GPU recomendadas: Tesla V100 de 16 GB (SM70) en configuración dual con TP2, que es el entorno de prueba documentado. No hay datos de rendimiento en A100, H100 ni RTX 4090 en la información disponible.
- Cabe en GPU consumer: no hay datos confirmados; el checkpoint está diseñado para SM70 y depende de un fork específico de vLLM (1Cat-vLLM 1.6.1 SM70), por lo que la compatibilidad con GPUs consumer no está verificada.
- Opciones de despliegue: 1Cat-vLLM 1.6.1 (fork SM70) con codec NVFP4 para KV cache; llama.cpp para el GGUF de origen; vLLM estándar requiere el parche de cargador mencionado en la model card para cargar el layout GSQ.
- Latencia y throughput: 29,5 tok/s con 1 usuario, 23,0 tok/s con 4 usuarios y 16,7 tok/s con 8 usuarios, con ambas tarjetas limitadas a 100 W y temperatura 0.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Heretic-v3-GSQ-RCO-IQ3XXS-RTN-int4 (esta ficha) | 35B totales / ~3B activos | 1.048.576 nativos; 500.000 medidos | Apache 2.0 | safetensors, 53 descargas |
| Qwen/Qwen4-35B-A3B | 35B totales / ~3B activos | 1.048.576 | Apache 2.0 | Modelo base oficial |
| OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3-GGUF | 35B totales / ~3B activos | no disponible | Apache 2.0 | GGUF, solo llama.cpp |

La diferencia clave frente al modelo base es la abliteración (eliminación de rechazos) y la cuantización int4 con conversión de formato; frente al GGUF de origen, la ventaja es la compatibilidad con cargadores vLLM a cambio de una ligera pérdida de fidelidad distribucional (KL ~0,50 en inglés) sin pérdida de respuestas factuales.

## Limitaciones y advertencias

- Es una conversión de formato, no un modelo nuevo: cualquier sesgo o limitación del Qwen4-35B-A3B original se hereda íntegramente.
- La variante "uncensored" elimina las capas de rechazo, lo que implica mayor riesgo de generar contenido inapropiado o inseguro; requiere filtros y supervisión en producción.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado tasas de alucinación específicas.
- Idiomas soportados limitados a inglés y japonés; el rendimiento en castellano no está documentado.
- El contexto nativo es de 1.048.576 tokens, pero el techo medido en inferencia real es de 500.000 tokens con el pool de KV cache documentado.
- La cuantización int4 RTN introduce ruido de doble cuantización; la fidelidad medida es alta (correlación 0,987-0,995) pero no es bit-exacta respecto al origen.
- Requiere un fork específico de vLLM (1Cat-vLLM 1.6.1 SM70) o un parche de cargador para el layout GSQ; no funciona en vLLM estándar sin ajustes.
- El checkpoint es solo texto: no incluye torre de visión aunque el pipeline original sea image-text-to-text.
- El modelo tiene solo 53 descargas y 1 like en el momento de la consulta; es un artefacto de nicho con validación limitada por la comunidad.
- La licencia Apache 2.0 permite uso comercial, pero el uso de una variante abliterada puede conllevar responsabilidades legales y de contenido según la jurisdicción.

## Enlaces

- Hugging Face: https://huggingface.co/MairuFrost/Qwen4-35B-A3B-Heretic-v3-GSQ-RCO-IQ3XXS-RTN-int4
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF de origen (Heretic v3): https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3-GGUF
- Paper, blog, repositorio o demo adicionales: no disponibles en la información proporcionada.
