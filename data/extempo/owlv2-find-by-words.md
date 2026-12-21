# Extempo/owlv2-find-by-words

## Resumen

Extempo/owlv2-find-by-words es una conversión a Core ML del modelo google/owlv2-base-patch16-ensemble de Google Research, orientada a la detección de objetos de vocabulario abierto (zero-shot) en macOS. El modelo permite buscar objetos en una imagen mediante descripciones textuales arbitrarias, como "coche rojo" o "perro jugando", sin necesidad de reentrenamiento ni de una lista cerrada de clases. La conversión ha sido realizada por el usuario Extempo para su aplicación de escritorio Extempo, donde alimenta la función "Find by words".

La arquitectura subyacente es OWLv2, un detector basado en transformer con codificadores separados de imagen y texto que comparten un espacio semántico común. Esta distribución divide el modelo original en dos paquetes Core ML (`OWLv2ImageEncoder.mlpackage` y `OWLv2TextEncoder.mlpackage`) con pesos en precisión media, lo que reduce el tamaño total del repositorio a unos 0,3 GB. La licencia es Apache 2.0, heredada del modelo original, y no se ha realizado ningún reentrenamiento: se trata de una conversión fiel del checkpoint de Google.

Su relevancia radica en que permite ejecutar detección zero-shot completamente en local en equipos Apple, sin depender de servicios en la nube ni de GPUs dedicadas, lo que resulta útil para aplicaciones de escritorio con requisitos de privacidad y latencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer dual (codificador de imagen ViT patch 16 + codificador de texto) con ensemble |
| Parametros totales | No disponible (pesos en half precision: ~180 MB imagen + ~127 MB texto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el codificador de texto procesa la consulta; sin ventana de contexto generativa) |
| Tipos de cuantizacion | Pesos en half precision (FP16) en la conversion Core ML; no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible (el codificador de texto usa tokenizador BPE con vocab.json y merges.txt del modelo original) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (.mlpackage) con weight.bin en FP16 |

## Arquitectura y entrenamiento

OWLv2 (Open-Vocabulary Object Detection v2) es un detector de objetos de vocabulario abierto desarrollado por Google Research, descrito en el artículo "Scaling Open-Vocabulary Object Detection" (Minderer et al., 2023). El modelo emplea un codificador de imagen basado en Vision Transformer con parches de 16x16 y un codificador de texto que proyecta las consultas textuales al mismo espacio de representación. La variante "ensemble" combina múltiples cabezas o pasadas para mejorar la precisión de las detecciones.

La conversión de Extempo no modifica el entrenamiento: se parte del checkpoint `cfd3195ba4ea9592eec887ded089f4c08eff231d` de google/owlv2-base-patch16-ensemble, se separa en dos submodelos (imagen y texto) y se convierte con coremltools a Core ML con pesos en FP16. El vocabulario y las fusiones BPE (`vocab.json`, `merges.txt`) se copian sin cambios del repositorio original. No se documenta en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO (no aplicables a un detector).

## Capacidades

- Detección de objetos de vocabulario abierto (zero-shot): permite localizar objetos descritos con texto libre sin entrenamiento específico por clase.
- Búsqueda por palabras en imágenes: dada una consulta textual como "coche rojo", devuelve las regiones de la imagen que coinciden.
- Procesamiento local en macOS mediante Core ML, sin conexión a servicios externos.
- Codificación de imagen y texto en dos etapas separadas, lo que permite reutilizar el codificador de imagen con múltiples consultas.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- No dispone de modo de pensamiento (thinking), visión generativa, audio ni capacidades conversacionales.

## Casos de uso

