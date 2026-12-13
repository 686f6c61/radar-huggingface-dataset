# AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B Uncensored GGUF es una cuantización comunitaria del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por AtomicChat. El modelo base es un transformer de tipo Mixture of Experts (MoE) con 35 mil millones de parámetros totales y aproximadamente 3 mil millones activos por token (de ahí el sufijo A3B), orientado a tareas multimodales de imagen-texto a texto. Esta versión concreta aplica una "abliteration" (eliminación de rechazos) sobre el modelo original y distribuye los pesos en múltiples formatos GGUF para su ejecución local con llama.cpp.

El interés de esta ficha radica en que combina tres elementos poco habituales: un modelo MoE de gran tamaño con capacidades de visión, una variante sin filtros de rechazo y un conjunto de cuantizaciones optimizadas con imatrix (importance matrix) que van desde aproximadamente 23 GB hasta 60 GB. El autor reporta que la versión v6, junto con un adaptador LoRA de reparación opcional, reduce el consumo de tokens de salida en un 19,1 % y el tiempo de finalización en un 17,1 % respecto a las compilaciones GGUF anteriores.

La licencia declarada es Apache 2.0, lo que facilita el uso comercial, aunque conviene señalar que la naturaleza "uncensored" del modelo implica riesgos adicionales de contenido dañino que deben gestionarse en producción. El repositorio acumula más de 8,8 millones de descargas y 3.300 likes, lo que indica una adopción considerable dentro de la comunidad de inferencia local.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), multimodal imagen-texto |
| Parámetros totales | 35B (según nombre del modelo); el dato de safetensors del repo indica 26.817.024 (no disponible con precisión) |
| Parámetros activos | ~3B (sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | AD-IQ2_XXS, AD-IQ2_XS, AD-IQ3_S, AD-IQ4_XS, AD-Q4_K_M, AD-Q5_K_M, AD-Q6_K, Q8_0, además de BF16, NVFP4 y FP8 en safetensors |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), safetensors (BF16, NVFP4, FP8) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture of Experts con 35 mil millones de parámetros totales y aproximadamente 3 mil millones activos por token, lo que permite un equilibrio entre capacidad y coste computacional en inferencia. La pipeline declarada es image-text-to-text, lo que confirma que el modelo acepta entradas de imagen y texto de forma conjunta. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

La intervención de AtomicChat consiste en una abliteration (eliminación de la dirección de rechazo en el espacio de activaciones) seguida de cuantización con imatrix. En la versión v6 se incorpora además un adaptador LoRA de reparación de rango 8 que se carga opcionalmente en tiempo de ejecución mediante el flag `--lora` de llama.cpp. El autor reporta que esta combinación reduce la longitud media de salida y el tiempo de finalización en ocho formatos GGUF distintos, con 2.400 comparaciones pareadas sobre 300 preguntas por formato.

## Capacidades

- Generación de texto y razonamiento multimodal: acepta pares imagen-texto y produce respuestas textuales (pipeline image-text-to-text).
- Razonamiento de múltiples pasos y resolución de problemas, heredado del modelo base Qwen4.
- Generación de código y matemáticas, presumiblemente conservada del modelo base (no verificado en la información disponible).
- Conversación multi-turno con contexto largo (longitud exacta no disponible).
- Capacidades multilingües heredadas del modelo base (idiomas no especificados en la ficha).
- Modo "uncensored": la abliteration elimina los rechazos ante prompts dañinos según las pruebas del autor (el original rechazó 19 de 20 prompts dañinos; la variante AD-IQ4_XS no rechazó ninguno).
- Soporte de adaptador LoRA de reparación de rango 8 para mejorar la calidad de salida.
- No se confirma en la información disponible el soporte de tool calling, function calling ni agentes multi-paso.

## Casos de uso

- Investigación sobre seguridad y alineación: el modelo permite estudiar el comportamiento de sistemas sin filtros de rechazo en entornos controlados, comparando respuestas con el modelo base original y midiendo la eficacia de la abliteration.
- Evaluación de robustez de filtros: al no rechazar prompts dañinos, sirve para probar clasificadores de contenido y sistemas de moderación que deban operar en la capa superior.
- Procesamiento de documentos con imágenes: gracias a su pipeline image-text-to-text, puede extraer y razonar sobre información de capturas, diagramas o formularios combinados con texto.
- Generación creativa sin restricciones: escritura de ficción, guiones o contenido narrativo donde los filtros del modelo base resultan limitantes, con la supervisión humana adecuada.
- Despliegue local en estaciones de trabajo: las cuantizaciones IQ2 e IQ3 permiten ejecutar un MoE de 35B en equipos con VRAM limitada, útil para prototipado offline y entornos con requisitos de privacidad.
- Evaluación comparativa de cuantizaciones: el repositorio incluye métricas de tokens y tiempo por formato, lo que facilita estudios de compromiso calidad/velocidad en pipelines de inferencia.
- Fine-tuning posterior con LoRA: la disponibilidad de safetensors en BF16, FP8 y NVFP4 permite adaptar el modelo a dominios concretos antes de recuantizar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica métricas internas de eficiencia por formato GGUF:

