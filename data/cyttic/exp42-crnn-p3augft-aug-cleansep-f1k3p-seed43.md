# cyttic/exp42-crnn-p3augft-aug-cleansep-f1k3p-seed43

## Resumen

El modelo `exp42-crnn-p3augft-aug-cleansep-f1k3p-seed43` es un modelo de reconocimiento óptico de caracteres (OCR/HTR) desarrollado por el usuario `cyttic`, concretamente un lector CRNN con decodificación CTC entrenado para reconocer líneas de texto manuscrito del corpus histórico *Pinkas*. Se trata de un ajuste fino (*finetune*) del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleansep-f1k3p-llmgen-50k-seed43`, realizado con 83 líneas reales del corpus y aumentación de datos activada en tiempo de entrenamiento.

El modelo resuelve la transcripción automática de líneas manuscritas históricas (siglos XVIII-XIX) del dataset Pinkas, un corpus de registros comunitarios judíos anotado por Rabaev, Kurar Barakat y El-Sana. Con 5.329.926 parámetros es un modelo compacto que puede ejecutarse en hardware modesto, y su relevancia radica en la especialización extrema: no es un modelo generalista, sino una herramienta afinada para una tarea concreta de transcripción de manuscritos con vocabulario y grafía históricos.

Los resultados publicados en la model card sobre el conjunto de desarrollo (3 páginas, 108 líneas, con estiramiento de contraste y decodificación greedy) son un CER de 0,1531 y un WER de 0,4931. La licencia MIT permite uso comercial sin restricciones significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con cabecera CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de imagen por línea de texto) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; pesos en safetensors |
| Idiomas soportados | no disponible en la model card |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN clásica para reconocimiento de texto en imagen: capas convolucionales para extraer características visuales de la línea manuscrita, seguidas de capas recurrentes que modelan la secuencia y una cabecera de pérdida CTC (*Connectionist Temporal Classification*) que permite alinear secuencia de imagen con secuencia de caracteres sin segmentación previa. El modelo parte del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleansep-f1k3p-llmgen-50k-seed43`, que ya incorporaba datos generados por LLM (`llmgen`) y una fase de limpieza de separadores (`cleansep`) con una configuración f1k3p.

El ajuste fino se realizó con 83 líneas reales del corpus Pinkas procedentes de 3 páginas adaptadas, semilla 43, y con aumento de datos activado (`exp42_pinkas/pinkas_augment.py`). El esquema de aumentación incluye una rotación A1 con plegado 1. Las páginas retenidas para validación fueron `pinkas:Page 130_2`, `pinkas:Page 115_1`, `pinkas:Page 121_2`, `pinkas:Page 130_1`, `pinkas:Page 107_1` y `pinkas:Page 122_1`. No se documenta en la model card el uso de RLHF, DPO ni un número explícito de tokens o muestras totales de entrenamiento más allá de las 83 líneas del ajuste fino.

## Capacidades

- Reconocimiento de texto manuscrito (*handwritten text recognition*, HTR) a nivel de línea sobre documentos históricos del corpus Pinkas.
- Transcripción con alineación CTC, lo que permite manejar variaciones de espaciado y segmentación sin diccionario externo.
- Especialización en grafía y vocabulario históricos del corpus Pinkas (registros comunitarios judíos).
- Robustez parcial ante aumento de datos aplicado en entrenamiento (rotación A1).
- Capacidad de limpieza de separadores (`cleansep`) heredada del modelo base.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión general ni multilingüismo más allá del dominio del corpus.
- No se documenta modo de razonamiento (*thinking*) ni capacidades de audio.

## Casos de uso

- Digitalización de archivos comunitarios históricos: transcripción automática de líneas de registros manuscritos del corpus Pinkas para proyectos de humanidades digitales. El modelo está afinado específicamente sobre este corpus, lo que reduce la necesidad de postprocesado manual en ese dominio.
- Indexación y búsqueda de archivos históricos: generar transcripciones de líneas para alimentar un motor de búsqueda textual sobre fondos documentales manuscritos; la salida CTC a nivel de línea encaja directamente en pipelines de OCR por línea.
- Investigación sobre HTR histórico: usar el checkpoint como punto de partida para experimentos de ajuste fino con pocas líneas (83 líneas en este run), útil para investigadores que comparan estrategias de aumentación y semillas.
- Procesos de validación de pipelines de OCR: el modelo es pequeño (5,3 M parámetros) y puede ejecutarse en CPU o GPU modesta, lo que lo hace adecuado como componente de pruebas en un pipeline mayor de digitalización.
- Limpieza de transcripciones heredadas: reutilizar el modelo junto con la fase `cleansep` para normalizar separadores en transcripciones previas de manuscritos del mismo corpus.
- Generación de datos etiquetados asistida: producir transcripciones preliminares sobre nuevas páginas del corpus que luego un paleógrafo revise, acelerando el etiquetado manual de nuevas muestras.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card son los del conjunto de desarrollo:

