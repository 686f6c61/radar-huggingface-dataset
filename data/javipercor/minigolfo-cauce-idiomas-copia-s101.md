# javipercor/minigolfo-cauce-idiomas-copia-s101

## Resumen

MiniGolfo Cauce Idiomas Copia S101 es un checkpoint experimental del proyecto parametro-golfo, publicado por el usuario javipercor. Se trata de un modelo de lenguaje de la familia «minigolfo» entrenado sobre el corpus Cauce Léxico y adaptado a cuatro lenguas de la península ibérica: español, catalán, gallego y euskera. El objetivo declarado es mejorar la modelización lexical en estas lenguas mediante una ponderación progresiva por idioma combinada con un refuerzo causal de copia de sufijos de 5 tokens.

El entrenamiento se realizó sobre la revisión `afaac338583a34e7437504a26f2bfb12f7424285` del dataset `rubenfb23/parametro-golfo-train`, empleando el tokenizador oficial `spanislm-16k-baseline` con un vocabulario de 16.384 tokens. El autor reporta 1,0375 BPB en la métrica Cauce Léxico, equivalent a una mejora de 1,28 mBPB frente al control local.

Su relevancia actual es limitada: se trata de un artefacto de investigación con 0 descargas y 0 likes, de reciente publicación (30 de diciembre de 2026), que sirve como punto de reproducibilidad de un experimento concreto de entrenamiento, más que como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia parametro-golfo / minigolfo); detalles de capas y dimensiones no disponibles |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los checkpoints publicados están en safetensors FP32) |
| Idiomas soportados | Español, catalán, gallego, euskera (según tags del autor) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (FP32) |
| Tokenizador | `spanislm-16k-baseline` (16.384 tokens) |
| Tamano del repo | 2,0 GB (incluye checkpoints `ck_010`, `ck_025`, `ck_050`, `ck_075`, `ck_100`) |

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia parametro-golfo, un proyecto de CervantesLabs orientado a modelos de lenguaje en lenguas ibéricas. La ficha del modelo no detalla número de capas, dimensión oculta, número de cabezas de atención ni tipo de atención; estos datos no están disponibles en la información proporcionada.

La innovación principal de este checkpoint es la combinación de dos técnicas de entrenamiento: una ponderación progresiva por idioma (progressive weighting) que ajusta el peso de cada lengua a lo largo del entrenamiento, y un refuerzo causal de copia de sufijos de 5 tokens (`copy_suffix=5`) entrenado a partir del 50 % del proceso. El resultado reportado es de 1,0375 BPB frente a un control local, una mejora de 1,28 mBPB. El entrenamiento se realizó sobre el dataset `rubenfb23/parametro-golfo-train` con el tokenizador `spanislm-16k-baseline`. No se indica información sobre RLHF, DPO u otras fases de alineación.

## Capacidades

- Generación de texto en las cuatro lenguas cubiertas (español, catalán, gallego, euskera).
- Mejora específica en modelización lexical mediante el refuerzo de copia de sufijos.
- Evaluación reproducible en la métrica Cauce Léxico.
- Al ser un modelo base experimental, no se documentan capacidades de tool calling, agentes, razonamiento estructurado ni modo pensamiento.
- No se documenta soporte multimodal (visión, audio).

## Casos de uso

- **Evaluación de técnicas de entrenamiento multilingüe**: reproducción del experimento con checkpoints intermedios (`ck_010` a `ck_100`) para comparar el efecto de la ponderación progresiva y el refuerzo de copia sobre la perplejidad/BPB en Cauce Léxico.
- **Investigación en modelización lexical**: uso del checkpoint como baseline experimental para estudiar la copia de sufijos en lenguas con morfología rica (euskera, gallego, catalán).
- **Aprendizaje y formación**: material docente para demostrar cómo se documenta un experimento reproducible (código exacto, dataset con revisión, tokenizador).
- **Punto de partida para fine-tuning multilingüe**: dado que la licenciaApache-2.0 lo permite, serviría como base para ajustar tareas específicas en las lenguas cubiertas, siempre que el rendimiento del modelo base se valide antes.
- **Benchmarking interno de modelos miniatura**: comparar el checkpoint contra el control local del proyecto parametro-golfo en métricas BPB para decidir arquitecturas futuras.
- **Integración en pipelines de investigación con vLLM o llama.cpp**: convertido a GGUF, permitiría pruebas de inferencia local, aunque no hay datos sobre su calidad generativa.

## Benchmarks y rendimiento

| Metrica | Valor | Comparativa |
|---|---|---|
| Cauce Léxico BPB | 1,0375 | -1,28 mBPB frente al control local |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K y similares) en la información disponible.

## Requisitos de hardware

- El tamaño del repo (2,0 GB) sugiere que cada checkpoint ronda los cientos de MB en FP32.
- No hay datos de VRAM de inferencia publicados; para FP32 el uso rondaría el tamaño del checkpoint más el estado KV, dependiente del contexto (no disponible).
- Cabe en GPUs de consumo (RTX 3060 12 GB o superiores) en FP32 o convertido a cuantizaciones de menor precisión, aunque no se han publicado pruebas.
- Opciones de despliegue: conversión a GGUF para llama.cpp/Ollama; vLLM y TGI compatibles si el modelo sigue la arquitectura estándar de transformers, extremo no confirmado en la información disponible.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniGolfo Cauce Idiomas Copia S101 | No disponible | No disponible | Cauce Léxico BPB 1,0375 | Apache-2.0 | Hugging Face, 0 descargas |
| parametro-golfo (CervantesLabs) | No disponible | No disponible | No disponible | Apache-2.0 (según atribución) | GitHub |
| Cauce Léxico (EduardGilM, PR #48) | No disponible | No disponible | No disponible | Apache-2.0 | GitHub |

No se han identificado modelos comparables adicionales en la información proporcionada.

## Limitaciones y advertencias

- Modelo experimental con 0 descargas y 0 likes; no hay evidencia pública de calidad generativa.
- No se documentan sesgos, pero la ausencia de evaluación limita su uso en producción.
- Riesgo de alucinación no cuantificado; no hay benchmarks de razonamiento ni de código.
- La información sobre contexto e idiomas reales no está validada más allá de los tags del autor.
- Licencia Apache-2.0: permite uso comercial, pero conviene mantener la atribución a parametro-golfo (CervantesLabs) y a Cauce Léxico (EduardGilM).
- Publicado el 30 de diciembre de 2026, sin histórico de mantenimiento ni revisiones posteriores.

## Enlaces

- Hugging Face: https://huggingface.co/javipercor/minigolfo-cauce-idiomas-copia-s101
- Código exacto (commit): https://github.com/Javipercor/parametro-golfo/commit/95e383658947f645d05a50f6af44bdb8451322e5
- Repositorio parametro-golfo (CervantesLabs): https://github.com/cervanteslabs/parametro-golfo
- Cauce Léxico (PR #48): https://github.com/cervanteslabs/parametro-golfo/pull/48
- Dataset: `rubenfb23/parametro-golfo-train` (revisión `afaac338583a34e7437504a26f2bfb12f7424285`)
