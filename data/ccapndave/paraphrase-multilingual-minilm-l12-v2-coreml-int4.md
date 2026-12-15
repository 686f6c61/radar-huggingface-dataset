# ccapndave/paraphrase-multilingual-MiniLM-L12-v2-coreml-int4

## Resumen

`ccapndave/paraphrase-multilingual-MiniLM-L12-v2-coreml-int4` es una conversión a Core ML con cuantización INT4 del modelo de embeddings de frases `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2`. Lo publica el usuario ccapndave y su objetivo es ejecutar generación de embeddings de 384 dimensiones de forma local en dispositivos Apple (iOS 18 o posterior y macOS sobre Apple silicon), sin depender de servicios en la nube ni de frameworks de Python en tiempo de ejecución.

El modelo resuelve tareas de similitud semántica, búsqueda semántica y recomendación local a partir de vectores normalizados. La conversión cuantiza los pesos a INT4 con escalas Float16 por cada 32 pesos, mantiene el tokenizador original sin cambios y elimina el pooler de BERT, que no se utiliza. El paquete compilado junto con el tokenizador ocupa aproximadamente 75,4 MB, lo que lo hace adecuado para aplicaciones móviles con restricciones de tamaño.

Es relevante porque demuestra un flujo reproducible de conversión de un modelo Sentence Transformers multilingüe a Core ML con cuantización agresiva, incluyendo script de conversión, sumas de verificación y una validación básica de similitud coseno frente al cálculo en FP32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (MiniLM-L12), encoder de frases; sin pooler |
| Parametros totales | no disponible (modelo base MiniLM-L12; el repo pesa 0,1 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens (truncado, incluyendo tokens de inicio y fin) |
| Tipos de cuantizacion | INT4 con signo, escala Float16 por cada 32 pesos; computo Float16 |
| Idiomas soportados | multilingue (la model card cita seis idiomas en la prueba de humo; no se detalla la lista completa) |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML (`.mlpackage` y `.mlmodelc`), tokenizador en `tokenizer.json` |
| Dimension de embedding | 384 |
| Libreria | coreml |
| Pipeline | sentence-similarity |
| Entrada | `input_ids` y `attention_mask`, arrays Int32 de forma `[1, 128]` |
| Salida | `token_embeddings`, array Float16 de forma `[1, 128, 384]` |

## Arquitectura y entrenamiento

El modelo es una conversión del checkpoint FP32 de `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2` (revisión `e8f8c211226b894fcb81acc59f3b34ba3efd5f42`), un encoder MiniLM de 12 capas orientado a generar embeddings de frases. La conversión a Core ML se realizó el 15 de diciembre de 2026 con `coremltools==9.0` y `numpy==2.5.5` sobre Python 3.12 en macOS con Xcode instalado.

Los pesos se cuantizan a INT4 con signo, con una escala Float16 por cada 32 pesos, y el cómputo se realiza en Float16; los sesgos y las capas de normalización permanecen en punto flotante. Se omite el pooler de BERT por no usarse. El tokenizador es idéntico al original. El proceso de inferencia consiste en codificar una cadena con el tokenizador, truncar a 128 tokens incluyendo los tokens especiales de inicio y fin, rellenar por la derecha con ID 1, ejecutar el encoder y promediar en Float32 las filas no enmascaradas de `token_embeddings`, seguido de normalización L2. La comparación entre vectores se hace por producto escalar.

La validación incluida es una prueba de humo local que compara 12 vectores normalizados con un cálculo FP32 separado usando los mismos tokens, con una similitud coseno media de 0,9875. Esta prueba cubre seis idiomas, emoji y truncado, pero no mide precisión de recuperación. No se dispone de información sobre el entrenamiento original del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO).

## Capacidades

- Generación de embeddings de frases de 384 dimensiones para similitud semántica y búsqueda semántica.
- Procesamiento multilingüe (la model card menciona seis idiomas en la validación; no se detalla la cobertura completa).
- Manejo de emoji y de texto truncado a 128 tokens.
- Ejecución local en dispositivos Apple (iOS 18 o posterior y macOS sobre Apple silicon).
- Inferencia de una secuencia cada vez (procesa una secuencia por pasada).
- No dispone de tool calling, agentes, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Búsqueda semántica local en aplicaciones iOS y macOS: el modelo genera embeddings normalizados de consultas y documentos, y la comparación por producto escalar permite recuperar resultados relevantes sin enviar datos a un servidor.
- Recomendación de contenido en el dispositivo: se indexan embeddings de artículos, productos o notas y se calcula la similitud con el historial del usuario para sugerir elementos afines, todo dentro de la app.
- Clasificación y agrupación de texto multilingüe: los vectores de 384 dimensiones sirven como entrada a clasificadores ligeros o algoritmos de clustering para organizar correos, tickets o reseñas en varios idiomas.
- Detección de duplicados y parafraseo: la similitud coseno entre embeddings permite identificar textos equivalentes o casi equivalentes en una base documental local.
- Asistente de notas y diarios personales: al ejecutarse en el dispositivo, permite buscar entradas por significado sin conexión y sin exponer contenido sensible.
- Filtrado de contenido en tiempo real: la comparación de embeddings de mensajes entrantes contra una lista de referencia permite señalar contenido similar a patrones conocidos con latencia baja en el dispositivo.
- Indexación offline en macOS: aplicaciones de escritorio pueden construir índices semánticos de archivos locales y ofrecer búsqueda por concepto sin dependencias de red.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica reportada es la prueba de humo de conversión: similitud coseno media de 0,9875 entre 12 vectores normalizados del modelo cuantizado y un cálculo FP32 separado con los mismos tokens, cubriendo seis idiomas, emoji y truncado. Esta métrica no mide precisión de recuperación.

