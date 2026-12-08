# 4ltena/combu-v4-10m

## Resumen

Combu v4-10M es un modelo de generación de texto de 10,05 millones de parámetros desarrollado por el usuario 4ltena, orientado específicamente a la conversión de texto japonés (IME, *Input Method Editor*). Forma parte de la familia Combu v4, también denominada DeltaStream v2, una arquitectura de secuencia que prescinde por completo de los mecanismos de atención tradicional y de softmax, apostando por un diseño 100% denso (sin MoE) con escalado lineal en CPU.

La propuesta técnica es inusual: sustituye la atención por capas Gated DeltaNet con transporte de estado matricial entre capas (StateFlow), incorpora una compuerta convolucional basada en la transformada rápida de Walsh-Hadamard (FWHT-ConvGate) y modula las activaciones SwiGLU con la lectura asociativa de cada capa (DeltaFFN). El resultado es un modelo recurrente con estado constante de 180 KB en FP32 y sin caché KV, lo que lo hace candidato a despliegue en entornos de borde (*edge AI*).

Es relevante ahora porque el repositorio se encuentra en estado de andamiaje (*scaffold*): incluye configuración, implementación de modelado, tokenizador y model card, pero los pesos entrenados en safetensors y Q8_0 todavía no se han subido. La información disponible es, por tanto, descriptiva de la arquitectura y no de un modelo verificado en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeltaStream v2 (densa, sin atención, sin MoE, sin cache KV, sin softmax) |
| Parametros totales | 10.049.553 (10,05M) |
| Parametros activos | No aplica (100% densa, sin MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 anunciada (pesos no publicados); safetensors |
| Idiomas soportados | Japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y Q8_0 (anunciados, aún no subidos); configuración transformers |

## Arquitectura y entrenamiento

DeltaStream v2 es una arquitectura recurrente lineal que elimina la atención y el softmax. Consta de 6 capas con un único bucle (Zero-Loop), cada una implementada como Gated DeltaNet con H=8 cabezas, d_k=16 y d_v=48. El tronco denso concentra 8.677.393 parámetros activos y emplea un GEMM con estructura Layer-Major de 4 tokens en formato Batched-Trie, optimizado para AVX-512 VNNI en CPU. Incluye una memoria léxica de bigramas de tres hashes en la capa 0 (2048 × 32 × 3, con 8,59 mil millones de direcciones virtuales) y un estado recurrente constante de 180 KB en FP32 sin caché KV.

Las innovaciones declaradas son tres: StateFlow, que permite a cada capa DeltaNet leer tanto su matriz asociativa como el estado causal de la capa anterior mediante una compuerta aprendida por cabeza, con equivalencia Chunk-Parallel WY exacta y cero fugas entre documentos; FWHT-ConvGate, que reemplaza la compuerta convolucional densa d × d por una transformada de Walsh-Hadamard ortonormal de 32 puntos sin parámetros más un adaptador diagonal de rango 24; y DeltaFFN, que modula las activaciones SwiGLU densas (dense_ff=864) con la lectura asociativa de cada capa. El tokenizador es kototok-ime-8k con vocabulario de 8.704 entradas y factorización atada 8.704 × 128 → 384. No se han publicado detalles sobre el corpus de entrenamiento, el número de tokens, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto orientada a conversión de entrada japonesa (IME): transformación de lecturas kana a kanji y corrección de candidatos.
- Modelado de secuencias con estado recurrente constante, adecuado para flujos incrementales token a token.
- Procesamiento monolingüe en japonés; no se declaran capacidades multilingües.
- Inferencia en CPU con escalado lineal respecto al número de parámetros, según el diseño declarado.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de razonamiento (*thinking*), visión ni audio.
- Al no haber pesos publicados, no es posible verificar ninguna capacidad de forma empírica.

## Casos de uso

- Conversión IME en teclados y editores japoneses: el modelo está entrenado para transformar lecturas kana en candidatos kanji, y su estado recurrente constante de 180 KB encaja en el flujo de tecleo incremental sin caché KV que crezca con la longitud de la frase.
- Autocompletado en aplicaciones de escritura japonesa: la arquitectura sin atención y de coste lineal permite ejecutar la inferencia en el mismo dispositivo del usuario, sin depender de un servidor.
- Procesamiento en dispositivos de borde (*edge AI*): con 10,05M de parámetros y cuantización Q8_0 anunciada, el modelo está pensado para CPU y hardware con memoria limitada, como teclados móviles o asistentes embebidos.
- Corrección y normalización de texto japonés en pipelines de preprocesado: el tokenizador kototok-ime-8k y la memoria léxica de bigramas pueden emplearse para tareas de normalización de entradas antes de otros sistemas.
- Investigación en arquitecturas recurrentes lineales: el código de modelado independiente con StateFlow, FWHT-ConvGate y DeltaFFN sirve como referencia reproducible para estudiar alternativas a la atención, aunque sin pesos entrenados.
- Prototipado de asistentes de escritura de bajo consumo: al no requerir GPU ni caché KV, puede integrarse en entornos con restricciones térmicas y de batería, siempre que se validen los pesos cuando se publiquen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; con 10,05M de parámetros, en FP32 ocuparía aproximadamente 40 MB y en Q8_0 en torno a 10 MB, aunque son estimaciones a partir del recuento de parámetros, no datos publicados.
- GPU recomendadas: no se especifican; el diseño está optimizado para CPU con AVX-512 VNNI.
- Cabe en GPU de consumo: sí, por tamaño, aunque no hay requisitos oficiales ni pesos para verificar.
- Opciones de despliegue: transformers con `trust_remote_code=True`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor declara escalado lineal en CPU, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Combu v4-10M | 10,05M | no disponible | DeltaStream v2 (recurrente, sin atención) | Apache 2.0 | Solo andamiaje, sin pesos |
| Alternativas de conversión IME en japonés | no disponible | no disponible | no disponible | no disponible | no disponible |
| Modelos recurrentes lineales comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- El repositorio es un andamiaje: no contiene pesos entrenados en safetensors ni Q8_0, por lo que el modelo no es utilizable para inferencia real.
- No hay datos publicados sobre el corpus de entrenamiento, el número de tokens ni el proceso de alineación, lo que impide evaluar sesgos.
- Riesgo de alucinación no evaluado: sin pesos ni benchmarks, no puede medirse.
- Modelo monolingüe en japonés; no se declara soporte de otros idiomas.
- Longitud de contexto no documentada, lo que limita el diseño de aplicaciones que dependan de entradas largas.
- La licencia Apache 2.0 permite uso comercial, pero al no existir pesos verificados no hay garantía de calidad para producción.
- Las afirmaciones sobre cero fugas entre documentos y equivalencia Chunk-Parallel WY provienen del autor y no han sido contrastadas de forma independiente.
- El uso de `trust_remote_code=True` implica ejecutar código personalizado del repositorio, con el riesgo de seguridad asociado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/4ltena/combu-v4-10m
