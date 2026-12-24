# cyttic/hmt-trocrctc-geom1-s43

## Resumen

`cyttic/hmt-trocrctc-geom1-s43` es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) basado en TrOCR con cabeza CTC, desarrollado por el usuario cyttic como parte de un estudio de aumento de datos denominado "htr-metrics-transfer". El modelo corresponde a una ejecución concreta: arquitectura `trocrctc`, aumento de datos `geom1` y semilla `43`.

El problema que resuelve es la transcripción de texto manuscrito en hebreo, tratado como una tarea de reconocimiento secuencia a secuencia mediante decodificación CTC. Se entrenó sobre el split de entrenamiento del dataset `cyttic/hhd-optionb-split`, excluyendo los escritores de validación, y se evaluó sobre el conjunto de test "HHD Option-B" con decodificación voraz y sin modelo de lenguaje, obteniendo un CER de 0,0792 y un WER de 0,3452.

Es relevante en el contexto de investigación en HTR porque documenta de forma reproducible el efecto de una política de aumento geométrico concreta y una semilla fija sobre las métricas de transferencia de reconocimiento, con los detalles completos en el archivo `results.json` referenciado por el autor. El repositorio pesa 0,3 GB y los pesos suman 87.279.756 parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TrOCR con cabeza CTC (tag `trocrctc`); detalles internos no disponibles |
| Parametros totales | 87.279.756 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hebreo (`he`) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo pertenece a la familia TrOCR aplicada a HTR, con decodificación CTC como mecanismo de salida a nivel de secuencia. La nomenclatura del repositorio indica la variante `trocrctc`, un estudio de aumento de datos llamado "htr-metrics-transfer" con la política `geom1`, y una semilla de entrenamiento fija de 43.

El entrenamiento se realizó sobre el split de entrenamiento de `cyttic/hhd-optionb-split`, excluyendo a los escritores que forman el conjunto de desarrollo, lo que convierte la evaluación en una prueba de generalización a escritores no vistos. La evaluación reportada se hizo sobre el test "HHD Option-B" con decodificación voraz y sin modelo de lenguaje, arrojando CER 0,0792 y WER 0,3452. No se dispone de información sobre volumen de tokens, composición del corpus, uso de RLHF o DPO, ni sobre innovaciones técnicas adicionales más allá del esquema de aumento geométrico aplicado.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) en hebreo mediante decodificación CTC.
- Transcripción de líneas de texto a secuencia de caracteres con salida greedy en la evaluación publicada.
- Operación sin modelo de lenguaje externo (decodificación puramente acústica/visual).
- Capacidad de transferencia a escritores no vistos, dada la partición por escritor del entrenamiento.
- Generación de texto libre, razonamiento, código, matemáticas, visión general, tool calling, agentes y multimodalidad: no disponibles en la información proporcionada.

## Casos de uso

- Digitalización de archivos históricos en hebreo: el modelo transcribe líneas manuscritas a texto plano con un CER de 0,0792 en el test publicado, útil para proyectos de preservación documental.
- Extracción de texto de formularios y registros manuscritos: al estar entrenado con partición por escritor, es adecuado para documentos con caligrafías no vistas durante el entrenamiento.
- Investigación en aumento de datos para HTR: sirve como punto de referencia reproducible (aumento `geom1`, semilla 43) para comparar políticas de aumento sobre las métricas CER y WER.
- Construcción de pipelines de OCR/HTR en producción con post-procesado lingüístico: al no incluir modelo de lenguaje, el modelo se puede combinar con un corrector ortográfico o un LM externo para reducir el WER de 0,3452.
- Etiquetado asistido de corpus manuscritos: puede generar transcripciones iniciales que luego se revisan manualmente, reduciendo el coste de anotación.
- Evaluación comparativa de arquitecturas CTC frente a modelos seq2seq en hebreo: proporciona una línea base con métricas numéricas y configuración de semilla explícita.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| CER (HHD Option-B test, greedy, sin LM) | 0,0792 |
| WER (HHD Option-B test, greedy, sin LM) | 0,3452 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible. No se dispone de comparación numérica con modelos similares dentro de la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 87,3 millones de parámetros, los pesos en precisión completa ocupan aproximadamente 0,35 GB, y en fp16 alrededor de 0,17 GB, más el coste de activaciones y del procesador de imagen asociado a TrOCR.
- GPU recomendadas: no disponibles; por tamaño, cualquier GPU con al menos 2 GB de VRAM debería ser suficiente, pero no hay datos publicados de latencia ni de configuración de referencia.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU de consumo moderna; no se especifican modelos concretos.
- Opciones de despliegue: no disponibles; el formato safetensors permite cargarlo con la librería `transformers`, pero no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/hmt-trocrctc-geom1-s43 | 87.279.756 | no disponible | CER 0,0792 / WER 0,3452 (HHD Option-B) | cc-by-nc-sa-4.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos sobre modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Restricción de licencia: cc-by-nc-sa-4.0 prohíbe el uso comercial y exige compartir bajo la misma licencia las obras derivadas.
- El modelo solo está entrenado y validado para hebreo (`he`); no hay evidencia de soporte para otros idiomas.
- Riesgo de alucinación inherente a la decodificación CTC sin modelo de lenguaje: el WER de 0,3452 indica una tasa alta de errores a nivel de palabra que conviene corregir con post-procesado.
- Es un modelo de investigación derivado de un estudio de aumento de datos concreto; no se documentan pruebas de robustez fuera del dominio HHD Option-B.
- No hay información sobre sesgos, comportamiento con escrituras degradadas, resolución de imagen requerida ni limitaciones de longitud de secuencia.
- El repositorio tiene 0 descargas y 0 likes, y no se documenta pipeline de Hugging Face; su madurez de producción es limitada.
- No se especifica compatibilidad con cuantización ni con motores de inferencia de alto rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/hmt-trocrctc-geom1-s43
- Dataset de entrenamiento referenciado: `cyttic/hhd-optionb-split` (sin URL directa en la información proporcionada)
- Archivo de resultados referenciado: `results.json` en el repositorio del modelo (sin URL directa en la información proporcionada)
