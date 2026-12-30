# EduardGM/lexical-mhc2-cross-splinekan-v4-minigolfo-s101

## Resumen

Lexical mHC2 Cross-SplineKAN v4 (`v4_fusion_mhc2`, checkpoint `s101`) es un modelo de lenguaje causal de autoría independiente (usuario EduardGM de Hugging Face) entrenado desde cero sobre el corpus «Parámetro Minigolfo» (`rubenfb23/parametro-golfo-train`), con foco en lenguas iberorromances y vasca: castellano, catalán, gallego y euskera. El repositorio publica cinco checkpoints intermedios y finales (`ck_010` a `ck_100`) que permiten reproducir la curva de aprendizaje, con un presupuesto estricto de 3 × 10¹⁷ FLOPs.

El modelo combina una pila transformer de 12 bloques con dos innovaciones propias: un transporte residual de doble corriente `mHC2` basado en matrices 2×2 doblemente estocásticas y una capa Cross-SplineKAN con 30.336 splines cuadráticas C¹, además de un módulo de memoria léxica compacta con copia causal intradocumento. Suma 106,3 millones de parámetros totales, de los cuales 79,0 millones son activos por token, y opera con una longitud de contexto de 1.000 tokens.

Su relevancia es experimental y metodológica: es un caso de estudio reproducible de entrenamiento de un LM multilingüe de escala ~100 M con arquitecturas alternativas a la FFN clásica, completamente auditable (semilla, revisión del dataset, cómputo exacto) y publicado con licencia MIT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal de 12 bloques con `mHC2` (`StreamRead`), Cross-SplineKAN, atención con prior local rotatorio y memoria léxica compacta + copia causal |
| Parámetros totales | 106.280.287 |
| Parámetros activos | 79.018.303 por token (arquitectura con módulos no activos en cada paso; no es MoE clásico) |
| Longitud de contexto | 1.000 tokens (contexto de entrenamiento) |
| Tipos de cuantización | No disponible (el repositorio publica pesos en safetensors; no se documentan variantes GGUF o cuantizadas) |
| Idiomas soportados | Castellano (es), catalán (ca), gallego (gl), euskera (eu) |
| Licencia | MIT |
| Formato de pesos | safetensors (verificado con `SHA256SUMS`) |

Otras especificaciones del entrenamiento: dimensión del modelo 704, 11 cabezas de atención de 64 dimensiones, FFN de 2.528 unidades, 7.812 pasos con lote de 64 y contexto de 1.000 (499.968.000 tokens, 2,9963 × 10¹⁷ FLOPs, 99,88 % del límite), entrenado en una NVIDIA H200 SXM5 de 141 GB en 39,9 minutos con un pico de 74,23 GiB de VRAM y 208.779 tok/s. Optimizador Headwise-64 QKV NorMuon (`NS=3`, normalización de varianza por filas y *cautious decay*) combinado con AdamW, `betas=(0.8, 0.999)` en el módulo de lectura.

## Arquitectura y entrenamiento

La arquitectura `lexical_mhc2_cross_splinekan` se aparta de la FFN estándar. En primer lugar, `mHC2` (`StreamRead`) sustituye la conexión residual convencional por un transporte de dos corrientes mediante matrices 2×2 exactamente doblemente estocásticas, lo que impone conservación de masa en la suma residual. En segundo lugar, la Cross-SplineKAN (`cross_spline`) integra 30.336 splines cuadráticas C¹ con nudos en 0, ±0,6 y ±1,5 en FP32, inicializadas con un prior par `z²/√2`, y un producto cruzado temporal filtrado por delimitador EOS.

La atención incorpora un prior local rotatorio mediante una convolución causal de tres pasos con máscara EOS, desplazamientos locales en espacio rotado (compatible al 100 % con `scaled_dot_product_attention(..., is_causal=True)`), QK-Norm, *value residuals* y una puerta sigmoide por cabeza. Sobre ese bloque se añade memoria léxica compacta: un banco comprimido de `bigram + prev + older` sin colisiones en unigramas previos, con puerta sigmoide, un spline residual `kan_read` de 7 nudos antes del `readout` y un puntero de copia causal intradocumento de 2 cabezas con sufijos exactos `r = 1..3`, caché empírica de continuaciones y un spline `delta3` de evidencia.