| Metrica | Valor | Conjunto | Notas |
|---|---|---|---|
| CER | 0,1531 | Dev (3 paginas, 108 lineas) | Contraste estirado, decodificacion greedy |
| WER | 0,4931 | Dev (3 paginas, 108 lineas) | Contraste estirado, decodificacion greedy |

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K ni otros benchmarks generales, ya que la tarea del modelo es específica de reconocimiento de texto manuscrito. Tampoco se proporcionan comparativas frente a otros checkpoints de la familia `exp42`.

## Requisitos de hardware

- VRAM estimada para inferencia: con 5,3 M parámetros, el modelo ocupa aproximadamente 21 MB en precisión fp32 o unos 10,6 MB en fp16, más los buffers de activación de la CRNN; en cualquier caso, muy por debajo de 1 GB en GPU.
- GPU recomendadas: cualquier GPU moderna es suficiente; no requiere A100, H100 ni RTX 4090. Una GPU de gama de entrada, una iGPU o incluso CPU son viables.
- Cabe en cualquier GPU de consumo: RTX 3060, RTX 4060, GTX 1650, e incluso en hardware embebido, dado el tamaño reducido.
- Opciones de despliegue: al ser un modelo CRNN con pesos en `safetensors`, lo natural es cargarlo con PyTorch o la librería original del proyecto (`exp42_pinkas`). No se documenta compatibilidad con vLLM, TGI, llama.cpp ni Ollama, que están orientados a modelos de lenguaje y no a modelos CRNN de OCR.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Dado el tamaño, se espera baja latencia por línea en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (`exp42-crnn-...-seed43`) | 5,3 M | no disponible | HTR linea Pinkas | MIT | Hugging Face |
| `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleansep-f1k3p-llmgen-50k-seed43` | no disponible | no disponible | HTR linea Pinkas | no disponible en la informacion | Hugging Face |
| Otros modelos CRNN HTR generalistas (p. ej. Kraken, Calamari) | no disponible | no disponible | HTR manuscrito generalista | variable | repos publicos |

No se dispone de modelos comparables con datos verificables en la información proporcionada; la comparativa arriba es orientativa y los datos de los modelos externos no están contrastados en este contexto.

## Limitaciones y advertencias

- Especialización muy estrecha: el modelo está afinado sobre 83 líneas del corpus Pinkas y puede degradar significativamente fuera de ese dominio, tipo de letra o época.
- Riesgo de alucinación: aunque en OCR el modo de fallo típico es la sustitución de caracteres (reflejado en el WER de 0,4931), la salida CTC puede producir transcripciones plausibles pero incorrectas en palabras desconocidas.
- CER y WER elevados en dev (0,1531 y 0,4931 respectivamente): el WER es particularmente alto, por lo que la transcripción debe considerarse preliminar y no lista para publicación sin revisión humana.
- Idiomas no declarados explícitamente en la model card; el corpus Pinkas contiene texto histórico en hebreo/lengua comunitaria, pero el comportamiento en otros alfabetos no está garantizado.
- La evaluación se hizo con contraste estirado y decodificación greedy; no hay datos de rendimiento con beam search ni con imágenes sin preprocesar.
- La licencia MIT permite uso comercial, pero los datos de entrenamiento provienen de Pinkas (Zenodo 2019, CC-BY-4.0), por lo que se debe mantener la atribución correspondiente al dataset.
- No se documentan sesgos sistemáticos más allá de los propios del corpus de entrenamiento (registros comunitarios históricos).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-cleansep-f1k3p-seed43
- Modelo base: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleansep-f1k3p-llmgen-50k-seed43
- Dataset Pinkas: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0)
- Otros enlaces relevantes (papers, blogs, repos, demos): no disponibles en la información proporcionada.
