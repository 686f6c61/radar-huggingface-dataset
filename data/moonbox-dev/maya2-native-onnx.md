# moonbox-dev/maya2-native-ONNX

## Resumen

Maya 2 Native ONNX es la conversión a formato ONNX del modelo de síntesis de voz Maya 2 Native, desarrollado originalmente por maya-research y empaquetado por moonbox-dev para su ejecución en dispositivo mediante ONNX Runtime (CPU, CUDA y DirectML). Se trata de un sistema de text-to-speech con capacidad de clonación de voz que combina un backbone de tipo Qwen3 con un códec de audio Mimi, generando audio a 24 kHz. El modelo cubre inglés y varias lenguas índicas (hindi, tamil, telugu, bengalí, entre otras), según indican las etiquetas del repositorio.

La relevancia de esta versión radica en su orientación a inferencia local: cada precisión se distribuye como una carpeta con los grafos ONNX y un pequeño `pipeline.py` en Python que gestiona la extracción de características, la construcción del prompt y el bucle de muestreo. El repositorio ocupa 5,8 GB e incluye pesos fp16, tablas de normalización de audio, un codificador de hablante ECAPA, embeddings de texto y utilidades de normalización textual para lenguas índicas.

La model card reporta métricas de calidad frente al modelo original en PyTorch sobre un conjunto propio de evaluación (clonación de voz de frases en inglés y chino a partir de prompts de LibriSpeech y AISHELL-1), con tasas de error de transcripción Whisper, similitud de hablante y DNSMOS muy cercanas al original. La licencia es doble (Apache 2.0 y CC-BY 4.0), con un fichero NOTICE que detalla las condiciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone tipo Qwen3 con codec de audio Mimi (generacion de tokens de audio) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16 (unica precision publicada en el repositorio) |
| Idiomas soportados | Ingles, hindi, tamil, telugu, bengali y otras lenguas indicas (segun etiquetas); lista completa no disponible |
| Licencia | Apache 2.0 y CC-BY 4.0 (ver NOTICE) |
| Formato de pesos | ONNX (grafos `.onnx` con datos externos `.onnx.data`) y arrays `.npy` |
| Frecuencia de muestreo de audio | 24 kHz |
| Tamano del repositorio | 5,8 GB |
| Libreria de inferencia | ONNX Runtime (CPU, CUDA, DirectML) |

## Arquitectura y entrenamiento

El modelo sigue un esquema de TTS neuronal basado en tokens de audio: un backbone de tipo Qwen3 procesa la secuencia de texto y genera tokens discretos que un decodificador (codec Mimi) convierte en forma de onda a 24 kHz. La carpeta de cada precision incluye varios grafos separados: `backbone.onnx` (con sus datos externos de 2,83 GB en fp16), `depth.onnx` (1,19 GB), `ecapa.onnx` (codificador de hablante para clonación, 83,2 MB de datos), además de tablas y embeddings como `embed_text.npy` (796,9 MB), `audio_in_table.npy` (268,4 MB) y `audio_in_norm.npy`. El pipeline en Python complementa los grafos con la lógica de prompt, muestreo y decisión de parada.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original. La model card de esta conversión se centra en la fidelidad de la cuantización: en modo teacher forcing sobre la voz y los frames del modelo original, el mismo muestreo del codebook 0 se reproduce en el 98,5 % de los casos y la misma decisión de parada en el 99,97 %, lo que indica una conversión a ONNX muy fiel al comportamiento del modelo PyTorch de referencia.

## Capacidades

- Síntesis de voz (text-to-speech) a 24 kHz a partir de texto de entrada.
- Clonación de voz: el pipeline incorpora un codificador de hablante ECAPA para condicionar la voz generada a partir de un prompt de audio.
- Soporte multilingüe para inglés y varias lenguas índicas (hindi, tamil, telugu, bengalí, asamés y otras), con módulos de normalización textual específicos por idioma.
- Normalización de texto (TN) integrada para números, identificadores y guardas de escritura en lenguas índicas.
- Inferencia en dispositivo mediante ONNX Runtime con ejecución en CPU, CUDA y DirectML.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada más allá del prompt de voz para clonación.

## Casos de uso

- Clonación de voz para audiolibros y contenido narrado: a partir de una muestra corta del hablante, el modelo genera narración con la voz clonada a 24 kHz, adecuada para publicación en plataformas de audio.
- Asistentes de voz locales en aplicaciones de escritorio o móviles: al ejecutarse con ONNX Runtime en CPU o DirectML, puede integrarse en aplicaciones sin depender de servicios en la nube, reduciendo latencia y preservando la privacidad del texto sintetizado.
- Accesibilidad: lectura en voz alta de contenido para personas con discapacidad visual, con soporte de inglés y lenguas índicas que amplía la cobertura más allá de los sistemas habituales centrados en inglés.
- Localización de contenidos para mercados índicos: generación de pistas de voz en hindi, tamil, telugu o bengalí para vídeos, cursos y materiales formativos, usando la normalización textual incluida para números e identificadores.
- Prototipado de interfaces conversacionales: integración del pipeline en aplicaciones de atención al cliente o kioscos interactivos donde se requiere una voz consistente y personalizable sin infraestructura GPU dedicada.
- Investigación en TTS y evaluación de cuantizaciones: el repositorio separa grafos y tablas, lo que facilita experimentar con el bucle de muestreo, el codec y las decisiones de parada en entornos de investigación.

