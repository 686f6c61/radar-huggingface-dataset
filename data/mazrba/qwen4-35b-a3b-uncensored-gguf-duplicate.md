# mazrba/Qwen4-35B-A3B-Uncensored-GGUF-Duplicate

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF-Duplicate es un repositorio de cuantizaciones GGUF del modelo Qwen/Qwen4-35B-A3B, una variante "uncensored" obtenida mediante técnicas de abliteration (eliminación de direcciones de rechazo en los pesos) y cuantizada por AtomicChat con su método propietario "Atomic Dynamic" e imatrix. El modelo base es un Mixture of Experts (MoE) de Qwen con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, según la nomenclatura A3B.

El repositorio ofrece ocho formatos de cuantización GGUF (desde AD-IQ2_XXS hasta AD-Q4_K_M), dos versiones del modelo (v1.8 original y v6 con una Repair LoRA separada) y variantes adicionales en Safetensors (BF16, FP8, NVFP4) y MLX 4-bit. Está pensado para ejecución local con llama.cpp y Atomic Chat, con soporte de entrada imagen-texto (pipeline image-text-to-text).

Su relevancia actual radica en que permite desplegar un modelo MoE de gran tamaño en hardware de consumo mediante cuantizaciones agresivas de 2 a 4 bits, manteniendo la arquitectura de activación dispersa que reduce el coste computacional por token.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) tipo transformer, según nomenclatura A3B del modelo base |
| Parametros totales | 35.000 millones (según nombre del modelo base; recuento sin verificar) |
| Parametros activos | Aproximadamente 3.000 millones (según sufijo A3B; sin verificar) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | AD-IQ2_XXS, AD-IQ2_XS, AD-IQ3_S, AD-IQ4_XS, AD-Q4_K_M (GGUF); BF16, FP8, NVFP4 (Safetensors); MLX 4-bit |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), Safetensors, MLX |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture of Experts con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, lo que reduce el coste de inferencia respecto a un modelo denso del mismo tamaño. La variante "Uncensored" se ha obtenido mediante abliteration, una técnica que identifica y elimina las direcciones del espacio de activaciones asociadas al rechazo de peticiones, lo que produce un modelo con menos restricciones de contenido.

La cuantización ha sido realizada por AtomicChat con su método "Atomic Dynamic" y tablas imatrix, generando ocho formatos GGUF en dos versiones: v1.8 (original) y v6 (actual, con una Repair LoRA separada que restaura capacidades degradadas por la cuantización). Según la model card, en 2.400 ejecuciones emparejadas, la v6 con Repair usó un 19,1 % menos de tokens de salida y tardó un 17,1 % menos de tiempo que la v1.8. No se proporcionan detalles sobre el dataset de entrenamiento original, el número de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multi-turno, con arquitectura MoE de activación dispersa.
- Procesamiento de imagen y texto (pipeline image-text-to-text), lo que permite tareas de visión por computador combinadas con lenguaje.
- Ejecución local en llama.cpp y Atomic Chat mediante GGUF.
- Variante "uncensored" con menos rechazos de contenido, orientada a casos de uso sin filtros restrictivos.
- Modo de reparación mediante Repair LoRA en la versión v6 para recuperar calidad tras la cuantización.
- Soporte de cuantizaciones de 2 a 4 bits para despliegue en hardware limitado.
- No se documentan capacidades de tool calling, agentes ni modo thinking en la información disponible.

## Casos de uso

