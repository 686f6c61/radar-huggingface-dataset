# N0t-Harshil/BHOLE

## Resumen

BHOLE es un modelo de síntesis de voz (text-to-speech) en inglés desarrollado por N0t-Harshil, diseñado para ejecutarse en CPU de forma offline con un tamaño de apenas 13,7 MB en su variante PyTorch y 26 MB en su variante ONNX. Con 4,98 millones de parámetros en la red TTS más una red de pronunciación de 0,83 millones, el modelo produce audio a 24 kHz con dos voces fijas (`heart` y `fenrir`) y sin necesidad de GPU ni PyTorch en su ruta ONNX.

El modelo es relevante porque demuestra que es posible obtener calidad de voz cercana a modelos de 80 millones de parámetros (Kokoro-82M, su profesor en destilación) con una huella de memoria de 114 MB en runtime ONNX y una velocidad de 34x tiempo real en CPU de portátil con 4 hilos. Se distribuye bajo licencia Apache-2.0, lo que facilita su integración en productos comerciales y aplicaciones embebidas.

Incluye además un modelo auxiliar de reconocimiento de voz (`stt.pt`, 10,1 millones de parámetros) que, aunque limitado, permite flujos de ida y vuelta en el mismo dispositivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal TTS destilada (detalles de arquitectura interna no disponibles); red de pronunciación auxiliar de 0,83M parámetros |
| Parametros totales | 4,98M (TTS) + 0,83M (red de pronunciación); STT auxiliar: 10,1M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS, no de texto) |
| Tipos de cuantizacion | No disponible (se distribuye en ONNX y PyTorch nativo; no se documentan cuantizaciones adicionales) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`tts_onnx/`, 26 MB) y PyTorch (`tts.pt`, 13,7 MB; `stt.pt`, 22,4 MB) |

## Arquitectura y entrenamiento

BHOLE está compuesto por dos redes escritas y entrenadas desde cero: una red TTS de 4,98 millones de parámetros y una red de pronunciación de 0,83 millones. La red TTS fue destilada a partir de Kokoro-82M: todo el audio de entrenamiento se generó con Kokoro usando las voces `af_heart` y `am_fenrir`, de modo que las voces de BHOLE imitan las de su profesor. No se incluyen pesos de Kokoro. El diccionario de pronunciación proviene de misaki y la cabeza de forma de onda se inspira en tiny-voca.

El modelo auxiliar de reconocimiento de voz (`stt.pt`, 10,1M parámetros, 22,4 MB con su modelo de lenguaje) se entrenó con LibriSpeech, People's Speech, AMI y VoxPopuli, parcialmente retranscritos con Qwen3-ASR-1.7B. La salida de audio es a 24 kHz. No se documentan detalles sobre la arquitectura interna (tipo de transformer, mecanismos de atención, decodificación especulativa u otras innovaciones) más allá de la destilación y las inspiraciones citadas.

## Capacidades

- Síntesis de voz en inglés a 24 kHz con dos voces fijas: `heart` (índice 0) y `fenrir` (índice 1).
- Ejecución en CPU sin GPU y sin PyTorch en la ruta ONNX Runtime.
- Control de velocidad de habla mediante el parámetro `speed`.
- Reconocimiento de voz en inglés mediante el modelo auxiliar `stt.pt` (10,1M parámetros).
- Funcionamiento offline y en dispositivo (on-device).
- No soporta clonación de voz.
- No soporta tool calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No soporta visión ni audio de entrada en el TTS (el STT es un componente separado).

## Casos de uso

- **Lectura de textos en aplicaciones de accesibilidad**: el modelo puede convertir texto en voz en tiempo real (90 ms hasta el primer sonido en PyTorch con 4 hilos) en dispositivos sin GPU, lo que lo hace adecuado para lectores de pantalla en portátiles antiguos o Raspberry Pi.
- **Asistentes de voz embebidos en dispositivos IoT**: con 114 MB de RAM para el modelo ONNX cargado y 34x tiempo real en CPU, puede integrarse en altavoces inteligentes o dispositivos de domótica que requieran funcionamiento offline sin conexión a la nube.
- **Generación de avisos y notificaciones dinámicas**: en sistemas de automatización del hogar o líneas de producción, el modelo puede sintetizar mensajes cortos predefinidos con las dos voces disponibles, sin depender de servicios externos.
- **Prototipado rápido de interfaces conversacionales**: los desarrolladores pueden usar BHOLE junto con `stt.pt` para construir un bucle de voz a texto y texto a voz completamente local en fase de pruebas, antes de migrar a modelos mayores.
- **Síntesis de audio para contenido educativo o documentación**: para narrar textos en inglés en aplicaciones de aprendizaje de idiomas o manuales offline, donde la calidad de la voz (UTMOS 4,44 en `heart`) es suficiente y el tamaño reducido permite distribuir la aplicación en un paquete pequeño.
- **Pruebas de concepto en entornos sin GPU**: en aulas, laboratorios o entornos de CI/CD donde no hay aceleradores, BHOLE permite generar audio de prueba para validar pipelines de audio sin infraestructura adicional.
- **Sistemas de reconocimiento de voz de bajo consumo**: el componente `stt.pt` puede usarse para transcribir voz clara y leída en inglés (10,5 % WER en LibriSpeech test-clean) en aplicaciones de dictado o comandos de voz simples, siempre que no haya ruido de fondo.

## Benchmarks y rendimiento

