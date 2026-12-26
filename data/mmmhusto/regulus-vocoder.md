# mmmhusto/Regulus-Vocoder

## Resumen

Regulus-Vocoder (también referido como Regulus 5) es un vocoder neuronal desarrollado por el usuario mmmhusto que convierte espectrogramas mel en voz a 24 kHz. Su función principal es sustituir a BigVGAN como etapa final de un pipeline de texto a voz (TTS), ya que acepta exactamente el mismo formato mel (100 bandas, FFT de 1024, hop de 256, escala Slaney) y puede operar como reemplazo directo en lugar de reentrenar el sistema completo.

La relevancia del modelo radica en su velocidad y despliegue: es aproximadamente 13 a 16 veces más rápido que el modelo base de BigVGAN en CPU, y también funciona con WebGPU y WebAssembly dentro del navegador usando onnxruntime-web. Con 18,2 millones de parámetros y un único archivo ONNX de 37 MB, está diseñado para inferencia en local (on-device) y para ejecutarse incluso en navegadores web.

El vocoder no procesa texto, sino audio representado como mel, por lo que puede acompañar a modelos acústicos de múltiples idiomas. Fue entrenado con datos de 18 idiomas y es la pieza por defecto del sistema TTS Regulus, orientado a eslovaco e inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red de decodificación neural (vocoder) sobre espectrograma mel; estructura interna detallada no disponible |
| Parámetros totales | 18.191.874 |
| Parámetros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No aplica; procesa espectrogramas mel con número variable de frames |
| Tipos de cuantización | Pesos almacenados en 16 bits en ONNX; pesos en 32 bits en `model.safetensors` |
| Idiomas soportados | 18 idiomas de entrenamiento: inglés, eslovaco, checo, polaco, alemán, español, francés, italiano, húngaro, turco, ruso, ucraniano, árabe, hindi, tailandés, chino, japonés y coreano |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | ONNX (`regulus5.onnx`) y safetensors (`model.safetensors` para PyTorch) |

## Arquitectura y entrenamiento

Regulus 5 es un vocoder neuronal que transforma espectrogramas mel en audio a 24 kHz. El modelo recibe como entrada `mel` en formato float32 con forma `[1, 100, frames]` y produce `wave` en float32 con forma `[1, 1, frames * 256]`, devolviendo directamente la señal temporal sin necesidad de escribir una IFFT inversa separada. El formato de mel esperado coincide con el de `nvidia/bigvgan_base_24khz_100band` y `nvidia/bigvgan_v2_24khz_100band_256x`: 24 000 Hz, FFT de 1024, ventana Hann de 1024, hop de 256, 100 bandas de 0 a 12 000 Hz con escala y normalización Slaney, y logaritmo natural de la magnitud con suelo de 1e-5.

Se entrenó con cinco conjuntos de datos de voz: `mythicinfinity/libritts_r`, `MikhailT/hifi-tts`, `badayvedat/VCTK`, `fixie-ai/common_voice_17_0` y `MatrixStudio/AISHELL-3`. La model card no indica el número total de tokens (audio) de entrenamiento ni si se utilizó RLHF o DPO (poco habitual en vocoders). La innovación destacable es su eficiencia computacional frente a BigVGAN: de 13 a 16 veces más rápido en CPU con dos hilos, 13 veces en WebAssembly con cuatro hilos y 57 veces con WebGPU en un Apple M1 Pro. La calidad subjetiva queda cerca de BigVGAN en las voces para las que fue ajustado, con peor rendimiento en otras grabaciones, y la model card indica que modelos como Vocos son aún más rápidos si solo importa la velocidad.

## Capacidades

- Conversión de espectrogramas mel a audio a 24 kHz (audio-a-audio).
- Compatible con cualquier formato mel que coincida con el de BigVGAN 24 kHz y 100 bandas.
- No requiere configuración de idioma, alfabeto ni lista de fonemas: lee sonido, no texto.
- Inferencia en Python con onnxruntime, en C++, C#, Java y JavaScript, incluido el navegador mediante onnxruntime-web.
- Ejecución en local con ONNX Runtime (CPU), WebAssembly y WebGPU.
- Generación por bloques mediante el método `stream(mel)` para condensar salida por chunks.
- Ajuste fino disponible con `regulus5_torch.py` y los pesos safetensors en 32 bits.
- No incluye capacidades de texto, visión, código ni razonamiento; su único dominio es la síntesis de audio a partir de mel.

## Casos de uso

- Sustitución directa de BigVGAN en pipelines TTS existentes: si el modelo acústico ya genera mel de 100 bandas a 24 kHz, Regulus 5 puede reemplazar al vocoder sin cambiar la arquitectura ni el formato de entrada, reduciendo el coste de inferencia.
- TTS en el navegador: mediante onnxruntime-web con WebGPU o WebAssembly, aplicaciones web pueden sintetizar voz localmente sin servidor, útil para demos interactivas o asistentes con privacidad de datos.
- Síntesis en tiempo real en dispositivos de borde: con 15 a 17 veces tiempo real en CPU de dos hilos (Apple M1 Pro), permite voz interactiva en portátiles o Raspberry Pi sin GPU.
- Demos y prototipado de modelos acústicos: el script `regulus5.py` convierte una grabación de 24 kHz en mel y de nuevo en audio, sirviendo para validar la cadena completa en pruebas rápidas.
- Aplicaciones multilingües sin reentrenamiento: al ser independiente del texto, puede cerrar pipelines TTS en idiomas distintos del eslovaco o el inglés, aunque la calidad varíe por idioma.
- Sistemas de accesibilidad y lectura en voz alta en local: integrable en herramientas de escritorio que lean documentos textuales, siempre que exista un modelo acústico compatible que produzca el mel requerido.
- Investigación sobre vocoders: modelo pequeño (18,2 M de parámetros, 37 MB) y código PyTorch disponible para experimentar con ajuste fino o comparar contra BigVGAN en la misma tarea.