## Benchmarks y rendimiento

La model card incluye métricas sobre el conjunto de evaluación propio de Moonbox (clonación de voz de frases en inglés y chino a partir de prompts de LibriSpeech y AISHELL-1), comparando la build fp16 en CUDA con el modelo original en PyTorch:

| Metrica | ONNX fp16 | Original PyTorch |
|---|---|---|
| WER (ingles, seeds 0-7) | 0,45 % | 0,0 % |
| Similitud de hablante | 0,953 | 0,953 |
| DNSMOS | 3,18 | 3,15 |
| Coincidencia codebook 0 (teacher forcing) | 98,5 % | referencia |
| Coincidencia decision de parada (teacher forcing) | 99,97 % | referencia |
| RTF (CUDA) | 1,21 | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que se trata de un modelo de síntesis de voz y no de un modelo de lenguaje generativo de propósito general.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: el backbone ocupa 2,83 GB de datos más el grafo, el decodificador de profundidad 1,19 GB y el codificador ECAPA 83,2 MB; en total, varios GB de memoria, por lo que se recomienda al menos 6-8 GB de VRAM para ejecución en GPU con margen para activaciones.
- GPU recomendadas: NVIDIA A100 o H100 para despliegues de alta concurrencia; RTX 4090, RTX 3090 o RTX 4080 para estaciones de trabajo; GPUs de gama media con 8 GB o más para uso individual.
- Ejecución en CPU: viable gracias a ONNX Runtime, aunque con latencia mayor; el RTF reportado en CUDA es de 1,21, lo que sugiere que la generación es más lenta que tiempo real en esa configuración y que en CPU el rendimiento será considerablemente inferior.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM en fp16; en configuraciones con menos memoria habría que valorar la ejecución parcial en CPU.
- Opciones de despliegue: ONNX Runtime con los execution providers CPU, CUDA y DirectML; el pipeline en Python incluido en cada carpeta de precisión gestiona la inferencia.
- Latencia y throughput: solo se dispone del RTF de 1,21 en CUDA para la build fp16; no hay datos de throughput para otras configuraciones.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Maya 2 Native ONNX (este) | TTS con clonación de voz | Ingles y lenguas indicas | Apache 2.0 + CC-BY 4.0 | ONNX | Conversion para ONNX Runtime, fp16 |
| Maya 2 Native (original) | TTS con clonación de voz | Ingles y lenguas indicas | no disponible en la informacion | PyTorch | Modelo de referencia del que deriva esta conversion |
| Alternativas TTS open source (p. ej. XTTS, Bark) | TTS con clonación | Mayoritariamente ingles y multilingue limitado | Varía segun proyecto | PyTorch, ONNX en algunos casos | No se dispone de comparacion directa de metricas en la informacion proporcionada |

No se dispone de datos de benchmarks comparativos con modelos alternativos en la información proporcionada, por lo que la comparación cuantitativa con XTTS, Bark u otros sistemas de TTS queda como no disponible.

## Limitaciones y advertencias

- Solo se publica la precisión fp16; no hay builds int8 ni otras cuantizaciones en el repositorio, lo que limita el despliegue en hardware con poca memoria.
- El WER en inglés de la build ONNX (0,45 %) es ligeramente superior al del original (0,0 %) en el conjunto de evaluación del autor, aunque la diferencia es pequeña.
- El RTF de 1,21 en CUDA indica generación más lenta que tiempo real en esa configuración; en CPU la latencia puede ser inaceptable para aplicaciones interactivas.
- Los benchmarks reportados proceden de un conjunto propio de Moonbox con prompts de LibriSpeech y AISHELL-1; no hay evaluación independiente ni cobertura completa de las lenguas índicas anunciadas.
- La clonación de voz plantea riesgos de suplantación de identidad y uso indebido; es responsabilidad del integrador aplicar consentimiento y salvaguardas.
- La licencia es doble (Apache 2.0 y CC-BY 4.0) con un fichero NOTICE que debe revisarse antes de uso comercial; no se detallan en la información disponible las restricciones concretas por componente.
- No se documentan sesgos específicos del modelo ni limitaciones de contexto o idioma más allá de las lenguas listadas.
- Al ser una conversión de un modelo de otro autor, la responsabilidad sobre los datos de entrenamiento y sus sesgos recae en el modelo original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/moonbox-dev/maya2-native-ONNX
- Modelo base: https://huggingface.co/maya-research/maya2-native
- Fichero NOTICE de licencia: https://huggingface.co/moonbox-dev/maya2-native-ONNX/blob/main/NOTICE
