# kaitchup/Qwen4-35B-A3B-dondon-GGUF

## Resumen

Qwen4-35B-A3B-dondon-GGUF es una colección de cuantizaciones de baja precisión en formato GGUF del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario kaitchup (autor de la newsletter técnica kaitchup.substack.com). No es un modelo entrenado desde cero, sino una distribución de pesos cuantizados pensada para su uso con llama.cpp y con kaiLLM, el motor de inferencia propio del autor. La propuesta central es una asignación de bits por capa (mixed-precision) ajustada de extremo a extremo contra BF16, de modo que cada capa recibe el formato GGML que mejor equilibra tamaño y fidelidad dentro de un presupuesto de disco dado.

El modelo base, Qwen4-35B-A3B, es un modelo de lenguaje de 35.037.607.040 parámetros totales (etiquetado A3B, lo que sugiere arquitectura de mezcla de expertos con aproximadamente 3 mil millones de parámetros activos por token) que además incorpora un codificador de visión y un drafter MTP para decodificación especulativa. La colección dondon ofrece cuatro checkpoints (IQ2_XXS, IQ2_XS, Q2_K_S y Q3_K_S) con tamaños que van de 7,99 GB a 15,98 GB, excluyendo la tabla Engram externa y los pesos MTP.

La relevancia de esta ficha es doble: por un lado, permite ejecutar un modelo de 35B con capacidades multimodales en hardware de consumo o en una sola GPU profesional; por otro, documenta con métricas de fidelidad (KL@10, EAR@10) y de rendimiento real (GPQA Diamond) el coste de bajar de precisión, algo poco habitual en el ecosistema de cuantizaciones GGUF. La licencia del modelo base es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), codificador de visión y drafter MTP; pesos en formato GGML/GGUF |
| Parámetros totales | 35.037.607.040 (35,04 B) |
| Parámetros activos | no disponible (la nomenclatura A3B sugiere ~3 B activos, dato no confirmado en la información disponible) |
| Longitud de contexto | 262.144 tokens (usada en la evaluación del autor; contexto máximo del modelo base no disponible) |
| Tipos de cuantización | IQ2_XXS, IQ2_XS, Q2_K_S, Q3_K_S (mixed-precision por capa); Engram externo en IQ4_NL, Q5_1, Q8_0, BF16; MTP en Q8_0 y BF16 |
| Idiomas soportados | no disponible (la evaluación menciona texto web en inglés y multilingüe, sin listado de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp y kaiLLM) |

Tamaños de los checkpoints (excluyendo Engram y MTP):

| Checkpoint | Descarga | Precisión por capa |
|---|---:|---|
| IQ2_XXS | 7,99 GB | heatmap por capa |
| IQ2_XS | 9,98 GB | heatmap por capa |
| Q2_K_S | 11,98 GB | heatmap por capa |
| Q3_K_S | 15,98 GB | heatmap por capa |

Componentes auxiliares: codificador de visión `Qwen4-35B-A3B-mmproj-BF16.gguf` (0,90 GB), drafter `mtp-Qwen4-35B-A3B-Q8_0.gguf` (2,01 GB) y tabla Engram compartida descargable por separado (IQ4_NL 11,52 GB, Q5_1 15,36 GB, Q8_0 21,76 GB, BF16 40,96 GB).

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura transformer con mezcla de expertos, tal como indica el sufijo A3B, e incorpora tres componentes adicionales que esta distribución replica como ficheros GGUF separados: un codificador de visión (mmproj) para entrada multimodal, un drafter MTP (multi-token prediction) que actúa como modelo especulativo para acelerar la decodificación, y una tabla n-gram por capas denominada Engram, que se mantiene externa al checkpoint y se carga mediante las variables `KAILLM_QWEN4_PLE` o el flag `--ple`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo original.

La innovación técnica de esta distribución es la asignación de precisión por capa: cada una de las capas 0–39 recibe un formato GGML distinto (de IQ2 a Q3 según el checkpoint) elegido según su presupuesto de tamaño, con escalas y capas densas ajustadas de extremo a extremo contra la referencia BF16. El autor documenta además dos releases paralelos: dondon (esta ficha) y chimachima (formato kaiPTQ, más preciso y rápido en inferencia por lotes a igual tamaño de fichero). Está anunciada una versión v2 con asignación de bits por capa mejorada.

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso, con un modo de esfuerzo de razonamiento configurable (`xhigh` en la evaluación publicada).
- Razonamiento científico y de posgrado: el checkpoint Q3_K_S alcanza 88,4 % en GPQA Diamond, dentro del ruido estadístico del BF16 (87,4 %).
- Codificación y matemáticas: los conjuntos de evaluación de fidelidad incluyen dominios de código y matemáticas, aunque no se publican puntuaciones específicas de HumanEval o GSM8K.
- Visión: entrada de imágenes mediante el codificador mmproj BF16, verificado de extremo a extremo en todos los checkpoints según el autor.
- Decodificación especulativa con MTP: aceleración de 1,22×–1,35× a lote 1 y de 1,03×–1,11× a lote 8 en kaiLLM.
- Soporte multilingüe: la evaluación de fidelidad incluye texto web en inglés y multilingüe, sin detalle de idiomas concretos.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere integración con infraestructura de inferencia tipo API.
- Tool calling y uso como agente: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en una sola GPU de consumo o profesional: el checkpoint IQ2_XXS (7,99 GB) o Q2_K_S (11,98 GB) cabe en tarjetas de 12–16 GB de VRAM, permitiendo ejecutar un modelo de 35B con visión en estaciones de trabajo modestas.
- Asistente de razonamiento científico local: con Q3_K_S (15,98 GB) se obtiene un 88,4 % en GPQA Diamond, adecuado para entornos con requisitos de privacidad donde no se puede enviar consultas a una API externa.
- Procesamiento de documentos largos: la ventana de 262.144 tokens permite analizar informes, expedientes o bases de código completas en una sola pasada, con caché KV en BF16.
- Servicio conversacional de bajo coste: el formato GGUF y la compatibilidad con llama.cpp permiten montar un endpoint de chat sobre CPU+GPU mixtas, con el checkpoint IQ2_XS (9,98 GB) como compromiso entre calidad y huella de memoria.
- Transcripción y análisis de imágenes en pipelines internos: el codificador mmproj BF16 añade descripción de imágenes y extracción de información visual a un flujo de texto ya existente.
- Inferencia por lotes en servidor: con kaiLLM y MTP K=3 se obtiene un 1,03×–1,11× de mejora a lote 8, útil para clasificación o generación masiva de contenido donde el throughput importa más que la latencia individual.
- Evaluación comparativa de cuantizaciones: la publicación de métricas KL@10 y EAR@10 por checkpoint permite a un equipo de MLOps elegir el punto de la frontera tamaño-fidelidad que mejor encaja con su presupuesto de memoria.

## Benchmarks y rendimiento

Evaluación retenida publicada por el autor (KL@10 y EAR@10 frente a BF16; GPQA Diamond con 396 muestras, contexto de 262.144 tokens, temperatura 1,0, top_p 0,95, top_k 20, MTP BF16 K=3):

| Checkpoint | GB (sin Engram ni MTP) | KL@10 ↓ | EAR@10 (%) ↑ | GPQA Diamond (%) ↑ |
|---|---:|---:|---:|---:|
| dondon IQ2_XXS | 7,99 | 0,3354 | 80,42 | 69,4 |
| dondon IQ2_XS | 9,98 | 0,2405 | 83,92 | 81,3 |
| dondon Q2_K_S | 11,98 | 0,1759 | 86,67 | 85,1 |
| dondon Q3_K_S | 15,98 | 0,0984 | 90,55 | 88,4 |
| chimachima IQ2_XXS | 7,98 | 0,2127 | 85,18 | 74,8 |
| chimachima IQ2_XS | 9,98 | 0,1586 | 87,62 | 79,8 |
| chimachima Q2_K_S | 11,98 | 0,1173 | 89,71 | 83,1 |
| chimachima Q3_K_S | 15,98 | 0,0754 | 92,04 | 87,6 |
| unsloth UD-IQ1_S | 9,27 (9,75 con MTP) | 0,3634 | 80,97 | 78,5 |
| unsloth UD-IQ2_XXS | 11,39 (11,88 con MTP) | 0,2524 | 84,69 | 83,8 |
| unsloth UD-Q2_K_XL | 15,67 (16,16 con MTP) | 0,1306 | 89,59 | 88,1 |
| unsloth UD-Q4_K_XL | 24,13 (24,72 con MTP) | 0,0684 | 93,37 | 88,9 |
| Qwen4-35B-A3B BF16 | 70,13 | — | — | 87,4 |

Notas del autor: el error estándar emparejado frente a BF16 en GPQA Diamond es de 1,4–2,6 puntos. IQ2_XXS queda claramente por debajo de BF16 (−17,9 puntos, EE 2,6) e IQ2_XS también (−6,1 puntos, EE 1,9); Q2_K_S (−2,3 puntos, EE 1,7) y Q3_K_S (+1,0 punto, EE 1,4) están dentro del ruido. Cambiar de Engram BF16 a Engram IQ4_NL altera KL@10 como máximo en 0,001–0,002.

Rendimiento en una NVIDIA RTX PRO 6000 Blackwell (96 GiB) con kaiLLM, caché KV BF16 y CUDA graphs, PP8192, mediana de 3 ejecuciones: MTP K=3 aporta 1,22×–1,35× de aceleración a lote 1 en todos los checkpoints y 1,03×–1,11× a lote 8 en chimachima; a lote 32/64 la configuración sin MTP es la más rápida.

