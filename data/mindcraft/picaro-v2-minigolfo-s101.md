# Mindcraft/picaro-v2-minigolfo-s101

## Resumen

picaro-v2-minigolfo-s101 es un modelo de lenguaje de tipo mezcla de expertos (MoE) de grano fino desarrollado por Mindcraft dentro del proyecto Parámetro Golfo. Con 197.486.288 parámetros totales y 48.069.776 activos, está entrenado sobre un prefijo de 1.000 millones de tokens del dataset `rubenfb23/parametro-golfo-train`, con un presupuesto de cómputo de 6ND = 2,884e+17 FLOPs. Según la model card, alcanza 0,9665 BPB en `max_length=1000` y ya lograba 0,9900 BPB en el checkpoint intermedio ck_075.

El modelo destaca por combinar varias innovaciones arquitectónicas poco habituales en modelos de este tamaño: MoE-16 en las 12 capas con balanceo dual (bias más auxiliar), memoria léxica canónica de 4 tablas coprimas, capas Spline-KAN C1 de 7 nudos, un lector ROSA en la capa 0, salida adaptativa de 8 ramas y el optimizador NorMuon V4. Su relevancia actual reside en ser una demostración reproducible de que las técnicas de eficiencia y especialización arquitectónica permiten superar la barrera de 1,0000 BPB en modelos compactos.

Está orientado a español, catalán, gallego y euskera según las etiquetas del repositorio, aunque la model card no detalla la composición lingüística del entrenamiento ni resultados de evaluación por idioma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE de grano fino, 12 capas con MoE-16, Spline-KAN C1 de 7 nudos, lector ROSA en capa 0 y salida adaptativa de 8 ramas |
| Parametros totales | 197.486.288 |
| Parametros activos | 48.069.776 |
| Longitud de contexto | max_length=1000 (según la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | español, catalán, gallego y euskera (según etiquetas del repositorio) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE alimentada por rutado de 16 expertos en cada una de las 12 capas, con mecanismo de balanceo dual basado en bias más término auxiliar. A esto se suman varias piezas diseñadas para mejorar la representación con pocos parámetros activos: una memoria léxica canónica de 4 tablas coprimas, capas Spline-KAN C1 con 7 nudos como aproximador de funciones no lineales, un lector ROSA en la capa 0 para el procesamiento inicial de tokens, y una cabeza de salida adaptativa de 8 ramas. El entrenamiento utilizó NorMuon V4 como optimizador.

El cómputo total reportado es 6ND = 2,884e+17 FLOPs, con operaciones causales medidas de 2,930e+17 (por debajo del límite de 3,0e+17). El entrenamiento se realizó sobre un prefijo de 1.000.000.000 tokens del dataset público `rubenfb23/parametro-golfo-train` (commit `afaac338583a34e7437504a26f2bfb12f7424285`). No se indica en la model card la composición del dataset por idioma, ni si se aplicaron fases de RLHF, DPO o ajuste fino supervisado.

## Capacidades

- Generación de texto en modelos de tamaño compacto con activación reducida (48 millones de parámetros activos).
- Soporte potencial multilingüe en español, catalán, gallego y euskera, según las etiquetas del repositorio (la model card no aporta evaluación específica por idioma).
- Optimización fuerte de perplejidad a contexto máximo de 1000 tokens, con 0,9665 BPB a `max_length=1000` según el autor.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento con etiquetas think.
- No se documenta explícitamente soporte para decodificación especulativa ni atención lineal.

## Casos de uso

- Completado y generación de texto en textos cortos en español o lenguas ibéricas: el límite de 1000 tokens y el BPB de 0,9665 lo hacen adecuado para fragmentos breves como resúmenes, descripciones de productos o generación de titulares.
- Experimentación en investigación sobre técnicas de eficiencia: ideal como base para reproducir los resultados de Parámetro Golfo (MoE-16, Spline-KAN, NorMuon V4) y comparar variantes arquitectónicas.
- Ajuste fino específico de dominio con bajos requisitos de VRAM: con 48 millones de parámetros activos, es viable hacer fine-tuning en GPU de consumo para tareas de generación restringida.
- Evaluación de lenguajes minoritarios: pese a no haber benchmarks por idioma, las etiquetas de catalán, gallego y euskera permiten emplearlo como punto de partida en experimentos de NLP para lenguas peninsulares con presupuesto computacional reducido.
- Prototipado docente: su tamaño (197M totales) y la combinación de técnicas exóticas lo convierten en un caso didáctico para explicar MoE, KAN y nuevos optimizadores a estudiantes de máster.
- Inferencia local en dispositivos modestos: con cuantización a 4 o 8 bits podría ejecutarse en CPU o GPU con poca VRAM, aunque el autor no proporciona cifras oficiales.
- Pipeline de generación de datos sintéticos a bajo coste: la baja activación por token lo hace viable para generar corpus cortos y filtrar ejemplos en tareas de destilación.

## Benchmarks y rendimiento

La model card únicamente reporta el resultado de perplejidad en formato Bits Per Byte:

| Benchmark | Resultado | Contexto |
|---|---|---|
| BPB (max_length=1000) | 0,9665 | Modelo final |
| BPB (checkpoint ck_075) | 0,9900 | Checkpoint intermedio |
| FLOPs de entrenamiento | 6ND = 2,884e+17 (causal medido: 2,930e+17) | — |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K y similares) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia, un modelo de 197 millones de parámetros en FP32 ocuparía aproximadamente 790 MB de pesos; en FP16 en torno a 395 MB; en 8 bits unos 200 MB; y en 4 bits alrededor de 100 MB, sin contar el coste del kernel MoE y estructuras auxiliares.
- GPU recomendadas: no disponibles. Por tamaño, cualquier GPU consumer moderna puede ejecutarlo; en el caso de un encoder/decoder con MoE-16, el peso de los expertos totales (197M) marca el requisito real de memoria.
- Cabe en GPU consumer: previsiblemente sí en RTX 3060 en adelante o inferiores con cuantización, aunque no hay confirmación del autor.
- Opciones de despliegue: no disponibles oficialmente. Al publicarse solo en safetensors, no hay pesos GGUF listos para llama.cpp u Ollama; sería necesario convertirlos, y no está garantizado que la arquitectura personalizada (Spline-KAN, ROSA, salida adaptativa) tenga soporte en vLLM, TGI o llama.cpp.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mindcraft/picaro-v2-minigolfo-s101 | 197.486.288 | 48.069.776 | 1000 (max_length) | apache-2.0 | safetensors en Hugging Face |
| No disponible | — | — | — | — | — |

