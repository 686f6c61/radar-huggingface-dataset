# maai-kyoto/continuous-mimi-onnx

## Resumen
Continuous Mimi ONNX es una exportación modificada a formato ONNX del codificador (encoder) del códec de audio Mimi, desarrollado originalmente por Kyutai. La modificación principal consiste en saltar el módulo de cuantización vectorial residual (RVQ) para emitir representaciones de características continuas en lugar de tokens discretos. Esto preserva detalles acústicos de grano fino que las representaciones discretas pierden, lo que resulta útil para tareas posteriores como el análisis de diálogo en tiempo real o el reconocimiento de emociones en voz.

El modelo está publicado por el usuario maai-kyoto en Hugging Face bajo licencia CC BY 4.0, con un tamaño de repositorio de 1,6 GB y la etiqueta de pipeline "feature-extraction". Se ofrece en variantes FP32 e INT8, con archivos complementarios de exportación en FP32 para el runtime MaAI v3 en el que se devuelven todas las capas del transformer. La versión actual corrige un problema de deriva numérica en streaming prolongado más allá de 10 segundos.

Su relevancia actual radica en que permite ejecutar el encoder de Mimi con un coste de cómputo notablemente menor que PyTorch (RTF de 0,14–0,18 frente a 0,22–0,32 en CPU de escritorio según las mediciones ilustrativas del autor), manteniendo coincidencia numérica casi exacta con la implementación de referencia. Esto lo hace adecuado para pipelines de audio en streaming y análisis de voz en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de Mimi (SEANet + transformer) de Kyutai, con RVQ omitido para emitir latentes continuos; exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | Ventana deslizante del transformer de 250 pasos (10 s); KV ring buffer de 251 slots en exportaciones de 1 frame y 253 en `_2f` |
| Tipos de cuantizacion | FP32 e INT8 (variantes discretas de los pesos ONNX) |
| Idiomas soportados | no disponible |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (con archivo `.json` complementario de configuración de runtime); scripts de exportación desde PyTorch `kyutai/mimi` |

## Arquitectura y entrenamiento
El modelo es una derivación del encoder de Mimi, el códec de audio de Kyutai. La arquitectura original combina una parte SEANet de extracción de características con un transformer de contexto y, a continuación, un módulo RVQ que discretiza las representaciones. En esta exportación se omite el RVQ, de modo que la salida son embeddings continuos por ventana de audio, con dos frames a 25 Hz por llamada de 80 ms (1920 muestras a 24 kHz) en la variante `_2f`. El transformer mantiene un buffer en anillo (KV ring buffer) que, en versiones anteriores, asumía orden cronológico de las entradas; la corrección de octubre de 2026 ajusta la máscara de atención usando la posición absoluta almacenada en cada slot y dimensiona el buffer a `sliding_window + steps_per_call − 1`.

No se entrenó un modelo nuevo: los pesos proceden de `kyutai/mimi` y el único proceso de transformación es la exportación a ONNX, según detalla la model card. La variante `continuous_mimi_alllayers_b2_fp32.onnx` añade batch 2 para procesar las voces de una conversación en una sola llamada y devuelve, además de los embeddings, la salida de SEANet y de cada una de las ocho capas del transformer (cada tensor de forma [2, 2, 512]). La coincidencia numérica entre PyTorch y ONNX en FP32 es muy alta: `max_abs` ≤ 1,3e−6 en 400 pasos de streaming y ≤ 5,4e−7 en 40 pasos en el caso all-layers, con similitud coseno ≈ 1,0. La variante INT8 sacrifica precisión numérica a cambio de mayor rendimiento en CPU.

