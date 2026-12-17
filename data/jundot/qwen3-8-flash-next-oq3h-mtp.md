# Jundot/Qwen3.8-Flash-Next-oQ3h-mtp

## Resumen

Qwen3.8-Flash-Next-oQ3h-mtp es una cuantización mixta de precisión del modelo Qwen/Qwen3.8-Flash-Next, publicada por el usuario Jundot en formato oQh trellis para el motor de inferencia oMLX. El modelo base es un MoE vision-language experimental de 125B parámetros totales y 6B activados, que la model card describe como un anticipo de la arquitectura de Qwen4: combina Gated DeltaNet con Qwen Sparse Attention (QSA) y flujos Gated Residual, y añade una tabla de embeddings n-gram de 51B parámetros, un codificador de visión de 0,449B y una cabeza de predicción multi-token (MTP) de 2,607B. El checkpoint completo suma 180B parámetros lógicos almacenados en 92,476 GB.

La relevancia de esta ficha es doble: por un lado, documenta un modelo de frontera con arquitectura híbrida (DeltaNet + atención dispersa) y decodificación especulativa mediante MTP; por otro, muestra una técnica de cuantización poco común (códigos trellis en lugar de niveles afines) que, según los datos del autor, reduce la divergencia KL frente al modelo BF16 entre un 51 % y un 60 % respecto a la cuantización oQe equivalente a 3 bits. El checkpoint está pensado exclusivamente para MLX en Apple Silicon y requiere oMLX 0.8.6rc2 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE vision-language híbrida: Gated DeltaNet + Qwen Sparse Attention (QSA), Gated Residual, con módulo MTP y tabla de embeddings n-gram |
| Parametros totales | 180B lógicos en el checkpoint (125,744B LM + 51,2B n-gram + 0,449B visión + 2,607B MTP); el modelo base se describe como 125B |
| Parametros activos | 6B (modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Trellis 3/3,5/4/6 bits con escala por fila, afín 4 bits grupo 64, afín 8 bits grupo 64/128, BF16; media efectiva 3,756 bits/peso sin la tabla n-gram y 4,110 bits/peso en el checkpoint completo |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | Qwen Community License 1.0 (etiqueta `other`, `qwen-community-1.0`) |
| Formato de pesos | MLX safetensors en formato oQh trellis (oQh v2); requiere oMLX 0.8.6rc2 o superior |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con dos mecanismos de atención combinados: Gated DeltaNet, una variante de atención lineal con estado recurrente, y Qwen Sparse Attention, que restringe la atención a un subconjunto disperso de tokens. A esto se añade Gated Residual para estabilizar el flujo de información entre capas. La cabeza MTP (multi-token prediction) permite decodificación especulativa: predice varios tokens por paso y los verifica el modelo principal, lo que reduce el coste de generación. El pipeline `image-text-to-text` y la presencia de un codificador de visión de 0,449B confirman que el modelo acepta entradas de imagen además de texto.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO. Sí indica que el modelo base es un "experimental preview" de la arquitectura de Qwen4, lo que sugiere que los pesos pueden no corresponder a un lanzamiento estable. La cuantización oQh, desarrollada por el autor en el proyecto oMLX, sustituye los niveles afines por códigos trellis: cada tensor se codifica con un codebook que aprovecha mejor los bits disponibles. El planificador oQ elige la precisión por tensor (de 3 a 8 bits, más BF16 residual), de modo que el tamaño del fichero se mantiene similar al de oQe pero la calidad sube. El coste es una decodificación "unos pocos por ciento más lenta" que oQe, según el autor.

## Capacidades

- Generación de texto y razonamiento en modo conversacional (pipeline `conversational`).
- Comprensión de imagen y texto combinados (pipeline `image-text-to-text`), con codificador de visión integrado.
- Generación de código y matemáticas: la model card reporta métricas de divergencia KL sobre un conjunto de 64 documentos Python, lo que indica evaluación específica en código.
- Decodificación especulativa mediante la cabeza MTP, que acelera la generación en motores que la soportan.
- Capacidades multilingües: la evaluación de calidad usa Aya, con 304 documentos en 7 idiomas, aunque la lista oficial de idiomas soportados no se publica.
- Modo de razonamiento con etiquetas think: la model card menciona que las métricas se obtuvieron con "thinking off", lo que implica que el modelo soporta activar y desactivar el modo de pensamiento.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Asistente multimodal en Apple Silicon: el checkpoint está optimizado para MLX y oMLX, por lo que encaja en estaciones de trabajo Mac con memoria unificada grande (el autor indica 60,5 GB / 56,3 GiB de pesos en memoria con la tabla n-gram en SSD). Se usaría para consultas sobre imágenes y documentos con conversación multi-turno.
- Generación de código asistida en local: el modelo base está evaluado en código Python y el checkpoint mantiene una divergencia KL de 0,001 en el conjunto de código a 3 bits, lo que permite integrarlo en editores o pipelines de revisión sin enviar código a la nube.
- Prototipado de arquitecturas Qwen4: al ser un preview experimental, es útil para investigadores que quieran medir el comportamiento de DeltaNet + QSA y de la cabeza MTP antes de que la arquitectura se estabilice.
- Evaluación de técnicas de cuantización: el checkpoint publica la distribución de bits por tensor y las curvas KL frente a BF16, por lo que sirve como referencia reproducible para comparar trellis frente a afín en modelos MoE grandes.
- Despliegue con offload de tabla n-gram: la opción SSD N-gram Offload de oMLX permite mantener los 32 GB de la tabla en disco y leer solo las filas necesarias por token, un patrón aplicable a servidores con memoria limitada.
- Investigación en decodificación especulativa: la inclusión de la cabeza MTP de 2,607B permite experimentar con verificación de múltiples tokens y medir ganancias de throughput frente a decodificación autoregresiva estándar.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K). Publica métricas de divergencia KL frente al modelo BF16 en oMLX, con etiquetas think desactivadas, sobre Aya (304 documentos, 7 idiomas) y código (64 documentos Python). Se omiten la tabla n-gram y la cabeza MTP en los tamaños.

