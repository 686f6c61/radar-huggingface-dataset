# moonbox-dev/magenta-realtime-2-small-TensorRT

## Resumen

Magenta RealTime 2 (small) TensorRT es una compilación a motores TensorRT del modelo de generación musical en tiempo real Magenta RealTime 2 (small) de Google DeepMind, publicada por moonbox-dev con el objetivo de ejecutarlo sobre GPUs NVIDIA RTX. El modelo base genera música estéreo a 48 kHz en fragmentos de 40 ms, guiado por un prompt de texto o de audio que puede modificarse mientras suena, lo que lo sitúa en el terreno de la generación musical interactiva y en streaming más que en la síntesis offline por lotes.

La aportación de esta ficha no es un modelo nuevo, sino un artefacto de despliegue: los grafos del pipeline original (transformador temporal de 12 capas, transformador de profundidad, decodificador SpectroStream y los codificadores MusicCoCa) se han convertido en engines TensorRT con precisión fp16, manteniendo en numpy la lógica de condicionamiento, muestreo y bucle de streaming. El resultado es un paquete de 2,3 GB que corre sin PyTorch, solo con TensorRT, Polygraphy y numpy.

Es relevante porque demuestra que un modelo de audio generativo en tiempo real puede desplegarse en hardware de consumo (RTX 30, 40 y 50) con compatibilidad binaria entre GPUs Ampere y posteriores y entre versiones de TensorRT 10.x desde la 10.13, sacrificando algo de velocidad frente a un engine compilado para una GPU concreta pero evitando recompilaciones. La licencia CC BY 4.0 facilita su uso comercial con atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de generación musical: transformador temporal (12 capas) + transformador de profundidad + decodificador SpectroStream (codec neuronal) + codificadores MusicCoCa (texto y audio) |
| Parametros totales | no disponible (el repo ocupa 2,3 GB en fp16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de atención de 41 frames más attention sinks en el transformador temporal |
| Tipos de cuantizacion | fp16 (única precisión publicada); matemática interna en fp32 |
| Idiomas soportados | no disponible (prompts de texto procesados por el codificador MusicCoCa; idiomas no declarados) |
| Licencia | cc-by-4.0 |
| Formato de pesos | motores TensorRT (`.engine`) + ONNX (`mapper.onnx`, `music_encoder.onnx`) + numpy (`.npz`) + SentencePiece (`spm.model`) |

## Arquitectura y entrenamiento

El pipeline reproduce el del modelo base `google/magenta-realtime-2`. La generación se descompone en cuatro etapas: un transformador temporal de 12 capas que recibe 144 tokens de condicionamiento por frame (12 tokens de estilo MusicCoCa, 128 notas de piano-roll, batería y escalas CFG) junto con los 12 códigos del frame anterior y su estado de atención, y devuelve un estado oculto; un transformador de profundidad que se ejecuta 12 veces por frame (una por nivel del codebook residual) para producir los logits del siguiente código; un decodificador SpectroStream que convierte los 12 códigos del frame en 1920 muestras estéreo; y los codificadores MusicCoCa (texto y audio) más su tokenizador RVQ. Los dos grafos MusicCoCa que son bucles while de TensorFlow (`mapper.onnx`, `music_encoder.onnx`) se ejecutan en el proveedor CPU de ONNX Runtime una vez por prompt, igual que en la build ONNX original.

La compilación se ha hecho con compatibilidad de hardware (Ampere y posteriores) y de versión (TensorRT 10.x desde 10.13 mediante su runtime ligero), lo que implica cierta pérdida de velocidad frente a un engine compilado para una GPU concreta a cambio de no requerir recompilación. El estado de cada paso permanece en GPU: hay dos conjuntos de buffers por grafo, se lee de uno y se escribe en el otro en cada paso. No se detallan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset, etapas de RLHF o DPO).

## Capacidades

- Generación de música estéreo a 48 kHz en streaming, en fragmentos de 40 ms.
- Condicionamiento por prompt de texto mediante el codificador MusicCoCa.
- Condicionamiento por prompt de audio mediante el codificador de audio MusicCoCa y su tokenizador RVQ.
- Cambio del prompt de texto o audio mientras la generación está en curso.
- Control de estilo mediante tokens MusicCoCa (12 por frame) y de contenido mediante piano-roll de 128 notas y batería.
- Clasificador libre de guía (CFG) configurable por frame.
- Inferencia sin PyTorch: solo TensorRT, Polygraphy y numpy.
- Compatibilidad binaria entre GPUs Ampere y posteriores (RTX 30, 40 y 50) y entre versiones de TensorRT 10.x desde la 10.13.
- No se documentan en la información disponible capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada distinto del prompt musical.

## Casos de uso

