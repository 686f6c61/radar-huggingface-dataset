# Achilles822/bambu-breeze

## Resumen

Bambu Breeze es un modelo de síntesis de voz (text-to-speech) de código abierto con 82 millones de parámetros, especializado en vietnamita y afinado a partir de Kokoro-82M de hexgrad. Lo desarrolla el usuario Achilles822 y se distribuye bajo licencia Apache 2.0, con pesos en formato ONNX y un repositorio de 2,7 GB.

El modelo resuelve la conversión de texto vietnamita a audio natural a 24 kHz, incluyendo la lectura correcta de tonos, números, fechas, unidades y fórmulas, además de palabras y frases en inglés incrustadas en texto vietnamita. Su principal atractivo es su reducido tamaño: puede ejecutarse más rápido que en tiempo real incluso en CPU, lo que lo hace adecuado para despliegues ligeros sin GPU dedicada.

La arquitectura se basa en StyleTTS 2 combinada con ISTFTNet, con bloques de inferencia únicamente (PL-BERT, codificador de texto, predictor de prosodia y decodificador ISTFTNet) y voces representadas como vectores fijos. El modelo se entrenó exclusivamente con audio sintético etiquetado con fonemas IPA y tokens de tono, unas 600 horas en total.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleTTS 2 + ISTFTNet (bloques de inferencia) |
| Parametros totales | 82 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, procesa una frase cada vez) |
| Tipos de cuantizacion | no disponible; pesos en ONNX y PyTorch (.pth) |
| Idiomas soportados | vietnamita (principal), inglés, chino, japonés, español, francés, italiano, portugués, hindi |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX y PyTorch (.pth) |
| Frecuencia de salida | 24 kHz mono |
| Modelo base | hexgrad/Kokoro-82M |
| Tamano del repositorio | 2,7 GB |
| Fecha de publicacion | 2026-12-15 (v1.0) |
| SHA256 | 6662683d60f213a351bd51aa734ab7fdf6e54e49beda43e05f7706970259375d |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura StyleTTS 2 (arXiv:2306.07691) con decodificador ISTFTNet (arXiv:2203.02395). Incluye únicamente los bloques de inferencia: PL-BERT, codificador de texto, predictor de prosodia y decodificador ISTFTNet. No incorpora codificador de estilo, por lo que las voces se representan como vectores fijos predefinidos (10 voces vietnamitas: 4 femeninas y 6 masculinas, del norte y del sur del país). Dispone de un muestreador opcional de difusión de estilo (ADPM2, 5 pasos), desactivado por defecto.

El pipeline de texto pasa primero por un normalizador vietnamita (números, fechas, unidades, monedas, abreviaturas, fórmulas químicas y matemáticas) y después por sea-g2p para convertir a IPA con tokens de tono. El entrenamiento se realizó exclusivamente con audio sintético etiquetado con fonemas IPA y tokens de tono, sobre un conjunto de aproximadamente 600 horas de audio, mediante un ajuste fino estándar de StyleTTS 2. El coste de entrenamiento declarado es de 350 horas de GPU A100 80GB, con un coste aproximado de 400 dólares.

## Capacidades

- Síntesis de voz en vietnamita con tonos completos y prosodia natural.
- Normalización de texto vietnamita: números, fechas, unidades, monedas, abreviaturas, fórmulas químicas y matemáticas.
- Lectura de palabras y frases en inglés incrustadas en texto vietnamita.
- Soporte multilingüe adicional: chino, japonés, español, francés, italiano, portugués e hindi (estos últimos mediante espeak-ng y phonemizer).
- 10 voces vietnamitas predefinidas (4 femeninas, 6 masculinas, acentos del norte y del sur).
- Inferencia en CPU sin PyTorch mediante ONNX (`Bambu("onnx")`), recibiendo token ids y vector de voz.
- Procesamiento por frases: `speak` lee una frase cada vez; el texto largo debe dividirse previamente.
- Modo batch opcional (`bucket` > 1) para múltiples flujos simultáneos en GPU.
- No dispone de tool calling, agentes ni razonamiento multi-paso (es un modelo TTS puro).

## Casos de uso

- Audiolibros y narración de contenido largo: el modelo lee texto vietnamita con prosodia natural y 10 voces distintas, lo que permite asignar voces diferentes a personajes o secciones; al procesar frase a frase, se puede encadenar la salida para textos extensos.
- Asistentes de voz en aplicaciones móviles o embebidas: al ejecutarse más rápido que en tiempo real en CPU con 2-4 hilos, es viable integrarlo en dispositivos sin GPU para respuestas habladas en vietnamita.
- Accesibilidad y lectores de pantalla: la normalización integrada de números, fechas, unidades y fórmulas permite leer en voz alta documentos técnicos, financieros o científicos sin preprocesado manual.
- Atención al cliente automatizada por voz: con 10 voces y salida a 24 kHz, se puede construir un sistema de respuesta hablada en vietnamita para call centers o IVR, generando audio bajo demanda en servidores modestos.
- Generación de contenido educativo multilingüe: el soporte de inglés, chino, japonés, español, francés, italiano, portugués e hindi permite producir materiales de aprendizaje con pronunciación controlada en varios idiomas.
- Doblaje y locución para vídeo: la velocidad de inferencia (una frase de 15 palabras en unos 0,1 s en una RTX 3060) facilita la generación de pistas de voz para vídeos cortos o prototipos de doblaje.
- Pruebas de integración continua de pipelines de audio: el modo ONNX sin PyTorch permite ejecutar pruebas de regresión de TTS en entornos ligeros de CI sin dependencias pesadas.