## Requisitos de hardware

- Tamaño en disco: el paquete compilado junto con el tokenizador ocupa aproximadamente 75,4 MB; el repositorio completo pesa 0,1 GB.
- Plataforma: iOS 18 o posterior y macOS sobre Apple silicon (el modelo compilado se probó en un Mac con Apple silicon).
- VRAM estimada: no disponible de forma explícita; por el tamaño del modelo (decenas de MB en INT4) la huella de memoria es pequeña y cabe en dispositivos móviles Apple.
- GPU recomendadas: no aplica en el sentido de GPU de escritorio; el modelo está pensado para el Neural Engine y la GPU integrada de Apple silicon.
- Cabe en GPU de consumo: sí, en el ecosistema Apple; no está orientado a GPU NVIDIA.
- Opciones de despliegue: Core ML en Xcode (`.mlpackage` o `.mlmodelc`), con `MLModel(contentsOf:)`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el modelo procesa una secuencia cada vez y no se publican cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension de embedding | Licencia | Formato / plataforma |
|---|---|---|---|---|---|
| `ccapndave/paraphrase-multilingual-MiniLM-L12-v2-coreml-int4` | no disponible (base MiniLM-L12) | 128 tokens | 384 | Apache-2.0 | Core ML INT4 (Apple) |
| `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2` | no disponible | 128 tokens | 384 | Apache-2.0 | PyTorch / safetensors |
| Otros modelos multilingües de embeddings | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa más relevante es con el modelo base en FP32: misma arquitectura, mismo tokenizador y misma dimensión de salida, pero el modelo cuantizado se ejecuta en Core ML con pesos INT4 y una similitud coseno media de 0,9875 frente al cálculo FP32 en la prueba de humo. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La cuantización INT4 modifica los embeddings: es necesario reconstruir los índices existentes al cambiar de modelo.
- La longitud de contexto está limitada a 128 tokens; los textos más largos requieren una política de truncado o fragmentación.
- El modelo procesa una secuencia cada vez, lo que limita el rendimiento en cargas por lotes.
- La prueba de humo no mide precisión de recuperación; no hay benchmarks publicados que respalden el rendimiento en tareas reales.
- La lista completa de idiomas soportados no está disponible; solo se mencionan seis idiomas en la validación.
- El modelo compilado se probó en un Mac con Apple silicon; para otras versiones de iOS o macOS hay que compilar el paquete fuente con la versión de Xcode correspondiente.
- La licencia Apache-2.0 permite uso comercial, pero conviene conservar los avisos de licencia y atribución del modelo base.
- Los token type IDs están fijados a cero, lo que restringe el uso a tareas de codificación de una sola secuencia.
- Riesgo de alucinación no aplica directamente al ser un modelo de embeddings, pero la similitud semántica puede producir falsos positivos en la recuperación.

## Enlaces

- Hugging Face: https://huggingface.co/ccapndave/paraphrase-multilingual-MiniLM-L12-v2-coreml-int4
- Paquete fuente: https://huggingface.co/ccapndave/paraphrase-multilingual-MiniLM-L12-v2-coreml-int4/resolve/main/MeaningEncoder.mlpackage.zip
- Paquete compilado: https://huggingface.co/ccapndave/paraphrase-multilingual-MiniLM-L12-v2-coreml-int4/resolve/main/MeaningEncoder.mlmodelc.zip
- Tokenizador: https://huggingface.co/ccapndave/paraphrase-multilingual-MiniLM-L12-v2-coreml-int4/resolve/main/tokenizer.json
- Script de conversión: https://huggingface.co/ccapndave/paraphrase-multilingual-MiniLM-L12-v2-coreml-int4/blob/main/convert.py
- Modelo base: https://huggingface.co/sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2
- Revisión del checkpoint base: https://huggingface.co/sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2/tree/e8f8c211226b894fcb81acc59f3b34ba3efd5f42
