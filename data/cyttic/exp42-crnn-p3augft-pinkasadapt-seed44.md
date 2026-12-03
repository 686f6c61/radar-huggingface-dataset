# cyttic/exp42-crnn-p3augft-pinkasadapt-seed44

## Resumen

exp42-crnn-p3augft-pinkasadapt-seed44 es un modelo de reconocimiento óptico de escritura manuscrita (HTR, *handwritten text recognition*) desarrollado por cyttic dentro de una serie experimental denominada exp42, orientada al análisis de documentos históricos hebreos. Se trata de una red neuronal convolucional recurrente (CRNN) con función de pérdida CTC, especializada en transcribir líneas de texto manuscrito del corpus Pinkas (registros comunitarios judíos históricos). No es un modelo de lenguaje generativo: es un lector de líneas de imagen a texto.

El modelo parte de un *checkpoint* previo del mismo autor (`cyttic/exp42-crnn-p3pre-aug-pinkasglyph-llmgen-50k`) y se ha afinado con 564 líneas reales del corpus Pinkas procedentes de 18 páginas adaptadas. Con 5.329.926 parámetros, es un modelo muy compacto, pensado para tareas de transcripción especializada y no para uso general.

Su relevancia es acotada pero concreta: demuestra una estrategia de adaptación de dominio sobre datos históricos reales con muy pocos ejemplos (564 líneas), reportando un CER de 0.1055 y un WER de 0.3693 en el conjunto de desarrollo. Es un artefacto de investigación reproducible (semilla 44, log de entrenamiento incluido) más que un modelo listo para producción general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con decodificación CTC |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de líneas de imagen, no de texto) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (orientado a escritura manuscrita hebrea del corpus Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con salida CTC, el esquema clásico para HTR de líneas: una pila convolucional extrae características de la imagen de la línea y una capa recurrente modela la secuencia antes de la decodificación CTC. El modelo se inicializa desde `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-llmgen-50k` y se afina con 564 líneas reales del corpus Pinkas extraídas de 18 páginas de adaptación, con semilla 44. La model card indica explícitamente que la aumentación de datos en tiempo de entrenamiento está desactivada (*train-time augmentation: off*).

No se detallan en la información disponible el número de tokens de entrenamiento, la composición completa del dataset más allá del subconjunto Pinkas, ni si se aplicaron técnicas de RLHF/DPO (no aplicables a un modelo CTC de este tipo). La innovación principal es metodológica: adaptación de dominio de un modelo preentrenado con datos sintéticos/generados por LLM a líneas manuscritas reales con un volumen muy reducido de ejemplos.

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea (imagen de línea a transcripción).
- Decodificación CTC codiciosa (*greedy*) reportada en la evaluación.
- Especialización en escritura manuscrita hebrea del corpus Pinkas.
- No dispone de tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No tiene modo de razonamiento (*thinking*) ni capacidades de visión general más allá de la lectura de líneas.
- Capacidades multilingües: no disponible; el modelo está orientado a un único dominio documental.

## Casos de uso

- Transcripción de registros comunitarios históricos: el modelo convierte imágenes de líneas manuscritas del corpus Pinkas en texto, adecuado para digitalizar archivos históricos judíos con un modelo ligero.
- Investigación en HTR de bajo recurso: sirve como punto de partida para estudiar adaptación de dominio con pocos cientos de líneas reales.
- Reproducción de experimentos: al incluir semilla, log de entrenamiento y predicciones de desarrollo, permite replicar el resultado CER 0.1055 / WER 0.3693.
- Preetiquetado asistido para revisión humana: dado su WER de 0.3693, puede generar transcripciones iniciales que un revisor humano corrija, acelerando el etiquetado de nuevos documentos.
- Evaluación comparativa de estrategias de aumentación: al estar documentado con aumentación desactivada, sirve como referencia frente a variantes del mismo autor con aumentación activa.
- Integración en pipelines de digitalización de archivos: por su tamaño (5,3 M de parámetros) puede ejecutarse en CPU o GPU modesta dentro de flujos de procesamiento por lotes de imágenes de líneas.

## Benchmarks y rendimiento

| Conjunto | Métrica | Valor |
|---|---|---|
| Dev (3 páginas, 108 líneas, contraste estirado, greedy) | CER | 0.1055 |
| Dev (3 páginas, 108 líneas, contraste estirado, greedy) | WER | 0.3693 |

No se han publicado resultados de benchmarks en la información disponible más allá de las métricas de desarrollo anteriores.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja por el tamaño del modelo (5,3 M de parámetros); cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; una GTX 1650, RTX 3060 o superior es más que suficiente, y la inferencia en CPU es viable.
- Cabe en GPU consumer: sí, en cualquier modelo actual e incluso en hardware embebido.
- Opciones de despliegue: al ser un modelo CRNN con pesos safetensors, requiere el código de inferencia del autor o un *wrapper* compatible con CTC; no es compatible con vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-p3augft-pinkasadapt-seed44 | 5.329.926 | no disponible | CER 0.1055 / WER 0.3693 (dev) | MIT | Hugging Face |
| cyttic/exp42-crnn-p3pre-aug-pinkasglyph-llmgen-50k | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otros modelos HTR de la serie exp42 del mismo autor | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Modelo altamente especializado: solo transcribe líneas manuscritas del dominio Pinkas; no es un modelo de propósito general.
- WER elevado (0.3693): la tasa de error a nivel de palabra es considerable, por lo que requiere revisión humana en producción.
- Conjunto de evaluación muy pequeño (3 páginas, 108 líneas): las métricas tienen alta varianza y no garantizan generalización.
- Entrenado con solo 564 líneas reales de 18 páginas: riesgo de sobreajuste al dominio y baja robustez ante variaciones de escritura, soporte o calidad de imagen.
- Aumentación desactivada en entrenamiento: puede ser menos robusto que variantes del mismo autor con aumentación.
- Riesgo de alucinación: en decodificación CTC puede producir caracteres o palabras espurias en zonas de imagen ruidosas.
- Sesgos conocidos: no documentados; el corpus Pinkas tiene una distribución histórica y geográfica concreta.
- Licencia MIT: permite uso comercial, pero el corpus de origen (Pinkas Dataset, Zenodo 2019, CC-BY-4.0) impone atribución sobre los datos.
- No compatible con servidores de inferencia estándar de LLM; requiere un pipeline HTR específico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-pinkasadapt-seed44
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-llmgen-50k
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): https://zenodo.org (referencia citada en la model card; URL exacta no disponible)
