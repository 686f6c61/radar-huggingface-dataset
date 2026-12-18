# jojonki/Haas-ja-v1.5-jojonki-onnx-quantized

## Resumen

Haas-ja-v1.5-jojonki-onnx-quantized es un modelo de reconocimiento automático del habla (ASR) en japones, derivado por fine-tuning de `third-intelligence/Haas-ja-v1.5` y adaptado a un unico hablante (`jojonki`) y a un microfono concreto (Ulanzi VibeKey AU05). El autor lo ha cuantizado y exportado al formato sherpa-onnx para su uso en KoeBoard, una aplicacion de dictado por voz. El paquete ocupa 459 MB e incluye el modo `intended` (supresion de muletillas y correcciones) integrado directamente en `decoder.onnx`.

La arquitectura subyacente es un FastConformer de 24 capas combinado con 2 capas KDA, decodificador TDT, etiquetas de modo (`mode_tags`) y condicionamiento de hablante mediante ReDimNet2, con 629 millones de parametros en el modelo base. El fine-tuning actualiza solo las 24 capas del encoder y congela el resto de componentes. El modelo esta pensado para dictado en voz baja y susurrada en japones, no para ASR generico multihablante.

Su relevancia es acotada pero clara: demuestra un flujo completo de adaptacion de hablante, cuantizacion int8/4-bit y despliegue en CPU (Apple Silicon, 6 hilos) con latencias medianas de 77 ms en audio susurrado, sin necesidad de GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (24 capas) + KDA (2 capas) + TDT + ReDimNet2 para condicionamiento de hablante |
| Parametros totales | 629 millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR, ventana dependiente del audio de entrada) |
| Tipos de cuantizacion | Encoder: int8 dinamico en pointwise Conv y 4-bit simetrico MatMulNBits (block_size=32) en MatMul; Decoder y Joiner en FP32 |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (encoder.quantized.onnx + encoder.data, decoder.onnx, joiner.onnx) y tokens.txt |
| Tamano del paquete | 459 MB |
| Libreria de despliegue | sherpa-onnx |
| Vocabulario | 3.072 tokens |
| Modelo base | third-intelligence/Haas-ja-v1.5 |

## Arquitectura y entrenamiento

El modelo parte de `third-intelligence/Haas-ja-v1.5`, un sistema ASR japones con encoder FastConformer de 24 capas, dos capas KDA, decodificador TDT, etiquetas de modo (`mode_tags`) y condicionamiento de hablante ReDimNet2 con FiLM. En este fine-tuning solo se actualizan las 24 capas del encoder; el Prediction Network (KDA), el Joint Network (TDT), las `mode_tags`, la red de hablante y todas las estadisticas y parametros affine de BatchNorm permanecen congelados. La funcion de perdida es la TDT original, con AdamW (lr=1.0e-5, cosine decay, warmup del 8 %, weight_decay=1e-3), batch efectivo de 16, 10 epocas y entrenamiento en Colab L4 con bf16-mixed en unos 23 minutos.

Los datos de entrenamiento suman 1.498 audios con el mismo vocabulario de 3.072 tokens que v1.0: 216 frases de voz normal en voz baja (ampliadas a 648 con factores de velocidad 0.93x y 1.07x), 150 frases susurradas (ampliadas a 450) y 400 audios de voz habitual del mismo hablante extraidos de `jojonki/lnlp-speech-ja` (unos 47 minutos) para prevenir olvido catastrofico. Se probo un barrido WiSE-FT con alpha en {0.70, 0.85, 0.92, 1.00} y el mejor resultado fue alpha=1.00, por lo que no se aplico fusion con el modelo base.

La exportacion a ONNX cuantiza el encoder con int8 dinamico en convoluciones pointwise y 4-bit simetrico MatMulNBits (block_size=32) en las MatMul, siguiendo el mismo esquema que `oboroge0/Haas-ja-v1.0-onnx-quantized`. El decoder mantiene FP32 y lleva el vector de modo `intended` incrustado en la tabla de embeddings, con verificacion de coincidencia numerica frente a la implementacion de referencia en PyTorch (6 pasos, max_abs_diff < 1e-4). El joiner permanece en FP32.