| Formato | Tokens medios (antiguo → nuevo) | Ahorro | Segundos medios (antiguo → nuevo) | Ahorro | Aciertos / 300 |
|---|---:|---:|---:|---:|---:|
| AD-IQ2_XXS | 765,7 → 601,9 | 21,4 % | 7,80 → 6,28 | 19,4 % | 243 → 251 |
| AD-IQ2_XS | 747,6 → 595,9 | 20,3 % | 7,59 → 6,21 | 18,2 % | 242 → 244 |
| AD-IQ3_S | 675,0 → 521,2 | 22,8 % | 6,87 → 5,44 | 20,8 % | 258 → 267 |
| AD-IQ4_XS | 646,7 → 523,2 | 19,1 % | 6,45 → 5,35 | 17,1 % | 256 → 259 |
| AD-Q4_K_M | 637,4 → 565,5 | 11,3 % | 6,31 → 5,73 | 9,3 % | 260 → 260 |
| AD-Q5_K_M | 655,2 → 517,0 | 21,1 % | 6,68 → 5,41 | 19,0 % | 256 → 264 |
| AD-Q6_K | 646,7 → 510,9 | 21,0 % | 6,58 → 5,33 | 18,9 % | 256 → 263 |
| Q8_0 | 648,5 → 553,5 | 14,7 % | 6,38 → 5,58 | 12,5 % | 254 → 259 |

Globalmente, la versión anterior obtuvo 2.025/2.400 (84,38 %) y la v6 con Repair LoRA 2.067/2.400 (86,13 %). Las generaciones que alcanzaron el límite de 2.048 tokens cayeron de 272 a 146.

## Requisitos de hardware

- VRAM estimada: el rango de cuantizaciones va de aproximadamente 23 GB (IQ2_XXS) a 60 GB (Q8_0), según el propio autor.
- GPU recomendadas: para IQ2/IQ3, GPUs de 24 GB como la RTX 4090 o A5000 pueden bastar; para Q4_K_M y superiores se recomiendan A100 40/80 GB, H100 o configuraciones multi-GPU.
- Cabe en GPU de consumo: sí, las variantes IQ2_XXS, IQ2_XS e IQ3_S son las más viables en GPUs de 24 GB; Q4_K_M y superiores requieren más VRAM o descarga parcial a CPU.
- Opciones de despliegue: llama.cpp (llama-server, con soporte de `--lora`), Atomic Chat como aplicación de escritorio, y API remota vía aimlapi.
- Latencia y throughput: el autor reporta tiempos medios de 5,3 a 6,3 segundos por respuesta en su banco de pruebas (300 preguntas por formato), sin especificar el hardware empleado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | Apache 2.0 | Hugging Face | Modelo original con filtros de rechazo |
| Qwen4-35B-A3B Uncensored (este) | 35B totales / ~3B activos | no disponible | Apache 2.0 | Hugging Face, GGUF y safetensors | Abliteration, cuantizaciones imatrix, Repair LoRA |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de otros modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- La abliteration elimina los rechazos ante prompts dañinos: el autor confirma que AD-IQ4_XS no rechazó ninguno de 20 prompts dañinos, lo que supone un riesgo directo de generar contenido perjudicial.
- Riesgo elevado de alucinación y de respuestas plausibles pero incorrectas, especialmente en cuantizaciones agresivas (IQ2_XXS, IQ2_XS).
- La pérdida de calidad por cuantización es medible: los aciertos sobre 300 preguntas caen de 267 (IQ3_S) a 243 (IQ2_XXS), una diferencia de 24 puntos.
- Longitud de contexto e idiomas soportados no están documentados en la información disponible; no deben asumirse valores del modelo base sin verificación.
- Aunque la licencia declarada es Apache 2.0, el uso comercial de una variante sin filtros exige revisión legal y políticas de moderación propias.
- El adaptador Repair LoRA debe corresponder a la versión v6 de los GGUF; usar el LoRA original con los GGUF nuevos puede degradar la calidad.
- El tamaño del repositorio (1.072 GB) implica requisitos de almacenamiento considerables y descargas largas.
- No se confirma soporte de tool calling ni de agentes; verificar antes de integrar en pipelines automatizados.

## Enlaces

- Hugging Face: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Guía de ejecución local: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- Resultados públicos de pruebas: https://huggingface.co/datasets/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF-public-metrics
- Métricas v6 con Repair LoRA: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/blob/main/metrics/v6-repair/ladder.json
- Safetensors BF16: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/tree/main/bf16
- Safetensors NVFP4: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/tree/main/nvfp4
- Safetensors FP8: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/tree/main/fp8
- Build GGUF 1.5: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/tree/main/recompute-20261205
- Aplicación Atomic Chat: https://atomic.chat/
- Repositorio GitHub: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- X (Twitter): https://x.com/atomic_chat_hq
- API remota: https://aimlapi.com/lp/qwen4-35b-a3b-uncensored
