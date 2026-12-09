# ghostwriter-app/moonshine-streaming-medium-gguf

## Resumen

Moonshine Streaming Medium es un modelo de reconocimiento automático del habla (ASR) desarrollado por Useful Sensors, disenado especificamente para transcripcion en streaming de baja latencia sobre hardware de clase edge. Pertenece a la familia Moonshine Streaming, junto con las variantes tiny y small, y es la mas profunda y ancha de las tres: 14 capas en encoder y decoder, con dimensiones ocultas de 768 (encoder) y 640 (decoder). El modelo combina un frontend de audio de 50 Hz en el dominio del tiempo con un encoder Transformer de ventana deslizante.

La arquitectura es encoder-decoder con un encoder "ergodico" que emplea atencion local acotada y carece de embeddings posicionales; un adaptador inyecta la informacion posicional antes de un decoder autorregresivo estandar. Esta diseno permite procesar audio de forma incremental, lo que lo hace adecuado para aplicaciones de dictado en vivo, subtitulado y asistentes de voz embebidos.

El repositorio aqui descrito es una conversion a formato GGUF realizada por ghostwriter-app para su uso con transcribe.cpp, una implementacion en C++ orientada a inferencia local. Incluye cuantizaciones F32, F16 y Q8_0, con pesos que oscilan entre 1,07 GB y 296 MB. El modelo solo soporta ingles, no realiza traduccion ni deteccion de idioma, y no genera timestamps.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder Transformer con encoder ergodico (atencion local acotada, sin embeddings posicionales) y frontend de audio de 50 Hz en dominio temporal |
| Parametros totales | 265.898.113 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo ASR con ventana deslizante; no se especifica un limite numerico de contexto) |
| Tipos de cuantizacion | F32, F16, Q8_0 (no se distribuyen Q6_K, Q5_K_M ni Q4_K_M para esta variante) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura encoder-decoder. El encoder es de tipo "ergodico": utiliza atencion local con ventana deslizante y prescinde de embeddings posicionales, lo que permite procesar el audio de forma incremental sin necesidad de conocer la longitud total de la secuencia. Un adaptador intermedio inyecta informacion posicional antes de alimentar el decoder autorregresivo estandar. El frontend de audio opera a 50 Hz en el dominio del tiempo, tomando como entrada WAV mono a 16 kHz. La variante medium cuenta con 14 capas tanto en encoder como en decoder, con dimensiones ocultas de 768 y 640 respectivamente.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card original remite al paper de Moonshine Streaming para los detalles completos de entrenamiento. La conversion a GGUF fue realizada por ghostwriter-app a partir del commit 57b8436 del modelo base, fijado el 2026-05-06, y validada contra la referencia de HF Transformers v5.7.0 en el commit 0d312ce de transcribe.cpp.

## Capacidades

- Transcripcion de voz a texto en ingles, tanto en modo one-shot (procesamiento completo del audio) como en modo streaming (procesamiento incremental).
- Diseno optimizado para baja latencia en hardware de clase edge gracias al encoder de atencion local y al frontend de 50 Hz.
- Entrada de audio: WAV mono a 16 kHz (se requiere conversion previa con ffmpeg si el audio no cumple este formato).
- No soporta traduccion.
- No soporta deteccion de idioma.
- No genera timestamps.
- No soporta tool calling ni function calling.
- No dispone de capacidades de agente ni razonamiento multi-paso.
- Capacidad multilingue limitada exclusivamente al ingles.

## Casos de uso

- Dictado en vivo en aplicaciones de escritorio: el modelo puede transcribir audio de microfono en tiempo real gracias a su encoder de ventana deslizante y su modo streaming, integrándose en editores de texto o herramientas de productividad.
- Subtitulado de reuniones y videollamadas: con una latencia baja y un frontend de 50 Hz, es adecuado para generar subtitulos en directo en ingles durante conferencias o sesiones de trabajo.
- Asistentes de voz embebidos: su tamano reducido (296 MB en Q8_0) y su licencia MIT permiten integrarlo en dispositivos con recursos limitados, como Raspberry Pi o moviles, para comandos de voz y transcripcion local.
- Transcripcion de notas de voz: en aplicaciones moviles o de escritorio, el modelo puede convertir grabaciones de audio en texto sin depender de servicios en la nube, preservando la privacidad del usuario.
- Indexacion y busqueda de contenido audiovisual: transcripcion por lotes de archivos de audio o video en ingles para generar indices searchables en sistemas de gestion documental o archivos multimedia.
- Accesibilidad para personas con discapacidad auditiva: generacion de transcripciones en tiempo real en entornos educativos o laborales, con la ventaja de ejecutarse localmente sin conexion.
- Automatizacion de flujos de trabajo con audio: integracion en pipelines de CI/CD o scripts de procesamiento por lotes mediante la CLI de transcribe.cpp para convertir grandes volumenes de audio a texto.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| LibriSpeech test-clean (F32) | WER | 2,16 % |
| LibriSpeech test-clean (F16) | WER | 2,16 % |
| LibriSpeech test-clean (Q8_0) | WER | 2,16 % |
| FLEURS en (Q8_0) | WER | 7,87 % |
| RTF en M4 Max (CPU) | Factor de tiempo real | 39,15 |
| RTF en M4 Max (Metal) | Factor de tiempo real | 61,36 |
| RTF en Ryzen 4750U (CPU) | Factor de tiempo real | 9,67 |
| RTF en Ryzen 4750U (Vulkan) | Factor de tiempo real | 14,28 |