## Capacidades

- Reconocimiento automatico del habla en japones para dictado en voz baja y en susurro (whisper).
- Modo `intended` fijo integrado en `decoder.onnx` para suprimir muletillas y reformulaciones (por ejemplo "etto", "ee", "maa").
- Condicionamiento de hablante mediante ReDimNet2, adaptado a un unico hablante.
- Inferencia offline en CPU con sherpa-onnx (greedy search).
- Salida en texto japones con vocabulario de 3.072 tokens.
- No soporta tool calling, agentes, razonamiento multi-paso ni vision.
- No soporta streaming en este paquete (solo reconocimiento offline).
- No soporta cambio dinamico entre modos `verbatim` e `intended` en este paquete.
- No soporta diccionario personalizado en este paquete.

## Casos de uso

- Dictado personal en escritorio: el modelo convierte voz baja o susurrada en texto japones con latencia mediana de 77 ms en CPU Apple Silicon, adecuado para escribir en entornos silenciosos o compartidos donde no se puede hablar en voz alta.
- Integracion en KoeBoard: el paquete es compatible con KoeBoard y sherpa-onnx, por lo que se puede cargar directamente con `OfflineRecognizer.from_transducer` y usar como entrada de voz de la aplicacion.
- Notas de reunion en susurro: al suprimir muletillas mediante el modo `intended`, el texto resultante es mas limpio y requiere menos edicion posterior en actas o resumentes.
- Prototipado de ASR japones en CPU: sirve como referencia de pipeline completo (fine-tuning de hablante, cuantizacion int8/4-bit, exportacion ONNX) para equipos que quieran replicar el flujo con otros hablantes o idiomas.
- Evaluacion de tecnicas de cuantizacion: el paquete documenta SHA-256 de cada fichero y verificacion numerica frente a PyTorch, lo que permite reproducir y comparar esquemas de cuantizacion en ASR.
- Despliegue en dispositivos sin GPU: al ocupar 459 MB y ejecutarse en CPU con 6 hilos, es viable en portatiles Apple Silicon, mini-PC o entornos embebidos con sherpa-onnx.
- Benchmark interno de adaptacion de hablante: los resultados publicados (1,19 % de tasa de error de lectura en test normal, 3,40 % en susurro) sirven como linea base para comparar futuras adaptaciones.

## Benchmarks y rendimiento

Evaluacion sobre grabaciones no usadas en entrenamiento, en CPU Apple Silicon (6 hilos, greedy) con el mismo preprocesado que KoeBoard (recorte de silencios y padding en los bordes). La "tasa de error de lectura" es el CER calculado tras convertir resultado y referencia a hiragana, eliminando variaciones de kanji y katakana.

