# aminechr54/glideprompter-voice-en

## Resumen

GlidePrompter voice pack (English) es un paquete de reconocimiento de voz en streaming publicado por el desarrollador independiente aminechr54 como componente del proyecto GlidePrompter, una aplicación de teleprompter que desplaza el texto siguiendo la voz del orador (modo Follow). No se trata de un modelo entrenado desde cero por el autor, sino de un ensamblado de piezas de terceros: el motor de reconocimiento es una exportación a ONNX del modelo NVIDIA `stt_en_fastconformer_hybrid_large_streaming_multi`, cuantizado a int8, acompañado del detector de actividad de voz Silero VAD y de los binarios de sherpa-onnx 2.0.2 y ONNX Runtime para Windows x64, Linux x64 y macOS (Apple silicon e Intel).

El problema que resuelve es concreto: alinear en tiempo real la transcripción de voz con el texto de un guion, de forma totalmente local y sin conexión, de modo que el teleprompter avance cuando el orador habla y se detenga cuando calla. Para ello se usa la rama CTC del modelo híbrido FastConformer con una ventana de anticipación de 80 ms (`att_context_size [70,1]`), lo que prioriza la latencia baja sobre la precisión máxima.

Es relevante para desarrolladores que necesiten un componente de ASR en streaming listo para empaquetar en una aplicación de escritorio con Electron o Node.js, ya que incluye los addons nativos por plataforma y verificación de integridad por SHA-256. El repositorio ocupa 0,3 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer híbrido (CTC + RNNT) en variante streaming, exportado a ONNX; VAD independiente basado en Silero |
| Parametros totales | no disponible (el modelo base NVIDIA se denomina "large"; el autor no publica el recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; ventana de anticipación configurada a 80 ms (`att_context_size [70,1]`) |
| Tipos de cuantizacion | int8 (`model/model.int8.onnx`) |
| Idiomas soportados | en (inglés) |
| Licencia | other (el paquete es "other"; el modelo ASR es CC-BY-4.0 de NVIDIA, sherpa-onnx es Apache-2.0, ONNX Runtime es MIT y Silero VAD es MIT) |
| Formato de pesos | ONNX (int8) para el ASR y para el VAD; `tokens.txt` como vocabulario |

## Arquitectura y entrenamiento

El componente principal es el modelo `nvidia/stt_en_fastconformer_hybrid_large_streaming_multi`, una arquitectura FastConformer con cabezas híbridas CTC y RNNT y soporte de inferencia en streaming mediante atención con contexto limitado. El autor no ha reentrenado ni ajustado el modelo: las únicas modificaciones declaradas son la conversión de formato a ONNX, la selección de la rama CTC y la cuantización a int8 siguiendo la receta de exportación de sherpa-onnx (`export-multi.py`). La configuración de streaming fija un look-ahead de 80 ms, el ajuste más agresivo en latencia de los disponibles en el modelo original, a costa de precisión frente a configuraciones con mayor anticipación.

El paquete añade Silero VAD para segmentar el habla y evitar que el teleprompter avance con ruido de fondo, y distribuye los binarios nativos de sherpa-onnx 2.0.2 como addon de Node.js para cuatro plataformas. No hay información publicada sobre el dataset de entrenamiento original, el número de tokens vistos ni sobre fases de RLHF o DPO; esos datos corresponden a la model card de NVIDIA, que no forma parte de la información proporcionada. La aplicación fija el repositorio a un commit exacto y verifica el SHA-256 de cada fichero antes de usarlo.

## Capacidades

- Reconocimiento de voz en streaming en inglés con latencia de anticipación de 80 ms.
- Salida CTC con marcas de tiempo a nivel de token, adecuada para alinear texto con audio.
- Detección de actividad de voz (Silero VAD) para activar y pausar el avance del teleprompter.
- Funcionamiento totalmente local y offline, sin llamadas a servicios externos.
- Integración como addon nativo de Node.js en Windows x64, Linux x64, macOS Apple silicon y macOS Intel.
- Verificación de integridad de los ficheros descargados mediante SHA-256 y pin a un commit concreto.
- No soporta tool calling, function calling, razonamiento multi-paso, visión, audio generativo ni modo thinking.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Teleprompter para creadores de vídeo: la aplicación descarga este paquete y usa la transcripción en streaming para desplazar el guion al ritmo del orador, deteniéndose cuando el VAD no detecta voz.
- Presentaciones y charlas en directo: el orador puede improvisar o pausar sin que el texto se desincronice, gracias a la ventana de 80 ms y a la segmentación por VAD.
- Grabación de locuciones para podcast: el guion avanza automáticamente mientras se graba, reduciendo la necesidad de un operador.
- Accesibilidad para personas con dificultad para seguir un texto estático: el seguimiento por voz mantiene la línea activa centrada en pantalla.
- Herramientas de subtitulado en tiempo real para emisiones locales: la salida CTC con timestamps permite generar subtítulos alineados sin conexión.
- Aplicaciones de escritorio Electron o Node.js que necesiten ASR embebido: los addons precompilados por plataforma evitan al desarrollador compilar sherpa-onnx y ONNX Runtime.
- Entornos con requisitos de privacidad o sin red: al ejecutarse íntegramente en local, el audio no sale del equipo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no incluye métricas de WER, latencia medida ni throughput, y la información proporcionada no reproduce los resultados de la model card original de NVIDIA.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo int8 es de tamaño moderado (el repositorio completo, con cuatro runtimes, ocupa 0,3 GB), por lo que es esperable que quepa en GPU de consumo, pero no hay cifra publicada.
- GPU recomendadas: no disponible. El paquete está pensado para ejecución local en CPU mediante ONNX Runtime; no se documenta una ruta GPU específica.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: sherpa-onnx 2.0.2 como addon de Node.js (incluido en el repositorio) sobre ONNX Runtime; no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo ASR.
- Latencia y throughput: la ventana de anticipación está fijada a 80 ms, pero no se publican medidas de latencia extremo a extremo ni de velocidad de transcripción en tiempo real.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Contexto / streaming | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GlidePrompter voice pack (EN) | FastConformer híbrido CTC/RNNT, ONNX int8 | en | Streaming, look-ahead 80 ms | other (componentes CC-BY-4.0, Apache-2.0, MIT) | Hugging Face, 0 descargas |
| nvidia/stt_en_fastconformer_hybrid_large_streaming_multi | FastConformer híbrido, NeMo | en | Streaming configurable (varias ventanas) | CC-BY-4.0 | Hugging Face (NVIDIA) |
| Whisper (variantes small/medium) | Transformer encoder-decoder | multilingüe | Por bloques de 30 s, no streaming nativo | MIT | Hugging Face (OpenAI) |
| Silero STT | Modelos ligeros de ASR | varios | Por fragmentos | MIT / otras | GitHub y Hugging Face |

La comparación cuantitativa de precisión y latencia no está disponible: el autor no publica WER ni comparaciones frente a estas alternativas.

## Limitaciones y advertencias

- Solo reconoce inglés; no hay soporte multilingüe.
- La ventana de anticipación de 80 ms es la configuración de menor latencia del modelo base y, por tanto, la de menor precisión relativa; en entornos ruidosos el WER puede degradarse.
- No es un modelo de propósito general: no genera texto, no razona, no ejecuta herramientas ni procesa imágenes.
- La licencia del paquete es "other", lo que obliga a revisar caso por caso las licencias de los componentes antes de un uso comercial: CC-BY-4.0 para el modelo NVIDIA (requiere atribución), Apache-2.0 para sherpa-onnx, MIT para ONNX Runtime y Silero VAD.
- El autor no publica métricas de calidad ni evaluación independiente; el repositorio no tiene descargas ni likes, por lo que no existe validación por parte de la comunidad.
- La aplicación fija un commit y verifica SHA-256, pero cualquier actualización del paquete requiere que el consumidor vuelva a validar los hashes.
- Riesgo de alucinación presente como en cualquier sistema ASR: la rama CTC puede producir transcripciones plausibles en segmentos con audio poco claro.
- No hay información sobre sesgos del modelo base ni sobre su comportamiento con acentos no estadounidenses o variedades del inglés.

## Enlaces

- Repositorio del modelo: https://huggingface.co/aminechr54/glideprompter-voice-en
- Proyecto GlidePrompter: https://github.com/AmineChr54/glideprompter
- Script de exportación: https://github.com/AmineChr54/glideprompter/blob/main/tools/follow/export-multi.py
- Modelo base NVIDIA: https://huggingface.co/nvidia/stt_en_fastconformer_hybrid_large_streaming_multi
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- ONNX Runtime: https://github.com/microsoft/onnxruntime
- Silero VAD: https://github.com/snakers4/silero-vad
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