## Benchmarks y rendimiento

Evaluación sobre el conjunto de test vietnamita de FLEURS (347 frases, 10.896 palabras). Bambu lee cada frase dos veces (2 semillas, rotando las 10 voces). El texto se normaliza antes de puntuar y dos modelos ASR transcriben el audio; la fila de consenso cuenta una palabra como errónea solo si ambos modelos la marcan como tal.

| WER (menor es mejor) | Grabaciones humanas | Bambu | Diferencia (IC 95%) |
|---|---|---|---|
| Zipformer-30M-RNNT | 6,54% | 4,30% | −2,24 (−2,71 a −1,79) |
| Qwen3-ASR-1.7B | 5,27% | 2,82% | −2,45 (−2,99 a −1,92) |
| Consenso (ambos ASR) | 2,73% | 1,47% | −1,27 (−1,57 a −0,97) |

El autor advierte que las grabaciones de FLEURS son de voluntarios y contienen ruido de sala, mientras que el audio de Bambu es limpio; por tanto, un WER menor indica que los modelos ASR entienden a Bambu al menos igual de bien que el habla real, no que Bambu lea mejor que las personas. La mayoría de los errores restantes de Bambu corresponden a nombres extranjeros y códigos como "802.11n".

Velocidad de inferencia declarada:

| Hardware | Velocidad |
|---|---|
| RTX 3060 | Frase de 15 palabras en ~0,1 s |
| RTX 3060, batch (`bucket` > 1) | 144 flujos en tiempo real simultáneos, 5 GB de VRAM |
| CPU, 2-4 hilos | 2-3 veces más rápido que en tiempo real |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con batch activado en RTX 3060 se reportan 5 GB de VRAM para 144 flujos simultáneos.
- GPU recomendadas: RTX 3060 o superior; el autor indica que GPU anteriores a Turing ejecutan sin `torch.compile`.
- Cabe en GPU de consumo: sí, con 82 millones de parámetros es apto para tarjetas de gama media y baja.
- Opciones de despliegue: `BambuServer` en PyTorch (con `torch.compile`, ~2,5 min de compilación la primera vez), `code/bambu_onnx.py` con clase `Bambu("onnx")` para CPU sin PyTorch, y el repositorio GitHub del proyecto.
- Latencia y throughput: frase de 15 palabras en ~0,1 s en RTX 3060; 144 flujos en tiempo real en batch con 5 GB; CPU con 2-4 hilos a 2-3× tiempo real.
- Dependencias: torch, munch, pyyaml, transformers<5, einops, einops-exts, librosa, soundfile, scipy, matplotlib, pandas, sea-g2p, jieba; para otros idiomas, phonemizer y espeak-ng.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bambu Breeze | 82 M | no disponible (TTS por frases) | WER consenso 1,47% en FLEURS vi | Apache 2.0 | Hugging Face, ONNX y PyTorch |
| hexgrad/Kokoro-82M | 82 M | no disponible (TTS por frases) | no disponible en la informacion | Apache 2.0 | Hugging Face |
| Otros modelos TTS vietnamitas | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa con Kokoro-82M es la más relevante por ser su modelo base: ambos comparten arquitectura StyleTTS 2, tamaño de 82 M y licencia Apache 2.0, pero Bambu añade normalización vietnamita, 10 voces específicas y evaluación publicada en FLEURS vietnamita. No se dispone de datos de benchmarks de Kokoro-82M en la información proporcionada para comparar cifras.

## Limitaciones y advertencias

- Las fórmulas anidadas largas se leen demasiado rápido, sin pausas en los paréntesis.
- Reduplicativos raros y algunos topónimos de las Tierras Altas Centrales pueden pronunciarse incorrectamente.
- No incluye codificador de estilo: las voces son vectores fijos, sin control dinámico de estilo.
- El modo batch puede introducir pausas extra en frases cortas, por lo que está desactivado por defecto.
- El texto debe dividirse en frases antes de llamar a `speak`; no gestiona automáticamente textos largos.
- Los idiomas distintos del vietnamita (español, francés, italiano, portugués, hindi) dependen de espeak-ng y phonemizer, con calidad presumiblemente inferior a la del vietnamita.
- El entrenamiento se realizó solo con audio sintético, lo que puede limitar la naturalidad frente a grabaciones humanas reales.
- Riesgo de alucinación no aplica en el sentido habitual de LLM, pero sí puede haber errores de pronunciación en nombres propios y códigos.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica un proyecto reciente y poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Achilles822/bambu-breeze
- Modelo base Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Achilles822/bambu-demo
- Repositorio GitHub: https://github.com/Biubiu82/bambu-breeze
- Voces y muestras: https://huggingface.co/Achilles822/bambu-breeze/blob/main/VOICES.md
- Muestras multilingües: https://huggingface.co/Achilles822/bambu-breeze/blob/main/SAMPLES.md
- Paper StyleTTS 2: https://arxiv.org/abs/2306.07691
- Paper ISTFTNet: https://arxiv.org/abs/2203.02395
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Paquete sea-g2p: https://pypi.org/project/sea-g2p/