## Requisitos de hardware

- VRAM estimada para inferencia: IQ2_XXS ~8 GB; IQ2_XS ~10 GB; Q2_K_S ~12 GB; Q3_K_S ~16 GB. Añadir 0,90 GB si se usa visión, 2,01 GB para el drafter MTP Q8_0 y entre 11,52 GB (Engram IQ4_NL) y 40,96 GB (Engram BF16) para la tabla Engram, que puede residir en RAM del sistema.
- GPU recomendadas: RTX 4090 (24 GB) para Q2_K_S o Q3_K_S con Engram en RAM; RTX 4080/4070 Ti Super (16 GB) para Q2_K_S; RTX 4060 Ti 16 GB o RTX 3060 12 GB para IQ2_XS; A100 40/80 GB, H100 o RTX PRO 6000 Blackwell para ejecución holgada con Engram en VRAM.
- Cabe en GPU de consumo: sí, todos los checkpoints en tarjetas de 12 GB o más, siempre que la tabla Engram se mantenga fuera de VRAM.
- Opciones de despliegue: llama.cpp (todos los checkpoints y MTP Q8_0) y kaiLLM (todos los checkpoints, con drafter MTP BF16 independiente y mejor rendimiento en inferencia por lotes). Compatibilidad con vLLM, Ollama o TGI: no disponible.
- Latencia y throughput: medidos únicamente en RTX PRO 6000 Blackwell con kaiLLM; no se publican cifras absolutas de tokens por segundo, solo los factores de aceleración de MTP indicados arriba.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / motor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dondon (esta ficha) | 35,04 B (MoE) | 262.144 tokens en evaluación | GGUF / llama.cpp, kaiLLM | Apache 2.0 | Hugging Face, 1.393 descargas |
| chimachima (mismo autor) | 35,04 B (MoE) | 262.144 tokens en evaluación | kaiPTQ / kaiLLM | Apache 2.0 | Hugging Face |
| Unsloth UD Qwen4-35B-A3B | 35,04 B (MoE) | no disponible | GGUF / llama.cpp | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B BF16 | 35,04 B (MoE) | no disponible | safetensors | Apache 2.0 | Hugging Face |

Frente a Unsloth UD, dondon ocupa menos disco a igualdad de fidelidad en varios puntos de la curva: Q2_K_S (11,98 GB, KL@10 0,1759) supera en fidelidad a UD-IQ2_XXS (11,39 GB, KL@10 0,2524) con un tamaño casi idéntico, y Q3_K_S (15,98 GB, KL@10 0,0984) mejora a UD-Q2_K_XL (15,67 GB, KL@10 0,1306). Frente a chimachima, dondon es peor en KL@10 (36,6 % peor en IQ2_XXS, 23,4 % peor en Q3_K_S) pero funciona en llama.cpp además de en kaiLLM.

## Limitaciones y advertencias

- Las cuantizaciones IQ2_XXS e IQ2_XS degradan el razonamiento de forma medible: −17,9 y −6,1 puntos en GPQA Diamond frente a BF16, respectivamente. No son adecuadas para tareas que exijan precisión científica o matemática.
- El checkpoint IQ2_XXS no se recomienda como sustituto de BF16 en producción; el propio autor lo sitúa claramente por debajo en la evaluación emparejada.
- La tabla Engram debe descargarse por separado y no está incluida en los tamaños anunciados de los checkpoints; olvidarla o cargarla mal impide el funcionamiento correcto.
- El rendimiento medido corresponde a kaiLLM sobre RTX PRO 6000 Blackwell; no hay datos de throughput en llama.cpp ni en otras GPU, por lo que las cifras de velocidad no son extrapolables.
- Sesgos conocidos del modelo base: no disponible en la información proporcionada.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no cuantificado en la información disponible.
- Idiomas soportados: no se detalla la lista; la evaluación solo distingue inglés y texto multilingüe genérico.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y de la tabla Engram de terceros (Unsloth) antes de redistribuir.
- El autor advierte explícitamente de que sus números deben comprobarse de forma independiente antes de confiar en ellos.
- Está anunciada una versión v2 con mejor asignación de bits; los checkpoints actuales pueden quedar obsoletos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kaitchup/Qwen4-35B-A3B-dondon-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Versión chimachima (kaiPTQ): https://huggingface.co/kaitchup/Qwen4-35B-A3B-chimachima-kaiPTQ
- Tabla Engram (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/main/engram
- Motor kaiLLM: https://github.com/the-kaitchup/kaiLLM
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Newsletter del autor: https://kaitchup.substack.com/subscribe
- Apoyo al autor: https://buymeacoffee.com/kaitchup
- Papers citados en las etiquetas: arXiv:2505.22988, arXiv:2406.11235
