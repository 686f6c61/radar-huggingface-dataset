# comfortxyz/lm70m-stepcredit-s0

## Resumen

`comfortxyz/lm70m-stepcredit-s0` es un modelo de lenguaje de 70 millones de parámetros con la forma de Pythia-70M (6 capas, anchura 512, 8 cabezas de atención), desarrollado por comfortxyz y entrenado desde cero con arquitectura GPT-NeoX. Forma parte de una serie de tres ejecuciones de entrenamiento (semillas 0, 1 y 2) cuyo propósito no es la inferencia sino el estudio de la dinámica de entrenamiento y la atribución exacta de crédito por paso.

El modelo se entrenó durante 30.000 pasos sobre el dataset The Pile sin material con derechos de autor (revisión `3be90335b66f24456a5d6659d9c8d208c0357119`) con el tokenizador de Pythia, usando lotes de 128 secuencias de 512 tokens, AdamW, precisión mixta fp16 y una tasa de aprendizaje pico de 1e-3 con decaimiento coseno. Su relevancia actual es metodológica: el repositorio publica cada parámetro en fp32 en 431 instantáneas, los tokens exactos de cada lote y un desglose por paso del cambio en la pérdida de evaluación atribuido a 8 grupos de parámetros mediante gradientes integrados, además de valores de Shapley por ventanas de 100 pasos.

