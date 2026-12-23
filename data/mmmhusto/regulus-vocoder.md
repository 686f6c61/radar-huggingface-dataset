# mmmhusto/Regulus-Vocoder

## Resumen

Regulus-Vocoder (también conocido como Regulus 5) es un vocodificador neuronal desarrollado por el usuario mmmhusto que convierte espectrogramas mel en audio de voz a 24 kHz. Está pensado como sustituto directo de BigVGAN base y v2 con formato mel de 100 bandas, y se distribuye como un único archivo ONNX de 37 MB con 18,2 millones de parámetros, lo que permite ejecutarlo tanto en CPU como en navegador mediante onnxruntime-web.

Su relevancia radica en la eficiencia: según la model card, alcanza entre 13 y 17 veces la velocidad en tiempo real en dos hilos de CPU, frente a 1,0x de BigVGAN base, y hasta 57x con WebGPU en un Apple M1 Pro. Es el vocodificador por defecto del sistema TTS Regulus (eslovaco e inglés) y está orientado a despliegues on-device y en navegador, donde el coste computacional del vocoder suele ser el cuello de botella.

La calidad se mantiene cercana a BigVGAN en las voces para las que fue ajustado (PESQ de 3,78 a 3,91 en mels generados), aunque queda por detrás en grabaciones reales de otros idiomas. La licencia es CC BY-SA 4.0, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vocodificador neuronal (mel a forma de onda); detalles internos no disponibles |
| Parametros totales | 18,2 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (audio-to-audio; entrada mel de 100 bandas x frames) |
| Tipos de cuantizacion | Pesos en 16 bits en el ONNX (37 MB); safetensors en 32 bits para PyTorch |
| Idiomas soportados | en, sk, cs, pl, de, es, fr, it, hu, tr, ru, uk, ar, hi, th, zh, ja, ko |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX (`regulus5.onnx`) y safetensors (`regulus5.safetensors`) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del vocodificador más allá de que transforma un espectrograma mel en muestras de audio a 24 kHz con un factor de sobremuestreo de 256 (cada frame mel produce 256 muestras). La entrada esperada es un tensor float32 de forma `[1, 100, frames]` y la salida un tensor float32 de forma `[1, 1, frames * 256]`. El formato mel de referencia es: frecuencia de muestreo 24 000 Hz, FFT y ventana Hann de 1024, hop de 256, 100 bandas de 0 a 12 000 Hz con escala y normalización Slaney (valores por defecto de librosa), y logaritmo natural de la magnitud con suelo de 1e-5. Este formato coincide con `nvidia/bigvgan_base_24khz_100band` y `nvidia/bigvgan_v2_24khz_100band_256x`.

Los datasets citados en la model card son `mythicinfinity/libritts_r`, `MikhailT/hifi-tts`, `badayvedat/VCTK`, `fixie-ai/common_voice_17_0` y `MatrixStudio/AISHELL-3`. No se indica el número de tokens ni de horas de audio empleadas, ni si hubo etapas de ajuste con RLHF o DPO (en un vocoder no serían aplicables en el sentido habitual). La model card menciona que BigVGAN actúa como "training teacher" en las pruebas de pitch, lo que sugiere destilación o ajuste supervisado contra las salidas de BigVGAN, aunque el procedimiento exacto no está documentado. Incluye un script `regulus5_torch.py` con los pesos en 32 bits para PyTorch y fine-tuning.

## Capacidades