- Inferencia local en estaciones de trabajo con GPU de consumo: las cuantizaciones AD-IQ2_XXS y AD-IQ3_S permiten cargar un MoE de 35.000 millones en GPUs con 16-24 GB de VRAM, aprovechando que solo se activan unos 3.000 millones de parámetros por token.
- Procesamiento de documentos con imágenes: el pipeline image-text-to-text permite extraer información de capturas, diagramas o documentos escaneados combinándola con generación de texto.
- Generación de contenido sin filtros editoriales: la abliteration reduce los rechazos en tareas creativas o de análisis sensible donde los modelos alineados bloquean respuestas.
- Evaluación comparativa de cuantizaciones: el repositorio incluye ocho formatos y dos versiones, lo que permite medir el impacto de la cuantización en calidad, latencia y consumo de tokens en un mismo modelo.
- Despliegue en entornos con presupuesto de memoria ajustado: las variantes IQ2 e IQ3 sacrifican precisión a cambio de caber en GPUs de 8-12 GB, útil para prototipado y pruebas.
- Integración en aplicaciones de chat local: Atomic Chat y llama.cpp ofrecen servidores compatibles con API, lo que facilita conectar el modelo a interfaces conversacionales.
- Investigación sobre abliteration: el modelo sirve como caso de estudio para analizar cómo la eliminación de direcciones de rechazo afecta a la calidad y la seguridad del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye una comparación interna entre v1.8 y v6 con Repair: en 2.400 ejecuciones emparejadas, la v6 usó un 19,1 % menos de tokens de salida y tardó un 17,1 % menos de tiempo. No hay datos de MMLU, HumanEval, GSM8K ni de otros conjuntos estándar.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa, un MoE de 35.000 millones con cuantización de 2 bits ronda los 9-11 GB de pesos, y con 4 bits los 18-20 GB; a esto hay que sumar KV cache y overhead, por lo que las cifras reales dependen de la longitud de contexto.
- GPU recomendadas: no disponibles en la información. Por tamaño de pesos, las cuantizaciones IQ2/IQ3 podrían caber en RTX 4090 (24 GB) y GPUs de 16 GB; las Q4_K_M requerirían 24 GB o más.
- Cabe en GPU de consumo: probablemente sí en RTX 4090 y GPUs de 24 GB para cuantizaciones bajas; no confirmado por el autor.
- Opciones de despliegue: llama.cpp (formato GGUF), Atomic Chat, y presumiblemente cualquier runtime compatible con GGUF; las variantes Safetensors y MLX permiten otros backends.
- Latencia y throughput: no disponibles. La única referencia es la mejora relativa de v6 frente a v1.8 (17,1 % menos tiempo en 2.400 ejecuciones).

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones verificadas de modelos comparables en la información proporcionada. La comparación se limita a aspectos estructurales:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B Uncensored (este) | 35B totales / ~3B activos | No disponible | Apache 2.0 | GGUF, Safetensors, MLX | Abliteration + cuantización Atomic Dynamic |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos | No disponible | Apache 2.0 | Safetensors | Modelo original alineado |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No se han identificado en la información |

## Limitaciones y advertencias

- La abliteration elimina direcciones de rechazo, lo que puede aumentar la probabilidad de generar contenido dañino, sesgado o inapropiado; no es apto para aplicaciones con requisitos de seguridad estrictos sin filtros adicionales.
- Las cuantizaciones de 2 bits (IQ2_XXS, IQ2_XS) degradan notablemente la calidad respecto al modelo original; la v6 incluye una Repair LoRA precisamente para mitigar esta pérdida.
- No se especifican idiomas soportados ni longitud de contexto, lo que impide garantizar el rendimiento multilingüe o en contextos largos.
- El recuento de parámetros no está verificado por la plataforma y no debe usarse para inferir tamaño de pesos ni VRAM.
- El repositorio es un "Duplicate" con 517,5 GB de tamaño y 0 likes; conviene verificar la integridad de los shards antes de usarlo en producción.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y la abliteration pueden conllevar obligaciones o riesgos adicionales no detallados en la model card.
- No hay información sobre sesgos conocidos, tasas de alucinación ni evaluación de seguridad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mazrba/Qwen4-35B-A3B-Uncensored-GGUF-Duplicate
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio original de AtomicChat (GGUF): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Guía de ejecución local: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- Repair LoRA (v6): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/resolve/v6/Qwen4-35B-A3B-Uncensored-Repair-LoRA.gguf
- Variante MLX 4-bit: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-MLX-AD-4bit
- Colección Uncensored: https://huggingface.co/collections/AtomicChat/qwen4-35b-a3b-uncensored-6b12666ecac890776f865b5d
- Atomic Chat: https://atomic.chat/
- GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- X (Twitter): https://x.com/atomic_chat_hq
- API Uncensored: https://aimlapi.com/uncensored-ai-api
