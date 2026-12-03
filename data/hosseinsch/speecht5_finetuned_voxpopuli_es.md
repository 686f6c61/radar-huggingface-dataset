# HosseinSch/speecht5_finetuned_voxpopuli_es

## Resumen

speecht5_finetuned_voxpopuli_es es un modelo de síntesis de voz (text-to-speech) en castellano obtenido mediante fine-tuning de microsoft/speecht5_tts sobre el conjunto de datos qmeeus/voxpopuli, una adaptación del corpus multilingüe VoxPopuli centrada en audio parlamentario europeo. Lo publica el usuario HosseinSch en Hugging Face, presumiblemente en el contexto del Hugging Face Audio Course, y está pensado para generar locuciones en español a partir de texto con una voz derivada de habla real de dominio público.

El modelo conserva la arquitectura SpeechT5 original: un encoder-decoder de tipo transformer con un encoder de texto y un decoder autorregresivo que predice frames de mel-espectrograma, apoyado en un speaker embedding (x-vector) y en un vocoder externo (HiFi-GAN) para convertir el espectrograma en onda de audio. Cuenta con 144.433.890 parámetros y un repositorio de 2.3 GB, lo que lo sitúa en la gama ligera y desplegable en CPU o GPU modesta.

Su relevancia es práctica: ofrece una alternativa MIT, sin restricciones de uso comercial, para TTS en español con una huella de memoria reducida, aunque con una calidad y un control prosódico limitados frente a sistemas neuronales más modernos basados en difusión o flow matching. El checkpoint se entrenó con un learning rate de 1e-05, batch efectivo de 32, 4000 pasos y precisión mixta nativa, alcanzando una pérdida de validación de 0.4916.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SpeechT5 (encoder-decoder transformer para texto a mel-espectrograma, con speaker embedding y vocoder externo) |
| Parámetros totales | 144.433.890 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base SpeechT5 está limitado a secuencias de texto cortas; no se especifica en la model card) |
| Tipos de cuantización | no disponible (pesos en safetensors; admite cuantización estándar de PyTorch, no documentada por el autor) |
| Idiomas soportados | español (es) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de microsoft/speecht5_tts, un sistema TTS preentrenado que combina un encoder de texto y un decoder autorregresivo transformer que genera frames de mel-espectrograma condicionados por un embedding de hablante. La síntesis final requiere un vocoder separado (típicamente microsoft/speecht5_hifigan) que transforma el espectrograma en audio. El fine-tuning se realizó sobre qmeeus/voxpopuli, un subconjunto en español del corpus VoxPopuli, con audio procedente de grabaciones del Parlamento Europeo, lo que imprime al modelo un registro formal y una prosodia característica de discurso leído.

Los hiperparámetros declarados son: learning rate 1e-05, batch de entrenamiento 4 con acumulación de gradientes de 8 (batch efectivo 32), batch de evaluación 2, semilla 42, optimizador AdamW fused (betas 0.9 y 0.999, epsilon 1e-08), scheduler lineal con 500 pasos de warmup, 4000 pasos totales y precisión mixta nativa (AMP). La pérdida de validación evolucionó de 0.5066 en el paso 1000 a 0.4916 en el paso 4000, con un mínimo de 0.4913 en el paso 3000. No se documentan técnicas de RLHF, DPO ni decodificación especulativa; el entrenamiento es supervisado sobre pares texto-audio.

## Capacidades

- Síntesis de voz en español a partir de texto (pipeline text-to-speech de transformers).
- Generación de mel-espectrogramas condicionados por un speaker embedding, lo que permite, en teoría, transferencia de voz si se dispone de un x-vector adecuado.
- Integración nativa con la librería transformers (clase SpeechT5ForTextToSpeech) y con el ecosistema de Hugging Face.
- Compatible con endpoints de inferencia de Hugging Face (tag endpoints_compatible).
- No soporta tool calling, function calling ni razonamiento multi-paso: no es un modelo de lenguaje.
- No soporta visión, audio de entrada ni modo thinking.
- Capacidad multilingüe limitada al español; no se declaran otros idiomas.
- Requiere un vocoder externo para producir audio reproducible.

## Casos de uso