## Benchmarks y rendimiento

| Escenario | Regulus 5 | BigVGAN base | Vocos |
|---|---|---|---|
| Apple M1 Pro, 2 hilos CPU, ONNX | 15-17x tiempo real | 1.0x | No disponible |
| Navegador, WebAssembly, 4 hilos | 13x | 0.4x | 49x |
| Navegador, WebGPU (M1 Pro) | 57x | 2.5x | No disponible |

La model card menciona dos medidas automáticas de calidad (PESQ, estimación sin referencia SQUIM de 1 a 4,5, y una métrica de tono sobre el porcentaje de frames sonoros), pero los valores numéricos no aparecen en la información disponible. No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, etc.) porque no aplican a un vocoder.

## Requisitos de hardware

- Inferencia en CPU viable: 15 a 17x tiempo real en Apple M1 Pro con dos hilos de CPU usando ONNX.
- Inferencia en navegador: 13x con WebAssembly (4 hilos) y 57x con WebGPU en M1 Pro.
- Tamaño de modelo reducido: 37 MB en ONNX con pesos en 16 bits, por lo que cabe en dispositivos con memoria muy limitada.
- VRAM estimada no disponible; al ejecutarse en CPU y navegador, el consumo de memoria es inferior al tamaño del archivo más los buffers de audio intermedios.
- Opciones de despliegue: onnxruntime (Python, C++, C#, Java, JavaScript), onnxruntime-web (WebGPU/WebAssembly), PyTorch mediante `regulus5_torch.py` y los pesos safetensors.
- No se indican cifras de latencia absoluta ni throughput medido en GPUs dedicadas (A100, H100, RTX 4090); los datos disponibles son ratios de velocidad en tiempo real.
- Ejecución sobre GPU de escritorio posible a través de onnxruntime con proveedores CUDA/DirectML, aunque no se proporcionan medidas específicas.

## Comparativa con modelos similares

| Modelo | Parámetros | Formato mel esperado | Velocidad CPU (M1 Pro, 2 hilos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Regulus 5 | 18,2 M | 24 kHz, 100 bandas, Slaney | 15-17x tiempo real | CC BY-SA 4.0 | Hugging Face (ONNX y safetensors) |
| BigVGAN base 24 kHz 100 bandas | No disponible en la información | 24 kHz, 100 bandas | 1,0x | No disponible en la información | Hugging Face (NVIDIA) |
| Vocos | No disponible en la información | No disponible en la información | No disponible en CPU; 49x en WebAssembly | No disponible en la información | No disponible en la información |

Regulus 5 se sitúa como alternativa rápida a BigVGAN con el mismo formato de mel y licencia permisiva compartida (CC BY-SA 4.0, con obligación de compartir igual). Vocos aparece en la model card como más rápido en el navegador (49x frente a 13x), pero con menor velocidad que Regulus 5 en WebGPU; comparaciones completas de calidad no están disponibles en la ficha.

## Limitaciones y advertencias

- La calidad es mejor en eslovaco e inglés; para el resto de los 18 idiomas puede ser desigual y la propia model card recomienda escuchar muestras antes de usarlo y ajustar fino si es necesario.
- Solo es compatible con el formato mel específico de BigVGAN 24 kHz, 100 bandas y escala Slaney; modelos con 80 bandas, 22,05 kHz u otra normalización requieren otro vocoder o reentrenar este.
- La licencia CC BY-SA 4.0 exige atribución y compartir igual: los derivados u obras adaptadas deben publicarse con la misma licencia, lo que puede ser restrictivo para uso comercial cerrado.
- Idiomas no vistos en el entrenamiento (por ejemplo, vietnamita) funcionan pero con tono menos estable, según el autor.
- No se han publicado resultados numéricos de PESQ ni de la métrica de tono en la información disponible, solo la afirmación cualitativa de cercanía a BigVGAN en voces ajustadas.
- Los datos de velocidad de BigVGAN en WebGPU se tomaron con la máquina ocupada, según la propia model card, por lo que pueden estar infravalorados.
- Riesgo de artefactos o degradación en grabaciones fuera de dominio no cuantificado; conviene validar con audio representativo antes de producción.
- El modelo no dispone de capacidades de texto ni de síntesis directa: requiere integrarse con un modelo acústico compatible que genere el mel correcto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mmmhusto/Regulus-Vocoder
- Modelo TTS Regulus: https://huggingface.co/mmmhusto/Regulus
- Demo en navegador: https://huggingface.co/spaces/mmmhusto/TTS-English-demo
- Muestras de audio: https://huggingface.co/mmmhusto/Regulus-Vocoder/resolve/main/samples/sk_1_bigvgan.wav (y resto de muestras del repositorio)
- Conjuntos de datos de entrenamiento: https://huggingface.co/datasets/mythicinfinity/libritts_r, https://huggingface.co/datasets/MikhailT/hifi-tts, https://huggingface.co/datasets/badayvedat/VCTK, https://huggingface.co/datasets/fixie-ai/common_voice_17_0, https://huggingface.co/datasets/MatrixStudio/AISHELL-3
- Vocoder de referencia para formato mel: https://huggingface.co/nvidia/bigvgan_base_24khz_100band y https://huggingface.co/nvidia/bigvgan_v2_24khz_100band_256x
