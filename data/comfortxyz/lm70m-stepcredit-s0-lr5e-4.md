# comfortxyz/lm70m-stepcredit-s0-lr5e-4

## Resumen

`comfortxyz/lm70m-stepcredit-s0-lr5e-4` es un modelo de lenguaje de 70 millones de parámetros con la arquitectura y la forma de Pythia-70M (6 capas, anchura 512, 8 cabezas de atención, GPT-NeoX), desarrollado por el usuario comfortxyz como pieza de un estudio sobre dinámica de entrenamiento y atribución exacta por paso (credit assignment). No es un modelo pensado para uso en producción: es un artefacto de investigación que acompaña a tres ejecuciones principales de 30.000 pasos (`lm70m-stepcredit-s0`, `-s1`, `-s2`) y que reproduce la semilla 0 con un único cambio, la tasa de aprendizaje máxima de 5e-4 en lugar de 1e-3, deteniéndose en el paso 2.000.

El interés del repositorio no está en el modelo en sí, sino en los datos de entrenamiento que publica: snapshots de todos los parámetros en fp32 cada 121 pasos, los identificadores de token de cada lote de entrenamiento, y registros por paso con el desglose exacto del cambio en la pérdida de evaluación sobre 8 grupos de parámetros (emb_in, L0-L5, emb_out) mediante gradientes integrados a lo largo del paso. También incluye valores de Shapley por ventanas de 100 pasos y métricas auxiliares como normas de gradiente, normas de actualización, cosenos entre actualizaciones consecutivas y la parte de weight decay del crédito.

