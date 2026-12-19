# logicmango/mangoscribe-langid-voxlingua107

## Resumen

`logicmango/mangoscribe-langid-voxlingua107` es una conversión a ONNX (float32) del modelo de identificación de idioma hablado `speechbrain/lang-id-voxlingua107-ecapa`, desarrollado originalmente por SpeechBrain y entrenado sobre el conjunto de datos VoxLingua107. Su tarea es la clasificación de audio: dada una señal de voz, predice cuál de 107 idiomas se está hablando y devuelve además un embedding de locución de 256 dimensiones.

La relevancia de esta conversión es práctica: elimina la dependencia de PyTorch en producción y empaqueta todo el pipeline de extracción de características (Fbank con 60 bancos de mel, ventana de 25 ms y salto de 10 ms, más normalización de media por frase) dentro del propio grafo ONNX. El modelo acepta directamente la forma de onda en bruto a 16 kHz y puede ejecutarse con `onnxruntime` en entornos ligeros, con un tamaño de repositorio de aproximadamente 0,1 GB.

La arquitectura subyacente es una ECAPA-TDNN, una red neuronal convolucional con atención de agregación de estadísticas, no un transformer. Los pesos son idénticos a los del modelo original, en float32, sin reentrenamiento ni cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ECAPA-TDNN (red convolucional con agregación de estadísticas y atención) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de audio de longitud arbitraria (mínimo aproximado de 800 muestras, 50 ms) |
| Tipos de cuantizacion | float32 únicamente; no se aplicó cuantización en la conversión |
| Idiomas soportados | 107 idiomas hablados (etiquetas ISO en `lang_map.json`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 18, IR version 8) |

Interfaz del grafo ONNX:

| Tipo | Nombre | Dtype | Forma | Notas |
|---|---|---|---|---|
| Entrada | `audio` | float32 | `[batch, samples]` (ambas dimensiones dinámicas) | 16 kHz mono, muestras en rango -1..1 |
| Salida | `logits` | float32 | `[batch, 107]` | log-probabilidades (log-softmax; `exp` suma 1) |
| Salida | `embedding` | float32 | `[batch, 256]` | embedding de locución |

## Arquitectura y entrenamiento

El modelo base es una ECAPA-TDNN de SpeechBrain, una arquitectura convolucional diseñada para tareas de verificación de hablante y reconocimiento de idioma. Emplea bloques residuales con convoluciones dilatadas y una capa de agregación de estadísticas con atención que resume la secuencia temporal en un vector de 256 dimensiones, seguido de un clasificador lineal sobre 107 clases.

El entrenamiento original se realizó sobre VoxLingua107 (dataset de Jörgen Valk y Tanel Alumäe, licencia CC BY 4.0), un corpus de reconocimiento de idioma hablado construido a partir de vídeos de YouTube. No se dispone en la información proporcionada del número exacto de tokens, horas de audio ni de si hubo etapas de ajuste fino con RLHF o DPO; estos datos no están disponibles.

La conversión a ONNX introduce una innovación técnica concreta: como `torch.stft` (con salida compleja) no es exportable a ONNX, el STFT se reimplementa como una `conv1d` con stride y una base DFT enventanada con Hamming. Según la model card, la diferencia máxima en log-probabilidades frente a PyTorch es de 1,1e-4. También se fija el batch-norm en modo inferencia y las longitudes relativas a 1.0 (se usa toda la entrada). La verificación reporta 163/163 coincidencias de etiqueta top-1 frente a SpeechBrain PyTorch y frente a una conversión ONNX de terceros.

## Capacidades

- Identificación de idioma hablado entre 107 clases, con salida en log-probabilidades.
- Extracción de embedding de locución de 256 dimensiones, reutilizable para tareas auxiliares (agrupación, búsqueda, verificación aproximada).
- Procesamiento de audio de longitud arbitraria con muestreo fijo a 16 kHz mono.
- Pipeline de características integrado en el grafo: no requiere extracción externa de Fbank ni normalización previa.
- Ejecución con `onnxruntime`, sin dependencia de PyTorch en inferencia.
- Compatible como reemplazo directo del archivo `christopherthompson81/voxlingua107-lid-onnx` (mismos nombres de entrada/salida, dtype, formas, frecuencia de muestreo y orden de etiquetas).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales más allá del audio.

## Casos de uso

