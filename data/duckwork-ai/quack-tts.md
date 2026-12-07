# duckwork-ai/quack-tts

## Resumen

Quack TTS es un modelo de sintesis de voz (text-to-speech) en ingles desarrollado por duckwork-ai, disenado para ejecutarse en la CPU de un portatil sin necesidad de GPU. Con 35,5 millones de parametros en total y un peso de descarga de aproximadamente 39 MB en cuantizacion int8, el modelo prioriza la eficiencia y la privacidad (procesamiento on-device) sobre la calidad de voces clonables. Incluye dos voces fijas, Brook (femenina, ingles americano) y Harbor (masculina, ingles americano), y un front end de texto propio para normalizar numeros, fechas, codigos y simbolos.

La arquitectura sigue el estilo Matcha-TTS: un codificador de texto transformer, un predictor de duracion entrenado con busqueda de alineamiento monotonico y un decodificador de flow-matching que genera el espectrograma mel en 10 pasos, seguido del vocoder Vocos (13,5M parametros, licencia MIT) para producir audio a 24 kHz. El modelo se entrena desde cero sobre voz de audiolibros con licencia abierta (LibriTTS-R y HiFi-TTS).

Su relevancia actual reside en la combinacion de tamano minimo, latencia baja (0,33 s hasta el primer audio en un Apple M4 con un solo hilo de CPU) y despliegue multiplataforma mediante Python, Swift con MLX y JavaScript con ONNX Runtime Web. Es una opcion practica para aplicaciones que requieren TTS local sin enviar texto a servidores externos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Matcha-TTS (transformer encoder + duration predictor + flow-matching decoder) con vocoder Vocos |
| Parametros totales | 35,5M (16,4M modelo acustico + 13,5M vocoder + 5,6M G2P) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 (pesos del release); ONNX con int8 sin cambios |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), ONNX (navegador), int8 |
| Frecuencia de muestreo | 24 kHz |
| Voces | Brook (en_female_1), Harbor (en_male_1) |
| Tamano del repo | 0,1 GB |
| Libreria | MLX |

## Arquitectura y entrenamiento

El modelo se compone de cuatro etapas encadenadas. Primero, un normalizador de texto basado en reglas convierte texto escrito en palabras habladas (por ejemplo, "$3.5M" a "three point five million dollars"). Segundo, la conversion de grafemas a fonemas utiliza el diccionario CMU Pronouncing Dictionary y un pequeno modelo G2P de 5,6M parametros para palabras desconocidas. Tercero, el modelo acustico de 16,4M parametros, inspirado en Matcha-TTS (Mehta et al., 2024), emplea un codificador transformer, un predictor de duracion entrenado con monotonic alignment search y un decodificador de flow-matching que genera el espectrograma mel completo de la frase en 10 pasos, no fotograma a fotograma. Cuarto, el vocoder Vocos de 13,5M parametros transforma el mel en audio a 24 kHz.

El entrenamiento se realizo desde cero sobre voz de audiolibros con licencia abierta, concretamente los datasets LibriTTS-R y HiFi-TTS. Las dos voces se obtuvieron como mezcla de dos lectores de LibriTTS-R (promedio de sus vectores de hablante), de modo que no corresponden a ninguna persona real. La seleccion de voces se hizo entre 2.315 lectores de entrenamiento mediante una puntuacion de naturalidad predicha (UTMOS) sobre frases no vistas y pruebas de escucha a ciegas. No se menciona el uso de RLHF ni DPO.

## Capacidades

- Sintesis de voz en ingles a 24 kHz con dos voces fijas (Brook y Harbor).
- Normalizacion de texto integrada para numeros, fechas, horas, moneda, codigos, URLs, unidades y matematicas.
- Conversion de grafemas a fonemas para nombres y terminos fuera del diccionario CMU.
- Deletreo de mayusculas (por ejemplo, "UPS" se pronuncia "U P S").
- Generacion de audio de la frase completa de una vez, no fotograma a fotograma.
- Ejecucion on-device: CPU en Python, GPU con MLX en Apple Silicon y navegador con ONNX Runtime Web.
- No soporta tool calling, agentes, vision, audio de entrada ni modo de razonamiento.

## Casos de uso

- Lectura por voz en aplicaciones de escritorio: el modelo se integra via paquete Python (`quack-tts`) y genera audio en CPU sin GPU, adecuado para herramientas de accesibilidad que leen texto seleccionado.
- Asistentes de voz en navegador: mediante `@duckwork-ai/quack-tts` y ONNX Runtime Web, el texto nunca sale de la pagina, lo que permite dictado de respuestas en aplicaciones web con requisitos de privacidad.
- Aplicaciones nativas en macOS/iOS: el paquete Swift con MLX aprovecha la GPU del Mac para generar una frase tipica en unos 0,1 s, util para interfaces conversacionales locales.
- Sistemas de anuncios y avisos automatizados: la normalizacion de fechas, horas y codigos permite leer horarios de transporte, numeros de pedido o citas medicas con una tasa de acierto del 85 % en frases dificiles.
- Prototipado de interfaces de voz: al ser un modelo pequeno (39 MB) y con licencia Apache 2.0, se puede embeber en demos y pruebas de concepto sin coste de infraestructura.
- Generacion de audio para contenido educativo o documentacion tecnica: la lectura correcta de simbolos matematicos y unidades ("x ≥ 0") lo hace util para narraciones de material cientifico en ingles.
- Pruebas de integracion continua de pipelines de audio: su baja latencia y su naturaleza determinista permiten usarlo como generador de audio de referencia en tests automatizados.