- Conversión de espectrograma mel (100 bandas, 24 kHz) a forma de onda de voz a 24 kHz.
- Inferencia en streaming: el método `stream(mel)` devuelve las muestras bloque a bloque.
- Ejecución en CPU con onnxruntime (Python, C++, C#, Java, JavaScript).
- Ejecución en navegador con onnxruntime-web, con backends WebAssembly y WebGPU.
- Compatibilidad como reemplazo directo de BigVGAN base y v2 de 24 kHz y 100 bandas en pipelines TTS existentes.
- Multilingüe en el sentido de que se ha evaluado con grabaciones de 18 idiomas, aunque la calidad varía según el idioma y la voz.
- No incluye capacidades de generación de texto, razonamiento, código, tool calling ni agentes: es exclusivamente un módulo de audio-to-audio.

## Casos de uso

- TTS en navegador sin servidor: integrar el vocoder en una aplicación web con onnxruntime-web y WebGPU permite sintetizar voz en el cliente a 57x tiempo real en un M1 Pro, evitando enviar texto a un backend.
- Asistente de voz on-device en dispositivos con CPU modesta: con 37 MB de pesos y 13-17x tiempo real en dos hilos de CPU, cabe en portátiles y móviles donde BigVGAN base (1,0x) no llega a tiempo real.
- Sustitución del vocoder en pipelines TTS existentes basados en BigVGAN 24 kHz/100 bandas: al compartir formato mel, basta cambiar el módulo de síntesis sin reentrenar el modelo acústico.
- Síntesis de voz para eslovaco e inglés en el sistema Regulus: es el vocoder por defecto del TTS Regulus, con PESQ de 3,91 en eslovaco y 3,78 en inglés sobre mels generados.
- Generación de audio para lectura de contenidos en aplicaciones de accesibilidad: la baja latencia y el tamaño reducido permiten leer texto en tiempo real en hardware sin GPU.
- Prototipado e investigación en TTS: los pesos safetensors en 32 bits y el script PyTorch facilitan el fine-tuning del vocoder sobre nuevos formatos mel o voces.
- Servicios de voz multilingüe con requisitos de privacidad: al ejecutarse localmente, el audio no sale del dispositivo, lo que encaja en entornos sanitarios o corporativos con datos sensibles.

## Benchmarks y rendimiento

Velocidad (según la model card):

| Entorno | Regulus 5 | BigVGAN base | Vocos |
|---|---|---|---|
| Apple M1 Pro, 2 hilos CPU, ONNX | 15-17x tiempo real | 1,0x | no disponible |
| Navegador, WebAssembly, 4 hilos | 13x | 0,4x | 49x |
| Navegador, WebGPU (M1 Pro) | 57x | 2,5x | no disponible |

Calidad sobre mels generados (28 frases retenidas por voz; referencia de pitch: BigVGAN):

| Voz | PESQ BigVGAN | PESQ Regulus 5 | PESQ Vocos | Pitch Regulus 5 | Pitch Vocos |
|---|---|---|---|---|---|
| Eslovaco `sk_a` | 3,91 | 3,91 | 2,77 | 85 % | 73 % |
| Inglés (dos voces) | 3,81 | 3,78 | 2,82 | 87 % | 83 % |
| Voz no vista en entrenamiento | 3,69 | 3,86 | 2,75 | 84 % | 80 % |

En una prueba separada de 60 frases en eslovaco, el PESQ estimado fue 3,82 (BigVGAN 3,90) y un Whisper eslovaco produjo un 1,0 % de errores de carácter (BigVGAN 0,6 %, diferencia de cinco caracteres).

Calidad sobre grabaciones reales de otros idiomas (referencia: la propia grabación; 8 clips por idioma, hasta 20 en chino y japonés, hasta 4 donde se marca con asterisco):

| Idioma | PESQ BigVGAN | PESQ Regulus 5 | Pitch BigVGAN | Pitch Regulus 5 |
|---|---|---|---|---|
| Chino | 2,83 | 2,72 | 90 % | 84 % |
| Japonés | no disponible (tabla truncada en la información proporcionada) | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo pesa 37 MB en ONNX de 16 bits y funciona en CPU.
- GPU recomendadas: no disponibles como requisito; se ha probado aceleración WebGPU en Apple M1 Pro.
- Cabe en cualquier equipo consumer: portátiles, móviles y navegadores; 18,2 M de parámetros y 37 MB de disco.
- Opciones de despliegue: onnxruntime (Python, C++, C#, Java, JavaScript), onnxruntime-web con backends WebAssembly y WebGPU, y PyTorch mediante `regulus5_torch.py` con safetensors para fine-tuning. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un vocoder).
- Latencia y throughput: 13-17x tiempo real en dos hilos de CPU (M1 Pro), 13x en WebAssembly con 4 hilos y 57x con WebGPU. No se publican cifras de latencia absoluta en milisegundos.

## Comparativa con modelos similares

| Modelo | Parámetros | Formato de entrada | Velocidad (CPU, 2 hilos) | Calidad (PESQ, mels generados) | Licencia |
|---|---|---|---|---|---|
| Regulus 5 | 18,2 M | Mel 100 bandas, 24 kHz | 15-17x tiempo real | 3,78-3,91 | CC BY-SA 4.0 |
| BigVGAN base (24 kHz, 100 bandas) | no disponible | Mel 100 bandas, 24 kHz | 1,0x | 3,69-3,91 | no disponible en la información proporcionada |
| Vocos | no disponible | Mel (formato no especificado) | no disponible en CPU; 49x en WebAssembly | 2,75-2,82 | no disponible en la información proporcionada |

Regulus 5 iguala o supera ligeramente a BigVGAN en PESQ sobre mels generados y es entre 13 y 17 veces más rápido en CPU, pero queda por detrás en grabaciones reales de idiomas distintos del eslovaco y el inglés (por ejemplo, chino: 2,72 frente a 2,83). Vocos es más rápido en WebAssembly (49x frente a 13x) pero con PESQ notablemente inferior en las pruebas publicadas.

## Limitaciones y advertencias

- Solo acepta el formato mel exacto de BigVGAN 24 kHz y 100 bandas; modelos con 80 bandas, 22,05 kHz u otra escala necesitan otro vocoder o reentrenar este.
- La calidad cae en grabaciones reales de idiomas distintos del eslovaco y el inglés, y las pruebas por idioma usan pocas muestras (4 a 20 clips), por lo que son indicativas.
- Riesgo de artefactos y alucinaciones acústicas inherente a los vocodificadores neuronales; no se documentan análisis específicos de sesgos.
- Licencia CC BY-SA 4.0: permite uso comercial con atribución y obliga a compartir las obras derivadas bajo la misma licencia, lo que puede ser restrictivo para productos propietarios.
- La model card advierte de que todos los audios de muestra son voz generada por IA.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; no hay evidencia de adopción ni mantenimiento a largo plazo.
- No se documentan detalles de la arquitectura interna ni del procedimiento de entrenamiento, lo que dificulta auditar su comportamiento.
- La tabla de calidad multilingüe está truncada en la información disponible (solo se ven chino y parte del japonés).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mmmhusto/Regulus-Vocoder
- Sistema TTS Regulus: https://huggingface.co/mmmhusto/Regulus
- Demo TTS en inglés (en navegador): https://huggingface.co/spaces/mmmhusto/TTS-English-demo
- BigVGAN base 24 kHz 100 bandas: https://huggingface.co/nvidia/bigvgan_base_24khz_100band
- BigVGAN v2 24 kHz 100 bandas 256x: https://huggingface.co/nvidia/bigvgan_v2_24khz_100band_256x
