# dcx514ai/piper_tts_turkish_medium

## Resumen

Piper TTS turco (tr_TR, piper-tr) es un modelo de síntesis de voz de código abierto entrenado con la librería Piper, un sistema de text-to-speech offline basado en la arquitectura VITS. Lo publica el usuario dcx514ai como un checkpoint en entrenamiento (epoch 218) orientado a la síntesis de voz en turco con dos voces diferenciadas (Can, voz masculina, y Ezgi, voz femenina). El modelo tiene aproximadamente 19 millones de parámetros y se distribuye en formato ONNX, lo que permite inferencia local sin necesidad de GPU dedicada.

El modelo resuelve la generación de audio a partir de texto en turco con fonemización mediante espeak-ng (idioma `tr`), a una frecuencia de muestreo de 22050 Hz. Su relevancia actual radica en que Piper es una de las librerías de TTS offline más ligeras y rápidas del ecosistema, y este repositorio aporta una variante en turco con cuantizaciones fp32, fp16 e int8, útil para integrar voz en aplicaciones locales, asistentes y pipelines sin dependencia de servicios en la nube.

La licencia está declarada como "other" y el autor indica que aún no se ha determinado mientras se aclaran los derechos de uso de los datos de entrenamiento; el repositorio se mantiene privado hasta entonces. Es un dato crítico para cualquier uso en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VITS (clase medium de Piper) |
| Parámetros totales | ~19,0 M |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantización | ONNX fp32, fp16 e int8 (quantización dinámica) |
| Idiomas soportados | Turco (tr_TR) |
| Licencia | other (pendiente de determinar; repositorio privado hasta aclarar derechos de datos) |
| Formato de pesos | ONNX (+ archivo `.onnx.json` de configuración de Piper) |
| Frecuencia de muestreo | 22050 Hz |
| Voces | 2: Can (speaker 0, masculina) y Ezgi (speaker 1, femenina) |
| Fonemización | espeak-ng, idioma `tr` |
| Tamaño del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura VITS, un sistema end-to-end de síntesis de voz que combina un codificador de texto, un normalizador de flujo y un decodificador generativo para producir audio directamente desde fonemas. Piper envuelve esta arquitectura en un pipeline ligero con fonemización externa vía espeak-ng. En este caso, la fonemización usa el idioma `tr` de espeak-ng.

El entrenamiento se realizó sobre un conjunto de 8.099 clips, aproximadamente 23,6 horas de audio, repartidos entre dos voces. El checkpoint publicado corresponde al epoch 218, con métricas de validación `val_mel` 0,4139 y `val_mos` 3,0963. El autor documenta que el mejor `val_mel` se alcanzó en el epoch 180 (0,4065) y el mejor `val_mos` en el epoch 195 (3,1197), pero esos checkpoints no se publicaron. El entrenamiento sigue en curso según la model card. No se especifican detalles sobre composición del dataset, uso de RLHF/DPO ni innovaciones técnicas adicionales más allá de la propia arquitectura VITS y las cuantizaciones ONNX.

## Capacidades

- Síntesis de voz en turco a partir de texto, con dos voces seleccionables por identificador de hablante (`-s 0` para Can, `-s 1` para Ezgi).
- Inferencia completamente offline, sin dependencia de servicios en la nube.
- Ejecución en CPU y GPU mediante ONNX Runtime; el autor indica que la versión fp32 es la más rápida en CUDA.
- Fonemización en turco mediante espeak-ng (`tr`).
- Distribución en tres cuantizaciones (fp32, fp16, int8) para ajustar calidad, tamaño y velocidad.
- No dispone de capacidades de razonamiento, generación de texto, visión, tool calling ni agentes: es exclusivamente un modelo text-to-speech.

## Casos de uso

- Asistentes de voz locales en turco: el modelo puede generar respuestas habladas en aplicaciones de escritorio o móvil sin conexión, gracias a su tamaño reducido (~19 M de parámetros) y a la inferencia ONNX en CPU.
- Lectura de textos largos (accesibilidad): conversión de artículos, libros o notificaciones a audio en turco usando la voz Ezgi, que el autor considera más natural en escucha subjetiva.
- Sistemas de megafonía y avisos automatizados: generación de mensajes pregrabados o dinámicos en turco para transporte, comercio o industria, con la ventaja de funcionar en dispositivos embebidos.
- Integración en pipelines de datos: narración automática de resúmenes o informes en turco dentro de flujos ETL o de generación de contenido, usando la cuantización int8 para minimizar el espacio en disco (22 MB).
- Prototipado de interfaces conversacionales: pruebas de concepto de IVR o chatbots de voz en turco donde se necesita un TTS ligero y sin coste de API.
- Generación de audio para contenidos educativos o de e-learning en turco: creación de locuciones para cursos, con la posibilidad de alternar entre dos voces para diálogos.