- Interpretación musical en directo asistida por IA: el modelo genera acompañamiento estéreo a 48 kHz en bloques de 40 ms y permite cambiar el prompt mientras suena, lo que encaja en un setup de escenario donde el músico ajusta el estilo en tiempo real.
- Instalaciones artísticas interactivas: el prompt de audio permite alimentar el modelo con fragmentos capturados del entorno o del público y reconducir la generación al vuelo, con latencia de frame de 40 ms.
- Prototipado rápido de ideas musicales: un compositor puede escribir un prompt de texto y obtener una textura o sección completa sin esperar renderizados offline, gracias al bucle de streaming.
- Herramientas de DJ y VJ: la ventana de atención de 41 frames más attention sinks mantiene coherencia a corto plazo, adecuada para capas generativas sobre una mezcla existente.
- Desarrollo de plugins de DAW: el paquete sin PyTorch (TensorRT + Polygraphy + numpy) simplifica el empaquetado en un plugin nativo que corra sobre RTX 30/40/50 sin arrastrar el stack de entrenamiento.
- Investigación en generación musical condicionada: la separación en engines por etapa (temporal, depth, codec, codificadores) permite instrumentar y medir cada componente por separado.
- Demos y benchmarks de despliegue en GPU de consumo: sirve como referencia de cuánto rinde un modelo de audio en tiempo real en fp16 sobre hardware RTX, con métricas de fidelidad publicadas (KL, top-1, dB del codec).

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden a la build fp16 frente a la build ONNX fp16-storage del mismo día:

| Metrica | Resultado (fp16 TensorRT) |
|---|---|
| Divergencia KL vs. referencia | 1.8e-6 (p95 3.3e-6) |
| Top-1 de códigos | 99.9 % (nivel 0: 100 %) |
| Calidad del codec | 100.8 dB |
| Igualdad de tokens de estilo | 3 de 3 prompts |
| Throughput | 40.4 frames/s (build ONNX fp16: 33.3 frames/s el mismo día) |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo ocupa 2,3 GB y los engines principales suman aproximadamente 1,9 GB (temporal 870,5 MB, text_encoder 466,9 MB, codec 215,5 MB, depth 194,6 MB, pretrained_vector_quantizer 118,4 MB), más los ONNX de MusicCoCa (371,0 MB y 86,2 MB) que corren en CPU.
- GPU recomendadas: cualquier NVIDIA Ampere o posterior; los engines están declarados compatibles con RTX 30, 40 y 50 series.
- Cabe en GPU de consumo: sí, en las series RTX 30/40/50 indicadas por el autor.
- Opciones de despliegue: TensorRT 10.x (desde 10.13) con su runtime ligero, Polygraphy y numpy; los grafos MusicCoCa en ONNX Runtime con proveedor CPU. Instalación: `pip install "tensorrt-cu12>=10.13,<11" "tensorrt-lean-cu12>=10.13,<11" polygraphy numpy`.
- Latencia y throughput: 40,4 frames/s en la build fp16, con frames de 40 ms de audio; la compatibilidad de hardware y versión implica una ligera pérdida de velocidad frente a un engine compilado para una GPU concreta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Magenta RealTime 2 (small) TensorRT (este) | no disponible | ventana de 41 frames + sinks | 40,4 frames/s en fp16; KL 1,8e-6; codec 100,8 dB | cc-by-4.0 | Hugging Face (moonbox-dev) |
| google/magenta-realtime-2 (base) | no disponible | no disponible | referencia del pipeline; sin cifras de throughput en esta ficha | no disponible en la información | Hugging Face (google) |
| Build ONNX fp16-storage del mismo pipeline | no disponible | misma ventana | 33,3 frames/s el mismo día | cc-by-4.0 (según repo) | referenciada en la model card |

No se dispone de datos de otros modelos de generación musical comparables en la información proporcionada.

## Limitaciones y advertencias

- Es un artefacto de despliegue, no un modelo nuevo: hereda las limitaciones y sesgos del modelo base `google/magenta-realtime-2`, que no se detallan en la información disponible.
- Solo se publica precisión fp16; no hay versiones int8 ni fp8, lo que limita el ajuste fino de VRAM y latencia.
- La compatibilidad de hardware y versión implica una ligera pérdida de velocidad frente a engines compilados para una GPU concreta.
- Los grafos MusicCoCa (`mapper.onnx`, `music_encoder.onnx`) se ejecutan en CPU vía ONNX Runtime porque son bucles while de TensorFlow que TensorRT 10 no soporta; esto puede añadir latencia en el arranque o al cambiar de prompt.
- La ventana de atención es de 41 frames más attention sinks, por lo que la coherencia musical a largo plazo es limitada.
- No se declaran idiomas soportados para los prompts de texto.
- Licencia CC BY 4.0: permite uso comercial con atribución, pero conviene revisar los términos del modelo base y de los componentes MusicCoCa y SpectroStream.
- Riesgo de alucinación y de artefactos de audio no cuantificado en la información disponible; las métricas publicadas son de fidelidad frente a la referencia, no de calidad musical subjetiva.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica poca validación por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/moonbox-dev/magenta-realtime-2-small-TensorRT
- Modelo base: https://huggingface.co/google/magenta-realtime-2
- Paper referenciado (arXiv:2508.04651): https://arxiv.org/abs/2508.04651
- Paper referenciado (arXiv:2508.05207): https://arxiv.org/abs/2508.05207
- Paper referenciado (arXiv:2205.01917): https://arxiv.org/abs/2205.01917
- Paper referenciado (arXiv:2208.12415): https://arxiv.org/abs/2208.12415
