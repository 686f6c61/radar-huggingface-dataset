# cyttic/exp42-crnn-hhdaugft-aug-f1k12p

## Resumen

`exp42-crnn-hhdaugft-aug-f1k12p` es un modelo de reconocimiento óptico de caracteres manuscritos (HTR) basado en una red convolucional recurrente (CRNN) con decodificación CTC, desarrollado por el usuario `cyttic` dentro de la serie experimental "Pinkas pilot" (exp42). El modelo parte de un ajuste fino del checkpoint `cyttic/optionb-crnn-hhdonly-aug-s42` y se entrena con 374 líneas reales del dataset Pinkas de 12 páginas adaptadas, con aumento de datos activado durante el entrenamiento.

Su relevancia es acotada: no es un modelo de propósito general ni un LLM, sino un lector de líneas manuscritas orientado a documentos históricos del corpus Pinkas. Con 5.329.926 parámetros de pesos completos según los metadatos del Hub, es un modelo pequeño pensado para investigación en transcripción de manuscritos, no para despliegue comercial (licencia CC-BY-NC-SA 4.0).

El ajuste reportado por el autor alcanza un CER de 0.1092 y un WER de 0.3555 sobre un conjunto de desarrollo de 3 páginas (108 líneas) con contraste estirado y decodificación greedy.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CRNN para lectura de líneas manuscritas: capas convolucionales para extracción de características visuales seguidas de capas recurrentes y una cabeza CTC que permite alinear secuencias sin segmentación explícita a nivel de carácter. Se trata de un ajuste fino (finetune) del checkpoint `cyttic/optionb-crnn-hhdonly-aug-s42`, con semilla 42, sobre 374 líneas reales del dataset Pinkas correspondientes a 12 páginas adaptadas.

El entrenamiento incluyó aumento de datos mediante el script `exp42_pinkas/pinkas_augment.py`, con una rotación "A1 rotation fold 1". Las páginas retenidas (held-out) fueron pinkas:Page 130_2, pinkas:Page 115_1, pinkas:Page 121_2, pinkas:Page 130_1, pinkas:Page 107_1 y pinkas:Page 122_1. No se documenta en la información disponible el número total de tokens de entrenamiento ni el uso de RLHF o DPO, algo esperable en un modelo de visión para transcripción.

## Capacidades

- Reconocimiento de texto manuscrito en líneas de documentos históricos (corpus Pinkas).
- Transcripción a nivel de secuencia mediante decodificación CTC (greedy en la evaluación reportada).
- Aumento de datos aplicado en entrenamiento (rotación A1 fold 1) para robustez frente a variaciones de orientación.
- Procesamiento sobre imágenes con contraste estirado, según la configuración de evaluación del autor.
- No se documentan capacidades de generación de texto libre, razonamiento, código, matemáticas, tool calling, agentes ni multimodalidad más allá de la lectura de imagen a texto.

## Casos de uso

- Digitalización de registros históricos: el modelo puede transcribir líneas manuscritas de páginas del corpus Pinkas, útil en proyectos de preservación documental donde se necesita texto plano a partir de escaneos.
- Investigación en HTR: sirve como punto de partida (checkpoint base) para experimentos de ajuste fino con más páginas o dominios adicionales, dado su tamaño reducido.
- Evaluación comparativa de aumento de datos: al estar etiquetado con la estrategia de augmentation concreta, permite medir el impacto de la rotación A1 fold 1 frente a otros checkpoints de la serie `crnn_f1k12p`.
- Generación de predicciones de referencia en conjuntos de desarrollo: los archivos `dev_predictions.tsv` y `results.json` incluidos en el repo permiten reproducir y auditar el CER/WER reportado.
- Prototipado de pipelines de transcripción línea a línea: el modelo puede integrarse en un sistema que recorte líneas de un escaneo y las pase secuencialmente por el lector CTC.
- Análisis de errores en manuscritos históricos: con CER 0.1092 y WER 0.3555 en dev, es adecuado para estudios de error (sustituciones, inserciones, borrados) antes de escalar a modelos mayores.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Configuracion |
|---|---|---|---|
| CER | 0.1092 | Dev (3 paginas, 108 lineas) | Contraste estirado, greedy |
| WER | 0.3555 | Dev (3 paginas, 108 lineas) | Contraste estirado, greedy |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible; estos no aplican a un modelo de HTR.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 5,3 M de parámetros en safetensors, la huella de pesos es del orden de decenas de MB en fp32, pero no se documenta el pico de memoria de activaciones.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU consumer moderna debería poder ejecutar el modelo, aunque no hay datos de latencia ni throughput.
- Cabe en GPU consumer: previsiblemente sí por el tamaño de parámetros, aunque el autor no lo confirma.
- Opciones de despliegue: no disponible; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (no son formatos típicos para CRNN CTC).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cyttic/exp42-crnn-hhdaugft-aug-f1k12p` | 5.329.926 | no disponible | CER 0.1092 / WER 0.3555 en dev (108 lineas) | cc-by-nc-sa-4.0 | Hugging Face, 0 descargas |
| `cyttic/optionb-crnn-hhdonly-aug-s42` (checkpoint base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otros modelos HTR de la serie `cyttic` | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparativa numérica queda limitada al checkpoint base y a las métricas de desarrollo del propio modelo.

## Limitaciones y advertencias

- Licencia CC-BY-NC-SA 4.0: prohíbe el uso comercial; cualquier producto comercial requiere autorización expresa del autor.
- Entrenado sobre un conjunto muy reducido (374 líneas reales de 12 páginas adaptadas), lo que limita la generalización a otros manuscritos o estilos caligráficos.
- El CER/WER reportado se mide en 3 páginas de desarrollo con contraste estirado y decodificación greedy; el rendimiento en condiciones distintas (sin preprocesado, otras resoluciones) no está documentado.
- Riesgo de alucinación en el sentido de transcripciones incorrectas: WER 0.3555 implica que aproximadamente un tercio de las palabras pueden contener errores, por lo que requiere revisión humana en uso documental.
- Sin información sobre sesgos, idiomas ni comportamiento fuera del dominio Pinkas; no debe asumirse soporte multilingüe.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño reportado es 0.0 GB: señales de un experimento de investigación no validado externamente.
- No se proporcionan instrucciones de inferencia, tokenizador ni pipeline en la model card; el pipeline de la ficha del Hub figura como "no disponible".

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-hhdaugft-aug-f1k12p
- Checkpoint base: https://huggingface.co/cyttic/optionb-crnn-hhdonly-aug-s42
- Dataset Pinkas: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0); el identificador exacto de Zenodo no está disponible en la información proporcionada.