La ficha describe un artefacto de investigación reproducible, no un modelo listo para producción. No se han publicado benchmarks estándar de capacidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-NeoX (transformer decoder-only), forma de Pythia-70M: 6 capas, anchura 512, 8 cabezas |
| Parametros totales | 70 millones (aproximado, segun la forma de Pythia-70M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (longitud de secuencia de entrenamiento) |
| Tipos de cuantizacion | No disponible (los pesos se publican en fp32 y el entrenamiento usó fp16) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pt` (PyTorch `state_dict` en fp32), más `final_state.pt` con estado de AdamW y loss scaler; tokens en `.npy` uint16 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GPT-NeoX con la configuración de Pythia-70M: 6 capas transformer decoder-only, dimensión de modelo 512 y 8 cabezas de atención. El entrenamiento parte de inicialización aleatoria (la semilla fija inicialización y orden de datos) y cubre 30.000 pasos con lotes de 128 × 512 tokens, AdamW con betas (0.9, 0.95), weight decay 0.01, clipping de gradiente 1.0, tasa de aprendizaje pico 1e-3 con 300 pasos de warm-up y decaimiento coseno hasta el 10 %, en precisión mixta fp16. El corpus es The Pile sin material con derechos de autor, en la revisión `3be90335b66f24456a5d6659d9c8d208c0357119`, tokenizado con el tokenizador de Pythia. No se menciona RLHF, DPO ni ajuste por instrucciones.

La innovación técnica no está en el modelo sino en el instrumental publicado. El repositorio contiene 431 instantáneas de todos los parámetros en fp32 (cada 10 pasos hasta 1.000, cada 50 hasta 5.000 y cada 100 después), los identificadores de token de cada lote de entrenamiento en ficheros `.npy` de 500 pasos, y `logs/lca.csv` con una fila por paso que registra la tasa de aprendizaje, la pérdida de entrenamiento, la pérdida de evaluación, el cambio real en la pérdida de evaluación y su reparto exacto entre 8 grupos de parámetros (emb_in, L0-L5, emb_out) mediante gradientes integrados con Simpson adaptativo (campos `error` y `splits`). Además, `logs/split_100.csv` contiene, para cada ventana de 100 pasos, el juego exacto de 8 jugadores sobre la pérdida de evaluación con valores de Shapley (`phi:`) y todos los valores individuales y por pares. `logs/docs.csv` y `logs/settings.json` permiten reconstruir el flujo de datos, y `logs/order_check.txt` verifica que el orden de datos se reproduce y coincide con la pérdida registrada. El conjunto de evaluación son 64 documentos retenidos, idénticos para las tres semillas.

## Capacidades

- Generación de texto autoregresiva básica, limitada por un modelo de 70 millones de parámetros y una ventana de 512 tokens.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües no disponibles: los idiomas no están declarados y el corpus es The Pile en inglés.
- Capacidades especiales: ninguna declarada (sin modo de razonamiento, visión ni audio).
- Capacidad diferencial del artefacto: trazabilidad exacta del entrenamiento paso a paso (instantáneas de parámetros, lotes de tokens, atribución de crédito por grupo de parámetros y valores de Shapley), orientada a análisis de dinámica de entrenamiento.

## Casos de uso

- Investigación en atribución de crédito: usar `logs/lca.csv` y `logs/split_100.csv` para estudiar cómo se reparte el cambio en la pérdida de evaluación entre embeddings, bloques y cabeza de salida, y validar métodos de atribución con un caso donde el reparto es exacto.
- Reproducción de experimentos de dinámica de entrenamiento: cargar `snapshots/step_XXXXXX.pt` y los lotes de `tokens/tokens_AAAAAA_BBBBBB.npy` para repetir un paso concreto y comprobar que la pérdida coincide con la registrada.
- Estudio de sensibilidad a la semilla: comparar esta ejecución (semilla 0) con las semillas 1 y 2 de la misma serie para medir la varianza de la trayectoria de pérdida y del reparto de crédito.
- Análisis de la fase inicial del entrenamiento (onset): el cuaderno `reproduce_onset_figure.ipynb` redibuja el crédito acumulado por paso del primer y el último bloque, útil para estudiar cuándo se especializan las capas.
- Referencia para modelos pequeños en pipelines de juguete: con 70 millones de parámetros y contexto de 512 tokens, sirve para probar infraestructura de inferencia o de registro de métricas sin coste de GPU grande.
- Docencia y validación metodológica: usar el flujo de datos reconstruible (`logs/docs.csv`, `logs/settings.json`) para enseñar cómo se audita un entrenamiento y cómo se verifica el orden de los datos.
- Línea base de comparación en estudios de atribución: al publicar los parámetros en 431 puntos y el reparto exacto, permite confrontar métodos aproximados (por ejemplo, gradientes o perturbaciones) contra un valor de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio solo registra pérdidas de entrenamiento y de evaluación por paso (columnas de `logs/lca.csv`) sobre un conjunto de 64 documentos retenidos, sin cifras concretas de pérdida en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 280 MB solo para pesos (70 M × 4 bytes), más activaciones y caché KV para 512 tokens; en fp16 bajaría a unos 140 MB.
- GPU recomendadas: cualquier GPU consumer moderna sirve; el modelo cabe holgadamente en tarjetas con 4 GB o más (GTX 1650, RTX 3050, RTX 4090). No requiere A100 ni H100.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 2-4 GB de VRAM.
- Opciones de despliegue: los pesos están en formato `.pt` de PyTorch, por lo que la carga directa con `torch.load` es la vía documentada (`load_run.py`). No se publican pesos en GGUF ni safetensors, de modo que llama.cpp, Ollama o vLLM requerirían conversión previa; no se documenta compatibilidad con TGI.
- Latencia y throughput estimados: no disponibles. El tamaño del repositorio (126,2 GB) corresponde al conjunto de instantáneas y tokens, no al modelo en inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| comfortxyz/lm70m-stepcredit-s0 | ~70 M | 512 | Estudio de dinámica de entrenamiento y atribución exacta | Apache 2.0 | Hugging Face, repo de 126,2 GB con instantáneas y logs |
| Pythia-70M (EleutherAI) | 70 M | 2048 | Modelo base de investigación con instantáneas periódicas | Apache 2.0 | Hugging Face, pesos en safetensors |
| GPT-Neo 125M (EleutherAI) | 125 M | 2048 | Modelo base de investigación | MIT | Hugging Face |
| TinyLlama-1.1B | 1,1 B | 2048 | Modelo pequeño ajustado por instrucciones | Apache 2.0 | Hugging Face |

La comparación relevante es con Pythia-70M, del que hereda la forma: comparten arquitectura y escala, pero Pythia-70M ofrece contexto de 2048 tokens y pesos listos para inferencia, mientras que esta ejecución sacrifica contexto y usabilidad para publicar el crédito exacto por paso, los tokens de cada lote y el reparto de Shapley. Frente a GPT-Neo 125M o TinyLlama-1.1B, la diferencia de escala es de un orden de magnitud y el propósito es distinto: aquí no hay ajuste por instrucciones ni benchmarks de capacidad.

## Limitaciones y advertencias

- No es un modelo para producción: 70 millones de parámetros, contexto de 512 tokens y entrenamiento sin ajuste por instrucciones implican una calidad de generación muy limitada y alta propensión a incoherencias.
- Riesgo de alucinación alto por escala y por ausencia de alineamiento; no se han medido tasas de error ni de toxicidad.
- Sesgos conocidos: no documentados, pero el corpus (The Pile sin material con derechos de autor) arrastra los sesgos de sus fuentes; no hay evaluación de sesgo publicada.
- Idiomas: no declarados; el entrenamiento es en inglés y no se garantiza ningún otro idioma.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el valor del artefacto es de investigación y su utilidad comercial es marginal.
- Caveat de formato: los pesos están en `.pt` en fp32 y el repositorio pesa 126,2 GB por las 431 instantáneas y los ficheros de tokens; descargarlo completo no es necesario para usar una sola instantánea.
- Estado del artefacto: la model card indica "Released for review", por lo que el contenido puede cambiar y no debe tratarse como una versión estable.
- Los resultados de atribución dependen de la revisión concreta del dataset y del orden de datos; cualquier cambio en `logs/settings.json` invalida la reproducibilidad.
- No se publican métricas de latencia, throughput ni benchmarks estándar, lo que impide comparar su rendimiento de forma cuantitativa con otros modelos.

## Enlaces

- Hugging Face: https://huggingface.co/comfortxyz/lm70m-stepcredit-s0
- Ficheros auxiliares citados en la model card (dentro del repositorio): `DATASHEET.md`, `load_run.py`, `reproduce_onset_figure.ipynb`, `final_state.pt`, `snapshots/step_XXXXXX.pt`, `tokens/tokens_AAAAAA_BBBBBB.npy`, `logs/lca.csv`, `logs/split_100.csv`, `logs/docs.csv`, `logs/settings.json`, `logs/eval_tokens.npy`, `logs/order_check.txt`
- Dataset The Pile (revisión citada): `3be90335b66f24456a5d6659d9c8d208c0357119`
- No se han encontrado en la información proporcionada otros enlaces a papers, blogs, repositorios o demos.
