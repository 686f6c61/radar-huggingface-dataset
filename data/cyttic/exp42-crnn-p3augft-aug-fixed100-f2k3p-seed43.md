# cyttic/exp42-crnn-p3augft-aug-fixed100-f2k3p-seed43

## Resumen

`exp42-crnn-p3augft-aug-fixed100-f2k3p-seed43` es un modelo de reconocimiento de texto manuscrito (HTR) desarrollado por el usuario `cyttic`. Consiste en un lector CRNN con decodificación CTC entrenado sobre el dataset Pinkas, un corpus de manuscritos históricos hebreos publicado en Zenodo por Rabaev, Kurar Barakat y El-Sana (2019, licencia CC-BY-4.0). El modelo se presenta como un fine-tuning de la variante `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k3p-llmgen-50k` (semilla 43) sobre 83 líneas reales del corpus Pinkas pertenecientes a 3 páginas de adaptación.

El problema que resuelve es la transcripción automática de líneas manuscritas del Pinkas, una tarea de visión por computador orientada a documentos históricos donde los modelos genéricos de OCR suelen degradarse. La relevancia es acotada: se trata de un experimento de investigación interno (denominado "Pinkas pilot exp42") con 0 descargas y 0 likes en el Hub, y sus métricas de desarrollo son moderadas (CER 0,1695 y WER 0,5295 sobre 108 líneas de validación).

