# cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k3p-llmgen-50k-seed43

## Resumen

El modelo `exp42-crnn-p3pre-aug-pinkasglyph-k3p-llmgen-50k-seed43`, publicado por el usuario `cyttic`, es un lector de texto manuscrito especializado en documentos históricos hebreos (páginas del corpus Pinkas) basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC. Se trata de un checkpoint de investigación de un piloto experimental (denominado exp42, ejecución `old_k3p_pre_s43`) entrenado desde cero con la semilla 43 sobre un conjunto de datos sintéticos generado en el propio Hub (`cyttic/heb-pinkasglyph-k3p-llmgen-50k`), aplicando aumentos de datos en tiempo de entrenamiento.

No es un modelo de lenguaje generativo al uso, sino un modelo de reconocimiento óptico de caracteres manuscritos (HWR/OCR) de aproximadamente 5,33 millones de parámetros. Su relevancia radica en que documenta una línea de trabajo concreta sobre reconocimiento de manuscritos hebreos mediante datos sintéticos, con métricas de desarrollo publicadas (CER 0,3417 y WER 0,8580 sobre 3 páginas y 108 líneas) y artefactos de evaluación incluidos en el repositorio (predicciones de desarrollo y registro de entrenamiento). El tamaño del repositorio figura como 0,0 GB, lo que sugiere que los pesos pueden ocupar pocos megabytes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (entrenado sobre manuscrito hebreo segun la model card) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card describe un lector CRNN con CTC entrenado desde cero (`pretrain from scratch`) sobre el conjunto sintetico `cyttic/heb-pinkasglyph-k3p-llmgen-50k`. La arquitectura combina capas convolucionales para la extraccion de caracteristicas visuales con capas recurrentes que modelan la secuencia de caracteres, y una cabeza CTC para la decodificacion sin segmentacion previa. El numero de capas, el tipo exacto de celda recurrente, las dimensiones de los canales y la tasa de aprendizaje no se detallan en la informacion disponible.

Durante el entrenamiento se activo un esquema de aumento de datos implementado en `exp42_pinkas/pinkas_augment.py`. La evaluacion publicada corresponde a 3 paginas de desarrollo (108 lineas) con contraste estirado y decodificacion voraz (greedy), obteniendo un CER de 0,3417 y un WER de 0,8580. Los datos fuente del dominio son los del *Pinkas Dataset* de Rabaev, Kurar Barakat y El-Sana (Zenodo 2019, CC-BY-4.0). No consta informacion sobre tokens de entrenamiento ni sobre tecnicas como RLHF o DPO, algo coherente con un modelo discriminativo de OCR.

## Capacidades

- Reconocimiento de texto manuscrito hebreo a nivel de linea en paginas de libros historicos (corpus Pinkas).
- Decodificacion CTC voraz de secuencias de caracteres.
- Incluye aumentos de datos de entrenamiento para robustecer frente a variaciones tipograficas y de contraste.
- No soporta tool calling, function calling ni uso como agente.
- No dispone de modo de razonamiento, vision general ni audio.
- Capacidad multilingue no disponible; el entrenamiento documentado se centra en hebreo.

## Casos de uso

- Digitalizacion de libros de registro comunitarios historicos (pinkasim): el modelo puede procesar lineas recortadas de manuscritos hebreos y producir transcripciones automaticas utiles como primer borrador para revision humana.
- Investigacion en paleografia y humanidades digitales: permite generar transcripciones preliminares con metricas CER/WER conocidas (0,3417 / 0,8580) para comparar sistemas de reconocimiento sobre el corpus Pinkas.
- Generacion de datos sinteticos para entrenamiento: el propio modelo se entrena sobre un set sintetico (`heb-pinkasglyph-k3p-llmgen-50k`), por lo que sirve de referencia metodologica para pipelines de datos sinteticos en OCR de alfabetos poco representados.
- Etiquetado asistido de lineas para entrenar modelos mayores: las predicciones CTC pueden usarse como preetiquetas para acelerar la anotacion manual de nuevas paginas.
- Baseline de investigacion en OCR hebreo: al incluir `results.json` y `dev_predictions.tsv`, permite reproducir y comparar metricas en experimentos academicos.
- Prototipado de lectores de documentos historicos: con ~5,33 millones de parametros y pesos safetensors ligeros, puede desplegarse en entornos con recursos limitados para pruebas de concepto de transcripcion.
- Integracion en herramientas de acceso a archivos judios: puede servir como modulo de lectura dentro de interfaces de busqueda sobre fondos documentales digitalizados.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Notas |
|---|---|---|---|
| CER | 0,3417 | Dev (3 paginas, 108 lineas) | Contraste estirado, decodificacion greedy |
| WER | 0,8580 | Dev (3 paginas, 108 lineas) | Contraste estirado, decodificacion greedy |

No se han publicado resultados de benchmarks en la informacion disponible aparte de los anteriores (no hay MMLU, HumanEval, GSM8K ni comparativas con otros modelos).

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion; con ~5,33 millones de parametros los pesos en FP32 ocuparian aproximadamente 21 MB, por lo que cabe en cualquier GPU consumer.
- GPU recomendadas: cualquiera con soporte para inferencia en PyTorch; probablemente incluso CPU es suficiente para pruebas.
- Cabe en GPU consumer: si (estimacion por tamano de parametros; no confirmado por el autor).
- Opciones de despliegue: no disponible; el formato de pesos es safetensors, por lo que se puede cargar con PyTorch o la libreria safetensors.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables en la misma categoria (OCR/CRNN para manuscritos hebreos).

## Limitaciones y advertencias

- Rendimiento bajo en el conjunto de desarrollo: CER 0,3417 y WER 0,8580 indican que alrededor de un tercio de los caracteres y la mayoria de las palabras se transcriben de forma incorrecta.
- Evaluacion muy limitada: solo 3 paginas y 108 lineas de desarrollo, lo que reduce la fiabilidad estadistica de las metricas.
- Entrenado exclusivamente con datos sinteticos y sin validacion publicada en conjuntos reales distintos del de desarrollo.
- Sesgos del dominio: el modelo esta ajustado a manuscritos hebreos del corpus Pinkas; no hay evidencia de generalizacion a otras lenguas o estilos caligraficos.
- Riesgo de alucinacion: como modelo CTC discriminativo, puede producir secuencias de caracteres plausibles pero incorrectas en zonas degradadas o de bajo contraste.
- Licencia MIT para el modelo; los datos fuente (Pinkas Dataset) estan bajo CC-BY-4.0, por lo que su reutilizacion debe respetar la atribucion correspondiente.
- Adecuado solo para investigacion y prototipado; no recomendado para produccion sin revision humana.
- No se documentan capacidades de idioma, cuantizacion ni despliegue en servidores de inferencia estandar.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k3p-llmgen-50k-seed43
- Conjunto sintetico de entrenamiento: https://huggingface.co/datasets/cyttic/heb-pinkasglyph-k3p-llmgen-50k
- Pinkas Dataset (Zenodo 2019, Rabaev, Kurar Barakat, El-Sana): https://zenodo.org/record/3474187 (referencia citada en la model card)
- Archivos del repositorio: `model.safetensors`, `results.json`, `dev_predictions.tsv`, registro de entrenamiento (incluidos en la pagina del modelo)