- Lectura de artículos y documentos: el modelo puede convertir texto plano en locución en español para sistemas de accesibilidad o lectura por voz, aprovechando su licencia MIT y su reducido tamaño para despliegue en servidor modesto.
- Generación de avisos y mensajes automáticos: adecuado para producir anuncios breves en aplicaciones de transporte, comercio o administración pública donde el registro formal encaja con la prosodia del corpus parlamentario.
- Prototipado de asistentes de voz en español: sirve como componente TTS de bajo coste en pruebas de concepto y demos, antes de migrar a sistemas de mayor calidad.
- Audiolibros de dominio público: puede narrar textos largos fragmentados en frases, aunque requiere segmentación manual por la limitación de longitud de secuencia del modelo base.
- Localización de contenido formativo: generación de pistas de audio en castellano para cursos y tutoriales, sustituyendo grabaciones humanas en iteraciones tempranas.
- Investigación en TTS: punto de partida para experimentos de fine-tuning, evaluación de vocoders o estudios de transferencia de hablante sobre SpeechT5 en español.
- Generación de datos sintéticos para entrenar sistemas ASR: el audio generado puede aumentar corpus de reconocimiento de voz en español, con las cautelas de sesgo de dominio.

## Benchmarks y rendimiento

La model card no declara resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros no aplican a un modelo TTS). El único dato cuantitativo publicado es la pérdida de validación.

| Métrica | Valor |
|---|---|
| Pérdida de validación (paso 1000) | 0.5066 |
| Pérdida de validación (paso 2000) | 0.4953 |
| Pérdida de validación (paso 3000) | 0.4913 |
| Pérdida de validación (paso 4000) | 0.4916 |
| Pérdida de entrenamiento (paso 4000) | 3.8203 |

No se han publicado resultados de benchmarks de calidad de audio (MOS, MCD, WER de ASR sobre la salida) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, los 144 millones de parámetros ocupan aproximadamente 0,58 GB de pesos; con activaciones y vocoder, el consumo real ronda 1-2 GB. En fp16, los pesos bajan a unos 0,29 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; una RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo está claramente sobredimensionado para hardware de gama alta.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1650 en adelante) e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: transformers con PyTorch, endpoints de Hugging Face (el modelo está marcado como endpoints_compatible), ONNX Runtime si se exporta, y despliegue en CPU con hilos múltiples. No hay soporte documentado para llama.cpp ni Ollama, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada; en la práctica, SpeechT5 genera audio más lento que tiempo real en CPU y varias veces más rápido que tiempo real en GPU, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| HosseinSch/speecht5_finetuned_voxpopuli_es | 144,4 M | no disponible | MIT | Hugging Face | Fine-tuning en español de SpeechT5 sobre VoxPopuli |
| microsoft/speecht5_tts | ~144 M | no disponible | MIT | Hugging Face | Modelo base multilingüe; requiere vocoder y speaker embedding |
| Coqui TTS (modelos VITS en español) | variable (decenas de M) | no disponible | MPL 2.0 / según checkpoint | Coqui, Hugging Face | Alternativa consolidada para TTS en español con vocoder integrado |
| Piper (voces en español) | variable (ligero) | no disponible | MIT / GPL según voz | GitHub, Hugging Face | Orientado a inferencia en tiempo real en CPU y dispositivos embebidos |

La comparación cuantitativa de calidad (MOS, naturalidad) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Sesgos de dominio: el corpus VoxPopuli procede de discurso parlamentario, por lo que la voz generada puede sonar formal y poco natural en registros coloquiales o conversacionales.
- Riesgo de artefactos y alucinación acústica: como todo TTS autorregresivo, puede producir ruidos, repeticiones o prosodia incorrecta en frases largas o con puntuación atípica.
- Limitación de longitud: el modelo base SpeechT5 maneja secuencias de texto cortas; textos largos deben fragmentarse, lo que puede introducir inconsistencias de entonación entre fragmentos.
- Un solo idioma: no se ha entrenado ni validado para otros idiomas; introducir texto en otra lengua produce resultados no fiables.
- Dependencia de vocoder y speaker embedding: el checkpoint no incluye el vocoder; sin microsoft/speecht5_hifigan y un x-vector adecuado, la salida no es reproducible.
- Licencia MIT: permite uso comercial y modificación, pero el autor no ofrece garantías ni soporte; conviene revisar también las condiciones del dataset VoxPopuli y del modelo base.
- Documentación escasa: la model card está generada automáticamente y no describe usos previstos, limitaciones ni evaluación subjetiva, lo que dificulta una validación rigurosa en producción.
- Sin benchmarks de calidad: no hay MOS ni comparaciones objetivas, por lo que su idoneidad en producción debe evaluarse con pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HosseinSch/speecht5_finetuned_voxpopuli_es
- Modelo base: https://huggingface.co/microsoft/speecht5_tts
- Dataset de fine-tuning: https://huggingface.co/datasets/qmeeus/voxpopuli
- Vocoder recomendado para SpeechT5: https://huggingface.co/microsoft/speecht5_hifigan
- Documentación de SpeechT5 en transformers: https://huggingface.co/docs/transformers/model_doc/speecht5
- Paper de SpeechT5: https://arxiv.org/abs/2110.07205
- Corpus VoxPopuli: https://arxiv.org/abs/2101.00390
