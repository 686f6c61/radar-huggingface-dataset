# litert-community/Irodori-TTS-v5-Small

## Resumen

Irodori-TTS-v5-Small es un modelo de texto a voz (TTS) en japones desarrollado originalmente por Aratako y convertido por litert-community a grafos LiteRT (`.tflite`) con pesos en fp16 para su ejecucion en dispositivos. Resuelve la sintesis de voz de alta fidelidad (48 kHz) con control fino mediante etiquetas de texto, descripciones de voz (voice caption), descripciones de estilo (style caption) e incluso clonacion de voz a partir de grabaciones de referencia. Es relevante ahora porque demuestra que un modelo TTS con transformer de difusion puede ejecutarse en un telefono Android moderno (Galaxy S26) usando aceleracion GPU via la API `CompiledModel` de LiteRT 2.4.1, con un consumo de memoria de 6.5 GiB y tiempos de inferencia de decenas de segundos por peticion.

La arquitectura combina un transformer de difusion con un codec de audio, y el proceso completo se divide en varios grafos `.tflite`: el transformer de difusion, el predictor de duracion y el decodificador del codec. El modelo esta orientado exclusivamente al idioma japones (`ja`) y su licencia es MIT. El repositorio ocupa 2.5 GB e incluye tanto el runner Python para Linux x86-64 como el codigo fuente de una app Android en Kotlin.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion + codec de audio (grafos LiteRT `.tflite`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens de texto y 128 tokens por caption (sin truncamiento) |
| Tipos de cuantizacion | fp16 (pesos); grafos fp32 disponibles para verificacion |
| Idiomas soportados | japones (`ja`) |
| Licencia | MIT |
| Formato de pesos | `.tflite` (LiteRT), fp16; `duration_layout.npz` y `tokenizer/` |

## Arquitectura y entrenamiento

El modelo es una conversion del original `Aratako/Irodori-TTS-v5-Small` (PyTorch) a grafos LiteRT ejecutables en dispositivo. La inferencia se reparte en varios grafos: un transformer de difusion (que puede ejecutarse en GPU o CPU), un predictor de duracion (opcional, se omite si se especifica `--seconds`) y un decodificador de codec que produce audio a 48 kHz mono float32. El sampler por defecto es de 40 pasos (`--meanflow` / `--no-meanflow`), y con guiado para texto, voz, estilo y etiquetas se realizan 104 llamadas al transformer de difusion por peticion.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO. La model card no detalla innovaciones de entrenamiento; si documenta la conversion a fp16 y una verificacion numerica exhaustiva frente a la referencia PyTorch: el latent final presenta un coseno >= 0.9999999998, longitudes identicas y una SNR de forma de onda de 87.7 a 106.8 dB en cuatro peticiones de prueba (texto plano, texto con etiquetas, clonacion de voz y estilo). Los grafos fp16 frente a los fp32 mantienen un coseno >= 0.99997.

## Capacidades

- Sintesis de texto a voz en japones con calidad de 48 kHz mono.
- Control mediante etiquetas incrustadas en el texto (por ejemplo, `<whisper>`).
- Control de voz mediante `--voice-caption` (descripcion textual de la voz, por ejemplo "落ち着いた低めの声の大人の男性。").
- Control de estilo mediante `--style-caption` (descripcion de la entrega global de la locucion).
- Clonacion de voz mediante `--ref-wav`: una o varias grabaciones de referencia, cada una hasta 30 s, con un total combinado de hasta 30 s.
- Control de longitud fija mediante `--seconds` (de 0.5 a 60 s), que omite el predictor de duracion.
- Reproducibilidad mediante `--seed` (ruido inicial) y numero de pasos configurable (`--num-steps`, por defecto 40).
- Ejecucion en dispositivo: app Android sobre la API `CompiledModel` de LiteRT 2.4.1 (arm64-v8a, Android 8.0 / API 26 o superior), con el transformer en GPU si pasa la verificacion frente a CPU.
- No se documenta soporte de tool calling, agentes, vision ni audio de entrada.

## Casos de uso

- **Locucion en apps Android**: integrar el modelo en una app Kotlin con LiteRT 2.4.1 para generar voz en japones directamente en el telefono, sin enviar texto a la nube; el transformer se ejecuta en GPU y el resto de grafos en CPU, con 36.4 s totales por peticion en Galaxy S26.
- **Audiolibros y narracion**: usar `--style-caption` para fijar un tono de narracion calmado y `--text` con etiquetas para cambios puntuales (por ejemplo, susurros), con salida de 48 kHz apta para publicacion.
- **Clonacion de voz con consentimiento**: emplear `--ref-wav` con hasta 30 s de grabaciones de un locutor para reproducir su timbre en locuciones nuevas, util en doblaje o accesibilidad.
- **Generacion por lotes en servidor Linux**: ejecutar `irodori_tts_litert.py` en CPU x86-64 con 8 hilos para producir audios de forma reproducible (fijando `--seed`), por ejemplo para pruebas de regresion o generacion de contenidos en japones.
- **Duracion fija para sincronizacion**: usar `--seconds` para forzar una longitud exacta (0.5 a 60 s) y encajar la locucion en un hueco de video o en una animacion, omitiendo el predictor de duracion.
- **Prototipado de interfaces conversacionales en japones**: combinar texto con etiquetas y captions de voz para evaluar variantes de personajes o estilos antes de llevarlos a produccion.
- **Investigacion en TTS en dispositivo**: usar los grafos fp32 y fp16 incluidos, junto con la verificacion numerica contra PyTorch, como banco de pruebas para medir latencia y memoria en hardware movil.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (tipo MMLU, HumanEval o GSM8K) en la informacion disponible. La model card si incluye mediciones de rendimiento y verificacion numerica:

| Medicion | Valor |
|---|---|
| Peticion de referencia | Texto con etiquetas + Voice caption + Style caption, 96 frames = 3.84 s de audio |
| Transformer de difusion en GPU (Galaxy S26) | 36.4 s totales; carga de grafos 14.4 s; difusion 16.5 s (mediana 157 ms por llamada); decodificador 4.0 s; pico 6.5 GiB (VmHWM) |
| Transformer de difusion en CPU, 4 hilos (Galaxy S26) | 52.8 s totales; carga 6.0 s; difusion 40.8 s (mediana 385 ms por llamada); decodificador 4.6 s; pico 5.4 GiB |
| Runner Python en Linux x86-64 (Core Ultra 9 386H, 8 hilos) | 3.64 s de audio a 48 kHz en 63 s; pico 5.9 GiB de memoria residente |
| Fidelidad grafos fp32 frente a PyTorch (4 peticiones) | Coseno del latent final >= 0.9999999998; longitudes identicas; SNR de forma de onda 87.7-106.8 dB |
| Fidelidad grafos fp16 frente a fp32 (4 peticiones) | Coseno >= 0.99997; longitudes identicas |

## Requisitos de hardware

- **Memoria**: el runner Python alcanza un pico de 5.9 GiB de memoria residente para 3.6-3.8 s de audio; la app Android, entre 6.5 y 6.7 GiB (VmHWM). Un telefono con menos memoria libre puede cerrar la app.
- **Android**: arm64-v8a, Android 8.0 (API 26) o superior; verificado en Galaxy S26 (SM-S942Q). El transformer de difusion usa GPU si su salida pasa la comprobacion frente a CPU al cargar.
- **Linux x86-64**: probado en WSL2 con Intel Core Ultra 9 386H, Python 3.12, `ai-edge-litert` 2.4.1, `numpy` 2.5.5, `soundfile` 0.14.0 y `tokenizers` 0.23.3.
- **GPU de escritorio**: no disponible; la model card no documenta ejecucion en A100, H100 ni RTX 4090, solo CPU en x86-64 y GPU/CPU en Android.
- **Opciones de despliegue**: LiteRT (`ai-edge-litert` en Python, `CompiledModel` en Android). No se mencionan vLLM, llama.cpp, Ollama ni TGI, ya que el artefacto son grafos `.tflite`, no pesos de transformer generativo estandar.
- **Latencia y throughput**: en Galaxy S26 con GPU, 157 ms medianos por llamada al transformer de difusion y 36.4 s por peticion de 3.84 s de audio; en CPU x86-64, 63 s para 3.64 s de audio con 8 hilos.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada; la model card no incluye comparativas con otras alternativas de TTS.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Irodori-TTS-v5-Small (LiteRT) | no disponible | 256 tokens de texto / 128 por caption | 36.4 s por 3.84 s de audio en Galaxy S26 (GPU) | MIT | Hugging Face, `.tflite` |
| Alternativas TTS en dispositivo | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Idioma**: solo japones (`ja`); no se documenta soporte multilingue.
- **Limites de longitud**: el texto esta limitado a 256 tokens y cada caption a 128 tokens, contando el token de inicio y el prefijo `Voice: ` o `Style: `, sin truncamiento; si se excede, se produce un error (`tokens outside [1,256]` o `[1,128]`).
- **Exclusion mutua**: no se puede proporcionar a la vez una grabacion de referencia (`--ref-wav`) y una descripcion de voz (`--voice-caption`).
- **Consumo de memoria elevado**: 5.9 GiB en Python y 6.5-6.7 GiB en Android para audios de ~3.6-3.8 s; telefonos con poca memoria libre pueden matar el proceso.
- **Velocidad**: la propia model card indica que la velocidad sigue en optimizacion; 36.4 s para 3.84 s de audio en un Galaxy S26 no es apto para tiempo real.
- **Verificacion sin escucha humana**: todas las comprobaciones de precision son numericas (latenes y formas de onda frente a la referencia PyTorch); nadie escucho la salida como prueba.
- **Clonacion de voz**: el modelo permite clonar voces a partir de grabaciones; es responsabilidad del usuario contar con consentimiento y cumplir la normativa aplicable.
- **Licencia MIT**: permite uso comercial, pero el modelo base es de Aratako y la conversion de litert-community; conviene conservar los avisos de licencia.
- **Alucinacion y sesgos**: no se documentan sesgos conocidos ni tasas de error en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/Irodori-TTS-v5-Small
- Modelo base: https://huggingface.co/Aratako/Irodori-TTS-v5-Small
- Repositorio del modelo original: https://github.com/Aratako/Irodori-TTS
- Guia de inferencia y control: https://github.com/Aratako/Irodori-TTS/blob/main/docs/inference.md
- App Android (carpeta `android/` del repositorio en Hugging Face): https://huggingface.co/litert-community/Irodori-TTS-v5-Small/tree/main/android
