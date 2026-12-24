# cyttic/exp42-crnn-real-aug-f1k12p-seed43

## Resumen

exp42-crnn-real-aug-f1k12p-seed43 es un modelo experimental de reconocimiento de texto manuscrito (OCR de línea) desarrollado por cyttic dentro de su línea de trabajo «Pinkas pilot (exp42)». Se trata de una red neuronal recurrente convolucional (CRNN) con salida CTC, entrenada desde cero sobre 374 líneas reales del dataset Pinkas correspondientes a 12 páginas adaptadas, con aumento de datos activado durante el entrenamiento y semilla fija 43.

El modelo aborda un problema muy concreto: la lectura de líneas manuscritas históricas en hebreo del corpus Pinkas (actas comunitarias), donde los enfoques genéricos de OCR fallan por la caligrafía cursiva, la variabilidad de la tinta y el estado del papel. Con 5,3 millones de parámetros, es un modelo pequeño, entrenable y desplegable en hardware muy modesto, pensado más como experimento reproducible de investigación que como producto final.

Su relevancia ahora es metodológica: documenta un punto de la ablación (augmentation real, 12 páginas, semilla 43) con métricas de dev claras (CER 0,1301; WER 0,4177) y predicciones publicadas, lo que permite comparar variantes del pipeline experimental. La licencia CC-BY-NC-SA-4.0 restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional + recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 (5,33 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de OCR de linea; no gestiona contexto textual) |
| Tipos de cuantizacion | no disponible (solo safetensors en precision de entrenamiento) |
| Idiomas soportados | no disponibles en metadatos; el corpus de entrenamiento es hebreo manuscrito historico (Pinkas) |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una CRNN con decodificación CTC: las capas convolucionales extraen rasgos visuales de la imagen de la línea de texto y las capas recurrentes modelan la secuencia antes de la capa de salida CTC, que alinea la salida con la transcripción sin necesidad de segmentación carácter a carácter. Se entrena «from scratch» (sin inicialización desde un modelo preentrenado) sobre 374 líneas reales de 12 páginas adaptadas del dataset Pinkas.

El entrenamiento incorpora aumento de datos en tiempo de ejecución (módulo `exp42_pinkas/pinkas_augment.py`) con un pliegue de rotación A1. El particionado deja fuera seis páginas held-out (pinkas:Page 130_2, 115_1, 121_2, 130_1, 107_1 y 122_1) y usa 3 páginas de desarrollo (108 líneas) para evaluar. Los datos proceden del Pinkas Dataset de Rabaev, Kurar Barakat y El-Sana (Zenodo 2019, CC-BY-4.0). El run se ejecutó con la semilla 43 para reproducibilidad.

## Capacidades

- Reconocimiento óptico de texto manuscrito a nivel de línea con transcripción alineada mediante CTC.
- Lectura de escritura hebrea cursiva de documentos históricos (corpus Pinkas), condicionada a la distribución de entrenamiento.
- Decodificación greedy para la generación de transcripciones.
- Robustez parcial a variaciones de la línea gracias al augmentation de entrenamiento (rotación).
- No dispone de generación de texto libre, diálogo, tool calling, razonamiento multi-paso, visión general, audio ni capacidades de agente.

## Casos de uso

- Transcripción histórica asistida: convertir escaneos de líneas de actas comunitarias (Pinkas) en texto hebreo editable, reduciendo el trabajo manual previo a la revisión humana.
- Digitalización de fondos archivísticos: como componente de un pipeline de OCR línea a línea tras segmentar las páginas, aplicable a colecciones con el mismo tipo de escritura.
- Investigación en HTR (Handwritten Text Recognition) histórica: línea base reproducible con semilla fija y métricas de dev publicadas para comparar con modelos mayores (TrOCR, modelos basados en Transformer).
- Búsqueda por texto en archivos manuscritos: generar transcripciones aproximadas para indexar y hacer búsqueda orientativa en colecciones, con acuse de revisión humana para citas exactas.
- Prototipado académico en hardware limitado: con 5,3 M de parámetros se puede entrenar y evaluar en una GPU consumer, lo que facilita experimentos de ablación con augmentation y particiones de datos.
- Generación de datos etiquetados: usar las predicciones y las métricas asociadas como referencia para armar conjuntos de entrenamiento adicionales.
- Comparativa de técnicas de augmentation sobre manuscrito hebreo: el nombre del run (aug, f1k12p, seed43) y los artefactos de resultados permiten reproducir comparaciones controladas.

