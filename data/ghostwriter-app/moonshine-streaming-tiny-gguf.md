# ghostwriter-app/moonshine-streaming-tiny-gguf

## Resumen

Moonshine Streaming Tiny es un modelo de reconocimiento automatico del habla (ASR) disenado especificamente para transcripcion en tiempo real sobre hardware de clase edge. Lo desarrolla Useful Sensors, y esta ficha concreta es una conversion a formato GGUF realizada por ghostwriter-app (bajo el namespace handy-computer) para su uso con transcribe.cpp, un runtime de inferencia ligero en C++. El modelo base resuelve el problema de la transcripcion de baja latencia: en lugar de procesar el audio completo de una vez, emplea un encoder con atencion local de ventana deslizante que permite emitir texto a medida que llega el audio.

La arquitectura combina un frontend de audio en dominio temporal a 50 Hz con un encoder Transformer de atencion acotada y sin embeddings posicionales (encoder "ergodico"), seguido de un adaptador que inyecta informacion posicional antes de un decoder autorregresivo estandar. Con 44 millones de parametros, esta variante "tiny" esta pensada para ejecutarse en CPU, moviles y dispositivos embebidos sin GPU dedicada.

La relevancia de esta publicacion radica en que ofrece los pesos en GGUF (F32, F16 y Q8_0) con validacion numerica contra la referencia de Hugging Face Transformers, lo que facilita el despliegue en entornos donde no se dispone de Python ni de CUDA. Es un modelo exclusivamente en ingles, sin traduccion, sin deteccion de idioma y sin marcas de tiempo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder Transformer (encoder ergodico con atencion local de ventana deslizante + adaptador posicional + decoder autorregresivo) |
| Parametros totales | 44.054.721 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana deslizante en encoder; frontend a 50 Hz) |
| Tipos de cuantizacion | F32, F16, Q8_0 (Q6_K, Q5_K_M y Q4_K_M no se distribuyen para esta variante) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF |
| Frecuencia de muestreo de entrada | 16 kHz mono WAV |
| Modos de operacion | One-shot y streaming |
| Tamano del repo | 0.3 GB |
| Libreria | transcribe.cpp |

## Arquitectura y entrenamiento

El modelo sigue un esquema encoder-decoder. El frontend de audio trabaja en dominio temporal a 50 Hz, lo que reduce la resolucion temporal frente a espectrogramas convencionales y aligera el coste computacional. El encoder emplea atencion local de ventana deslizante y prescinde de embeddings posicionales (el denominado encoder "ergodico"), de modo que la informacion de posicion se inyecta posteriormente mediante un adaptador antes de alimentar el decoder autorregresivo. Esta separacion es la que habilita el modo streaming: el encoder puede procesar fragmentos de audio de forma incremental sin requerir la secuencia completa.

Los detalles concretos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. La model card original remite al paper de Moonshine Streaming para la descripcion completa. La conversion GGUF fue realizada por ghostwriter-app a partir del commit upstream f8e9dfd (fijado el 2026-05-06) y validada contra la referencia de HF Transformers v5.7.0 en el commit 0d312ce de transcribe.cpp. La validacion reporta un 99,6 % de hipotesis identicas byte a byte entre la salida F32 del port y la referencia, lo que indica paridad numerica exacta.

## Capacidades

- Transcripcion de voz a texto en ingles, tanto en modo one-shot (audio completo) como en modo streaming (incremental).
- Procesamiento de audio de entrada en formato WAV mono a 16 kHz.
- Inferencia de baja latencia sobre hardware de clase edge (CPU, Metal, Vulkan).
- No soporta traduccion.
- No soporta deteccion de idioma.
- No genera marcas de tiempo (timestamps: none).
- No soporta tool calling ni function calling.
- No dispone de modo de razonamiento extendido ni capacidades multimodales mas alla del audio.

## Casos de uso

- Subtitulado en directo de reuniones y videollamadas: el modo streaming permite emitir texto a medida que llega el audio, con una ventana deslizante que evita esperar al final de la intervencion. Adecuado por su baja latencia y su coste computacional reducido en CPU.
- Dictado por voz en aplicaciones de escritorio: con el GGUF Q8_0 (50 MB) se puede empaquetar el modelo dentro de una aplicacion nativa y transcribir localmente sin conexion, preservando la privacidad del audio.
- Asistentes de voz embebidos en dispositivos IoT: los 44 millones de parametros y la licencia MIT permiten integrarlo en firmware o aplicaciones moviles con presupuesto de memoria limitado.
- Transcripcion de notas de voz y podcasts en ingles: el modo one-shot con Q8_0 ofrece un WER del 4,52 % en LibriSpeech test-clean, suficiente para generar borradores que un humano revise.
- Accesibilidad para personas con discapacidad auditiva: generacion de subtitulos en tiempo real en eventos presenciales o retransmisiones, ejecutandose en un portatil sin GPU dedicada.
- Preprocesado de pipelines de datos de audio: transcripcion por lotes de grabaciones en ingles para alimentar sistemas de busqueda, analitica o indexacion, aprovechando el bajo coste por hora de audio en CPU.
- Integracion en herramientas de linea de comandos: el binario transcribe-cli permite procesar ficheros WAV desde scripts y pipelines de CI/CD sin dependencias de Python.

## Benchmarks y rendimiento

| Metrica | F32 | F16 | Q8_0 |
|---|---:|---:|---:|
| WER LibriSpeech test-clean | 4,53 % | 4,53 % | 4,52 % |
| WER FLEURS (en) | no disponible | no disponible | 18,18 % |