En cuanto a arquitectura y tamaño, la model card describe un CRNN (red convolucional recurrente) con CTC, con 5.329.926 parámetros totales según los metadatos del Hub. No se especifica la longitud de contexto ni atributos propios de un modelo generativo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red neuronal convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision/OCR, no de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (entrenado sobre manuscritos hebreos del corpus Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Pipeline declarado | No disponible |
| Repo en el Hub | 0.0 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El modelo se enmarca en los "Pinkas pilot" (exp42), concretamente la ejecución `crnn_f2k3p_p3augft_aug_fixed100_s43`. Es un lector CRNN con decodificación CTC, inicializado a partir del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k3p-llmgen-50k` y afinado con semilla 43 sobre 83 líneas reales de 3 páginas de adaptación del corpus Pinkas.

Durante el entrenamiento se aplicó aumento de datos gestionado por `exp42_pinkas/pinkas_augment.py` (A1, rotación, fold 2). Las páginas retenidas como validación (held-out) son `pinkas:Page 112_2`, `pinkas:Page 127_2`, `pinkas:Page 131_1`, `pinkas:Page 116_2`, `pinkas:Page 105_2` y `pinkas:Page 113_1`. La planificación de entrenamiento se fijó de antemano: 100 épocas con selección del modelo final; no se realizó selección de checkpoint guiada por el conjunto de desarrollo (dev). El corpus fuente Pinkas proviene de Rabaev, Kurar Barakat y El-Sana, *The Pinkas Dataset*, Zenodo 2019.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) a nivel de línea sobre manuscritos hebreos del corpus Pinkas.
- Decodificación CTC codiciosa (greedy) para la generación de transcripciones.
- Robustez parcial ante variaciones de escritura mediante aumento de datos de entrenamiento (rotaciones A1).
- Manejo de imágenes con estiramiento de contraste (las métricas de desarrollo se calcularon sobre páginas con contraste estirado).
- No se documenta soporte de tool calling, razonamiento multi-paso, agentes, visión general ni audio.

## Casos de uso

- **Transcripción de líneas manuscritas hebreas del corpus Pinkas:** el modelo realiza una transcripción directa línea a línea, adecuada como base para digitalización de fondos archivísticos del tipo Pinkas.
- **Investigación en HTR y comparación de esquemas:** su condición de experimento controlado (semilla fija 43, planificación de 100 épocas) permite reproducir y comparar variantes del sistema exp42 frente al checkpoint base.
- **Pipeline de digitalización de archivos históricos:** puede integrarse en un flujo de segmentación de líneas seguido de transcripción y revisión humana, dado su CER de 0,1695 en dev, aceptable solo con postproceso humano.
- **Aumento y evaluación de modelos OCR sobre dominios históricos:** el script `exp42_pinkas/pinkas_augment.py` y el registro de resultados permiten evaluar el efecto del aumento de datos en tareas de HTR hebreo.
- **Validación de métricas CER/WER en manuscritos antiguos:** sirve de referencia para calibrar métricas de error en líneas manuscritas con escritura cursiva hebrea.
- **Generación de predicciones para inspección cualitativa:** el archivo `dev_predictions.tsv` incluido en el repo permite analizar errores sistemáticos del decodificador CTC sobre las páginas de dev.

## Benchmarks y rendimiento

| Conjunto | Métrica | Valor |
|---|---|---|
| Dev (3 páginas, 108 líneas, contraste estirado, greedy) | CER | 0.1695 |
| Dev (3 páginas, 108 líneas, contraste estirado, greedy) | WER | 0.5295 |

No se han publicado resultados de benchmarks adicionales en la información disponible (no hay MMLU, HumanEval, GSM8K ni comparativas con modelos HTR estándar).

## Requisitos de hardware

- Con 5,3 millones de parámetros, el modelo cabe en CPU y en cualquier GPU de consumo actual.
- VRAM estimada para inferencia en FP32: en torno a 21 MB solo de pesos, más activaciones y overhead del runtime; holgadamente por debajo de 1 GB.
- GPU recomendadas: no requiere GPU dedicada; una RTX 4060 o superior acelera la inferencia de forma significativa, aunque una CPU moderna es suficiente para uso por lotes.
- Opciones de despliegue: carga directa con `safetensors` desde Hugging Face; no se documenta integración con vLLM, llama.cpp, Ollama ni TGI (poco relevantes para un CRNN de OCR).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| exp42-crnn-p3augft-aug-fixed100-f2k3p-seed43 | CRNN + CTC (HTR Pinkas) | 5.329.926 | No aplica | CER 0,1695 / WER 0,5295 en dev | MIT | Hub, 0 descargas |
| exp42-crnn-p3pre-aug-pinkasglyph-k3p-llmgen-50k | CRNN + CTC (checkpoint base) | No disponible | No aplica | No disponible | No disponible | Hub |
| Otros HTR sobre Pinkas (Rabaev et al. 2019) | Modelos de reconocimiento de mano | No disponible | No aplica | Reportados en el artículo original, no verificados aquí | Datos CC-BY-4.0 | Zenodo |
| OCR genéricos (Tesseract, Kraken) | Línea/componente/visión | No disponible | No aplica | No reportados en esta información | Variadas | Múltiples |

La comparativa con otros modelos HTR específicos para el corpus Pinkas no está disponible con cifras verificables en la información proporcionada.

## Limitaciones y advertencias

- Error alto en palabras: WER de 0,5295 en dev implica que más de la mitad de las palabras presentan al menos un error. No es apto para transcripción sin revisión humana.
- Evaluación reducida: el conjunto de dev son solo 3 páginas (108 líneas), lo que da métricas con alta varianza y poca fiabilidad estadística.
- Sesgo de dominio: entrenado exclusivamente sobre el corpus Pinkas (manuscritos hebreos históricos); el rendimiento fuera de ese dominio o en otras lenguas no está caracterizado.
- Limitación de semilla y planificación: el modelo corresponde a una semilla (43) y a una planificación de 100 épocas; el modelo final se eligió sin selección guiada por dev, por lo que puede no ser óptimo.
- No documentado: no hay idiomas soportados declarados en la model card, ni cuantizaciones, ni pipeline declarado en el Hub.
- Licencia MIT en los pesos; los datos originales Pinkas están bajo CC-BY-4.0, atribución requerida para el corpus fuente.
- Uso comercial permitido por la licencia MIT, pero el estado experimental y las métricas hacen desaconsejable cualquier uso en producción sin evaluación previa y postproceso.
- Modelo de cero descargas y sin modelo card extendida: la reproducibilidad depende de los archivos `results.json`, `dev_predictions.tsv` y el log de entrenamiento incluidos en el repo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-fixed100-f2k3p-seed43
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k3p-llmgen-50k
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): https://zenodo.org/
- Repositorio de Hugging Face (artefactos `model.safetensors`, `results.json`, `dev_predictions.tsv`, log de entrenamiento): https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-fixed100-f2k3p-seed43/tree/main