## Benchmarks y rendimiento

Los datos de evaluacion proporcionados por el autor comparan la tasa de error de palabra (WER) transcrita por Whisper large-v3, con una toma por frase.

| Metrica | Resultado |
|---|---|
| WER en frases cotidianas (500 frases de LibriTTS-R test-clean) | ~2 % |
| Frases dificiles correctas (500 frases de Gradium TTS Hard Cases, juez LLM) | ~85 % |
| Latencia hasta primer audio (Apple M4, 1 hilo CPU) | 0,33 s |
| Velocidad de sintesis (Apple M4, 1 hilo CPU) | 13x mas rapido que tiempo real |
| Velocidad con MLX en GPU (Apple M4) | ~0,1 s por frase tipica |
| Velocidad en navegador (ONNX, 4 hilos WebAssembly, M4) | ~5x mas rapido que tiempo real |
| Primera frase en navegador | Menos de 1 s |
| Tamano de descarga | ~39 MB (int8), ~37 MB (ONNX) |

No se han publicado resultados de benchmarks estandar como MMLU o HumanEval, ya que no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo ocupa aproximadamente 39 MB en int8 y puede ejecutarse en RAM de CPU.
- GPU recomendadas: no son necesarias. En Apple Silicon se puede usar la GPU via MLX (M4 y superiores recomendados para el rendimiento indicado).
- Cabe en cualquier GPU consumer e incluso en CPUs de portatil; no se requiere A100 ni H100.
- Opciones de despliegue: paquete Python `quack-tts` (CPU), paquete Swift `quack-tts-swift` con MLX (GPU Apple), paquete npm `@duckwork-ai/quack-tts` con ONNX Runtime Web (navegador). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 13x tiempo real en un hilo de CPU M4; 0,1 s por frase en GPU M4; 5x tiempo real en navegador con 4 hilos WebAssembly.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Despliegue |
|---|---|---|---|---|---|
| Quack TTS | 35,5M | No disponible | Ingles | Apache 2.0 | CPU, MLX, ONNX Web |
| Matcha-TTS (referencia) | No disponible | No disponible | Ingles | MIT (repo original) | PyTorch |
| Piper TTS | No disponible | No disponible | Multiples | MIT | CPU, ONNX |
| Kokoro TTS | 82M | No disponible | Multiples | Apache 2.0 | CPU, ONNX |

No se dispone de datos de benchmarks comparativos directos entre estos modelos en la informacion proporcionada; la comparativa se limita a parametros, licencia y opciones de despliegue.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues.
- Solo dispone de dos voces fijas (Brook y Harbor); no permite clonacion de voz ni seleccion de hablante fuera de las dos incluidas.
- La evaluacion de frases dificiles depende de un juez LLM (Claude Opus 5.5) y no de grabaciones de referencia, lo que introduce incertidumbre en la metrica del 85 %.
- El WER del 2 % se mide con Whisper large-v3 como transcriptor, lo que puede no reflejar la percepcion humana en todos los casos.
- Riesgo de errores en la normalizacion de texto para formatos no contemplados por las reglas.
- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes.
- La licencia Apache 2.0 permite uso comercial, pero el vocoder Vocos tiene licencia MIT y los datasets de entrenamiento (LibriTTS-R, HiFi-TTS) tienen sus propias condiciones que conviene revisar.
- En ONNX Runtime nativo es necesario configurar `session.disable_quant_qdq = "1"` para evitar que los productos matriciales se hagan en int8 y cambie ligeramente la voz.
- El modelo tiene solo 98 descargas y 0 likes en Hugging Face, lo que indica una adopcion muy limitada y poca validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/duckwork-ai/quack-tts
- Repositorio Swift (MLX): https://github.com/duckwork-ai/quack-tts-swift
- Repositorio JavaScript (ONNX): https://github.com/duckwork-ai/quack-tts-js
- MLX Swift: https://github.com/ml-explore/mlx-swift
- ONNX Runtime: https://onnxruntime.ai
- Vocoder Vocos: https://huggingface.co/charactr/vocos-mel-24khz
- Dataset LibriTTS-R: https://huggingface.co/datasets/mythicinfinity/libritts_r
- Dataset HiFi-TTS: https://huggingface.co/datasets/MikhailT/hifi-tts
- Dataset Gradium TTS Hard Cases: https://huggingface.co/datasets/gradium/tts-hard-sentences-202610