Resultados del Open TTS Leaderboard (conjuntos en inglés, 2.241 frases, evaluados con el código del leaderboard; la fila de BHOLE es una ejecución propia del autor, no está en el tablero alojado):

| Modelo | Tamaño | WER (menor es mejor) | UTMOS naturalidad (mayor es mejor) |
|---|---|---|---|
| tiny-voca-english (#1) | 4,5M | 1,39 % | 4,55 |
| Kokoro-82M (profesor de BHOLE) | 82M | 1,97 % | 4,51 |
| **BHOLE, heart** | **5,0M** | **2,52 %** | **4,44** |
| **BHOLE, fenrir** | **5,0M** | **2,60 %** | **4,21** |
| Qwen3-TTS 1.7B | 1,9B | 3,08 % | 4,43 |
| Chatterbox | 800M | 3,84 % | 4,41 |
| Voxtral-4B-TTS | 4,0B | 4,22 % | 4,28 |

La voz `heart` se situaría en el puesto 15 de 53 por WER. En reconocimiento de voz, `stt.pt` obtiene 10,5 % WER en LibriSpeech test-clean y 28,1 % de media en los 8 conjuntos en inglés del Open ASR Leaderboard.

Rendimiento en CPU de portátil con 4 hilos: 49x tiempo real en PyTorch, 34x en ONNX. Tiempo hasta el primer sonido: 90 ms de mediana en PyTorch con 4 hilos. RAM del modelo ONNX cargado: 114 MB sin contar Python; sube a unos 134 MB para una frase de 3 s y 266 MB para una frase de 11 s.

## Requisitos de hardware

- **VRAM**: no requiere GPU; el modelo está diseñado para CPU.
- **RAM**: 114 MB para el modelo ONNX cargado (sin contar Python); hasta 266 MB durante frases de 11 s.
- **GPU recomendadas**: no aplica; no se documenta soporte GPU.
- **Consumer GPU**: no es necesario; funciona en cualquier CPU.
- **Opciones de despliegue**: ONNX Runtime (ruta principal, sin PyTorch), PyTorch con torchaudio, y scripts incluidos `say.py` y `bhole.cli`.
- **Latencia y throughput**: 90 ms hasta el primer sonido (PyTorch, 4 hilos); 49x tiempo real en PyTorch y 34x en ONNX en CPU de portátil con 4 hilos.

## Comparativa con modelos similares

| Modelo | Parámetros | Tamaño | WER (leaderboard) | UTMOS | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| BHOLE | 4,98M + 0,83M | 13,7 MB (PyTorch) / 26 MB (ONNX) | 2,52 % (heart) / 2,60 % (fenrir) | 4,44 / 4,21 | Apache-2.0 | Hugging Face |
| tiny-voca-english | 4,5M | No disponible | 1,39 % | 4,55 | No disponible | Hugging Face |
| Kokoro-82M | 82M | No disponible | 1,97 % | 4,51 | No disponible | Hugging Face |
| Qwen3-TTS 1.7B | 1,9B | No disponible | 3,08 % | 4,43 | No disponible | Hugging Face |

BHOLE compite en la categoría de TTS ultraligero: frente a tiny-voca-english (4,5M) queda por detrás en WER (2,52 % vs 1,39 %) pero ofrece dos voces y una ruta ONNX documentada; frente a Kokoro-82M (su profesor) es 16 veces más pequeño con una degradación moderada de WER (2,52 % vs 1,97 %) y UTMOS (4,44 vs 4,51). Frente a modelos de miles de millones de parámetros como Qwen3-TTS 1.7B, BHOLE obtiene mejor WER pese a ser tres órdenes de magnitud menor.

## Limitaciones y advertencias

- Solo inglés; no soporta otros idiomas.
- Solo dos voces fijas (`heart` y `fenrir`); no hay clonación de voz ni voces adicionales.
- Los números, fechas y acrónimos son su punto más débil; el autor recomienda escribirlos como palabras si se leen incorrectamente.
- Los nombres poco frecuentes pueden pronunciarse mal.
- El componente STT (`stt.pt`) tiene 28,1 % WER de media en los 8 conjuntos del Open ASR Leaderboard, muy por detrás de Whisper; solo es adecuado para voz clara y leída, no para audio con ruido o reuniones.
- La evaluación de BHOLE en el Open TTS Leaderboard es una ejecución propia del autor, no una entrada verificada en el tablero alojado.
- El modelo TTS fue destilado a partir de Kokoro-82M; aunque no se incluyen pesos de Kokoro, la licencia Apache-2.0 de BHOLE debe verificarse frente a las condiciones de uso de Kokoro si se redistribuye.
- No se documentan sesgos específicos más allá de las limitaciones de idioma y pronunciación.
- No hay información sobre cuantizaciones adicionales ni sobre el comportamiento en GPUs.

## Enlaces

- Hugging Face: https://huggingface.co/N0t-Harshil/BHOLE
- Repositorio GitHub (código, recetas de entrenamiento y benchmarks completos): https://github.com/N0t-Harshil/Bhole
- Kokoro-82M (modelo profesor): https://huggingface.co/hexgrad/Kokoro-82M
- tiny-voca (inspiración para la cabeza de forma de onda): https://huggingface.co/n4ze3m/tiny-voca
- misaki (diccionario de pronunciación): https://github.com/hexgrad/misaki
- Qwen3-ASR-1.7B (retranscripción parcial del dataset STT): https://huggingface.co/Qwen/Qwen3-ASR-1.7B-hf
- Open TTS Leaderboard: https://huggingface.co/spaces/hf-audio/open_tts_leaderboard
