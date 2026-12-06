# GODELEV/Rose-1.5-Medium

## Resumen

Rose-1.5-Medium es un modelo de lenguaje causal de ~98,6 millones de parámetros (98.612.288 según los pesos en safetensors) desarrollado por GODELEV, un autor independiente que publica bajo la familia "Rose". Se presenta como la cuarta entrega de una saga de modelos pequeños (Rose-Mini, Rose-Medium, Rose Pro) y estrena la arquitectura Rose X1.5, una evolución de la anterior Rose X1. El modelo está entrenado con aproximadamente 100.000 millones de tokens y soporta una ventana de contexto nativa de 4096 tokens.

Su relevancia radica en que, con un presupuesto de parámetros casi idéntico al de Rose-Medium (~97,8M), supera en el índice propietario del autor (Intelligence Index, 21,07 frente a 20,97) al anterior buque insignia Rose Pro, que tiene 151,3M de parámetros. Además, es el primer modelo de la familia que supera el 40 % en ArithMark-3 (40,70 %), un benchmark aritmético definido por el propio ecosistema del autor.

El modelo se distribuye con licencia Apache 2.0, pesos en safetensors, vocabulario de 32.768 tokens y está etiquetado únicamente para inglés. Es, por tanto, un modelo de nicho orientado a experimentación con arquitecturas compactas y a tareas de generación de texto de baja latencia en hardware muy modesto, no un modelo de propósito general comparable a los grandes modelos actuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Rose X1.5 (transformer causal con atención Rose X1.5 / XSA) |
| Parametros totales | 98.612.288 (~98M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | inglés (etiqueta `en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Otros datos de configuración publicados en la model card: 22 capas, tamaño oculto 576, 9 cabezas de atención, 3 cabezas KV (GQA), dimensión de cabeza 64, tamaño intermedio 1532, vocabulario 32.768, embeddings atados (tied), activación SiLU, normalización RMSNorm, dropout 0, normalización QK y refresh gates en las capas 6 y 13.

## Arquitectura y entrenamiento

Rose-1.5-Medium es un transformer causal decoder-only con atención de tipo Rose X1.5 / XSA, que combina atención con query-key normalization (QK-Norm), RoPE para codificación posicional y GQA con 9 cabezas de query y 3 cabezas KV (ratio 3:1), lo que reduce el coste de memoria de la caché KV. La MLP usa SwiGLU con tamaño intermedio 1532 y activación SiLU, y la normalización es RMSNorm. Los embeddings de entrada y salida están atados, lo que ahorra parámetros en un modelo de este tamaño.

La innovación más destacada que declara el autor son las "refresh gates" en las capas 6 y 13, un mecanismo propietario cuya descripción técnica completa no está disponible en la información proporcionada. El entrenamiento se realizó sobre aproximadamente 100.000 millones de tokens, una cifra muy elevada respecto al tamaño del modelo (ratio de unos 1000 tokens por parámetro), lo que sugiere un enfoque de sobrentrenamiento típico de los modelos pequeños de alta calidad. No se documentan en la información disponible detalles sobre la composición del dataset, el uso de RLHF/DPO, ni técnicas de decodificación especulativa.

## Capacidades

- Generación de texto causal en inglés: continuación de texto, redacción y respuestas a instrucciones simples.
- Razonamiento básico y sentido común a pequeña escala, evaluado mediante HellaSwag, PIQA y ARC.
- Aritmética elemental: el modelo obtiene 40,70 % en ArithMark-3, el mejor resultado de su familia.
- Comprensión lectora de opción múltiple (ARC-Easy 47,22 %, ARC-Challenge 27,13 %).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma; no se documentan otros idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Prototipado de arquitecturas de investigación: por su tamaño (~98M) y su licencia Apache 2.0, es adecuado para experimentar con variantes de atención, QK-Norm y refresh gates en entornos académicos con recursos limitados.
- Clasificación y puntuación de texto en inglés: puede usarse como modelo base para tareas de scoring de frases o detección de continuación plausible, gracias a su contexto de 4096 tokens.
- Generación de texto de baja latencia en dispositivos: al caber holgadamente en CPU y en GPUs de gama baja, sirve para autocompletado o generación de borradores en aplicaciones locales sin conexión.
- Evaluación comparativa de modelos pequeños: útil como referencia en pipelines de benchmarking de modelos sub-100M, especialmente en pruebas aritméticas tipo ArithMark-3.
- Filtrado y generación de datos sintéticos a escala: su bajo coste de inferencia permite generar grandes volúmenes de texto en inglés para aumentar datasets de entrenamiento de modelos mayores.
- Educación y demostraciones: adecuado para explicar el funcionamiento interno de un transformer causal (GQA, RoPE, RMSNorm, SwiGLU) con un modelo cuyo grafo de arquitectura es público y manejable.
- Base para fine-tuning específico de dominio: con 98M de parámetros, el ajuste fino completo es viable en una sola GPU consumer, lo que permite adaptarlo a dominios concretos en inglés con presupuestos reducidos.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (familia Rose):

| Modelo | Parametros | Intelligence Index | HellaSwag | ARC-Easy | ARC-Challenge | PIQA | ArithMark-3 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Rose-Mini | 49,4M | 10,85 | 28,95 % | 36,62 % | 24,32 % | 58,54 % | 36,50 % |
| Rose-Medium | ~97,8M | 17,73 | 35,29 % | 44,19 % | 26,19 % | 62,95 % | 38,30 % |
| Rose Pro | 151,3M | 20,97 | 38,24 % | 48,65 % | 26,96 % | 65,18 % | 38,20 % |
| **Rose-1.5-Medium** | **~98M** | **21,07** | 38,09 % | 47,22 % | **27,13 %** | 64,80 % | **40,70 %** |

No se han publicado resultados de benchmarks estándar externos (MMLU, HumanEval, GSM8K) en la información disponible. El Intelligence Index y ArithMark-3 son métricas definidas en el ecosistema del autor (AxiomicLabs Open SLM leaderboard), por lo que no son directamente comparables con evaluaciones de terceros.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: ~394 MB solo para pesos (98,6M × 4 bytes), más caché KV y activaciones; en la práctica, menos de 1 GB.
- VRAM estimada en fp16/bf16: ~197 MB para pesos; el modelo completo con contexto de 4096 tokens cabe en menos de 1 GB.
- Cuantización a 8 bits: ~99 MB de pesos; a 4 bits: ~50 MB, aunque no se publican ficheros GGUF oficiales.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) lo ejecuta con enorme holgura; también es viable en CPU y en GPUs integradas.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 2 GB de VRAM, e incluso en Raspberry Pi o dispositivos móviles con cuantización.
- Opciones de despliegue: al ser un modelo con `custom_code` y arquitectura Rose X1.5, requiere `trust_remote_code=True` en Transformers; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Rose-1.5-Medium | ~98M | 4096 | Intelligence Index 21,07; ArithMark-3 40,70 % | Apache 2.0 | Hugging Face (GODELEV/Rose-1.5-Medium) |
| Rose Pro | 151,3M | no disponible | Intelligence Index 20,97; ArithMark-3 38,20 % | no disponible en la información | Hugging Face (familia Rose) |
| Rose-Medium | ~97,8M | no disponible | Intelligence Index 17,73; ArithMark-3 38,30 % | no disponible en la información | Hugging Face (familia Rose) |
| Rose-Mini | 49,4M | no disponible | Intelligence Index 10,85; ArithMark-3 36,50 % | no disponible en la información | Hugging Face (familia Rose) |

No se dispone de datos de benchmarks comparables con modelos de otros autores (por ejemplo, GPT-2 small, Pythia-70M o SmolLM-135M) en la información proporcionada, por lo que la comparación se limita a la propia familia Rose.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse presumiblemente con datos web en inglés, es probable que herede sesgos de género, raza y cultura, pero no hay análisis publicado.
- Riesgo de alucinación: alto en un modelo de ~98M de parámetros; no debe usarse para tareas que requieran veracidad factual sin verificación externa.
- Limitaciones de contexto: ventana de 4096 tokens, suficiente para documentos cortos pero insuficiente para casos que requieran contexto largo.
- Limitaciones de idioma: solo inglés etiquetado; el rendimiento en castellano u otros idiomas no está evaluado y probablemente sea deficiente.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no obstante, el modelo usa `custom_code`, por lo que conviene revisar el código remoto antes de desplegarlo en producción.
- Caveat de producción: el modelo depende de código personalizado (`trust_remote_code=True`) y no se documenta compatibilidad con motores de inferencia estándar como vLLM o llama.cpp, lo que complica su integración en infraestructuras existentes.
- Métricas propietarias: el Intelligence Index y ArithMark-3 son benchmarks del propio autor, no validados de forma independiente; los resultados deben interpretarse con cautela.
- Madurez del proyecto: el autor anuncia una pausa en el desarrollo tras la serie Rose-1.5, lo que reduce las perspectivas de mantenimiento y soporte a medio plazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GODELEV/Rose-1.5-Medium
- Visor de arquitectura (hfviewer): https://hfviewer.com/GODELEV/Rose-1.5-Medium
- Configuración del modelo: disponible en el `config.json` del repositorio de Hugging Face
- Paper, blog, repositorio de código y demo: no disponibles en la información proporcionada