| Modelo (tamano cuantizado) | Voz normal `test` 30 frases (error / coincidencia exacta) | Voz normal `dev` 50 frases (error / coincidencia exacta) | Susurro `test` 50 frases (error / coincidencia exacta) | Mediana de inferencia (susurro 50 frases) |
|---|---|---|---|---|
| v1.0 base (sherpa-onnx, 459 MB) | 4,37 % / 12/30 | 6,29 % / 23/50 | 11,09 % / 14/50 | 88 ms |
| v1.0-jojonki (anterior, 459 MB) | 1,19 % / 19/30 | 1,88 % / 32/50 | 4,37 % / 29/50 | 93 ms |
| v1.5 base (int8 oficial, `intended`, 733 MB) | 4,37 % / 12/30 | 6,94 % / 23/50 | 6,88 % / 19/50 | 42 ms |
| Este modelo (v1.5-jojonki sherpa-onnx, `intended` integrado, 459 MB) | 1,19 % / 20/30 | 1,63 % / 34/50 | 3,40 % / 32/50 | 77 ms |

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB en GPU; el modelo esta disenado para ejecucion en CPU. En GPU, el consumo seria minimo (menos de 1 GB) pero no es el escenario previsto.
- GPU recomendadas: no aplica; el autor evalua en CPU Apple Silicon con 6 hilos. En GPU no hay datos publicados.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 1 GB de memoria, aunque el despliegue recomendado es CPU.
- Opciones de despliegue: sherpa-onnx (libreria principal, con `OfflineRecognizer.from_transducer`), KoeBoard. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: mediana de 77 ms por frase susurrada en CPU Apple Silicon con 6 hilos y greedy search; 42 ms para el v1.5 base oficial int8 (733 MB) en el mismo entorno.
- Tamano en disco: 459 MB (encoder.quantized.onnx 42,26 MB + encoder.data 410,74 MB + decoder.onnx 15,65 MB + joiner.onnx 12,16 MB + tokens.txt 28,7 KB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / modalidad | Rendimiento (susurro test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Haas-ja-v1.5-jojonki-onnx-quantized (este) | 629 M (base) | ASR offline japones, hablante unico | 3,40 % error, 32/50 exactas, 77 ms | Apache 2.0 | Hugging Face, sherpa-onnx |
| third-intelligence/Haas-ja-v1.5 (base) | 629 M | ASR japones generico | 6,88 % error (int8 oficial), 42 ms | Apache 2.0 | Hugging Face |
| third-intelligence/Haas-ja-v1.5-ONNX | 629 M | ASR japones generico, ONNX Runtime | no disponible | Apache 2.0 | Hugging Face |
| jojonki/Haas-ja-v1.5-jojonki-ONNX | 629 M (base) | ASR offline con streaming, cambio de modo, foco de hablante y diccionario | no disponible | Apache 2.0 | Hugging Face |
| jojonki/Haas-ja-v1.0-jojonki-onnx-quantized | 629 M (base) | ASR offline japones, hablante unico (version anterior) | 4,37 % error, 29/50 exactas, 93 ms | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Especializado en un unico hablante (`jojonki`) y un unico microfono (Ulanzi VibeKey AU05); no hay garantia de mejora de precision con otras voces o entornos.
- Para ASR japones generico el autor recomienda usar `third-intelligence/Haas-ja-v1.5` o `third-intelligence/Haas-ja-v1.5-ONNX`.
- Este paquete sherpa-onnx solo admite reconocimiento offline y modo `intended` fijo; no permite streaming, cambio dinamico `verbatim`/`intended`, foco de hablante ni diccionario personalizado (para ello existe `jojonki/Haas-ja-v1.5-jojonki-ONNX`).
- Riesgo de alucinacion en ASR: al estar entrenado con 1.498 audios y vocabulario de 3.072 tokens, puede producir transcripciones incorrectas en vocabulario fuera de dominio o audio con ruido.
- Sesgos: el modelo hereda los sesgos y la cobertura limitada del dataset de entrenamiento, centrado en un hablante y frases concretas.
- Licencia Apache 2.0 para el modelo, pero los datos de entrenamiento del modelo base tienen sus propias condiciones; revisar `LICENSE` y `NOTICE` antes de uso comercial.
- La cuantizacion 4-bit en MatMul y int8 en convoluciones puede introducir pequenas diferencias numericas frente a FP32; el autor verifica coincidencia con PyTorch en 6 pasos (max_abs_diff < 1e-4), pero no se publican metricas exhaustivas de degradacion por cuantizacion.
- El modelo base tiene 629 millones de parametros; el tamano del paquete (459 MB) corresponde al encoder cuantizado, no a los parametros totales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jojonki/Haas-ja-v1.5-jojonki-onnx-quantized
- Modelo base: https://huggingface.co/third-intelligence/Haas-ja-v1.5
- Modelo base en ONNX: https://huggingface.co/third-intelligence/Haas-ja-v1.5-ONNX
- Version ONNX Runtime con streaming y cambio de modo: https://huggingface.co/jojonki/Haas-ja-v1.5-jojonki-ONNX
- Version anterior cuantizada: https://huggingface.co/jojonki/Haas-ja-v1.0-jojonki-onnx-quantized
- Receta de cuantizacion de referencia: https://huggingface.co/oboroge0/Haas-ja-v1.0-onnx-quantized
- Dataset de voz del hablante: https://huggingface.co/datasets/jojonki/lnlp-speech-ja
- Aplicacion KoeBoard: https://github.com/jojonki/KoeBoard