| Plataforma | RTF CPU | RTF GPU/acelerador |
|---|---:|---:|
| Apple M4 Max | 219,61 | 175,68 (Metal) |
| AMD Ryzen 4750U | 56,27 | 59,15 (Vulkan) |

Notas: el WER de LibriSpeech test-clean se mide sobre las 2.620 emisiones completas con decodificacion greedy (num_beams=1, do_sample=False). La referencia de HF Transformers obtiene 4,52 % con un 99,6 % de hipotesis identicas byte a byte al F32 del port. Useful Sensors reporta 4,49 % en la tabla del Open ASR Leaderboard; la diferencia de +0,04 pp se atribuye a normalizacion de texto y metodologia de scoring, no a deriva numerica. Los valores de RTF (real-time factor) indican velocidad relativa al tiempo real; valores mas altos implican mayor velocidad de transcripcion respecto a la duracion del audio.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido habitual; el modelo esta disenado para CPU. En GPU, el F32 ocupa 178 MB, el F16 90 MB y el Q8_0 50 MB de memoria.
- GPU recomendadas: cualquier GPU con soporte Metal (Apple Silicon) o Vulkan; no requiere GPU dedicada de datacenter.
- Cabe en cualquier GPU de consumo e incluso en dispositivos sin GPU; el Q8_0 de 50 MB es apto para moviles y embebidos.
- Opciones de despliegue: transcribe.cpp (CLI y libreria), con backend CPU, Metal y Vulkan. Tambien es compatible con Hugging Face Transformers mediante la clase MoonshineStreamingForConditionalGeneration.
- Latencia y throughput: RTF de 219,61 en CPU de Apple M4 Max y 56,27 en CPU AMD Ryzen 4750U; con Metal 175,68 y con Vulkan 59,15. Un RTF superior a 1 indica transcripcion mas rapida que el tiempo real.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto/streaming | WER LibriSpeech test-clean | Licencia | Formato |
|---|---|---:|---|---:|---|---|
| moonshine-streaming-tiny (este) | 44 M | en | streaming | 4,52-4,53 % | MIT | GGUF, safetensors |
| Whisper tiny | 39 M | multilingue | no nativo | no disponible en esta ficha | MIT | safetensors, GGUF |
| Whisper base | 74 M | multilingue | no nativo | no disponible en esta ficha | MIT | safetensors, GGUF |

No se dispone de datos de benchmarks de los modelos alternativos en la informacion proporcionada; la comparacion se limita a parametros, idiomas, licencia y disponibilidad de formatos. La ventaja diferencial de Moonshine Streaming Tiny frente a Whisper es el soporte nativo de streaming y su frontend de 50 Hz, que reduce el coste por fragmento de audio.

## Limitaciones y advertencias

- Solo soporta ingles; no transcribe otros idiomas ni traduce.
- No genera marcas de tiempo, lo que limita su uso en subtitulado sincronizado o alineacion forzada.
- El WER en FLEURS (18,18 % con Q8_0) es notablemente superior al de LibriSpeech, lo que sugiere degradacion en audio con acentos, ruido o dominio distinto al de lectura limpia.
- Riesgo de alucinacion en segmentos de silencio o ruido: como todo modelo autorregresivo, puede generar texto no presente en el audio.
- No se han publicado datos sobre sesgos demograficos o de acento en la informacion disponible.
- La licencia MIT permite uso comercial sin restricciones, pero se hereda del modelo base y conviene revisar el NOTICE y la model card upstream para condiciones de atribucion.
- El modelo base fue fijado a un commit concreto (f8e9dfd); actualizaciones posteriores de Useful Sensors no estan reflejadas en esta conversion.
- Solo se distribuyen las cuantizaciones F32, F16 y Q8_0; no hay variantes Q6_K, Q5_K_M ni Q4_K_M, lo que limita el ahorro de memoria en entornos muy restringidos.
- La validacion se realizo contra Transformers v5.7.0; versiones distintas pueden introducir diferencias de tokenizacion o preprocesado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ghostwriter-app/moonshine-streaming-tiny-gguf
- Modelo base: https://huggingface.co/UsefulSensors/moonshine-streaming-tiny
- Commit upstream fijado: https://huggingface.co/UsefulSensors/moonshine-streaming-tiny/commit/f8e9dfd
- Paper de Moonshine Streaming: https://download.moonshine.ai/docs/moonshine_streaming_paper.pdf
- Repositorio transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Commit de validacion transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/tree/0d312ce
- Pagina del modelo en transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/blob/main/docs/models/moonshine-streaming-tiny.md
- Pesos F32: https://huggingface.co/handy-computer/moonshine-streaming-tiny-gguf/resolve/main/moonshine-streaming-tiny-F32.gguf
- Pesos F16: https://huggingface.co/handy-computer/moonshine-streaming-tiny-gguf/resolve/main/moonshine-streaming-tiny-F16.gguf
- Pesos Q8_0: https://huggingface.co/handy-computer/moonshine-streaming-tiny-gguf/resolve/main/moonshine-streaming-tiny-Q8_0.gguf
- Licencia: https://huggingface.co/handy-computer/moonshine-streaming-tiny-gguf/blob/main/LICENSE
- NOTICE: https://huggingface.co/handy-computer/moonshine-streaming-tiny-gguf/blob/main/NOTICE
