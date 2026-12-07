# Bigboy001/Libra-TTS

## Resumen

Libra-TTS es un modelo de síntesis de voz (text-to-speech) multilingüe derivado por destilación de Qwen3-TTS-12Hz-1.7B-CustomVoice. Lo publica el desarrollador independiente Bigboy001 (con código en el repositorio de GitHub de ekambrar100) bajo licencia Apache 2.0. Su propuesta central es ofrecer una calidad de síntesis competitiva con un tamaño muy reducido: 307 millones de parámetros reales, aproximadamente una sexta parte del modelo de 1.7B del que procede, lo que permite inferencia más rápida que tiempo real en hardware de consumo.

El modelo cubre 16 idiomas (inglés, chino, japonés, coreano, alemán, francés, español, italiano, portugués, ruso, árabe, hindi, punjabi, bengalí, urdú e indonesio), seis más que su modelo base, e incluye ocho voces predefinidas con estilos de habla configurables. Está pensado para despliegue local en Apple Silicon (MLX), GPUs NVIDIA (PyTorch con CUDA graphs) y CPU genérica (ONNX Runtime), lo que lo hace relevante para aplicaciones de accesibilidad, lectura de documentos y asistentes por voz que no pueden depender de APIs en la nube.

La relevancia actual del modelo reside en su relación calidad/tamaño/velocidad: según la model card, logra un 1,64% de WER en inglés, por delante de alternativas como Kokoro-82M y los propios Qwen3-TTS, y mantiene una ventaja de error medio (1,77% frente a 2,75% y 2,62%) en los diez idiomas compartidos con el modelo base. No obstante, el repositorio es muy reciente (creado en diciembre de 2026), con cero descargas y un solo like en el momento de la consulta, por lo que su validación independiente es todavía escasa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Derivada por destilación de Qwen3-TTS-12Hz-1.7B-CustomVoice (no se detalla la arquitectura interna en la información disponible) |
| Parámetros totales | 307.149.568 (≈0,3B) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (el repo incluye safetensors, ONNX y pesos MLX; no se detallan esquemas de cuantización) |
| Idiomas soportados | en, zh, ja, ko, de, fr, es, it, pt, ru, ar, hi, pa, bn, ur, id (16 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX, MLX |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo más allá de que se trata de una destilación de Qwen3-TTS-12Hz-1.7B-CustomVoice, un modelo de síntesis de voz de Qwen. El tamaño final (307M de parámetros) sugiere una destilación agresiva del modelo de 1,7B, pero no se especifican detalles sobre el tipo de transformer, el tokenizador de audio, el vocoder ni el mecanismo de generación de habla (por ejemplo, si emplea tokens discretos de audio a 12 Hz como indica el nombre del modelo base).

Tampoco se detallan en la información proporcionada el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o ajuste fino supervisado. La model card menciona únicamente que el modelo "lee texto en bruto" (números, fechas, horas y monedas sin preprocesamiento), lo que implica un componente de normalización textual integrado, y que ofrece 12 estilos de habla con control de velocidad. La innovación técnica destacable es la eficiencia: inferencia 7,7x más rápida que tiempo real en un MacBook Pro y 8,7x en una RTX 3090 para una frase, y 44x/72x respectivamente para texto largo.

## Capacidades

- Síntesis de voz multilingüe en 16 idiomas, incluyendo lenguas con escritura no latina (árabe, hindi, punjabi, bengalí, urdú, chino, japonés, coreano, ruso).
- Ocho voces predefinidas (Nina, Bob, Sofia, Aliya, Maya, Sam, Jon, Omar) utilizables en distintos idiomas.
- Doce estilos de habla configurables, desde tono cálido hasta susurrante, con control de velocidad (más lento o más rápido).
- Lectura de texto en bruto: normalización integrada de números, fechas, horas y monedas sin preprocesamiento.
- Generación de audio más rápida que tiempo real en GPU de consumo, Apple Silicon y CPU con ONNX.
- Despliegue multiplataforma: MLX en macOS, PyTorch con CUDA en Windows y Linux, ONNX Runtime en CPU.
- No se mencionan capacidades de clonación de voz a partir de muestras, tool calling, razonamiento multi-paso ni procesamiento de audio de entrada en la información disponible.

## Casos de uso

- Lectura de documentos y artículos: el modelo procesa texto largo a 44x-72x tiempo real y normaliza números, fechas y monedas, por lo que puede convertir informes, noticias o libros en audio sin limpieza previa del texto.
- Accesibilidad para personas con discapacidad visual: integrado en lectores de pantalla o aplicaciones de escritorio, su reducido tamaño (0,3B) y su capacidad de correr en CPU con ONNX permiten desplegarlo localmente sin conexión.
- Asistentes de voz en aplicaciones de escritorio: con 12 estilos y 8 voces, se puede adaptar el tono (cálido, susurrante, más rápido) según el contexto de la interacción, en un Mac o un PC con GPU.
- Audiolibros y contenido editorial: la velocidad de generación para texto largo (72x en RTX 3090) permite procesar capítulos completos en minutos, y la licencia Apache 2.0 facilita su uso comercial.
- Aprendizaje de idiomas: al cubrir 16 idiomas con voces nativas, puede generar material de escucha en inglés, hindi, árabe o punjabi con distintos estilos y velocidades para práctica de comprensión.
- Prototipado y demos en local: el modelo cabe en cualquier GPU de consumo moderna y en Apple Silicon, lo que permite iterar en notebooks sin depender de servicios en la nube.
- Localización de contenido multimedia: generación de pistas de voz en varios idiomas para vídeos o tutoriales, con la misma voz (por ejemplo, Nina en inglés y francés) para mantener coherencia de marca.

## Benchmarks y rendimiento

Los datos de la model card comparan la tasa de error de palabra (WER) en inglés y la media en los diez idiomas compartidos con Qwen3-TTS:

| Modelo | Parámetros | WER inglés | Error medio (10 idiomas) |
|---|---|---|---|
| Libra-TTS | 0,3B | 1,64% | 1,77% |
| Qwen3-TTS 1.7B | 1,7B | 2,74% | 2,75% |
| Qwen3-TTS 0,6B | 0,6B | 3,21% | 2,62% |
| Magpie-357M | 0,357B | por encima de 1,64% (no se da cifra exacta) | no disponible |
| Kokoro-82M | 0,082B | por encima de 1,64% (no se da cifra exacta) | no disponible |
| Modelo base de la destilación (1,9B) | 1,9B | no disponible | 1,91% |

No se han publicado en la información disponible resultados de benchmarks estándar de TTS como MCD, MOS o SIM, ni métricas por idioma individuales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 307M de parámetros, los pesos en fp32 ocupan aproximadamente 1,2 GB y en fp16 unos 0,6 GB, más el coste del vocoder y del runtime.
- GPU recomendadas: RTX 3090 (8,7x tiempo real por frase, 72x en texto largo), GeForce RTX 20-series o superior según la model card; Apple Silicon con MLX (7,7x por frase, 44x en texto largo en MacBook Pro).
- Cabe en GPU de consumo: sí, cualquier GPU NVIDIA moderna con soporte CUDA, así como en Apple Silicon.
- Opciones de despliegue: MLX (macOS), PyTorch con CUDA graphs (Windows y Linux), ONNX Runtime (CPU). El paquete se instala como `libra-tts` con extras `[cuda,ja]` o `[ja]`.
- Latencia y throughput: 2,4x tiempo real en CPU con ONNX; en Linux, la compilación de capas al cargar (unos segundos, cacheada) añade aproximadamente un 15% de velocidad por frase.
- El repositorio ocupa 2,7 GB, lo que incluye pesos en varios formatos.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | WER inglés | Error medio (10 idiomas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Libra-TTS | 0,3B | 16 | 1,64% | 1,77% | Apache 2.0 | Hugging Face, GitHub, demo en Spaces |
| Qwen3-TTS 1.7B | 1,7B | 10 | 2,74% | 2,75% | no disponible en la información | Hugging Face (modelo base) |
| Qwen3-TTS 0.6B | 0,6B | 10 | 3,21% | 2,62% | no disponible en la información | Hugging Face |
| Kokoro-82M | 0,082B | no disponible | por encima de 1,64% | no disponible | no disponible en la información | no disponible |
| Magpie-357M | 0,357B | no disponible | por encima de 1,64% | no disponible | no disponible en la información | no disponible |

Libra-TTS destaca por combinar el menor error en inglés de los modelos comparados con el mayor número de idiomas y un tamaño intermedio entre Kokoro-82M y Magpie-357M. Su licencia Apache 2.0 es explícita, a diferencia de las alternativas, para las que no se detalla licencia en la información disponible.

## Limitaciones y advertencias

- El repositorio es muy reciente (creado el 6 de diciembre de 2026) y cuenta con cero descargas y un solo like, por lo que no hay validación independiente de los resultados reportados en la model card.
- Los benchmarks de WER proceden del propio autor; no se han publicado evaluaciones de calidad perceptual (MOS), similitud de voz ni métricas por idioma.
- No se documentan sesgos de género, acento o idioma en las voces ni en los datos de entrenamiento.
- Riesgo de alucinación o errores de pronunciación en texto ambiguo, siglas, nombres propios o idiomas de bajos recursos (punjabi, bengalí, urdú) no cuantificado.
- La longitud máxima de texto por generación y el comportamiento con entradas muy largas no se especifican.
- Aunque la licencia es Apache 2.0, el modelo deriva de Qwen3-TTS; conviene verificar las condiciones del modelo base para uso comercial.
- La información sobre cuantización y formatos alternativos es escasa; el despliegue en CPU depende de ONNX Runtime y su rendimiento (2,4x tiempo real) es notablemente inferior al de GPU.
- No se detallan requisitos de memoria exactos ni límites de concurrencia para despliegues en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bigboy001/Libra-TTS
- Repositorio de código en GitHub: https://github.com/ekambrar100/Libra-TTS
- Demo en vivo (Hugging Face Spaces): https://huggingface.co/spaces/Ekam/Libra-TTS
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice
