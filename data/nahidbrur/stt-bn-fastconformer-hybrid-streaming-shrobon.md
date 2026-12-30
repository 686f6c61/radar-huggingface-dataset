# nahidbrur/stt-bn-fastconformer-hybrid-streaming-shrobon

## Resumen

Shrobon (`stt-bn-fastconformer-hybrid-streaming-shrobon`) es un modelo de reconocimiento automático del habla en bengalí de 115 millones de parámetros desarrollado por el usuario `nahidbrur`. Se trata de un ajuste fino del modelo base `nvidia/stt_en_fastconformer_hybrid_large_streaming_multi` sobre aproximadamente 4.460 horas de audio en bengalí, con la particularidad de que un mismo checkpoint sirve tanto para transcripción offline de ficheros completos como para transcripción en tiempo real con streaming cache-aware.

La relevancia del modelo reside en cubrir un hueco poco atendido: la mayoría de los sistemas ASR en bengalí son offline y requieren la grabación completa antes de emitir texto, lo que invalida casos de uso como subtitulado en directo, asistentes de voz o análisis de llamadas en tiempo real. Shrobon ofrece latencia algorítmica configurable en tiempo de inferencia (1,12 s, 0,56 s, 0,16 s y 0,08 s) desde el mismo checkpoint, sin reentrenamiento, gracias a un decodificador híbrido Transducer (RNNT) más CTC compartiendo un encoder FastConformer.

El modelo se publica con licencia CC-BY-4.0, lo que permite uso comercial con atribución, y un tamaño de repositorio de 0,5 GB, lo que facilita su despliegue en hardware de consumo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | FastConformer con decodificador híbrido Transducer (RNNT) + CTC, streaming cache-aware |
| Parámetros totales | 115M |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Contexto izquierdo limitado de 70 frames (5,6 s) más lookahead derecho fijo configurable (13, 6, 1 o 0 frames de 80 ms) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Bengalí (bn) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Pesos PyTorch para NeMo (repositorio de 0,5 GB); no se indica explícitamente GGUF ni safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura FastConformer, una variante de Conformer orientada a eficiencia en la que varias capas de atención comparten o subsampelan el coste de atención, con soporte nativo de streaming cache-aware. El encoder usa contexto izquierdo limitado a 70 frames (5,6 s) y un lookahead derecho pequeño y fijo. Durante el streaming mantiene una caché de activaciones pasadas, de modo que cada fragmento de audio se procesa una única vez y el coste computacional por chunk permanece constante independientemente de la duración del flujo.

El decodificador es híbrido RNNT + CTC, entrenado conjuntamente con una pérdida combinada de 0,7·RNNT + 0,3·CTC. El decodificador Transducer condiciona cada token al texto ya emitido y es el decodificador por defecto por su mayor precisión; la cabeza CTC es síncrona con los frames y resulta útil para decodificación rápida y alineamiento. El entrenamiento con ambos decodificadores regulariza el encoder compartido.

El ajuste fino se realizó sobre aproximadamente 4.460 horas de audio en bengalí procedentes de los conjuntos SKNahin/open-large-bengali-asr-data, ai4bharat/IndicVoices, SUST-CSE-Speech/SUBAK.KO, bengaliAI/Ben-10 y google/fleurs. Durante el entrenamiento se sortean aleatoriamente cuatro lookaheads (13, 6, 1 y 0 frames) en cada paso, lo que permite seleccionar la latencia en inferencia sin reentrenar. No se indica en la información disponible el uso de RLHF ni DPO.

## Capacidades

- Reconocimiento automático del habla en bengalí, tanto en modo offline (fichero completo) como en modo streaming en tiempo real, seleccionables en tiempo de inferencia.
- Cuatro ajustes de latencia algorítmica desde el mismo checkpoint: 1,12 s, 0,56 s, 0,16 s y 0,08 s, según el lookahead elegido.
- Decodificación híbrida con Transducer (RNNT) como decodificador principal y CTC como alternativa síncrona con frames para decodificación rápida y alineamiento.
- Streaming cache-aware determinista: procesar un fichero en streaming produce siempre el mismo texto.
- Entrada de audio mono a 16 kHz; el loader incluido convierte otras frecuencias de muestreo y audio estéreo.
- Salida en escritura bengalí, sin puntuación y con los números escritos como palabras.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento explícito.

## Casos de uso

- Subtitulado en directo: con el lookahead de 13 frames (1,12 s de latencia) el modelo puede generar subtítulos mientras la persona habla, sin esperar a que termine la grabación, algo imposible con modelos ASR offline.
- Asistentes de voz y comandos hablados: con el lookahead de 1 o 0 frames (0,16 s o 0,08 s) la latencia es compatible con interfaces conversacionales que requieren respuesta casi inmediata.
- Análisis de llamadas en tiempo real: el coste por chunk constante (unos 10 ms de cómputo en GPU según el autor) permite procesar flujos largos sin degradación a medida que avanza la conversación.
- Transcripción de archivos y actas: en modo offline con búsqueda por haces (beam search), el mismo checkpoint produce la menor tasa de error de palabra entre los modelos comparados por el autor en dialectos regionales, SUBAK.KO y FLEURS.
- Alineamiento y análisis acústico: la cabeza CTC síncrona con frames facilita la obtención de alineamientos temporales necesarios en herramientas de anotación o de análisis de pronunciación.
- Procesamiento de audio heterogéneo: el loader incluido convierte audio estéreo y frecuencias distintas de 16 kHz, lo que simplifica la integración en pipelines con fuentes variadas.
- Plataformas de accesibilidad para bengalí-parlantes: con 115M de parámetros y pesos de 0,5 GB el modelo puede desplegarse en entornos con recursos limitados para transcripción de contenido en bengalí.