- Enrutamiento de llamadas en centros de atención: clasificar el idioma del interlocutor en los primeros segundos de audio para dirigir la llamada al agente o al flujo automatizado adecuado, aprovechando que el modelo acepta clips cortos (a partir de ~50 ms).
- Moderación y análisis de contenido en plataformas de audio: etiquetar automáticamente audios subidos por usuarios para aplicar políticas por idioma o priorizar revisiones humanas.
- Transcripción multilingüe previa a ASR: seleccionar el modelo de reconocimiento de voz correcto antes de transcribir, evitando ejecutar varios ASR en paralelo.
- Indexación y búsqueda de archivos de audio: almacenar el embedding de 256 dimensiones junto a la etiqueta de idioma para búsquedas por similitud o agrupación de locuciones.
- Análisis de datos de investigación lingüística: procesar corpus de audio para cuantificar la distribución de idiomas sin infraestructura de GPU.
- Despliegue en dispositivos o entornos edge: al ser un ONNX de ~0,1 GB en float32 y sin PyTorch, puede integrarse en servicios ligeros o contenedores pequeños con `onnxruntime` en CPU.
- Filtrado previo en pipelines de datos de entrenamiento: detectar y separar audios por idioma antes de alimentar modelos de ASR o TTS específicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica reportada es de verificación de equivalencia: 163/163 coincidencias de etiqueta top-1 frente a SpeechBrain PyTorch, con diferencia máxima de log-probabilidades de 1,07e-4 y de embedding de 9,1e-4; y 163/163 coincidencias top-1 frente a la conversión ONNX de terceros, con diferencia máxima de log-probabilidades de 5,6e-3.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio ocupa ~0,1 GB en float32, por lo que la huella de memoria es reducida y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; al ser un modelo pequeño en ONNX, funciona en CPU y en GPU de gama baja (por ejemplo, RTX 3060 o superiores) sin requisitos especiales.
- Cabe en GPU consumer: sí, con amplio margen, dado el tamaño del modelo.
- Opciones de despliegue: `onnxruntime` (CPU o GPU), integración en servicios Python, contenedores ligeros; no se mencionan vLLM, llama.cpp ni Ollama porque no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `logicmango/mangoscribe-langid-voxlingua107` | ECAPA-TDNN (ONNX) | 107 | ONNX float32 | Apache-2.0 | Conversión verificada, pipeline integrado |
| `speechbrain/lang-id-voxlingua107-ecapa` | ECAPA-TDNN (PyTorch) | 107 | PyTorch checkpoint | Apache-2.0 | Modelo original; requiere PyTorch y pipeline externo |
| `christopherthompson81/voxlingua107-lid-onnx` | ECAPA-TDNN (ONNX) | 107 | ONNX | no disponible | Conversión de terceros; el modelo de logicmango es reemplazo directo |

## Limitaciones y advertencias

- La precisión baja en clips cortos, dialectos, cambio de código (code-switching) y lenguas estrechamente relacionadas, tal como advierte la model card.
- Riesgo de confusión entre idiomas con fonética próxima; la salida son log-probabilidades, por lo que conviene aplicar umbrales de confianza en producción.
- Requiere audio a 16 kHz mono en rango -1..1; audio con otra frecuencia o con múltiples canales debe preprocesarse antes.
- Entrada mínima de aproximadamente 800 muestras (50 ms); clips más cortos no son válidos.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento.
- La licencia Apache-2.0 permite uso comercial, pero el dataset de entrenamiento VoxLingua107 está bajo CC BY 4.0 y requiere atribución.
- El modelo no está respaldado por SpeechBrain ni por los autores de VoxLingua107.
- Los nombres de idioma son los de SpeechBrain (por ejemplo, "Panjabi", "Pushto", "Central Khmer") y el orden de etiquetas usa códigos como `iw` para hebreo y `zh` para chino; hay que respetar `lang_map.json`.

## Enlaces

- Hugging Face: https://huggingface.co/logicmango/mangoscribe-langid-voxlingua107
- Modelo base: https://huggingface.co/speechbrain/lang-id-voxlingua107-ecapa
- Conversión ONNX de terceros: https://huggingface.co/christopherthompson81/voxlingua107-lid-onnx
- Paper de SpeechBrain (arXiv:2106.04624): https://arxiv.org/abs/2106.04624
- Dataset VoxLingua107 (Valk y Alumäe, IEEE SLT 2021): https://arxiv.org/abs/2106.04624 (referencia citada en la model card; el paper del dataset se cita como Valk y Alumäe, Proc. IEEE SLT Workshop, 2021)
