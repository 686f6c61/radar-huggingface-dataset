# litert-community/Irodori-TTS-v5-Small

## Resumen

Irodori-TTS-v5-Small es un modelo de síntesis de voz (text-to-speech) en japonés desarrollado originalmente por Aratako y convertido a formato LiteRT (`.tflite`) por la comunidad `litert-community` para su ejecución en dispositivos. El modelo toma texto con etiquetas de control, una descripción de voz opcional o una grabación de referencia, y una descripción de estilo opcional, y devuelve audio a 48 kHz. La conversión mantiene los pesos en fp16 y divide el modelo en varios grafos: un transformer de difusión, un predictor de duración y un decodificador de códec.

La relevancia de esta ficha radica en que demuestra la viabilidad de ejecutar un pipeline TTS completo con clonación de voz en un teléfono Android de gama alta, con el transformer de difusión acelerado por GPU y el resto de grafos en CPU. Es un caso práctico de cuantización y despliegue en el borde (edge) de un modelo de difusión para audio, un dominio donde las conversiones a formatos móviles son todavía poco frecuentes.

El modelo base es de tamaño Small, orientado a inferencia en dispositivo, con soporte para etiquetas de control en el texto, descripciones de voz y estilo en lenguaje natural, y clonación de voz a partir de hasta 30 segundos de referencia. La licencia MIT facilita su integración en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (DiT) para TTS, con predictor de duración y decodificador de códec; exportado como grafos LiteRT |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens de texto y 128 tokens por caption (voz o estilo), contando tokens especiales y prefijos |
| Tipos de cuantizacion | Pesos fp16 en los grafos `.tflite`; el modelo base PyTorch es fp32 |
| Idiomas soportados | Japonés (ja) |
| Licencia | MIT |
| Formato de pesos | `.tflite` (LiteRT), con tokenizer y `duration_layout.npz`; modelo base en PyTorch |

## Arquitectura y entrenamiento

El pipeline consta de varios grafos LiteRT: un transformer de difusión que genera los latentes de audio, un predictor de duración que estima la longitud de la salida (salvo que se fije con `--seconds`), y un decodificador de códec que convierte los latentes en waveform a 48 kHz. El sampler por defecto es de 40 pasos y sigue el esquema MeanFlow del transformer de difusión incluido en el repositorio. La inferencia aplica guidance para texto, voz, estilo y etiquetas, lo que resulta en 104 llamadas al transformer de difusión por petición en la configuración medida.

La model card no detalla la composición del dataset de entrenamiento, el número de tokens vistos ni si hubo RLHF o DPO. La información disponible se centra en la conversión a LiteRT y en las comprobaciones numéricas frente al modelo original en PyTorch: los grafos fp32 conducidos por el mismo sampler alcanzan un coseno de latentes finales ≥ 0,9999999998 y una SNR de waveform entre 87,7 y 106,8 dB en cuatro peticiones de prueba; los grafos fp16 frente a los fp32 mantienen un coseno ≥ 0,99997. No se ha realizado ninguna prueba de escucha subjetiva según la model card.

## Capacidades

- Síntesis de voz en japonés a 48 kHz a partir de texto plano o texto con etiquetas de control (por ejemplo, tramos con etiqueta whisper).
- Control de voz mediante caption en lenguaje natural (por ejemplo, "voz grave y calmada de hombre adulto") o mediante grabación de referencia para clonación.
- Control de estilo global de la locución mediante caption independiente del timbre de voz.
- Clonación de voz con hasta 30 segundos de audio de referencia, leyendo cada archivo hasta 30 s y el conjunto hasta 30 s.
- Control explícito de la duración de salida entre 0,5 y 60 segundos mediante `--seconds`, que omite el predictor de duración.
- Sampler configurable con `--num-steps` (40 por defecto) y semilla de ruido inicial reproducible con `--seed`.
- Ejecución en Android (arm64-v8a, API 26 o superior) mediante la API `CompiledModel` de LiteRT 2.4.1, con el transformer de difusión en GPU cuando pasa una comprobación frente a CPU al cargar.
- Ejecución en CPU x86-64 en Linux mediante el runner de Python incluido en el repositorio.

## Casos de uso

- Lectura por voz en aplicaciones Android: el modelo se integra como motor TTS local en un teléfono, sin conexión a red, generando audio a 48 kHz con el transformer de difusión en GPU; adecuado para lectores de pantalla y apps de accesibilidad en japonés.
- Audiolibros y narración automatizada: el control de estilo global permite fijar un tono de narración consistente (por ejemplo, "narración calmada y medida") en fragmentos largos, dividiendo el texto en tramos de hasta 256 tokens.
- Clonación de voz para doblaje o locución personalizada: con hasta 30 segundos de referencia se puede reproducir el timbre de un locutor concreto, útil para prototipos de doblaje o contenido personalizado con consentimiento del hablante.
- Asistentes de voz embebidos: al ejecutarse en dispositivo con LiteRT, encaja en asistentes que requieren baja dependencia de la nube y privacidad del texto introducido.
- Generación de avisos y anuncios en transporte público o comercio: la duración controlable con `--seconds` permite ajustar la locución a una ventana fija de reproducción.
- Pruebas de accesibilidad y localización: generación de muestras de audio en japonés con distintas voces y estilos para validar interfaces y contenidos antes de grabar locuciones definitivas.
- Investigación en TTS en el borde: sirve como referencia reproducible para comparar exportaciones LiteRT frente a PyTorch con métricas numéricas de latentes y waveform.