- Búsqueda visual en la app Extempo para macOS: el usuario escribe una descripción ("perro marrón") y el modelo localiza las regiones correspondientes en la imagen actual, aprovechando la ejecución local en Core ML.
- Organización de bibliotecas fotográficas: indexar imágenes por descripciones textuales arbitrarias y permitir consultas posteriores sin etiquetado manual previo.
- Etiquetado asistido en flujos de anotación: generar propuestas de bounding boxes a partir de descripciones para que un anotador humano las revise, acelerando la creación de datasets.
- Filtrado de contenido en aplicaciones de escritorio: detectar objetos o escenas descritas por texto (por ejemplo, "arma", "documento con texto") antes de compartir imágenes, con procesamiento local por privacidad.
- Accesibilidad: localizar y describir la posición de objetos solicitados por un usuario con discapacidad visual mediante consultas de voz transcritas a texto.
- Automatización de inventario visual: en aplicaciones de catálogo, localizar productos descritos por texto en fotos de estanterías o almacenes sin reentrenar el modelo por cada categoría nueva.
- Análisis de capturas en herramientas de desarrollo: buscar elementos de interfaz descritos en lenguaje natural ("botón de enviar", "icono de ajustes") en capturas de pantalla para pruebas automatizadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card de la conversión no incluye métricas (mAP, precisión, latencia) y no se proporcionan datos del modelo original en la información suministrada.

## Requisitos de hardware

- VRAM/RAM estimada: los pesos suman aproximadamente 307 MB en FP16 (180 MB del codificador de imagen y 127 MB del codificador de texto), más el overhead de ejecución de Core ML.
- GPU recomendadas: no aplica GPU dedicada; el modelo está diseñado para ejecutarse en Apple Silicon (Neural Engine y GPU integrada) y en Macs con macOS compatibles con Core ML.
- Cabe en equipos consumer: sí, en cualquier Mac con Apple Silicon; el tamaño reducido permite ejecución en portátiles sin problemas de memoria.
- Opciones de despliegue: Core ML (coremltools, Xcode, aplicaciones macOS nativas). No se proporcionan pesos en GGUF, safetensors ni formatos para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Extempo/owlv2-find-by-words | No disponible (repo 0,3 GB) | No aplica | Detección zero-shot | Apache 2.0 | Core ML, macOS |
| google/owlv2-base-patch16-ensemble | No disponible | No aplica | Detección zero-shot | Apache 2.0 | PyTorch (Hugging Face) |
| OWL-ViT (google/owlvit-base-patch32) | No disponible | No aplica | Detección zero-shot | Apache 2.0 | PyTorch (Hugging Face) |
| Grounding DINO (IDEA-Research) | No disponible | No aplica | Detección guiada por texto | Apache 2.0 (variantes) | PyTorch (Hugging Face) |

La diferencia principal frente al modelo original de Google es el formato: esta versión está optimizada para Core ML y ejecución local en macOS, mientras que el original se distribuye en PyTorch. Frente a OWL-ViT, OWLv2 es la evolución del mismo equipo con mejor escalado; frente a Grounding DINO, la disponibilidad en Core ML y la licencia Apache 2.0 son ventajas para integración en aplicaciones de escritorio.

## Limitaciones y advertencias

- Es una conversión de un modelo de detección, no un modelo de lenguaje: no genera texto ni mantiene conversaciones.
- El rendimiento de detección depende de la calidad y especificidad de la consulta textual; descripciones ambiguas pueden producir detecciones imprecisas o falsos positivos.
- No se han publicado métricas de evaluación de la conversión Core ML; no hay garantía documentada de que la precisión sea idéntica a la del modelo PyTorch original.
- La cuantización a FP16 puede introducir pequeñas diferencias numéricas respecto al checkpoint original.
- Restricción de plataforma: los paquetes Core ML solo son ejecutables en el ecosistema Apple (macOS/iOS); no son portables a Linux o Windows sin reconversión.
- Licencia Apache 2.0: permite uso comercial con atribución; debe conservarse el aviso de licencia y citar a los autores originales (OWLv2, Google Research).
- El modelo se distribuye "as is", sin garantía, según indica la model card.
- No se documentan sesgos específicos ni cobertura idiomática del codificador de texto más allá del tokenizador BPE heredado del modelo original.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Extempo/owlv2-find-by-words
- Modelo original: https://huggingface.co/google/owlv2-base-patch16-ensemble
- Artículo de referencia: Minderer et al., "Scaling Open-Vocabulary Object Detection" (2023) — no se proporciona URL en la información disponible
- Aplicación Extempo: no se proporciona URL en la información disponible
