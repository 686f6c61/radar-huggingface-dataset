# mikelou/Qwen4-35B-A3B-PES

## Resumen

Qwen4-35B-A3B-PES es una cuantización jerárquica del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario mikelou. El objetivo declarado es permitir ejecutar un modelo MoE de 35.000 millones de parámetros totales en un Mac con Apple Silicon disponiendo de solo 4 a 8 GB de memoria para los pesos, mediante un esquema denominado HiRound (hierarchical rounding) que almacena cada experto en cuatro partes de precisión decreciente.

El artefacto es relevante porque documenta una estrategia distinta de la cuantización clásica en GGUF: en lugar de comprimir linealmente cada peso, descompone cada experto en niveles, mantiene en RAM las partes más útiles, lee del SSD las restantes cuando el coste temporal lo justifica y descarta las de menor impacto. El autor reporta entre 39,6 y 55,6 tokens por segundo con 5 a 8 GB de memoria reservada para el modelo.

La advertencia principal es que los ficheros solo funcionan con el programa `pes`, que el autor indica que no está abierto al público, por lo que actualmente los pesos se pueden descargar pero no ejecutar. Además, no se detalla la arquitectura interna del modelo base, el número de parámetros activos ni la longitud de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) heredada del modelo base Qwen4-35B-A3B; detalle interno no disponible |
| Parametros totales | 35.000 millones (según el identificador del modelo base) |
| Parametros activos | no disponible (el sufijo A3B del modelo base sugiere 3.000 millones activos, pero la informacion disponible no lo confirma) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | HiRound (hierarchical rounding), basado en SignRound; cuantizacion de 4,5 bpw para la tabla PLE; ajuste configurable con `--quality` (4 GB, `--quality 90`, 5, 6, 7 y 8 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato propietario del programa `pes`; no compatible con llama.cpp, MLX ni Transformers |
| Tamano del repositorio | 36,7 GB |
| Pipeline | text-generation |
| Modelo base | Qwen/Qwen4-35B-A3B (relación: quantized) |
| Descargas / likes | 578 descargas, 2 likes (a 31 de diciembre de 2026) |
| Fecha de creacion | 28 de diciembre de 2026 |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura del modelo base Qwen4-35B-A3B más allá de asignarle la etiqueta MoE. Este repositorio no entrena ningún modelo: publica una representación comprimida de los pesos. El esquema HiRound almacena cada experto en cuatro partes, y cada parte divide en tamaños progresivamente más finos los de la anterior. Se apoya en SignRound (referenciado en la model card mediante el enlace al artículo de Findings EMNLP 2024) y funciona con el programa `pes`.

El mecanismo de ejecución combina tres decisiones: qué partes de cada experto residen en memoria, qué partes se leen en streaming desde el SSD y qué partes se omiten por aportar poco a la salida. El autor describe además el uso de MTP (multi-token prediction) en todos los programas comparados. Para medir la calidad se usa la coincidencia del siguiente token con el modelo original en BF16, no una puntuación de benchmark. Se menciona el uso de una tabla PLE almacenada en disco a 4,5 bpw, redondeada inicialmente por Unsloth y sustituida por una versión propia de igual tamaño y formato; con ella y 6 GB de memoria se obtiene un 90,2 % de coincidencia, frente al 90,3 % de la tabla original en BF16.

## Capacidades

- Generación de texto (pipeline declarado como text-generation).
- Ejecución local en macOS sobre Apple Silicon con 4 a 8 GB de memoria asignada al modelo.
- Lectura en streaming de expertos desde SSD, con la caché de ficheros de macOS desactivada para esas lecturas.
- Ajuste de compromiso velocidad/calidad mediante `--quality`, desde el ajuste por defecto (objetivo 90 %, que alcanza 89,0–89,9 % con 5–8 GB y 85,5 % con 4 GB) hasta `--quality 90` (89,0 % con 4 GB y 24,5 tokens por segundo).
- Predicción multi-token (MTP) soportada por el entorno de ejecución comparado.
- No se documentan capacidades de tool calling, razonamiento en pasos múltiples, visión, audio ni modo de pensamiento en la información disponible.
- No se documenta el soporte multilingüe.

## Casos de uso

- Despliegue local en Mac mini M4 de 16 GB: con 4 GB dedicados al modelo se reportan 47,5 tokens por segundo a un 85,5 % de coincidencia con el siguiente token del modelo original, lo que permite demos interactivas de generación en un equipo de escritorio sin GPU dedicada.
- Experimentación con el modelo Qwen4-35B-A3B completo en hardware de gama media: en lugar de usar una cuantización Q3_K_XL o Q4_K_M en llama.cpp, se puede recurrir a HiRound para reducir la huella en memoria a 5–8 GB manteniendo un 89–90 % de coincidencia.
- Evaluación de cuantizaciones basadas en expertos: los ficheros sirven como referencia para reproducir las mediciones del autor (coincidencia de siguiente token frente a bpw en recetas de Unsloth Dynamic y llama-quantize).
- Benchmarking de motores de inferencia en Apple Silicon: la model card proporciona cifras comparables entre `pes`, Strata 0.2.44, llama.cpp b13759 y oMLX 0.8.9 con el mismo Mac, lo que permite medir el impacto del streaming desde disco.
- Investigación sobre cuantización de modelos MoE: el esquema HiRound, derivado de SignRound, es un objeto de estudio para casos donde el almacenamiento en SSD es más barato que la memoria unificada.
- Prototipado en entornos con almacenamiento rápido: el autor mide con un SSD de aproximadamente 2 GB/s, por lo que este tipo de despliegue encaja en equipos con discos de alto rendimiento y no en HDD.
- Referencia histórica de calidad: las tablas de la model card vinculan el porcentaje de coincidencia con el número de bits por peso (de 71,5 % a 2,10 bpw hasta 92,0 % a 5,50 bpw en la receta de Unsloth), útil para calibrar expectativas al elegir otra cuantización.

## Benchmarks y rendimiento

Las cifras publicadas son mediciones de velocidad y de coincidencia del siguiente token con el modelo original en BF16, no benchmarks de tareas estándar. Entorno: Mac mini M4 con 16 GB, macOS 15.3.1, SSD propio de unos 2 GB/s. Las velocidades son medias de todas las respuestas a ocho preguntas (seis de texto y dos de código) con respuestas de 256 tokens.

| Memoria para el modelo | 4 GB | 4 GB, `--quality 90` | 5 GB | 6 GB | 7 GB | 8 GB |
|---|---|---|---|---|---|---|
| *Tokens por segundo (media)* | | | | | | |
| pes | 47,5 | 24,5 | 39,6 | 46,4 | 52,3 | 55,6 |
| pes, solo codigo | 61,3 | 29,7 | 50,8 | 57,0 | 59,3 | 62,9 |
| Strata 0.2.44 | – | – | – | 7,9 | 10,2 | 11,8 |
| llama.cpp b13759 | – | – | – | 6,6 | 7,5 | 8,5 |
| oMLX 0.8.9 | – | – | – | 8,1 | 8,8 | 10,0 |
| *Mismo siguiente token que el original* | | | | | | |
| pes | 85,5 % | 89,0 % | 89,0 % | 89,7 % | 89,9 % | 89,6 % |
| Strata 0.2.44 | – | – | – | 89,8 % | 89,8 % | 89,8 % |
| llama.cpp b13759 (4 textos) | – | – | – | 89,6 % | 89,6 % | 89,6 % |
| oMLX 0.8.9 (4 textos) | – | – | – | 86,4 % | 86,4 % | 86,4 % |
| *GB realmente usados* | | | | | | |
| pes | 3,7 | 3,7 | 4,7 | 5,7 | 6,7 | 7,7 |
| Strata 0.2.44 | – | – | – | 6,0 | 7,0 | 8,1 |
| llama.cpp b13759 | – | – | – | 6,4 | 7,1 | 8,8 |
| oMLX 0.8.9 | – | – | – | 6,1 | 7,1 | 8,1 |

Notas del autor: la coincidencia en el ajuste por defecto de `pes` y en Strata se midió sobre 16 textos de 1.024 tokens; el resto de ajustes de `pes`, sobre cuatro (sus valores se corrigen a la baja entre 0,3 y 0,9 puntos). Con 6 GB de memoria, las respuestas individuales alcanzaron entre 36 y 66 tokens por segundo. En código, `pes` es un 17–39 % más rápido que en texto. macOS mantuvo otros 4–5,5 GB de ficheros de oMLX en RAM libre, no contabilizados.

Otros datos de la model card: en la receta Unsloth Dynamic, la coincidencia con el original es del 71,5 % a 2,10 bpw (IQ1_S), 78,8 % a 2,59 bpw (IQ2_XXS), 84,8 % a 3,32 bpw (IQ2_M), 89,2 % a 4,30 bpw (Q3_K_XL), 91,9 % a 5,25 bpw (Q4_K_M) y 92,0 % a 5,50 bpw (Q4_K_XL); con llama-quantize, 62,6 % a 2,95 bpw (Q2_K), 72,7 % a 3,84 bpw (Q3_K_M), 88,2 % a 4,86 bpw (Q4_K_M) y 91,1 % a 5,69 bpw (Q5_K_M). No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para el modelo: 3,7 GB con el ajuste de 4 GB, 4,7 GB con 5 GB, 5,7 GB con 6 GB, 6,7 GB con 7 GB y 7,7 GB con 8 GB (mediciones reales del autor).
- Plataforma probada: Apple Silicon, en concreto Mac mini M4 con 16 GB y macOS 15.3.1. No se documenta soporte en GPU NVIDIA o AMD.
- Memoria del sistema: además de los 4–8 GB del modelo, macOS mantiene otras reservas de caché de ficheros; en las mediciones de oMLX llegó a retener 4–5,5 GB adicionales.
- Almacenamiento: las partes de expertos no residentes se leen del SSD; el entorno medido dispone de un SSD de unos 2 GB/s. El repositorio ocupa 36,7 GB.
- Motores de despliegue: únicamente `pes`, cuyo acceso público no está disponible. Los ficheros no son compatibles con llama.cpp, MLX ni Transformers. Como alternativas funcionales se citan Strata 0.2.44, llama.cpp b13759 y oMLX 0.8.9, cada uno con sus propios ficheros cuantizados.
- Latencia y rendimiento: entre 36 y 66 tokens por segundo por respuesta individual con 6 GB, y medias de 39,6 a 55,6 tokens por segundo con 5–8 GB; con 4 GB, 47,5 tokens por segundo.

## Comparativa con modelos similares

La comparación disponible se refiere a motores de inferencia y a cuantizaciones del mismo modelo base, no a modelos distintos.

| Opcion | Memoria | Tokens/s (6 GB) | Coincidencia (6 GB) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-PES (HiRound) | 4–8 GB | 46,4 (6 GB); 47,5 (4 GB) | 89,7 % | Apache 2.0 | Pesos descargables; ejecucion no publica (`pes`) |
| Qwen4-35B-A3B en Strata 0.2.44 (GSQ-RCO Q3_K_XL) | 6–8 GB | 7,9 | 89,8 % | Modelo base Apache 2.0; licencia de Strata no disponible | Publica (GitHub) |
| Qwen4-35B-A3B en llama.cpp b13759 (GGUF Q3_K_XL) | 6–8 GB | 6,6 | 89,6 % | MIT para llama.cpp; modelo base Apache 2.0 | Publica (GitHub) |
| Qwen4-35B-A3B en oMLX 0.8.9 (oQ3e-mtp) | 6–8 GB | 8,1 | 86,4 % | no disponible | Publica (GitHub) |

No hay datos comparativos frente a modelos de otros fabricantes con el mismo tamaño, porque la información disponible no los incluye.

## Limitaciones y advertencias

- El formato solo lo interpreta el programa `pes`, que el autor declara no público: los pesos se pueden descargar pero no ejecutar. No hay alternativa de uso con llama.cpp, MLX ni Transformers.
- No se documentan la arquitectura interna del modelo base, el número de parámetros activos, la longitud de contexto ni los idiomas soportados.
- La métrica de calidad es la coincidencia del siguiente token con el modelo original en BF16, no evaluaciones en tareas; no permite estimar directamente el rendimiento en razonamiento, código o matemáticas.
- Las medias de velocidad se calcularon sobre ocho preguntas (256 tokens por respuesta) con MTP activado y un SSD de ~2 GB/s; discos más lentos penalizarán el streaming de expertos.
- Parte de las mediciones de `pes` se hicieron sobre cuatro textos en lugar de dieciséis, con una corrección estimada de 0,3 a 0,9 puntos; son datos autoinformados por el autor.
- La coincidencia cae al 85,5 % en el ajuste de 4 GB por defecto; si la calidad es prioritaria, el ajuste `--quality 90` reduce la velocidad a 24,5 tokens por segundo.
- La cuantización de punta a punta (coincidencia en tres métodos de cuantización) no está disponible en el benchmark de referencia; el rendimiento de tareas reales no se ha publicado.
- Licencia Apache 2.0 declarada para el repositorio, pero sujeta a las condiciones de modelo base Qwen4-35B-A3B, cuyas condiciones no aparecen detalladas en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/mikelou/Qwen4-35B-A3B-PES
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Articulo de SignRound (Findings EMNLP 2024): https://aclanthology.org/2024.findings-emnlp.662/
- Strata: https://github.com/Niko1221/Strata
- llama.cpp: https://github.com/ggml-org/llama.cpp
- oMLX: https://github.com/jundot/omlx
- Graficas de resultados: https://huggingface.co/mikelou/Qwen4-35B-A3B-HiRound/resolve/main/results.png
- Graficas de resultados (tema oscuro): https://huggingface.co/mikelou/Qwen4-35B-A3B-HiRound/resolve/main/results_dark.png
- Grafica de cuantizaciones: https://huggingface.co/mikelou/Qwen4-35B-A3B-HiRound/resolve/main/quants.png
- Grafica de cuantizaciones (tema oscuro): https://huggingface.co/mikelou/Qwen4-35B-A3B-HiRound/resolve/main/quants_dark.png