El entrenamiento se realizó desde cero, sin inicializar desde pesos preentrenados, sobre las primeras 500.000 filas del corpus `parametro-golfo-train` (revisión `afaac338583a34e7437504a26f2bfb12f7424285`), con semilla 101. La model card no documenta fases de RLHF, DPO ni ajuste por instrucciones: se trata de un modelo base preentrenado sobre texto. Los cinco checkpoints se evalúan con `evals/bpb_heldout` v1.2 y `prefix_token_id=1`.

## Capacidades

- Modelado de lenguaje causal y generación de texto en castellano, catalán, gallego y euskera.
- Ponderación de idiomas en el entrenamiento y la evaluación: 40 % castellano, 20 % catalán, 20 % gallego y 20 % euskera.
- Soporte explícito de copia de contexto a corta distancia y entre segmentos delimitados por EOS: puntero de copia causal intradocumento de 2 cabezas con sufijos exactos de longitud 1 a 3.
- Memoria léxica con continuaciones cacheadas (caché empírica) y banco de `bigram + prev + older`.
- Capacidad de rellenado y continuación condicionada por prefijo con ventana de 1.000 tokens.
- Entrenado sin ajuste por instrucciones: no consta soporte de *chat*, ni de *tool calling* o *function calling*, ni de razonamiento multi-paso, ni capacidades de visión o audio.
- No se documenta modo *thinking* ni etiquetas think.

## Casos de uso

- Modelado y puntuación probabilística de texto (perplejidad/BPB) en las cuatro lenguas del ámbito: sirve para comparar tokenizadores, datasets o variantes de arquitectura con una métrica homogénea, dado que el autor publica la curva de BPB por checkpoint y por idioma.
- Prototipado de investigación en arquitecturas alternativas a la FFN: es un caso reproducible y auditable de sustitución de MLP por SplineKAN y de residual por transporte doblemente estocástico, con semilla, revisión del dataset y conteo de FLOPs explícitos.
- Autocompletado y continuación de documentos cortos: con 1.000 tokens de ventana encaja en tareas de generación de párrafos, resúmenes cortos y reescritura de frases dentro de un documento de longitud moderada.
- Normalización y coherencia léxica multilingüe: los mecanismos de copia y memoria léxica están diseñados para reproducir nombres propios, entidades y terminología técnica presente en el contexto, útil en glosarios y transcripciones.
- Evaluación de técnicas de entrenamiento con presupuesto de cómputo fijo: el modelo encaja como referencia para experimentos que deban mantenerse por debajo de 3 × 10¹⁷ FLOPs en una única GPU.
- Educación y demostración técnica: los cinco checkpoints permiten mostrar en clase o en un blog cómo evoluciona la pérdida con 50, 125, 250, 375 y 500 millones de tokens sin necesidad de reentrenar.
- Generación de texto de bajo coste en entornos con una sola GPU de gama alta: al requerir ~75 GiB de VRAM en entrenamiento y ser mucho menor en inferencia, es viable para pruebas internas con una A100/H100 compartida.

## Benchmarks y rendimiento

Resultados oficiales de BPB (bits por byte) en `evals/bpb_heldout` v1.2, `prefix_token_id=1`, con BPB ponderado según 40 % ES, 20 % CA, 20 % GL y 20 % EU:

| Corte | Paso | Tokens | ES | CA | GL | EU | BPB ponderado |
|---|---:|---:|---:|---:|---:|---:|---:|
| `ck_010` (10 %) | 782 | 50,05 M | 1,1496 | 1,2955 | 1,3497 | 1,4961 | 1,2881 |
| `ck_025` (25 %) | 1.955 | 125,12 M | 1,0686 | 1,2041 | 1,2587 | 1,3930 | 1,1986 |
| `ck_050` (50 %) | 3.910 | 250,24 M | 1,0217 | 1,1406 | 1,1992 | 1,3213 | 1,1409 |
| `ck_075` (75 %) | 5.866 | 375,42 M | 0,9699 | 1,0816 | 1,1380 | 1,2498 | 1,0818 |
| `ck_100` (100 %) | 7.812 | 499,97 M | 0,9257 | 1,0273 | 1,0834 | 1,1836 | 1,0291 |