## Capacidades
- Extracción de características de audio continuas por ventana (embeddings de latentes sin discretizar mediante RVQ).
- Procesamiento en streaming con ventana deslizante de 10 segundos y buffer en anillo de 251 o 253 slots.
- Salida de 25 Hz de frames (dos frames por llamada de 80 ms en la variante `_2f`).
- Variante con batch 2 para conversaciones de dos hablantes y salida de capas intermedias (SEANet + 8 capas del transformer).
- Ejecución en CPU con ONNX Runtime y en GPU mediante el execution provider CUDA de `onnxruntime-gpu`.
- CLI de inferencia (`inference.py`) con soporte de comparación Torch vs ONNX y entrada opcional por micrófono.
- Compatibilidad con el runtime MaAI v3 (`maai.models.vap_v3`) para modelos VAP `medium` y `medium+`.

## Casos de uso
- Análisis de diálogo en tiempo real: el encoder produce embeddings continuos cada 80 ms con ventana de 10 s, lo que permite clasificar el estado de una conversación (turnos, interrupciones, actividad de voz) sin la pérdida de información que implica la discretización RVQ.
- Reconocimiento de emociones en voz: la preservación de detalles acústicos finos en los latentes continuos es el argumento que el autor señala para este uso, especialmente en combinación con clasificadores entrenados sobre los embeddings.
- Pipelines de audio en CPU: con RTF de 0,14–0,18 en FP32 ONNX en CPU de escritorio, el modelo puede alimentar servicios de análisis de voz en máquinas sin GPU.
- Detección de actividad de voz y predicción de turnos (VAP): la variante all-layers proporciona las salidas de todas las capas del transformer para los modelos VAP `medium` y `medium+` de MaAI v3, lo que la convierte en su exportación de referencia.
- Análisis de conversaciones de dos hablantes: el export `b2` procesa ambas voces en una sola llamada, reduciendo el coste de gestionar dos flujos independientes en aplicaciones como transcripción con diarización o atención al cliente.
- Integración con modelos de audio: los embeddings continuos a 25 Hz sirven como entrada a clasificadores downstream (clasificación de intención, detección de hablante, análisis de estilo prosódico) sin necesidad de decodificar tokens discretos.
- Prototipado de sistemas de voz en entornos `.onnx`: los scripts en `export/` permiten regenerar los ficheros y verificar la paridad Torch–ONNX a lo largo de 400 pasos, útil para equipos que necesitan reproducir la obtención de los pesos.

## Benchmarks y rendimiento
El autor publica mediciones ilustrativas de velocidad (RTF) y de precisión numérica Torch frente a ONNX. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Metrica | Resultado |
|---|---|
| RTF, PyTorch `kyutai/mimi` (CPU de escritorio, ventanas de 1 s) | ≈ 0,22–0,32 |
| RTF, ONNX FP32 (misma configuración) | ≈ 0,14–0,18 |
| Ventaja ONNX en tiempo de pared | ~1,5–2× menor respuesta frente a Torch |
| Paridad numérica FP32, 400 pasos (32 s) | `max_abs` ≤ 1,3e−6, similitud coseno ≈ 1,0 |
| Paridad numérica FP32 all-layers, 40 pasos | `max_abs` ≤ 5,4e−7 en cada salida de capa |
| Deriva tras envolver el buffer (versión previa a la corrección de octubre de 2026) | De ~1e−7 a ~1e−3…5e−2, similitud coseno hasta ~0,97 |
| Entrada por recreación | `emit=1280` a 16 kHz; ventana de llamada de 80 ms = 1920 muestras a 24 kHz en el export `_2f` |

Las cifras de RTF dependen de la máquina, el número de hilos y las compilaciones de ORT y PyTorch, y el autor las califica explícitamente de ilustrativas. La variante INT8 intercambia precisión numérica por mayor rendimiento en CPU; el par FP32 publicado es el que el autor considera emparejado con Torch.

