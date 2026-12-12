# comfortxyz/lm70m-stepcredit-s0-wu1000

## Resumen

`comfortxyz/lm70m-stepcredit-s0-wu1000` es un modelo de lenguaje de 70 millones de parámetros con arquitectura GPT-NeoX, misma forma que Pythia-70M (6 capas, anchura 512, 8 cabezas de atención). Lo desarrolla el usuario `comfortxyz` y no es un modelo pensado para uso generativo en producción, sino un artefacto de investigación sobre dinámica de entrenamiento y atribución de crédito por paso (per-step credit attribution). Su interés está en los registros que acompaña: snapshots cada pocos pasos, tokens de cada lote y descomposiciones exactas de la variación de la pérdida de evaluación por grupo de parámetros.

La variante `wu1000` es un complemento corto de las tres ejecuciones principales de 30.000 pasos (`lm70m-stepcredit-s0`, `-s1`, `-s2`). Parte de los pesos iniciales de la semilla 0 y usa su mismo orden de datos y conjunto de evaluación, con un único cambio: 1.000 pasos de warm-up en lugar de 300. La ejecución se detiene en el paso 2.000 y conserva el calendario de learning rate del entrenamiento largo (warm-up lineal y decaimiento coseno hasta el 10 % a lo largo de 30.000 pasos), de modo que sus pasos son comparables con los mismos pasos de la semilla 0.

