# gpuprog/trafit-whisper-turbo-acft-litert

## Resumen

`gpuprog/trafit-whisper-turbo-acft-litert` es una conversión al formato LiteRT (antes TensorFlow Lite) del modelo de reconocimiento automático del habla `MahmoudAshraf/acft-whisper-large-v3-turbo`, que a su vez es un ajuste fino de OpenAI Whisper large-v3-turbo. El desarrollador gpuprog publica esta conversión para inferencia en dispositivo (GPU y CPU) dentro de la aplicación trafit, empaquetando los pesos en un contenedor propio con cuantización NVFP4 y builds derivados en int8 y fp16.

El modelo resuelve el problema de ejecutar Whisper large-v3-turbo en hardware de consumo sin depender de frameworks de servidor. Para ello aplica una ventana de encoder fija de 200 posiciones (4 s de audio: hasta 2,72 s de voz más 1,28 s de relleno), de modo que las frases más largas se reconocen por fragmentos. La variante CPU (`int8/`) incluye cuatro ventanas (200, 300, 400 y 500 posiciones, es decir, 4, 6, 8 y 10 s) y ocupa 0,84 GB.

La relevancia actual está en el despliegue on-device de ASR de alta calidad con licencia permisiva (Apache 2.0 sobre el ajuste, MIT sobre los pesos originales) y en el formato de empaquetado reproducible con verificación SHA-256, que permite reconstruir builds bit-exactos a partir de un único fichero de descarga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo) convertido a LiteRT |
| Parametros totales | no disponible (el repo pesa 8,0 GB e incluye varios builds y pesos NVFP4) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventana de audio fija: 200 posiciones de encoder = 4 s (hasta 2,72 s de voz + 1,28 s de pad); variante CPU con ventanas de 200, 300, 400 y 500 posiciones (4, 6, 8 y 10 s); cache de decoder de 128 tokens |
| Tipos de cuantizacion | NVFP4 (E2M1 en bloques de 16 con escala E4M3 y escala tensorial fp64), int8 por canal con activaciones float, fp16 |
| Idiomas soportados | no disponible en la informacion proporcionada (heredados de Whisper large-v3-turbo, multilingue) |
| Licencia | Apache 2.0 (pesos originales de Whisper bajo MIT de OpenAI) |
| Formato de pesos | `.tflite` (int8 y fp16), contenedor propietario `.trwb` / `.trw4` con pesos NVFP4, `mel_filters.bin`, `tokens.txt`, `whisper.json` |

## Arquitectura y entrenamiento

La arquitectura subyacente es el transformer encoder-decoder de Whisper large-v3-turbo, ajustado por MahmoudAshraf para ventanas de audio cortas mediante `futo-org/whisper-acft`. La conversión a LiteRT no reentrena el modelo: transforma los pesos y fija firmas de entrada y salida concretas. El encoder recibe `mel [1,128,400]` y produce claves de cross-attention `[4,20,64,200]` y valores `[4,20,200,64]`; el paso de decoder recibe `token [1,1]`, `pos [1]`, cache `k_cache [4,20,64,128]` y `v_cache [4,20,128,64]`, más las claves y valores de cross-attention, y devuelve logits `[1,51866]` junto con la cache actualizada de 128 tokens.

El empaquetado es la innovación técnica destacable. El fichero `whisper.trwb` guarda los pesos una sola vez en NVFP4 y el resto de cada build; la aplicación reconstruye de forma bit-exacta los builds que necesita su hardware y verifica su SHA-256. Se generan `whisper_encoder.int8.tflite` y `whisper_decoder.int8.tflite` (pesos int8 por canal, activaciones float, para XNNPACK o GPU compatible con int8) y `whisper_encoder.f16.tflite` (fp16 para GPUs que no ejecutan el encoder int8). La reconstrucción de pesos sigue `w = e2m1 * (e4m3 * g)` en float64; para int8, `q = floor(w / channel_scale + 0.5)` recortado a -127..127; para fp16, redondeo al par más cercano.

Hay dos correcciones numéricas documentadas para GPUs fp16: LayerNorm calcula `(x - mean) / 16` porque el flujo residual de Whisper tiene un canal atípico con `|x - mean|` de unos 290 cuya raíz cuadrada desborda fp16, y el decoder emite la posición en 4D porque el delegado GPU de LiteRT calcula mal el broadcast rank-1 de un escalar de entrada contra un vector constante. El decoder usa decodificación greedy con probabilidades por token y fallback de temperatura al estilo whisper.cpp, ejecutado por la aplicación llamante.

## Capacidades

- Reconocimiento automático del habla (ASR) sobre audio corto, con ventana de encoder de 4 s en el build principal y de hasta 10 s en la variante CPU.
- Reconstrucción de frases largas por fragmentos cuando se usa la ventana de 4 s, o en una sola pasada de 10 s con la descarga int8.
- Inferencia en dispositivo en CPU (XNNPACK) y GPU (delegado GPU de LiteRT), con builds int8 y fp16.
- Salida de logits sobre un vocabulario de 51.866 tokens, con tokens especiales, listas de supresión y configuración de ventanas en `whisper.json`.
- Decodificación greedy con probabilidades por token y fallback de temperatura implementada por el llamante.
- Capacidades multilingües heredadas de Whisper large-v3-turbo (idiomas concretos no disponibles en la información proporcionada).
- No se documenta soporte de tool calling, agentes, visión ni audio más allá del propio ASR.

