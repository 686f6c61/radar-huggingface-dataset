# f1rediablo/minigolfo-aleixandre-s101

## Resumen

Aleixandre es un modelo de lenguaje causal de tipo Chinchilla MoE-32 desarrollado por f1rediablo dentro del proyecto "parametro-golfo" / "minigolfo", orientado al modelado de lenguas peninsulares (etiquetado como `spanislm`). Cuenta con 272,90 M de parámetros totales y 52,70 M activos, con una arquitectura de 14 capas, dimensión de modelo 512 y atención GQA con 8 cabezas de consulta y 2 de clave/valor. Todas sus 14 capas incorporan mezcla de expertos fina con expertos compartidos y top-2 sobre 32 expertos.

El modelo se entrena sobre un prefijo secuencial estricto de 928 M tokens procedentes de los shards 0 y 1 del dataset `rubenfb23/parametro-golfo-train`, con un presupuesto de cómputo extendido de 2,9740e17 FLOPs y 14.500 pasos de optimización usando NorMuon V4 y Cautious WD. Su métrica principal es una perplejidad en bits por byte (BPB) ponderado v1.2 de 0,9863, con desglose por lengua (ES 0,8971, CA 0,9773, GL 1,0372, EU 1,1229), lo que lo sitúa como un experimento de escala pequeña con arquitectura deliberadamente sofisticada y evaluación honesta a `max_length=1000`.

Es relevante ahora porque documenta un caso reproducible de diseño MoE de grano fino con innovaciones concretas (KAN spline, lector de trigramas ROSA, Canon-A/C, puntero neuronal, balanceo aux-loss-free) sobre un corpus peninsular reducido, y sirve como referencia para quien investiga mezcla de expertos de bajo coste computacional y modelos multilingües peninsulares de tamaño contenido.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal MoE fino (Chinchilla MoE-32), 14 capas, d=512, GQA 8/2, 14/14 capas MoE (`shared=512 + 32×512 top-2`), con Spline-KAN C1, Canon-A/C, Value Residual v0, U-Net skips, XSA y Gated Attention |
| Parámetros totales | 272,90 M |
| Parámetros activos | 52,70 M |
| Longitud de contexto | No disponible explícitamente; la evaluación se realizó a `max_length=1000` |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponibles formalmente; las métricas BPB cubren ES, CA, GL y EU |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Aleixandre es un transformer causal de 14 capas y dimensión 512 con atención GQA (8 cabezas de consulta, 2 de clave/valor) y mezcla de expertos en las 14 capas, cada una con un experto compartido de dimensión 512 más 32 expertos de dimensión 512 y enrutamiento top-2, con balanceo aux-loss-free. Incorpora una Spline-KAN cuadrática C1 de 5 nudos compartida con `grouped_mm` fusionado, un lector causal de trigramas ROSA en la capa 0, Canon-A/C con `k=4`, Value Residual v0, U-Net skips, XSA, Gated Attention, una doble tabla coprima de bigramas con `wd=0`, un puntero neuronal de 2 cabezas con temperaturas aprendidas, 32 buckets de distancia, frecuencia causal y null-key, y una mezcla adaptativa de salida en 7 ramas con recencia aprendida.

El entrenamiento emplea NorMuon V4 (`NS=5` en el tronco, `NS=3` en los 32 expertos, batch 64, 14.500 pasos) con Cautious WD y una rampa progresiva suave de idioma y dominio sobre el prefijo secuencial estricto de 928 M tokens de los shards 0 y 1 de `rubenfb23/parametro-golfo-train`. El cómputo total extendido es de 2,9740e17 FLOPs (incluyendo atención causal, puntero completo, ROSA, Canon, NorMuon NS y EMA), frente a `6ND = 2,9343e17`. No se documenta en la información disponible si hubo RLHF, DPO o ajuste por preferencias.

## Capacidades

- Generación de texto causal autoregresiva en lenguas peninsulares (español, catalán, gallego y euskera, según las métricas BPB reportadas).
- Modelado de lenguaje con evaluación en bits por byte (BPB) ponderado v1.2.
- Mezcla de expertos fina con enrutamiento top-2 y experto compartido en todas las capas.
- Puntero neuronal de 2 cabezas con 32 buckets de distancia, frecuencia causal y null-key para modelado de dependencias de largo alcance.
- Mezcla adaptativa de salida en 7 ramas con recencia aprendida.
- Lectura causal de trigramas ROSA en la capa 0.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso explícito, visión, audio ni modo de pensamiento.