## Requisitos de hardware
- VRAM estimada para inferencia: no se proporciona cifra directa. El repositorio pesa 1,6 GB y el tamaño real dependerá de la variante seleccionada (FP32 o INT8); las cifras exactas por archivo no están disponibles.
- GPU recomendadas por el autor: no especificadas más allá de indicar que `onnxruntime-gpu` usa el execution provider CUDA con `--device cuda`. No hay lista de modelos de GPU recomendados.
- GPU de consumo: no se indica compatibilidad con RTX 4090 ni similares; el diseño está orientado a CPU por defecto.
- Opciones de despliegue: ONNX Runtime (`onnxruntime` para CPU, `onnxruntime-gpu` para GPU), CLI `inference.py`, e integración con el runtime de MaAI v3 (`maai.models.vap_v3`) para la variante all-layers. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un encoder de audio).
- Latencia y throughput: RTF ≈ 0,14–0,18 en CPU de escritorio con ONNX FP32 para ventanas de 1 s, es decir, por debajo de tiempo real en esa configuración. No se publican latencias absolutas ni throughput en tok/s o frames/s más allá del 25 Hz de tasa de frames.
- Requisitos de software: Python 3.10+, `transformers==5.5.3` recomendado, `torch`, `einops`, `numpy`, `huggingface_hub`, `onnxruntime` o `onnxruntime-gpu`, y `pyaudio` opcional para el micrófono.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| continuous-mimi-onnx (este) | no disponible | 10 s (250 pasos, ring buffer 251/253) | RTF 0,14–0,18 (ONNX FP32, CPU); paridad Torch ≤ 1,3e−6 | CC BY 4.0 | Hugging Face (`maai-kyoto/continuous-mimi-onnx`), 0 descargas, 2 likes |
| `kyutai/mimi` (PyTorch, referencia) | no disponible | Ventana equivalente; el export se valida contra él | RTF 0,22–0,32 en la misma prueba; salida discreta tras RVQ | CC BY 4.0 | Hugging Face / GitHub (kyutai-labs/moshi) |
| Otros encoders de audio continuos de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables adicionales en la documentación proporcionada. La comparación más directa es frente al propio `kyutai/mimi` en PyTorch, del que este modelo es derivado directo: comparten pesos y arquitectura salvo por la omisión del RVQ y el formato ONNX.

## Limitaciones y advertencias
- Sesgos conocidos: no hay información sobre sesgos en la model card; el uso de pesos de Mimi hereda los del modelo original de Kyutai.
- Riesgo de alucinación: no aplica en sentido generativo, al ser un encoder de características; sí existe riesgo de error numérico en la variante INT8, explícitamente señalado por el autor como intercambio precisión–rendimiento.
- Limitaciones de contexto: la ventana del transformer es de 10 s (250 pasos). Aunque el buffer en anillo permite streaming continuo, la atención solo cubre ese horizonte; la corrección de octubre de 2026 resuelve la deriva numérica tras el envolvimiento del buffer, pero no amplía el contexto efectivo.
- Restricciones de licencia: CC BY 4.0 permite uso comercial, pero exige atribución a Kyutai como desarrollador original de Mimi y mención de las modificaciones (omisión del RVQ y exportación a ONNX).
- Caveats de producción: las cifras de RTF son ilustrativas y dependen de hardware, hilos y build de ORT; el export `_2f` corrige un error previo que usaba pesos afinados en lugar de los de `kyutai/mimi`, por lo que conviene verificar qué revisión del archivo se está consumiendo. Los modelos VAP de MaAI v3 requieren específicamente la variante all-layers y su runtime propio, no el camino `EncoderMimiOnnx` estándar.
- Idiomas: no disponibles; al ser un encoder acústico, la cobertura lingüística dependerá del modelo downstream, no de este export.
- Software: la paridad y el comportamiento de caché están validados contra `transformers==5.5.3`; otras versiones pueden requerir ajustes.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/maai-kyoto/continuous-mimi-onnx
- Repositorio de Moshi y Mimi (Kyutai): https://github.com/kyutai-labs/moshi
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Scripts de exportación y verificación de paridad: carpeta `export/` dentro del repositorio de Hugging Face, con instrucciones en `export/README.md`
- Script de inferencia y comparativa Torch–ONNX: `inference.py` en el repositorio de Hugging Face
- Diagrama de arquitectura incluido en la model card: `./vis/continues_mimi.png`