## Benchmarks y rendimiento

El autor publica una tabla de WER/CER en porcentaje sobre varios conjuntos de evaluación, pero en la información proporcionada solo aparece el encabezado de la sección y la descripción de los conjuntos de test, sin las cifras completas. El único dato numérico concreto disponible es que el WER de Shrobon en BanSpeech es de 19,55 cuando se evalúa sobre la mitad del conjunto no usada para elegir la configuración de decodificación.

| Dato | Valor |
|---|---|
| WER en BanSpeech (mitad no usada para selección de decodificación) | 19,55 % |
| Resto de conjuntos (dialectos regionales, SUBAK.KO, FLEURS) | Cifras no disponibles en la información proporcionada |

La evaluación normaliza el texto con Unicode NFC, eliminación de puntuación y dígitos escritos como palabras en bengalí. El autor afirma que el modelo obtiene la menor tasa de error de palabra entre los modelos comparados en dialectos regionales, SUBAK.KO y FLEURS, pero los valores concretos no figuran en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 115M parámetros y un repositorio de 0,5 GB, la inferencia en FP32 rondaría los 0,5-1 GB de VRAM, pero es una estimación no confirmada por el autor.
- GPU recomendadas: el autor reporta unos 10 ms de cómputo por chunk de streaming en una RTX 5090; no se aportan datos para A100, H100 u otras GPU.
- GPU de consumo: por el tamaño del modelo (115M parámetros), es razonable esperar que quepa en GPU de consumo, pero no se documentan modelos concretos ni rendimientos.
- Opciones de despliegue: NeMo (biblioteca declarada del modelo) con pesos PyTorch; no se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: latencia algorítmica configurable de 1,12 s, 0,56 s, 0,16 s o 0,08 s según el lookahead; coste de cómputo por chunk constante de unos 10 ms en RTX 5090.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / streaming | Licencia | Disponibilidad |
|---|---|---|---|---|
| Shrobon (`stt-bn-fastconformer-hybrid-streaming-shrobon`) | 115M | Contexto izquierdo de 70 frames (5,6 s) y lookahead configurable; streaming y offline | CC-BY-4.0 | Hugging Face (nahidbrur) |
| Rumble-2-Flash-Shrobon (hermano del autor) | No disponible | Solo ficheros completos (offline) | No disponible en la información | Hugging Face (nahidbrur) |
| `nvidia/stt_en_fastconformer_hybrid_large_streaming_multi` (modelo base) | No disponible | Streaming multi-latencia | No disponible en la información | Hugging Face (nvidia) |

No se dispone de datos adicionales de modelos comparables de ASR en bengalí en la información proporcionada.

## Limitaciones y advertencias

- La salida es texto en bengalí sin puntuación y con los números escritos como palabras, por lo que cualquier requisito de puntuación o de dígitos debe añadirse en posprocesado.
- El modelo solo soporta bengalí; no hay capacidades multilingües documentadas.
- La ventana de contexto izquierdo está limitada a 70 frames (5,6 s), lo que restringe la información acústica disponible para desambiguar según qué casos.
- La afirmación de menor WER frente a otros modelos procede del propio autor y no se acompaña en la información disponible con cifras completas ni comparativas independientes.
- La elección de la búsqueda por haces con 0,5 s de padding se hizo sobre datos de desarrollo que incluían la mitad aleatoria de BanSpeech; aunque el autor reporta 19,55 de WER en la otra mitad, existe un posible sesgo de selección de configuración.
- No se documentan sesgos conocidos, riesgos de alucinación en transcripción ni comportamiento en condiciones de audio ruidoso.
- La licencia CC-BY-4.0 permite uso comercial pero exige atribución.
- No se indican cuantizaciones soportadas ni formatos optimizados para despliegue en CPU; el despliegue documentado depende de NeMo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- [Hugging Face: nahidbrur/stt-bn-fastconformer-hybrid-streaming-shrobon](https://huggingface.co/nahidbrur/stt-bn-fastconformer-hybrid-streaming-shrobon)
- [Modelo base: nvidia/stt_en_fastconformer_hybrid_large_streaming_multi](https://huggingface.co/nvidia/stt_en_fastconformer_hybrid_large_streaming_multi)
- [Modelo hermano offline: Rumble-2-Flash-Shrobon](https://huggingface.co/nahidbrur/Rumble-2-Flash-Shrobon)
- [Dataset SKNahin/open-large-bengali-asr-data](https://huggingface.co/datasets/SKNahin/open-large-bengali-asr-data)
- [Dataset ai4bharat/IndicVoices](https://huggingface.co/datasets/ai4bharat/IndicVoices)
- [Dataset SUST-CSE-Speech/SUBAK.KO](https://huggingface.co/datasets/SUST-CSE-Speech/SUBAK.KO)
- [Dataset bengaliAI/Ben-10](https://huggingface.co/datasets/bengaliAI/Ben-10)
- [Dataset google/fleurs](https://huggingface.co/datasets/google/fleurs)
