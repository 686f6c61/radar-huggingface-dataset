# jiangzhuo9357/lang-id-voxlingua107-ecapa-onnx-int8

## Resumen

`jiangzhuo9357/lang-id-voxlingua107-ecapa-onnx-int8` es una exportación a ONNX con pesos cuantizados a int8 del modelo `speechbrain/lang-id-voxlingua107-ecapa`, un clasificador de idioma hablado basado en arquitectura ECAPA-TDNN y entrenado sobre el conjunto VoxLingua107. El modelo identifica cuál de 107 idiomas se habla en un fragmento de audio de 16 kHz mono, devolviendo log-probabilidades sobre las 107 etiquetas.

El autor de esta conversión es el usuario `jiangzhuo9357`, que prepara el artefacto para la extensión de navegador AhaOnAir, donde se ejecuta con `onnxruntime-web` (WASM) y se empaqueta dentro de la extensión. La conversión reduce el tamaño del fichero de aproximadamente 85 MB (exportación float32) a 22,6 MB, manteniendo una precisión prácticamente idéntica en las pruebas publicadas.

Es relevante porque demuestra que un clasificador de idioma de 107 clases puede ejecutarse íntegramente en el navegador con WASM y un presupuesto de memoria muy reducido, lo que habilita casos de uso de detección de idioma en cliente sin enviar audio a servidores externos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ECAPA-TDNN (1D convolucional con atención por canales y estadísticas agregadas) |
| Parametros totales | no disponible de forma explícita; el fichero ONNX int8 pesa 22.553.094 bytes |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; el modelo procesa fragmentos de audio (evaluado con 3, 5 y 10 s de habla) |
| Tipos de cuantizacion | int8 dinámico (`MatMulInteger`) para las MatMul; pesos int8 con `DequantizeLinear` para las convoluciones, que se ejecutan en float32 |
| Idiomas soportados | 107 idiomas (etiquetas ISO en `labels.txt`; incluye `iw` = hebreo y `jw` = javanés) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 18), fichero `onnx/model.onnx` |

## Arquitectura y entrenamiento

El modelo original es un ECAPA-TDNN de SpeechBrain entrenado sobre VoxLingua107 (dataset de reconocimiento de idioma hablado de TalTechNLP, 107 clases). La arquitectura ECAPA-TDNN combina bloques convolucionales 1D con atención por canales y pooling de estadísticas (media y desviación estándar) para producir un embedding de hablante/idioma que se clasifica mediante una capa lineal sobre las 107 etiquetas.

Esta exportación concreta se generó a partir del commit `0253049ae131d6a4be1c4f0d8b0ff483a0f8c8e9` del modelo original usando PyTorch 2.16.0 y SpeechBrain 1.1.2. Las convoluciones 1×1 se reescribieron como MatMul y sus pesos se cuantizaron a int8 dinámico. Posteriormente se aplicó el script `tools/lid-conv-int8.py` de AhaOnAir para cuantizar también los pesos de las convoluciones restantes (int8 simétrico, una escala por canal de salida, zero point 0), manteniendo su aritmética en float32 mediante `DequantizeLinear`. La extracción de características (60 filtros mel) y la normalización por media de cada enunciado están integradas dentro del grafo, de modo que la entrada es audio crudo. La conversión es determinista: la misma entrada produce exactamente el mismo fichero.

## Capacidades

- Identificación de idioma hablado entre 107 clases, devolviendo log-probabilidades por etiqueta.
- Entrada de audio crudo a 16 kHz mono en float32 (rango −1…1); la extracción de características mel está dentro del grafo.
- Ejecución en navegador mediante `onnxruntime-web` (WASM) y también en entornos ONNX Runtime nativos.
- Compatible con `transformers.js` (`AutoModel`) gracias al `config.json` con `model_type: custom`.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es un clasificador de audio.
- Capacidad multilingüe limitada a las 107 clases de VoxLingua107.

## Casos de uso

- Detección de idioma en el navegador: la extensión AhaOnAir lo ejecuta con WASM para identificar el idioma del audio capturado sin enviar datos a un servidor, con un fichero de 22,6 MB empaquetado.
- Enrutado de llamadas o streams de audio: clasificar el idioma de un fragmento de 3-5 s para dirigir la llamada a un agente o modelo ASR del idioma correspondiente.
- Filtrado previo en pipelines ASR: descartar o etiquetar audio antes de transcribir, evitando cargar modelos de reconocimiento de voz innecesarios.
- Moderación y análisis de contenido audiovisual: etiquetar automáticamente el idioma de clips subidos por usuarios para cumplimiento o indexación.
- Subtitulado y doblaje: determinar el idioma de origen de material audiovisual como paso previo a la selección de modelo de traducción.
- Investigación en lingüística computacional: analizar la distribución de idiomas en corpus de audio con un modelo ligero y de código abierto.
- Aplicaciones de accesibilidad: ajustar la interfaz o las voces sintéticas según el idioma detectado en el audio del usuario.