## Benchmarks y rendimiento

El autor publica una evaluación de WER y CER sobre 40 frases de test en turco, transcritas con Whisper large-v3 (idioma `tr`) y normalizadas (minúsculas, sin puntuación). Los resultados son:

| Formato | Voz | WER | CER |
|---|---|---|---|
| fp32 | Can | 1,51% | 0,29% |
| fp32 | Ezgi | 1,81% | 0,45% |
| fp16 | Can | 4,23% | 1,07% |
| fp16 | Ezgi | 3,32% | 0,70% |
| int8 | Can | 5,74% | 0,99% |
| int8 | Ezgi | 3,02% | 0,78% |

Como referencia, el checkpoint anterior (epoch 157) obtuvo en fp32: Can 5,74% WER / 1,24% CER y Ezgi 3,63% WER / 0,66% CER. El autor advierte de que 40 frases es un conjunto pequeño y que los valores son comparativos entre formatos, no una medida absoluta de calidad; además, los errores del propio ASR contribuyen al WER. No se realizó test de escucha formal. No se han publicado resultados de benchmarks adicionales (como MOS subjetivo formal) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~19 M de parámetros, el uso de memoria es mínimo. En fp32 el archivo ONNX ocupa 77 MB; en fp16, 39 MB; en int8, 22 MB. La inferencia puede ejecutarse en CPU sin GPU dedicada.
- GPU recomendadas: cualquier GPU con soporte CUDA es suficiente; el autor indica que fp32 es la versión más rápida en CUDA. No se especifican modelos concretos (A100, H100, RTX 4090, etc.) en la información disponible.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en CPU; el modelo está diseñado para ejecución ligera.
- Opciones de despliegue: Piper (librería nativa), ONNX Runtime (CPU/CUDA), y herramientas compatibles con el formato ONNX de Piper. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS.
- Latencia y throughput: no se proporcionan cifras concretas de latencia o throughput en la información disponible; el autor solo señala que int8 es aproximadamente 5 veces más lento en CPU y GPU, y que fp16 es más lento que fp32 en CUDA.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Piper TTS turco medium (este modelo) | ~19,0 M | no aplica (TTS) | WER fp32 1,51–1,81% (40 frases, ASR) | other (pendiente) | Hugging Face, ONNX |
| Piper TTS otros idiomas (medium) | ~19 M típicamente | no aplica (TTS) | no disponible en esta ficha | MIT/Apache según variante de Piper | Hugging Face / Piper releases |
| Coqui TTS (variantes VITS) | variable (decenas de M) | no aplica (TTS) | no disponible | MPL 2.0 / otras | GitHub / Hugging Face |

No se dispone de datos comparativos de benchmarks frente a otros modelos TTS en turco en la información proporcionada; la comparativa se limita a características estructurales y de licencia. Cualquier comparación de calidad con alternativas requeriría evaluaciones propias.

## Limitaciones y advertencias

- Licencia sin determinar: el autor indica que la licencia está pendiente y que el repositorio se mantiene privado hasta aclarar los derechos de uso de los datos de entrenamiento. No debe asumirse uso comercial permitido.
- Modelo en entrenamiento: el checkpoint publicado (epoch 218) no es el de mejor `val_mel` (epoch 180) ni el de mejor `val_mos` (epoch 195), que no se publicaron.
- Calidad subjetiva desigual: el autor reporta en escucha subjetiva que la voz Can presenta un timbre robótico y una distorsión extraña, mientras que Ezgi resulta más inteligible y natural. Esto contradice las métricas ASR (Can obtiene mejor WER/CER en fp32), y la causa no está determinada.
- Evaluación limitada: solo 40 frases de test, transcritas por Whisper large-v3, sin test de escucha formal; los valores de WER/CER son comparativos entre formatos, no una medida absoluta.
- Cuantizaciones con degradación: fp16 e int8 muestran WER notablemente superior a fp32 en la evaluación publicada, e int8 es aproximadamente 5 veces más lento en CPU y GPU.
- Cobertura lingüística: solo turco (tr_TR); no soporta otros idiomas.
- Riesgo de alucinación en TTS: como todo modelo generativo de audio, puede producir artefactos o pronunciaciones incorrectas en textos fuera de dominio o con símbolos no cubiertos por espeak-ng.
- Sin datos de sesgos: no se documentan sesgos conocidos en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/dcx514ai/piper_tts_turkish_medium
- Muestras de audio (epoch 218, fp32): https://huggingface.co/dcx514ai/piper-tr-turkish-tts-medium/resolve/main/samples/ep218/speaker0_0.wav (y sucesivos `speaker0_1.wav`, `speaker1_0.wav`, etc.)
- Repositorio Piper (librería): no se incluye enlace en la información proporcionada
- Paper de VITS: no se incluye enlace en la información proporcionada