El modelo usa el dataset The Pile sin derechos de autor (revisión 3be90335b66f24456a5d6659d9c8d208c0357119) con el tokenizador de Pythia, lotes de 128 x 512 tokens y entrenamiento en fp16 con AdamW. El repositorio ocupa 35,2 GB y se publica bajo licencia Apache 2.0 con la etiqueta de estado "released for review".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-NeoX (transformer decoder-only), forma de Pythia-70M: 6 capas, anchura 512, 8 cabezas |
| Parametros totales | ~70 millones (forma Pythia-70M) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 512 tokens (longitud de secuencia de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (entrenado sobre The Pile, mayoritariamente inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch `.pt` (snapshots en fp32 y `final_state.pt` con estado de AdamW y loss scaler) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con la arquitectura GPT-NeoX y la configuración exacta de Pythia-70M: 6 capas, dimensión de modelo 512 y 8 cabezas de atención. Se entrenó sobre The Pile sin derechos de autor (revisión 3be90335b66f24456a5d6659d9c8d208c0357119) con el tokenizador de Pythia, en lotes de 128 secuencias de 512 tokens (65.536 tokens por paso), con AdamW (betas 0,9 y 0,95), recorte de gradiente de 1,0, precisión mixta fp16, weight decay de 0,01 y 300 pasos de warm-up. La tasa de aprendizaje máxima es 5e-4 y sigue un decaimiento coseno hasta el 10 % a lo largo de 30.000 pasos, aunque la ejecución se detiene en el paso 2.000.

La innovación técnica no está en la arquitectura sino en la instrumentación del entrenamiento. Para cada paso se registra el cambio real en la pérdida de evaluación y su reparto exacto entre 8 grupos de parámetros mediante gradientes integrados a lo largo de la trayectoria del paso, junto con la contribución del gradiente de evaluación al inicio del paso, la parte de weight decay, la norma del gradiente de entrenamiento antes del recorte, las normas de gradiente de evaluación y de entrenamiento, las normas de actualización y de pesos, el coseno entre la actualización actual y la anterior, y la norma que vio el recorte. Además se publican valores de Shapley y dividendos de coaliciones para cada ventana de 100 pasos, y un desglose más fino por subbloque (ln1, attn, ln2, mlp, ln_f, head).

## Capacidades

- Generación de texto autoregresiva básica a escala de 70 millones de parámetros, con contexto de 512 tokens.
- No se documentan capacidades de razonamiento avanzado, matemáticas, código ni visión; el tamaño y el régimen de entrenamiento (2.000 pasos) no las favorecen.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no documentadas; el corpus de entrenamiento (The Pile) es mayoritariamente inglés.
- Capacidad especial del artefacto: trazabilidad completa del entrenamiento paso a paso (snapshots de pesos, lotes de tokens, crédito por grupo de parámetros y valores de Shapley), orientada a análisis de dinámica de entrenamiento y atribución.

## Casos de uso

- Investigación en atribución de crédito por paso: el repositorio permite reproducir y auditar el reparto exacto del cambio en la pérdida de evaluación entre grupos de parámetros en cada paso, algo raro en modelos publicados.
- Estudio de sensibilidad a la tasa de aprendizaje: al ser una réplica de la semilla 0 con lr máxima 5e-4 frente a 1e-3, permite comparar paso a paso el efecto del hiperparámetro sobre la pérdida de entrenamiento y evaluación.
- Análisis de valores de Shapley en ventanas de 100 pasos: los ficheros `logs/split_100.csv` sirven para estudiar juegos cooperativos entre bloques del transformer y su contribución marginal a la pérdida.
- Diagnóstico de estabilidad del entrenamiento: las columnas de normas de gradiente, normas de actualización, cosenos entre actualizaciones y norma vista por el recorte permiten detectar fases de inestabilidad o de saturación.
- Reproducción de experimentos de dinámica de entrenamiento: los lotes de tokens en uint16 y los snapshots cada 121 pasos permiten reentrenar o reanudar desde cualquier punto con exactitud.
- Docencia y formación en interpretabilidad: el tamaño de 70 millones de parámetros y la disponibilidad de snapshots intermedios lo hacen manejable para cursos y talleres sobre análisis de redes neuronales.
- No es adecuado como modelo de producción para atención al cliente, generación de código ni tareas generativas generales: solo se entrenó durante 2.000 pasos y su propósito es experimental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio incluye métricas internas de entrenamiento y evaluación (pérdida de entrenamiento y de evaluación por paso, `logs/probes.csv` con pérdida de texto y "copy gap" en cada snapshot), pero no resultados de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, los ~70 millones de parámetros ocupan aproximadamente 280 MB de pesos; en fp16, unos 140 MB; en int8, unos 70 MB. Con contexto de 512 tokens y caché KV de 6 capas x 8 cabezas x 512 posiciones, la memoria adicional es mínima (decenas de MB).
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente para inferencia; para reentrenar o reproducir el entrenamiento completo se recomienda una GPU con al menos 16-24 GB (por ejemplo RTX 4090, A100 o H100) para acomodar lotes de 128 x 512 en fp16 con estado de AdamW.
- Cabe holgadamente en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares; incluso en CPU es viable para inferencia puntual.
- Opciones de despliegue: el repositorio no incluye pesos en formatos estándar de inferencia (safetensors, GGUF); los snapshots están en `.pt` de PyTorch con `state_dict`, por lo que habría que convertirlos a safetensors o GGUF para usar vLLM, llama.cpp, Ollama o TGI. El script `load_run.py` del repositorio carga snapshots, lotes y crédito por paso.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| comfortxyz/lm70m-stepcredit-s0-lr5e-4 | ~70M | 512 | Apache 2.0 | Hugging Face (0 descargas, 1 like) | Artefacto de investigación con trazabilidad paso a paso; entrenado solo 2.000 pasos |
| EleutherAI/pythia-70m | ~70M | 2048 | Apache 2.0 | Hugging Face | Modelo de referencia con la misma arquitectura; entrenado 143.000 pasos sobre The Pile |
| EleutherAI/pythia-70m-deduped | ~70M | 2048 | Apache 2.0 | Hugging Face | Variante con The Pile deduplicado; mismo tamaño y contexto |
| GPT-2 small (OpenAI) | 124M | 1024 | MIT (código) / uso de pesos con restricciones | Hugging Face | Alternativa clásica de tamaño comparable, sin instrumentación de crédito |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos, pero el modelo se entrenó sobre The Pile, un corpus con sesgos conocidos de género, raza y dominio; además, con solo 2.000 pasos de entrenamiento, el modelo está muy lejos de converger.
- Riesgo de alucinación: alto en cualquier uso generativo, dado el tamaño reducido y el entrenamiento parcial; no debe usarse en producción para generación de texto fiable.
- Limitaciones de contexto o idioma: contexto máximo de 512 tokens; idiomas no documentados, pero el corpus de entrenamiento es mayoritariamente inglés.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo es un artefacto experimental sin garantías de calidad; conviene revisar también las condiciones de uso de The Pile para cualquier redistribución de datos derivados.
- Caveats para producción: el repositorio ocupa 35,2 GB y contiene snapshots y logs, no un paquete de inferencia listo para usar; los pesos están en `.pt` en fp32 y no se han publicado cuantizaciones ni formatos GGUF/safetensors. El estado del modelo es "released for review", sin pipeline declarado y con 0 descargas en el momento de la consulta.
- El modelo no debe interpretarse como un modelo de propósito general: es una réplica experimental de la semilla 0 de los runs principales, con un único hiperparámetro cambiado, y su valor está en los logs y snapshots, no en las capacidades del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/comfortxyz/lm70m-stepcredit-s0-lr5e-4
- Repositorio de la familia de runs (referenciado en la model card): `comfortxyz/lm70m-stepcredit-s0`, `comfortxyz/lm70m-stepcredit-s1`, `comfortxyz/lm70m-stepcredit-s2` (no se proporcionan URLs directas en la información disponible)
- Dataset The Pile sin derechos de autor, revisión 3be90335b66f24456a5d6659d9c8d208c0357119 (referenciado en la model card; sin URL directa en la información disponible)
- Ficheros internos del repositorio: `DATASHEET.md`, `load_run.py`, `reproduce_onset_figure.ipynb`, `snapshots/step_XXXXXX.pt`, `final_state.pt`, `tokens/tokens_AAAAAA_BBBBBB.npy`, `logs/lca.csv`, `logs/lca_parts.csv`, `logs/lca_fine.csv`, `logs/split_100.csv`, `logs/docs.csv`, `logs/settings.json`, `logs/eval_tokens.npy`, `logs/probes.csv`, `logs/resolutions_*`, `logs/paths_*/`