## Casos de uso

- Modelado de lenguaje en español y lenguas peninsulares: el modelo está entrenado sobre un corpus peninsular con mezcla de ES, CA, GL y EU, y sus métricas BPB desglosadas por lengua permiten usarlo como base para evaluación comparativa de modelos pequeños en estas lenguas.
- Investigación en arquitecturas MoE de grano fino: la combinación de 14/14 capas MoE con `shared=512 + 32×512 top-2`, balanceo aux-loss-free y NorMuon permite reproducir experimentos de mezcla de expertos a escala pequeña (prácticamente 52,70 M activos) con coste reducido.
- Experimentos de ablación sobre componentes concretos: Spline-KAN, Canon-A/C, Value Residual v0, XSA, Gated Attention y ROSA están documentados y son susceptibles de ablación individual para estudiar su contribución a la BPB.
- Base para fine-tuning en tareas peninsulares de baja huella de memoria: con 52,70 M activos y 272,90 M totales en safetensors, el modelo cabe en GPU de consumo y sirve de punto de partida para ajuste supervisado en clasificación o generación acotada.
- Evaluación de estrategias de optimización: el uso de NorMuon V4 con distintos NS según módulo (5 en tronco, 3 en expertos) y rampa progresiva de idioma/dominio constituye un caso de estudio reproducible de optimización a 14.500 pasos y 2,9740e17 FLOPs.
- Experimentos sobre modelado de dependencias largas: el puntero neuronal con 32 buckets de distancia y frecuencia causal, más la mezcla adaptativa de 7 ramas con recencia aprendida, es útil para investigar mecanismos de atención alternativa a la ventana de contexto estándar.
- Benchmark de referencia para el proyecto "parametro-golfo": la BPB ponderado v1.2 de 0,9863 (ES 0,8971 · CA 0,9773 · GL 1,0372 · EU 1,1229) sirve como métrica de comparación frente a otros checkpoints de la serie minigolfo.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| BPB ponderado v1.2 (`ck_100`) | 0,9863 |
| BPB ES | 0,8971 |
| BPB CA | 0,9773 |
| BPB GL | 1,0372 |
| BPB EU | 1,1229 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 272,90 M parámetros totales en safetensors (aproximadamente 545 MB en FP16 por los parámetros de 16 bits) y 52,70 M activos por token, el modelo es manejable en GPU de consumo.
- GPU recomendadas: no disponible explícitamente; por tamaño, cualquier GPU de consumo con más de 1-2 GB de VRAM libre en FP16 sería suficiente, aunque no se documentan medidas reales.
- Cabe en GPU de consumo: no se indica explícitamente, pero el tamaño (272,90 M totales) está muy por debajo del umbral típico de GPUs como RTX 3060, 4090 o similares.
- Opciones de despliegue: no disponible; el formato publicado es safetensors, sin versión GGUF documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no evaluado ni documentado; el modelo es un LM causal entrenado sobre 928 M tokens, por lo que el riesgo de alucinación es sustancial en generación abierta.
- Limitaciones de contexto e idioma: la ventana de contexto no está documentada explícitamente; la evaluación se hizo a `max_length=1000`. Las métricas reportadas cubren ES, CA, GL y EU, pero no se declara oficialmente la lista de idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificación, con las obligaciones habituales de atribución y aviso de licencia.
- Advertencias para producción: se trata de un checkpoint de investigación con 0 descargas y 0 likes en Hugging Face en el momento de la consulta, sin pipeline declarado, sin cuantizaciones publicadas y con evaluación honesta limitada a 1000 tokens; no está validado para producción y las métricas son BPB, no benchmarks de tarea.
- El entrenamiento usa un prefijo secuencial estricto de 928 M tokens, muy por debajo de corpus multilingües generales; el rendimiento en dominio abierto fuera de las lenguas peninsulares es incierto.

## Enlaces

- Hugging Face: https://huggingface.co/f1rediablo/minigolfo-aleixandre-s101
- Dataset de entrenamiento referenciado: `rubenfb23/parametro-golfo-train` (referencia textual en la model card, sin URL directa en la información disponible)