No se han identificado en la información proporcionada modelos comparables de la misma categoría (MoE pequeño orientado a lenguas ibéricas). Cualquier comparación con alternativas como SmolLM, Pythia o Qwen pequeños carecería de base porque la model card no publica métricas comparables (BPB con la misma configuración ni benchmarks estándar).

## Limitaciones y advertencias

- El proyecto forma parte del experimento "Parámetro Golfo" con arquitectura no estándar (Spline-KAN, ROSA, salida de 8 ramas, NorMuon V4). El soporte en frameworks de inferencia populares (llama.cpp, vLLM, TGI) no está garantizado, y la conversión a GGUF puede requerir implementación a medida.
- La model card no documenta evaluación de sesgos, seguridad ni alucinación.
- El contexto está limitado a `max_length=1000` tokens, lo cual excluye casos de uso que requieran ventanas más amplias.
- Aunque las etiquetas incluyen español, catalán, gallego y euskera, el dataset es un prefijo de 1.000 millones de tokens y no se detalla el reparto lingüístico; la calidad en gallego y euskera podría ser limitada.
- No hay evidencia de fases de alineación (RLHF, DPO o SFT) ni de filtrado de datos; el riesgo de generar contenido inapropiado o inexacto no puede descartarse.
- Los 6ND de entrenamiento (2,884e+17 FLOPs) suponen un régimen IsoFLOP muy contenido; el modelo puede ser menos robusto que modelos del mismo tamaño entrenados con más datos.
- Licencia Apache 2.0 permite uso comercial y modificación siempre que se cumplan obligaciones de atribución y aviso de cambios.
- Las descargas y likes son 0 en el momento del análisis; el modelo es muy reciente y no ha sido validado por la comunidad.
- No se ofrecen pesos cuantizados; el uso en producción exige cuantización manual y verificación de la calidad del resultado en la arquitectura personalizada.

## Enlaces

- Hugging Face: https://huggingface.co/Mindcraft/picaro-v2-minigolfo-s101
- Repositorio Parametro Golfo (commit de referencia): https://github.com/ArthurOstapenko/parametro-golfo/commit/f83804c326d072283c675db5acb148f9b767b8e1
- Dataset `rubenfb23/parametro-golfo-train` (commit citado en la model card): https://huggingface.co/datasets/rubenfb23/parametro-golfo-train
- Paper del proyecto Parámetro Golfo: no disponible
- Blog del autor: no disponible
- Demo: no disponible