## Casos de uso

- Transcripción en tiempo casi real en aplicaciones móviles: el build int8 de 0,84 GB y las ventanas de 4 a 10 s permiten transcribir dictado por frases en CPU sin conexión, seleccionando la ventana según la duración de la frase.
- Subtitulado de notas de voz y mensajes cortos: la ventana de 4 s (2,72 s de voz útil) encaja con fragmentos de mensajería y el llamante encadena fragmentos para audios más largos.
- Asistentes de voz integrados en el dispositivo: la inferencia local con LiteRT evita enviar audio a servidores y la licencia Apache 2.0 facilita la integración en productos comerciales.
- Procesamiento por lotes en servidores sin GPU dedicada: la variante int8 con XNNPACK permite transcribir en CPU, con la ventana de 10 s reduciendo el número de pasadas por frase.
- Aplicaciones de accesibilidad (transcripción de conversaciones presenciales): el modelo cabe en hardware de consumo y funciona sin red, requisito habitual en entornos con conectividad limitada.
- Evaluación y prototipado de ASR on-device: el contenedor `.trwb` con verificación SHA-256 y la reconstrucción bit-exacta de builds facilitan reproducir resultados y comparar variantes int8 frente a fp16 en el mismo hardware.
- Integración en pipelines de aplicaciones Android/escritorio con LiteRT: las firmas `enc_<p>` y `dec_<p>` permiten invocar directamente el encoder y el paso de decoder desde el runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta una comparación cualitativa interna: con una única ventana de 4 s que empalma frases largas por piezas, los errores de palabra en FLEURS se duplicaban; usar una ventana por frase iguala a whisper.cpp. Además, el recorrido de cuantización a 4 bits degrada la precisión en frases largas (32 de 32 frases largas de prueba con todos los números correctos, frente a 26), motivo por el que la descarga CPU no usa 4 bits.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo completo ocupa 8,0 GB, pero la descarga CPU int8 es de 0,84 GB y los builds fp16 son mayores que sus equivalentes int8.
- GPU recomendadas: no disponibles en la información proporcionada; se documenta compatibilidad con GPUs que aceptan pesos int8 y con GPUs fp16 que no ejecutan el encoder int8.
- CPU: variante int8 con XNNPACK, pensada para ejecución en CPU sin GPU.
- ¿Cabe en GPU de consumo? No se especifica; el tamaño reducido de la variante int8 (0,84 GB) sugiere que sí en GPUs de consumo con soporte int8, pero no hay confirmación en la información disponible.
- Opciones de despliegue: runtime LiteRT (antes TensorFlow Lite) con delegado GPU o XNNPACK en CPU; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpuprog/trafit-whisper-turbo-acft-litert | no disponible (base large-v3-turbo) | Ventana fija de 4 s (hasta 10 s en int8 CPU) | LiteRT `.tflite`, contenedor `.trwb` | Apache 2.0 (pesos base MIT) | Hugging Face, 158 descargas |
| MahmoudAshraf/acft-whisper-large-v3-turbo | large-v3-turbo | Ventanas cortas (ACFT) | safetensors (formato del modelo base) | no disponible en la informacion | Hugging Face |
| OpenAI Whisper large-v3-turbo | large-v3-turbo | 30 s | PyTorch, safetensors, conversiones a GGUF/CTranslate2 | MIT | Hugging Face, OpenAI |

La comparación cuantitativa de rendimiento entre estas alternativas no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Ventana de audio limitada: el build principal solo cubre 4 s por pasada (2,72 s de voz); las frases más largas requieren segmentación por parte del llamante y pueden degradar la precisión si se empalman piezas.
- La cuantización NVFP4 a 4 bits reduce la precisión en frases largas, según reconoce el autor; por eso la descarga CPU usa int8 sin paso por 4 bits.
- El decoder necesita que el llamante implemente la decodificación greedy, el fallback de temperatura y la gestión de la cache de 128 tokens; no es un pipeline ASR autónomo.
- Correcciones numéricas específicas para fp16 (`/16` en LayerNorm y posición en 4D) indican sensibilidad del modelo a la precisión y al delegado GPU de LiteRT; cambios de runtime pueden alterar resultados.
- Idiomas soportados no documentados en esta ficha; deben verificarse contra el modelo base.
- Riesgo de alucinación y sesgos: no se documentan en la información proporcionada, pero son conocidos en la familia Whisper y deben evaluarse en producción.
- El repositorio contiene ficheros de versiones anteriores de la aplicación (varias ventanas, descargas separadas), lo que puede confundir la selección de artefactos.
- Licencia Apache 2.0 para el ajuste y el empaquetado, MIT para los pesos originales de OpenAI; conviene conservar los avisos de ambas licencias en uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gpuprog/trafit-whisper-turbo-acft-litert
- Modelo base: https://huggingface.co/MahmoudAshraf/acft-whisper-large-v3-turbo
- Herramienta de ajuste ACFT: https://github.com/futo-org/whisper-acft
- Pesos originales de OpenAI Whisper: no se proporciona enlace en la información disponible
- Scripts de conversión (`tool/gpu/whisper_litert.py`, `tool/gpu/whisper_pack.py`): referenciados en la model card dentro de la aplicación trafit, sin URL pública en la información disponible