| Nivel | Tamaño oQe / oQh | KL Aya (oQe -> oQh) | KL código (oQe -> oQh) |
|---|---|---|---|
| oQ2 | 48,93 GB (oQ2.5e) / 42,97 GB | 0,153 -> 0,0718 (-53 %) | 0,0069 -> 0,0034 (-51 %) |
| oQ3 | 58,16 GB (oQ3e) / 58,07 GB | 0,06 -> 0,0242 (-60 %) | 0,0021 -> 0,001 (-52 %) |
| oQ4 | 73,26 GB (oQ4e) / 73,17 GB | 0,0178 -> 0,0159 (-11 %) | 0,0007 -> 0,0004 (-43 %) |

Distribución de bits del checkpoint oQ3h:

| Formato de almacenamiento | Pesos lógicos | Porcentaje | Almacenamiento | Bits/peso efectivos |
|---|---|---|---|---|
| Trellis 3 bits, escala por fila | 22,649B | 12,583 % | 7,978 GiB | 3,03 |
| Trellis 3,5 bits, escala por fila | 70,464B | 39,147 % | 28,924 GiB | 3,53 |
| Afín 4 bits, grupo 64 | 2,517B | 1,398 % | 1,318 GiB | 4,50 |
| Trellis 4 bits, escala por fila | 27,682B | 15,379 % | 12,974 GiB | 4,03 |
| Trellis 6 bits, escala por fila | 2,596B | 1,442 % | 1,817 GiB | 6,01 |
| Afín 8 bits, grupo 128 | 0,005B | 0,003 % | 0,005 GiB | 8,25 |
| Afín 8 bits, grupo 64 | 2,371B | 1,317 % | 2,346 GiB | 8,50 |
| BF16 | 0,516B | 0,287 % | 0,961 GiB | 16,00 |
| I64 | 0,000B | 0,000 % | 0,000 GiB | 64,00 |
| N-gram afín 4 bits, grupo 32 | 51,200B | 28,445 % | 29,802 GiB | 5,00 |
| Total | 180,000B | 100 % | 86,125 GiB | 4,110 |