## Benchmarks y rendimiento

La model card proporciona medidas de latencia y memoria en un Galaxy S26 (SM-S942Q) con la app LiteRT 2.4.1, sobre una petición fija de 96 frames (3,84 s de audio) con 40 pasos y guidance:

| Diffusion transformer en | Total | Carga de grafos | Transformer de difusión (mediana por llamada) | Decodificador de códec, CPU | Memoria pico (VmHWM) |
|---|---:|---:|---:|---:|---:|
| GPU | 36,4 s | 14,4 s | 16,5 s (157 ms) | 4,0 s | 6,5 GiB |
| CPU, 4 hilos ¹ | 52,8 s | 6,0 s | 40,8 s (385 ms) | 4,6 s | 5,4 GiB |

¹ Medido con una compilación anterior de la app y una exportación anterior del transformer de difusión con los mismos pesos; la GPU del S26 no aceptó esa exportación.

En Linux x86-64 (WSL2, Intel Core Ultra 9 386H, Python 3.12, 8 hilos), el runner de Python generó 3,64 s de audio a 48 kHz en 63 s con un pico de 5,9 GiB de memoria residente. No se han publicado resultados de benchmarks de calidad (MOS, WER, similitud de hablante) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: pico de 5,9 GiB de memoria residente en el runner de Python (Linux x86-64) y de 6,5 a 6,7 GiB en la app Android (VmHWM) para una petición de 3,6 a 3,8 s de audio.
- GPU recomendadas: en Android, GPU integrada de un Galaxy S26 (el transformer de difusión se ejecuta en GPU si supera la comprobación frente a CPU al cargar). En escritorio, la model card solo documenta ejecución en CPU x86-64; no se especifican GPU de escritorio compatibles.
- ¿Cabe en GPU de consumo? No hay datos publicados para GPU de consumo de escritorio. En móvil requiere un dispositivo con al menos 6,5-6,7 GiB de memoria libre; un teléfono con menos memoria puede cerrar la app.
- Opciones de despliegue: LiteRT (`ai-edge-litert` 2.4.1) con `Interpreter` en Python y `CompiledModel` en Android; no se documentan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: 36,4 s en GPU móvil y 52,8 s en CPU móvil de 4 hilos para 3,84 s de audio; 63 s en CPU x86-64 de 8 hilos para 3,64 s de audio. La velocidad sigue en ajuste según la model card.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos TTS en formato LiteRT ni con el modelo base PyTorch más allá de las comprobaciones numéricas de fidelidad de la conversión.

## Limitaciones y advertencias

- Solo soporta japonés; no se documentan otros idiomas.
- Límite estricto de 256 tokens de texto y 128 tokens por caption, sin truncado: textos o captions más largos provocan el error `tokens outside [1,256]` o `[1,128]`.
- `--ref-wav` y `--voice-caption` son mutuamente excluyentes; proporcionar ambos provoca error.
- El consumo de memoria es elevado para un dispositivo móvil: 6,5-6,7 GiB en Android, lo que puede provocar el cierre de la app en teléfonos con poca memoria libre.
- La app Android recarga y recompila los grafos en cada petición, lo que añade 14,4 s de carga en la medición en GPU.
- Las comprobaciones de precisión son exclusivamente numéricas (coseno de latentes y SNR de waveform); no se realizó ninguna prueba de escucha subjetiva, por lo que la calidad perceptual no está validada en la información disponible.
- Riesgo de alucinación y sesgos: no documentado en la model card; al ser un modelo TTS, el riesgo relevante es de pronunciación incorrecta o artefactos de audio, no evaluados.
- Clonación de voz: requiere consentimiento del hablante y cumplimiento de la normativa aplicable sobre síntesis de voz; la licencia MIT no exime de estas obligaciones.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base Aratako/Irodori-TTS-v5-Small, también MIT según los metadatos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una conversión reciente y poco validada por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litert-community/Irodori-TTS-v5-Small
- Modelo base: https://huggingface.co/Aratako/Irodori-TTS-v5-Small
- Guía de inferencia y control del modelo original: https://github.com/Aratako/Irodori-TTS/blob/main/docs/inference.md
- Repositorio del modelo original: https://github.com/Aratako/Irodori-TTS