## Benchmarks y rendimiento

Datos de evaluación publicados en la model card sobre el conjunto de desarrollo (3 páginas, 108 líneas, contraste estirado, decodificación greedy):

| Conjunto | CER | WER | Filas | Decodificacion | Preprocesado |
|---|---|---|---|---|---|
| Dev (3 paginas, 108 lineas) | 0,1301 | 0,4177 | 108 | Greedy | Contraste estirado |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible; este es un modelo de OCR y esas pruebas no son aplicables.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el modelo tiene 5,33 M de parámetros y el repo ocupa 0,0 GB. La memoria dominante será la de las activaciones de la CRNN a lo largo de la línea.
- GPU recomendadas: cualquier GPU con compute capability moderna; una GPU integrada o CPU puede bastar dado el tamaño. Para entrenamiento, una RTX 4090 o superior acelera las ablaciones; A100/H100 no son necesarias.
- Cabe en GPU consumer: sí, y muy holgadamente (incluso en CPU para inferencia por lotes pequeños).
- Opciones de despliegue: PyTorch directo (safetensors); exportación a ONNX posible mediante conversión propia; no hay GGUF ni llama.cpp porque no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-real-aug-f1k12p-seed43 | CRNN + CTC | 5,33 M | N/A (OCR de linea) | CC-BY-NC-SA-4.0 | Hugging Face (cyttic) |
| TrOCR (Microsoft) | Transformer encoder-decoder (ViT + texto) | ~62 M (small) a ~558 M (large) | 384-512 px de imagen | MIT (según variante) | Hugging Face |
| Modelos Tesseract (LSTM) | LSTM + CTC | ~few M | N/A | Apache 2.0 | Repositorio OCR estándar |
| Variantes exp42 de cyttic | CRNN + CTC | ~5 M | N/A | CC-BY-NC-SA-4.0 | Hugging Face |

No hay una comparativa con métricas equivalentes sobre Pinkas disponible en la información; el modelo se posiciona como experimento de investigación frente a HTR genéricos como TrOCR, con la ventaja de ser entrenable desde cero en hardware modesto y la desventaja de la licencia no comercial.

## Limitaciones y advertencias

- Entrenamiento muy acotado: 374 líneas reales de 12 páginas; la generalización fuera de ese subconjunto de Pinkas es esperablemente pobre.
- Métricas de dev modestas: CER 0,1301 y WER 0,4177 implican que aproximadamente 1 de cada 8 caracteres se transcribe mal y más de 2 de cada 5 palabras contienen error; no apto para transcripción sin revisión humana.
- Sin información de idiomas declarada en metadatos; el vocabulario y la escritura cubiertos son los del corpus Pinkas (hebreo cursivo histórico), no siquiera hebreo moderno impreso.
- Riesgo de alucinación típico de CTC en líneas cortas o degradadas: el modelo puede omitir o repetir caracteres y «completar» tramos ilegibles.
- Licencia CC-BY-NC-SA-4.0: uso comercial prohibido y obras derivadas bajo la misma licencia con atribución; restringe la integración en productos comerciales.
- Sesgos de dominio: el preprocesado de evaluación usa contraste estirado; sin ese tratamiento el rendimiento puede caer y no está documentado en la model card.
- Documentación escasa: sin ficha de pipeline, sin idiomas declarados y con el log de entrenamiento y predicciones adjuntos, pero sin un README exhaustivo.
- El repositorio muestra 0 descargas y 0 likes; es un experimento aislado sin garantía de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-aug-f1k12p-seed43
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019): https://zenodo.org/record/ (entrada de Zenodo no disponible con URL exacta)
- Repositorio de código asociado (exp42_pinkas/pinkas_augment.py): no disponible
- Paper «The Pinkas Dataset»: no disponible en la información proporcionada
- Entradas de resultados adjuntas en el repo: model.safetensors, results.json, dev_predictions.tsv, train log (accesibles desde la URL de Hugging Face)