Las cifras de WER en LibriSpeech test-clean se obtuvieron sobre las 2.620 emisiones completas con decodificacion greedy (num_beams=1, do_sample=False). Las cuantizaciones F16 y Q8_0 son numericamente indistinguibles de F32 en este conjunto de evaluacion. El dato autoinformado por Useful Sensors en el Open ASR Leaderboard para esta misma particion es 2,08 %; la diferencia de +0,08 puntos porcentuales se atribuye a diferencias de puntuacion y normalizacion de texto, no a deriva numerica. Los valores de RTF (real-time factor) indican la relacion entre tiempo de procesamiento y duracion del audio; valores superiores a 1 implican procesamiento mas rapido que tiempo real.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en todas las cuantizaciones (F32: ~1,07 GB en disco; F16: ~534 MB; Q8_0: ~296 MB). El modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria libre; funciona en CPU sin GPU dedicada. Se ha validado en Apple M4 Max (Metal y CPU) y AMD Ryzen 4750U (Vulkan y CPU).
- Cabe en GPU consumer: si, en practicamente cualquier modelo, incluidas GTX 1050, RTX 3050, RTX 4090, asi como en iGPU y dispositivos edge.
- Opciones de despliegue: transcribe.cpp (CLI incluida), HF Transformers (MoonshineStreamingForConditionalGeneration) y el framework Moonshine Voice para dispositivos edge. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: los factores de tiempo real medidos oscilan entre 9,67 (Ryzen 4750U, CPU) y 61,36 (M4 Max, Metal), lo que indica procesamiento entre 9 y 61 veces mas rapido que tiempo real segun la plataforma.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER LibriSpeech test-clean | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Moonshine Streaming Medium (este) | 265,9 M | Ventana deslizante (no especificado) | 2,16 % (F32/F16/Q8_0) | MIT | GGUF en HF, transcribe.cpp, HF Transformers |
| Moonshine Streaming Small | No disponible en la informacion | Ventana deslizante | No disponible | MIT | HF, transcribe.cpp |
| Moonshine Streaming Tiny | No disponible en la informacion | Ventana deslizante | No disponible | MIT | HF, transcribe.cpp |
| Whisper (variantes) | No disponible en la informacion | No disponible | No disponible | MIT | Amplia disponibilidad |

La model card unicamente proporciona datos comparativos internos de la familia Moonshine Streaming (tiny, small, medium), indicando que medium es la variante mas profunda y ancha. No se han proporcionado resultados de benchmarks frente a modelos de otros autores en la informacion disponible.

## Limitaciones y advertencias

- Solo soporta ingles; no es utilizable para otros idiomas sin un modelo especifico.
- No realiza traduccion ni deteccion automatica de idioma.
- No genera timestamps, lo que limita su uso en aplicaciones que requieran alineacion temporal precisa.
- Riesgo de alucinacion inherente a los modelos ASR: puede producir transcripciones plausibles pero incorrectas en audio con ruido, acentos marcados o vocabulario tecnico.
- No se dispone de informacion sobre sesgos especificos del modelo; como todo sistema ASR, puede presentar diferencias de rendimiento segun el acento, la edad o el genero del hablante.
- La licencia MIT permite uso comercial sin restricciones, pero se recomienda revisar el NOTICE y la licencia del modelo base para cumplir con los terminos de atribucion.
- El modelo requiere audio de entrada en formato WAV mono a 16 kHz; es necesario convertir otros formatos previamente.
- No se distribuyen cuantizaciones Q6_K, Q5_K_M ni Q4_K_M para esta variante, lo que limita las opciones de compresion adicional.
- El rendimiento en produccion dependera de la plataforma; los RTF medidos en CPU pueden ser insuficientes para aplicaciones de muy baja latencia en hardware antiguo.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/ghostwriter-app/moonshine-streaming-medium-gguf
- Modelo base en Hugging Face: https://huggingface.co/UsefulSensors/moonshine-streaming-medium
- Commit del modelo base: https://huggingface.co/UsefulSensors/moonshine-streaming-medium/commit/57b8436
- Repositorio transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Commit de validacion en transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/tree/0d312ce
- Pagina del modelo en transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/blob/main/docs/models/moonshine-streaming-medium.md
- Paper de Moonshine Streaming: https://download.moonshine.ai/docs/moonshine_streaming_paper.pdf
- Framework Moonshine Voice: https://github.com/moonshine-ai/moonshine
- Licencia del repositorio: https://huggingface.co/handy-computer/moonshine-streaming-medium-gguf/blob/main/LICENSE
- NOTICE del repositorio: https://huggingface.co/handy-computer/moonshine-streaming-medium-gguf/blob/main/NOTICE
