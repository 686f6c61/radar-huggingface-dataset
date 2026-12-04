# cyttic/exp42-crnn-p3ft-k1p-seed43

## Resumen

exp42-crnn-p3ft-k1p-seed43 es un modelo de reconocimiento óptico de escritura manuscrita (OCR/HWR) desarrollado por el usuario cyttic dentro del proyecto experimental exp42, un "pilot" centrado en la transcripción de manuscritos históricos hebreos del corpus Pinkas. Se trata de una red neuronal convolucional recurrente (CRNN) con decodificación CTC, no de un transformer generativo, y su función es convertir imágenes de líneas de texto manuscrito en secuencias de caracteres.

El modelo es un ajuste fino (finetune) del checkpoint cyttic/exp42-crnn-p3pre-pinkasglyph-k1p-llmgen-50k, entrenado con solo 12 líneas reales del corpus Pinkas procedentes de una página de adaptación, con semilla 43. Con 5.329.926 parámetros, es un modelo muy pequeño orientado a una tarea concreta y a un dominio muy específico.

Su relevancia es limitada y experimental: los resultados publicados en la model card son modestos (CER 0,5969 y WER 0,9830 sobre 3 páginas de desarrollo y 108 líneas con decodificación greedy), lo que indica que el modelo aún está en fase de investigación. No obstante, resulta interesante como ejemplo de adaptación de bajo coste de un lector CRNN a un corpus histórico concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision-secuencia, no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (orientado a manuscrito hebreo del corpus Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con función de pérdida CTC, un esquema clásico en reconocimiento de texto en imágenes: una pila convolucional extrae características visuales de la línea de texto y una capa recurrente modela la secuencia, que se decodifica con CTC para alinear caracteres sin segmentación previa. El modelo parte de un checkpoint preentrenado (cyttic/exp42-crnn-p3pre-pinkasglyph-k1p-llmgen-50k) y se ajusta con 12 líneas reales del corpus Pinkas procedentes de una única página de adaptación, con semilla 43.

Los datos de entrenamiento provienen del Pinkas Dataset (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019, licencia CC-BY-4.0). El ajuste se realizó sobre líneas reales, presumiblemente tras una fase previa de preentrenamiento con datos generados (el sufijo "llmgen" del checkpoint base sugiere generación sintética mediante un LLM). No se dispone de información sobre número total de tokens, composición completa del dataset ni uso de RLHF o DPO, que no aplican a este tipo de modelo.

## Capacidades

- Reconocimiento de texto manuscrito en imágenes de líneas (transcripción de secuencias de caracteres a partir de píxeles).
- Decodificación CTC greedy para generar la secuencia de salida.
- Adaptación a un dominio concreto: manuscrito histórico hebreo del corpus Pinkas.
- No dispone de tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- Capacidades multilingües no documentadas; el modelo está orientado a un único corpus.
- No dispone de modo thinking, visión general, audio ni otras capacidades multimodales más allá del OCR de líneas.

## Casos de uso

- Digitalización de manuscritos históricos hebreos: el modelo puede procesar imágenes de líneas del corpus Pinkas y producir transcripciones preliminares que un revisor humano corrija después, dado su CER elevado.
- Investigación en HWR de bajo recurso: sirve como punto de partida para experimentos de ajuste fino con pocas líneas anotadas, replicando la metodología del pilot exp42.
- Generación de transcripciones auxiliares para indexación: las salidas pueden alimentar motores de búsqueda sobre colecciones manuscritas, aceptando la necesidad de corrección posterior.
- Evaluación comparativa de arquitecturas CRNN frente a modelos transformer en OCR histórico, usando los resultados de dev_predictions.tsv como referencia.
- Prototipado rápido en pipelines de OCR: al pesar solo 5,3 M de parámetros, puede integrarse en entornos con recursos muy limitados para pruebas de concepto.
- Anotación asistida (pre-anotación): el modelo propone transcripciones que aceleran el etiquetado manual de nuevas líneas del corpus, aunque la calidad actual exige revisión exhaustiva.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0,5969 | 3 paginas de dev, 108 lineas, decodificacion greedy |
| WER | 0,9830 | 3 paginas de dev, 108 lineas, decodificacion greedy |

No se han publicado resultados adicionales de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no son aplicables a un modelo de OCR.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB con pesos en fp32 (5,3 M de parámetros, ~21 MB de pesos), por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU moderna es suficiente; incluso CPU es viable para inferencia por lotes pequeños.
- Cabe en GPU consumer: sí, en cualquier modelo (GTX 1050, RTX 3060, RTX 4090, etc.), con un consumo de memoria mínimo.
- Opciones de despliegue: carga directa con PyTorch y safetensors; no se documenta soporte específico para vLLM, llama.cpp, Ollama o TGI (herramientas orientadas a LLM, no a CRNN de OCR).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | CER | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-p3ft-k1p-seed43 | 5,3 M | OCR de lineas manuscritas (Pinkas) | 0,5969 | MIT | Hugging Face |
| cyttic/exp42-crnn-p3pre-pinkasglyph-k1p-llmgen-50k (checkpoint base) | no disponible | OCR de lineas manuscritas (Pinkas) | no disponible | no disponible | Hugging Face |
| Modelos OCR genericos (p. ej. TrOCR, Kraken) | no disponible en esta ficha | OCR de texto impreso/manuscrito | no disponible | variable | Hugging Face / repos publicos |

No se dispone de datos comparativos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa fiable con alternativas.

## Limitaciones y advertencias

- Rendimiento bajo en el conjunto de desarrollo: CER 0,5969 y WER 0,9830 indican que la mayoría de las palabras se transcriben incorrectamente; no es apto para producción sin revisión humana.
- Entrenado con solo 12 líneas reales de una única página de adaptación, lo que limita gravemente su generalización.
- Sesgos conocidos: no documentados, pero el modelo está sesgado hacia el estilo caligráfico y el vocabulario del corpus Pinkas.
- Riesgo elevado de errores de alucinación de caracteres en la decodificación CTC, especialmente en líneas con contraste o caligrafía no vistas.
- Limitaciones de idioma: no se documentan idiomas soportados; el dominio es el hebreo manuscrito histórico.
- Licencia MIT permite uso comercial, pero la calidad actual hace desaconsejable su uso en entornos productivos sin validación.
- El modelo base y los datos Pinkas tienen su propia licencia (CC-BY-4.0 para el dataset); conviene revisar la atribución requerida al reutilizar datos derivados.
- No hay información sobre cuantizaciones ni formatos alternativos de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3ft-k1p-seed43
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p3pre-pinkasglyph-k1p-llmgen-50k
- Pinkas Dataset (Zenodo 2019, Rabaev, Kurar Barakat, El-Sana): https://zenodo.org/record/3231736 (referencia citada en la model card; no se proporciona URL exacta en la información disponible)