Desglose por componente:

| Componente | Pesos lógicos | Almacenamiento |
|---|---|---|
| Modelo de lenguaje | 125,744B | 58,065 GB / 54,077 GiB |
| Embedding n-gram | 51,200B | 32,000 GB / 29,802 GiB |
| Visión | 0,449B | 0,898 GB / 0,836 GiB |
| Cabeza MTP | 2,607B | 1,513 GB / 1,409 GiB |
| Total | 180,000B | 92,476 GB / 86,125 GiB |

## Requisitos de hardware

- VRAM/memoria unificada: 60,5 GB / 56,3 GiB de pesos en memoria con SSD N-gram Offload activado; la caché KV y los buffers de ejecución se suman a esa cifra. Sin offload, la tabla n-gram añade 32 GB.
- GPU recomendadas: no disponible; el checkpoint es MLX y está orientado a Apple Silicon con memoria unificada amplia (Mac Studio o MacBook Pro de gama alta). No se indican GPU NVIDIA.
- GPU de consumo: no cabe en tarjetas de consumo convencionales por el tamaño del checkpoint (92,476 GB en disco y más de 56 GiB en memoria con offload).
- Opciones de despliegue: exclusivamente oMLX 0.8.6rc2 o superior, con el formato oQh v2. Las versiones anteriores de oMLX no pueden cargarlo. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor señala únicamente que la decodificación es "unos pocos por ciento más lenta" que la cuantización oQe equivalente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.8-Flash-Next-oQ3h-mtp (este) | 180B lógicos (125B LM + 51B n-gram + MTP), 6B activos | No disponible | Qwen Community License 1.0 | MLX vía oMLX 0.8.6rc2+ |
| Qwen/Qwen3.8-Flash-Next (base) | 125B + n-gram y MTP, 6B activos | No disponible | Qwen Community License 1.0 | Pesos originales en Hugging Face |
| Misma familia en oQe | 58,16 GB a nivel oQ3 | No disponible | Qwen Community License 1.0 | MLX estándar, compatible con más motores |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Es un preview experimental de la arquitectura de Qwen4; el autor lo describe como tal, por lo que no debe tratarse como un lanzamiento estable para producción.
- Dependencia estricta de oMLX 0.8.6rc2 o superior y del formato oQh v2: no se puede cargar en versiones anteriores ni en motores MLX genéricos.
- El repositorio se re-cuantizó el 2026-12-13 (antes contenía una build oQh v1); las copias descargadas con anterioridad deben volver a descargarse.
- La cuantización a 3 bits introduce divergencia respecto al BF16 (KL de 0,0242 en Aya y 0,001 en código a nivel oQ3); para tareas sensibles a la precisión se recomienda el nivel oQ4.
- La decodificación es unos pocos por ciento más lenta que oQe por el uso de códigos trellis.
- La lista de idiomas soportados no está publicada; la evaluación multilingüe se limita a 7 idiomas en Aya.
- Riesgo de alucinación y sesgos: no se han publicado análisis específicos en la información disponible.
- Licencia Qwen Community License 1.0: es necesario revisar el fichero LICENSE para conocer las restricciones de uso comercial, que no se detallan en la model card.
- El alcance del recuento de parámetros no está verificado; no deben inferirse tamaños de pesos ni requisitos de VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/Jundot/Qwen3.8-Flash-Next-oQ3h-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Proyecto oMLX (cuantización oQ y motor de inferencia): https://github.com/jundot/omlx
- Pull request del formato oQh trellis: https://github.com/jundot/omlx/pull/6211
- Releases de oMLX (versión mínima 0.8.6rc2): https://github.com/jundot/omlx/releases/latest
