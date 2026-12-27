# cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n500-o43-s44

## Resumen
`optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n500-o43-s44` es un modelo de reconocimiento de texto manuscrito (line reader) desarrollado por el usuario cyttic y publicado en Hugging Face bajo licencia MIT. Se trata de una red neuronal convolucional recurrente (CRNN) con capas CTC, de arquitectura estilo PyLaia: cinco bloques convolucionales seguidos de una BiLSTM de tres capas. Cuenta con 5.329.926 parámetros y está entrenada sobre el split Option-B de HHD (`cyttic/hhd-optionb-split`).

Su relevancia principal es experimental: forma parte de una curva de aprendizaje (learning curve) sobre 500 líneas de entrenamiento procedentes de 31 escritores, partiendo del modelo preentrenado `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`. El objetivo es medir el rendimiento de la arquitectura con datos escasos y aumento de datos activado.

El mejor checkpoint corresponde a la época 62 sobre un conjunto de desarrollo fijo del 20 % de escritores (sin fase 2). En el conjunto de test (955 líneas, decodificación greedy, entrada con contraste estirado) obtiene CER 0,0980 y WER 0,4033.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN con CTC (5 bloques convolucionales + BiLSTM de 3 capas, estilo PyLaia) |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de líneas; la longitud depende de la entrada) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
La arquitectura es una CRNN clásica de reconocimiento de líneas: cinco bloques convolucionales que extraen características visuales de la línea de texto y una BiLSTM de tres capas que modela la secuencia, con decodificación CTC. Sigue el esquema habitual de PyLaia para HTR (handwritten text recognition).

Se entrenó con el split HHD Option-B (`cyttic/hhd-optionb-split`), en la ejecución `lc_wgsaug_n500_o43_s44` con semilla 44, partiendo del checkpoint preentrenado `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`. El ajuste usa 500 líneas de entrenamiento de 31 escritores (subconjuntos anidados de escritores, SUBSET_SEED 43) y aumento de datos activado en tiempo de entrenamiento (script `exp42_pinkas/pinkas_augment.py`). El mejor resultado se alcanzó en la época 62 sobre el conjunto de desarrollo fijo del 20 % de escritores, sin fase 2. No se documenta uso de RLHF/DPO ni de datos adicionales fuera de los citados.

## Capacidades
- Reconocimiento de texto manuscrito en líneas (OCR/HTR con decodificación CTC greedy).
- Inferencia sobre imágenes de línea con contraste estirado como preprocesado.
- Entrenamiento y evaluación con particiones basadas en escritores (evita fuga de escritor en los splits).
- Compatible con el ecosistema PyLaia para transcripción de manuscritos.
- Soporte de aumento de datos en entrenamiento mediante el script proporcionado.
- Tool calling / function calling: no disponible.
- Agentes y razonamiento multi-paso: no disponible (no es un LLM generativo).
- Capacidades multilingües: no disponible.

## Casos de uso
- Digitalización de archivos históricos: el modelo transcribe líneas de manuscrito de forma automática; su CER de 0,0980 lo hace útil como base para pipelines de digitalización masiva con revisión humana posterior.
- Transcripción asistida de colecciones por escritor: al haberse entrenado con particiones por escritor, puede evaluarse y desplegarse sobre colecciones agrupadas por mano para calibrar la calidad esperada.
- Evaluación de curvas de aprendizaje en HTR: sirve como referencia reproducible (semilla 44, 31 escritores, 500 líneas) para estudiar cómo escala la arquitectura con más datos anotados.
- Línea base de comparación para modelos HTR: su checkpoint y métricas (CER/WER) permiten comparar arquitecturas o estrategias de aumento de datos bajo el mismo split.
- Preetiquetado semiautomático: generar transcripciones con decodificación greedy sobre nuevas líneas para acelerar la anotación manual, dado su coste computacional reducido (5,3 M de parámetros).
- Integración en sistemas de búsqueda de archivos: convertir imágenes de líneas en texto indexable, con la WER de 0,4033 como límite a considerar para consultas exactas.
- Prototipado en entornos con recursos limitados: el tamaño del modelo permite ejecución en CPU/GPU de consumo para pruebas de transcripción.

## Benchmarks y rendimiento

| Conjunto | Métrica | Resultado |
|---|---|---|
| Test (955 líneas, greedy, contraste estirado) | CER | 0,0980 |
| Test (955 líneas, greedy, contraste estirado) | WER | 0,4033 |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: muy reducida por el tamaño (5,3 M de parámetros); no disponible un valor exacto publicado.
- GPU recomendadas: no requiere GPU dedicada; puede ejecutarse en CPU o en cualquier GPU de consumo (p. ej., RTX 4090) sin limitaciones de memoria.
- Cabe en GPU de consumo: sí, con amplio margen, dado el bajo número de parámetros.
- Opciones de despliegue: PyLaia (framework nativo) y cargadores de safetensors; no disponible soporte documentado en vLLM ni llama.cpp/Ollama (no es un LLM).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Arquitectura | Licencia | Contexto | Rendimiento |
|---|---|---|---|---|---|
| Este modelo (cyttic/optionb-crnn-...) | 5.329.926 | CRNN + CTC (PyLaia) | MIT | no disponible | CER 0,0980 / WER 0,4033 (test) |
| cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k | no disponible | CRNN + CTC (PyLaia) | no disponible | no disponible | no disponible (modelo preentrenado de partida) |
| Otros modelos HTR comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Es un modelo especializado en líneas manuscritas; no es un LLM y no soporta generación de texto general, tool calling ni razonamiento.
- La WER de 0,4033 es elevada en comparación con el CER de 0,0980, lo que indica errores frecuentes a nivel de palabra completas; conviene validar sobre datos propios antes de uso productivo.
- El modelo se entrenó con pocos datos (500 líneas de 31 escritores); su generalización a otras manos, estilos y dominios puede ser limitada.
- No se especifican idiomas ni composición del corpus, por lo que no puede asumirse cobertura lingüística concreta.
- Riesgo de alucinación: no aplica como en un LLM, pero la decodificación CTC puede producir inserciones, sustituciones y omisiones en zonas ambiguas o de bajo contraste.
- Licencia MIT: permite uso comercial y modificación; aun así, conviene revisar los términos del dataset HHD subyacente por si imponen restricciones adicionales.
- Los datos de entrenamiento y test proceden de un split experimental; no hay garantía de comportamiento en producción sin revalidación.

## Enlaces
- Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n500-o43-s44
- Split HHD Option-B: https://huggingface.co/cyttic/hhd-optionb-split
- Modelo preentrenado de partida: https://huggingface.co/cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k