Comparación declarada por el autor: el `ck_100` obtiene 1,0291 de BPB ponderado, un 11,95 % (−0,1396 BPB) mejor que el baseline GPT-98M (1,1688) y −0,0038 BPB respecto a `kan_v3` (1,0330). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- El entrenamiento consumió hasta 74,23 GiB de VRAM en una NVIDIA H200 SXM5 de 141 GB en 39,9 minutos; ese dato corresponde al pico en FP32 para los splines y al estado completo del optimizador.
- Inferencia: el repositorio ocupa 2,1 GB, coherente con pesos FP32 de 106,3 M de parámetros empaquetados en varios checkpoints. Se estima aproximadamente 0,4 GB de pesos en FP32 por checkpoint; la VRAM de trabajo depende del lote y de la ventana de 1.000 tokens y es reducida (del orden de 1-3 GB con lotes pequeños en BF16/FP32).
- Con estas cifras, el modelo cabe en cualquier GPU de consumo actual (RTX 3060 12 GB, RTX 4090, etc.) y en Apple Silicon vía MPS, para inferencia.
- Opciones de despliegue: la carga documentada es de Hugging Face `transformers` con `AutoModelForCausalLM.from_pretrained(..., trust_remote_code=True)` y `subfolder="s101/ck_100"`. No se documentan conversiones a GGUF, integraciones en vLLM, TGI, Ollama ni llama.cpp.
- Latencia y throughput: durante el entrenamiento se registró un rendimiento de 208.779 tok/s con lote 64 y contexto 1.000 en H200; no se publican mediciones de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Rendimiento publicado | Disponibilidad |
|---|---|---|---|---|---|
| Lexical mHC2 Cross-SplineKAN v4 `s101` (este) | 106,28 M totales / 79,02 M activos | 1.000 | MIT | BPB ponderado 1,0291 (heldout multilingüe propio) | Hugging Face, 5 checkpoints, safetensors |
| Baseline GPT-98M (referencia del autor) | ~98 M | No disponible | No disponible | BPB ponderado 1,1688 | No disponible |
| `kan_v3` (versión anterior del autor) | ~128 M (este v4 tiene −21,8 M respecto a él) | No disponible | No disponible | BPB ponderado 1,0330 | No disponible |
| Modelos ~100 M de la familia Qwen3 / Llama 3.2 1B | 0,6-1,2 B | 8K-128K | Apache 2.0 / Llama | No comparable (evaluaciones LLM estándar, no BPB del corpus Parámetro Minigolfo) | Hugging Face |

La comparación es limitada: el único punto de referencia publicado por el autor es el BPB sobre un corpus propio, no comparable con evaluaciones estándar de modelos abiertos de tamaños similares.

## Limitaciones y advertencias

- Es un modelo base preentrenado, no ajustado por instrucciones: no se espera buen comportamiento en tareas conversacionales, de preguntas y respuestas formales ni de seguimiento de instrucciones sin un ajuste posterior.
- La ventana de contexto es de 1.000 tokens, muy por debajo de los 8K-128K habituales en modelos contemporáneos; las tareas con contexto largo quedan fuera de alcance.
- El entrenamiento cubre ~500 millones de tokens, un volumen pequeño: el conocimiento factual será limitado y el riesgo de alucinación en preguntas abiertas es elevado.
- La distribución de idiomas está fijada en 40 % ES y 20 % cada uno de CA, GL y EU, lo que sesga el modelo hacia el corpus Parámetro Minigolfo; el desempeño fuera de ese dominio no está medido.
- La evaluación se basa en un único benchmark propio (BPB heldout v1.2) con `prefix_token_id=1`; no hay evaluación en MMLU, HumanEval, GSM8K ni en tareas de razonamiento o generación, por lo que las capacidades declaradas fuera del modelado de lenguaje no están validadas.
- El registro central de glifos (30.336 splines en FP32) y el uso de `trust_remote_code=True` implican ejecutar código del propio repositorio; conviene auditar el archivo remoto antes de producir.
- Se recomienda fijar la revisión del repositorio y comprobar `SHA256SUMS` (el autor lo indica como verificación oficial) al cargar pesos.
- Licencia MIT: permite uso comercial con atribución y sin garantías; no hay restricciones de campo de uso documentadas, pero tampoco garantías de idoneidad para producción.
- El modelo es de reciente publicación (creado en diciembre de 2026, 0 descargas y 0 likes), por lo que no existe comunidad de usuarios ni informes independientes de comportamiento.
- Las convenciones de generación (token de relleno, filtros, parada) no están documentadas más allá de `prefix_token_id=1` en la evaluación; hay que verificarlas en el tokenizador antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/EduardGM/lexical-mhc2-cross-splinekan-v4-minigolfo-s101
- Corpus de entrenamiento: https://huggingface.co/datasets/rubenfb23/parametro-golfo-train (revisión `afaac338583a34e7437504a26f2bfb12f7424285`)
- No se han facilitado en la información disponible enlaces a papers, blogs, repositorios de código, demos o repositorios de cuantizaciones adicionales.