El modelo se publica bajo licencia Apache 2.0, ocupa 35,2 GB en el repositorio (por los snapshots en fp32 y los tensores de tokens) y no declara pipeline, idiomas ni métricas de benchmarks. Es relevante ahora para quienes investigan interpretabilidad y atribución de gradientes, porque ofrece una traza completa y reproducible de cómo cada paso de optimización afecta a la pérdida de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-NeoX (transformer decoder-only), forma de Pythia-70M: 6 capas, anchura 512, 8 cabezas |
| Parametros totales | 70 millones (aproximado, segun la forma de Pythia-70M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (longitud de secuencia de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32; no se documentan cuantizaciones) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch `.pt` (`snapshots/step_XXXXXX.pt`, `final_state.pt`); tokens en `.npy` (uint16); registros en `.csv` |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con la arquitectura GPT-NeoX y la forma exacta de Pythia-70M: 6 capas, anchura 512 y 8 cabezas de atención. Se entrena sobre The Pile sin material con copyright (revision `3be90335b66f24456a5d6659d9c8d208c0357119`) con el tokenizador de Pythia, lotes de 128 secuencias de 512 tokens, AdamW con betas (0,9, 0,95), recorte de gradiente de 1,0 y precisión mixta fp16.

La configuración de esta variante concreta es warm-up de 1.000 pasos, learning rate máximo de 0,001 y weight decay de 0,01. El entrenamiento se detiene en el paso 2.000, pero mantiene el calendario del run de 30.000 pasos (warm-up lineal seguido de decaimiento coseno hasta el 10 %), lo que permite comparar paso a paso con la semilla 0. La innovación no está en el modelo sino en el registro: se guardan snapshots en fp32 cada 10 pasos hasta el 1.000 y cada 50 después, los identificadores de token de cada lote de entrenamiento y una descomposición exacta de la variación de la pérdida de evaluación por integración de gradientes a lo largo del paso, dividida en 8 grupos de parámetros y, con mayor granularidad, en subbloques (normas, atención, MLP, embedding de entrada, norma final y cabeza de salida).

## Capacidades

- Generación de texto autoregresiva básica, limitada por su tamaño de 70 millones de parámetros y su contexto de 512 tokens.
- Reproducción exacta de la dinámica de entrenamiento: snapshots por paso, tokens de cada lote y registros de pérdida de entrenamiento y evaluación.
- Atribución de crédito por paso mediante integración de gradientes, con desglose por grupo de parámetros y por subbloque.
- Cálculo de valores de Shapley exactos sobre la pérdida de evaluación en ventanas de 100 pasos (juego de 8 jugadores).
- Registro de normas de gradiente de evaluación y de entrenamiento, normas de actualización y de pesos, y coseno entre actualizaciones consecutivas.
- No se documentan tool calling, capacidades de agente, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigación en atribución de crédito: usar `logs/lca.csv` y `logs/lca_parts.csv` para estudiar qué grupos de parámetros explican la variación de la pérdida de evaluación en cada paso, comparando el término de primer orden con la contribución de la curvatura de la pérdida.
- Análisis del efecto del warm-up: comparar esta ejecución de 1.000 pasos de warm-up con la semilla 0 de 300 pasos en los mismos pasos, aislando el impacto del calendario de learning rate en la dinámica temprana.
- Reproducción de experimentos de entrenamiento: los tokens de cada lote en `tokens/tokens_AAAAAA_BBBBBB.npy` permiten reconstruir exactamente qué datos vio el modelo en cada paso sin depender del muestreo de The Pile.
- Estudio de valores de Shapley en optimización: `logs/split_100.csv` ofrece el juego exacto de 8 jugadores sobre la pérdida de evaluación por ventana de 100 pasos, útil para validar métodos de atribución aproximados.
- Análisis de recorte de gradiente: los campos `gnorm`, `tgnorm` y `clipnorm` permiten estudiar cuándo el recorte de 1,0 se activa y cómo afecta a la actualización efectiva.
- Docencia y validación de metodologías: el paquete de snapshots y registros sirve como banco de pruebas reproducible para técnicas de interpretabilidad sin necesidad de reentrenar.
- Estudio de dinámica de normas y direcciones: `unorm`, `wnorm` y `ucos` permiten analizar la evolución de la magnitud de las actualizaciones y su alineación entre pasos consecutivos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: un modelo de 70 millones de parámetros en fp32 ocupa aproximadamente 280 MB de pesos; en fp16, unos 140 MB. La inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para inferencia en fp16; para cargar snapshots completos en fp32 y reproducir el entrenamiento se recomienda una GPU con 16 GB o más (por ejemplo, RTX 4090, A100 o H100).
- GPU consumer: sí, cabe en GTX 1060, RTX 3060, RTX 4090 y similares para inferencia.
- Despliegue: los pesos están en `.pt` de PyTorch, no en formatos GGUF ni safetensors; para servir el modelo habría que convertirlos previamente. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Almacenamiento: el repositorio ocupa 35,2 GB, dominado por los snapshots en fp32 y los tensores de tokens; conviene descargar solo los ficheros necesarios.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lm70m-stepcredit-s0-wu1000 | 70 M | 512 | Investigacion de dinamica de entrenamiento y atribucion | Apache 2.0 | Hugging Face |
| Pythia-70M | 70 M | 2048 | Modelo base de investigacion con checkpoints publicos | Apache 2.0 | Hugging Face |
| lm70m-stepcredit-s0 / -s1 / -s2 | 70 M | 512 | Ejecuciones largas de 30.000 pasos del mismo proyecto | Apache 2.0 | Hugging Face |

La comparación con Pythia-70M es la más directa por compartir forma y tokenizador, aunque Pythia-70M declara una ventana de contexto mayor y checkpoints orientados a uso general, mientras que esta variante está orientada exclusivamente al análisis de la traza de entrenamiento.

## Limitaciones y advertencias

- No es un modelo para uso generativo en producción: su tamaño de 70 millones de parámetros y su contexto de 512 tokens limitan severamente la calidad y la longitud de las respuestas.
- No se declaran idiomas soportados; el entrenamiento sobre The Pile está dominado por inglés.
- Riesgo alto de alucinación y de incoherencia en generación libre, inherente a la escala del modelo.
- Estado del arte declarado por el autor: "Released for review", es decir, publicación para revisión, sin garantías de estabilidad ni de soporte.
- El repositorio de 35,2 GB incluye snapshots y tensores de tokens que no son necesarios para inferencia; conviene seleccionar ficheros.
- Los pesos están en `.pt` en fp32; no hay versiones cuantizadas ni formatos de despliegue estándar documentados.
- Aunque la licencia es Apache 2.0, el uso comercial del modelo como generador de texto no está respaldado por evaluaciones de calidad ni de seguridad.
- Sesgos conocidos: no documentados por el autor; los sesgos de The Pile son aplicables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/comfortxyz/lm70m-stepcredit-s0-wu1000
- Ejecución principal semilla 0: https://huggingface.co/comfortxyz/lm70m-stepcredit-s0
- Ejecución principal semilla 1: https://huggingface.co/comfortxyz/lm70m-stepcredit-s1
- Ejecución principal semilla 2: https://huggingface.co/comfortxyz/lm70m-stepcredit-s2
- Pythia-70M (referencia de arquitectura): https://huggingface.co/EleutherAI/pythia-70m
- The Pile (revision citada): https://huggingface.co/datasets/EleutherAI/the_pile_deduplicated