## Benchmarks y rendimiento

Evaluación publicada en la model card sobre 1.400 clips de FLEURS (100 por idioma para 14 idiomas: en, de, fr, it, es, pt, el, nl, pl, ar, vi, zh, ja, ko), eligiendo entre esos 14 idiomas:

| Audio escuchado | Este modelo (int8 conv + MatMul) | Fichero previo (solo MatMul int8) | Exportación float32 |
|---|---|---|---|
| 3 s | 92,57 % | 92,50 % | 92,57 % |
| 5 s | 97,93 % | 97,93 % | 97,86 % |
| 10 s | 99,57 % | 99,36 % | 99,57 % |

Las diferencias son de 0 a 3 clips sobre 1.400. Tamaños: float32 ≈ 85 MB, int8 previo 26,5 MB, este fichero 22,6 MB.

Latencia en navegador (Chrome 160, onnxruntime-web 1.31 WASM, 1 hilo, Intel i3-14100): aproximadamente 184 ms para 3 s de audio, 318 ms para 5 s y 636 ms para 10 s.

## Requisitos de hardware

- VRAM estimada: el fichero ONNX ocupa 22,6 MB; en ejecución en CPU/WASM no requiere VRAM dedicada.
- GPU recomendadas: no aplica; el modelo está pensado para CPU y navegador. Puede ejecutarse en GPU mediante ONNX Runtime con providers CUDA o DirectML, pero no hay datos de rendimiento publicados.
- Cabe en cualquier GPU consumer y en CPU de gama baja; el benchmark de referencia usa un Intel i3-14100 con un solo hilo.
- Opciones de despliegue: `onnxruntime-web` (WASM), ONNX Runtime nativo, `transformers.js` (`AutoModel`), y en general cualquier runtime compatible con ONNX opset 18.
- Latencia y throughput estimados: 184/318/636 ms para 3/5/10 s de audio en el entorno de referencia (WASM, 1 hilo).

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jiangzhuo9357/lang-id-voxlingua107-ecapa-onnx-int8` | 22,6 MB (int8) | audio 16 kHz mono; evaluado 3-10 s | 92,57 % (3 s), 99,57 % (10 s) en 14 idiomas FLEURS | Apache 2.0 | Hugging Face (ONNX) |
| `speechbrain/lang-id-voxlingua107-ecapa` | exportación float32 ≈ 85 MB | audio 16 kHz mono | 92,57 % (3 s), 99,57 % (10 s) en la misma evaluación | Apache 2.0 | Hugging Face (PyTorch/SpeechBrain) |
| Fichero previo int8 (solo MatMul) | 26,5 MB | audio 16 kHz mono | 92,50 % (3 s), 99,36 % (10 s) | Apache 2.0 | commit anterior del mismo repo |

No se dispone de datos comparativos con otros clasificadores de idioma (por ejemplo, modelos de Whisper o VoxLingua107 alternativos) en la información proporcionada.

## Limitaciones y advertencias

- Es un clasificador de 107 clases; no genera texto ni transcribe, solo etiqueta idioma.
- La evaluación publicada cubre 14 de los 107 idiomas; el rendimiento en el resto no está documentado en la model card.
- El modelo puede confundir idiomas cercanos o fragmentos muy cortos; a 3 s la precisión cae al 92,57 %.
- Riesgo de sesgo derivado de la composición de VoxLingua107 (audio de YouTube), no analizado en la model card.
- La cuantización int8 introduce diferencias mínimas (0-3 clips sobre 1.400) frente a float32, pero no se han publicado evaluaciones exhaustivas en los 107 idiomas.
- Licencia Apache 2.0: permite uso comercial con atribución; el crédito corresponde a los autores de SpeechBrain y de VoxLingua107.
- El modelo está pensado para ejecución en navegador; el rendimiento en GPU no está medido.
- La extracción de características está integrada en el grafo, por lo que la entrada debe ser exactamente audio float32 16 kHz mono en rango −1…1.

## Enlaces

- Hugging Face: https://huggingface.co/jiangzhuo9357/lang-id-voxlingua107-ecapa-onnx-int8
- Modelo base: https://huggingface.co/speechbrain/lang-id-voxlingua107-ecapa
- Dataset VoxLingua107: https://huggingface.co/datasets/TalTechNLP/VoxLingua107
- Paper VoxLingua107 (Valk y Alumäe, IEEE SLT 2021): https://arxiv.org/abs/2106.04624
- Paper SpeechBrain (arXiv:2106.04624): https://arxiv.org/abs/2106.04624
- Repositorio SpeechBrain: https://github.com/speechbrain/speechbrain
