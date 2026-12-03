# litert-community/ZONOS3-Mini

## Resumen

ZONOS3-Mini para LiteRT es una conversión del modelo de síntesis de voz (text-to-speech) ZONOS3-Mini de Zyphra al formato LiteRT (`.tflite`), publicada por la comunidad `litert-community`. El objetivo es permitir la inferencia de un modelo TTS directamente en dispositivos Android de gama alta sin necesidad de GPU ni de conexión a un servidor, ejecutando los grafos en la CPU del terminal. Se distribuye como tres grafos float32 (modelo de lenguaje, decodificador de códec y codificador de hablante) junto con un runner Android precompilado para arm64-v8a y un script de escritorio en Python.

La relevancia de esta ficha radica en que demuestra la viabilidad de llevar un modelo TTS de aproximadamente 3.300 millones de parámetros (el grafo del modelo de lenguaje ocupa 3,34 GB en float32) a un teléfono móvil, con un consumo de memoria pico de 2,57 a 2,85 GB y latencias de 3,2 a 5,1 s por frase en un Snapdragon Galaxy S26 y de 5,5 a 37,1 s en un Pixel 11 Pro. Es, por tanto, una pieza de infraestructura para desarrolladores que quieran integrar voz sintética local en aplicaciones Android, no un modelo nuevo entrenado desde cero.

El modelo base es Zyphra/ZONOS3-Mini-hf, del que esta publicación es una cuantización/conversión (relación `quantized`). La licencia es Apache 2.0 y el idioma declarado es únicamente inglés, aunque el kit incluye una frase de prueba en japonés. La documentación es explícita sobre las limitaciones actuales: el runner Android no tiene front-end de texto y solo reproduce seis frases preparadas; para texto libre en inglés hay que usar el script de escritorio, que requiere los ficheros originales del publicador y ha sido validado en un Mac.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | TTS neuronal basada en modelo de lenguaje autorregresivo + decodificador de códec (tres grafos LiteRT: LM, decodificador y codificador de hablante) |
| Parámetros totales | No disponible de forma agregada; el grafo del modelo de lenguaje pesa 3.342.589.152 bytes en float32 (≈3,34 mil millones de parámetros solo en ese grafo) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | float32 (los tres grafos `.tflite` son float32); no se ofrecen variantes int8/int4 en esta publicación |
| Idiomas soportados | Inglés (`en`); el kit incluye una frase de prueba en japonés, pero el pipeline declarado es inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT `.tflite` (tres grafos) + runner Android `zonos_host` (arm64-v8a, API 28) + script Python de escritorio |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo ZONOS3-Mini de Zyphra, un sistema TTS que combina un modelo de lenguaje autorregresivo que genera códigos de audio con un decodificador de códec que convierte esos códigos en filas espectrales y, finalmente, en forma de onda. La conversión a LiteRT separa el pipeline en tres grafos: `lm_step_p768.tflite` (modelo de lenguaje, 3,34 GB), `codec_dec_f150.tflite` (decodificador, 572 MB) y `spk_enc_t998.tflite` (codificador de hablante, 45 MB, usado solo por el script de escritorio para clonar voz a partir de una grabación).

No se proporcionan en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO. La model card de esta conversión tampoco detalla innovaciones de decodificación especulativa ni atención lineal; se limita a describir el proceso de conversión y validación. Sí se documenta una validación de equivalencia numérica: en CPU de Mac, los grafos produjeron los mismos códigos de audio que el modelo PyTorch del publicador en 60 de 60 ejecuciones, y en un Pixel 11 Pro y un Galaxy S26 (Snapdragon SM8850) las seis frases preparadas dieron los mismos códigos que en el Mac en todos los frames. El grafo del modelo de lenguaje fue sustituido posteriormente por uno más rápido con las mismas entradas y salidas, verificado como equivalente en las seis frases.

## Capacidades

- Síntesis de voz (text-to-speech) en inglés a partir de texto, con salida WAV mono, 16 bits, 44,1 kHz.
- Generación de códigos de audio (10 códigos por frame) y forma de onda en float32, lo que permite integrar el pipeline en herramientas propias.
- Clonación de voz mediante el codificador de hablante: el script de escritorio acepta `--speaker-wav` para tomar la voz de una grabación (lee solo los primeros 10 s, frente a los 60 s del modelo original).
- Reproducción de seis frases preparadas en Android sin front-end de texto, mediante el runner `zonos_host`.
- Control de aleatoriedad mediante semilla (`--seed`, por defecto 1000) en el script de escritorio.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada más allá de la referencia de voz.

## Casos de uso

- Síntesis de voz local en aplicaciones Android: el runner `zonos_host` permite reproducir frases predefinidas en un teléfono arm64 sin conexión, con un pico de memoria de 2,57 a 2,85 GB, adecuado para asistentes o avisos pregrabados dinámicos.
- Clonación de voz para personalización: el script de escritorio con `--speaker-wav` permite generar audio con la voz de un usuario a partir de una grabación de hasta 10 s, útil en aplicaciones de accesibilidad o avatares.
- Generación de audio para pruebas automatizadas: los ficheros `codes.npy`, `waveform.npy` y `run.json` permiten comparar salidas entre versiones del modelo o entre dispositivos, como ya se hizo en la validación de equivalencia.
- Integración en pipelines de CI/CD para verificar regresiones de TTS: la reproducibilidad con semilla y la salida estructurada facilitan tests de comparación de códigos de audio.
- Investigación en TTS en dispositivos: sirve como banco de pruebas para medir latencia y memoria de un modelo de ~3,3 mil millones de parámetros en CPU móvil (Snapdragon Galaxy S26 frente a Pixel 11 Pro).
- Prototipado de interfaces de voz en escritorio: el script `desktop/speak.py` permite generar frases en inglés con la voz Savannah para demos y maquetas antes de portar a Android.
- Evaluación de LiteRT como runtime de TTS: los tres grafos y el runner permiten comparar el rendimiento de LiteRT 2.3.0 frente a PyTorch en la misma tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que se trata de un modelo TTS. Los datos de rendimiento medidos son los siguientes:

| Dispositivo | Frase preparada | Tiempo hasta WAV | Paso previo (caché de prompt) |
|---|---|---|---|
| Snapdragon Galaxy S26 (CPU) | s00–s05 | 3,2–5,1 s | 3,2–3,7 s |
| Pixel 11 Pro (CPU) | s00–s05 | 5,5–37,1 s | 9,8–13,1 s |
| Mac (CPU) | validación de equivalencia | No disponible | No disponible |

Cada frase preparada genera entre 3,8 y 5,1 s de audio. El runner imprime `TAKE s00 frames=62 samples=182280 wall_s=…` como métrica de tiempo. El script de escritorio usa ai-edge-litert 2.3.0 con 4 hilos de CPU.

## Requisitos de hardware

- VRAM: no aplica; la inferencia documentada es en CPU. El pico de memoria en Android fue de 2,57 a 2,85 GB.
- Almacenamiento: unos 4,7 GB de descarga y aproximadamente 4,8 GB libres en el teléfono para el runner Android.
- GPU recomendadas: no se documentan; de hecho, la model card advierte que en GPU la salida no coincidió y recomienda ejecutar los grafos en CPU.
- ¿Cabe en GPU de consumo? No aplica según la documentación; el objetivo es CPU móvil y de escritorio.
- Opciones de despliegue: runner Android `zonos_host` (arm64-v8a, API 28) con LiteRT 2.3.0, y script Python de escritorio `desktop/speak.py` con ai-edge-litert 2.3.0. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks; el rendimiento aún se está optimizando según el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| ZONOS3-Mini (LiteRT, esta ficha) | ≈3,34 mil millones en el grafo LM (float32) | No disponible | Apache 2.0 | LiteRT en CPU Android y escritorio | Solo inglés; runner Android limitado a seis frases preparadas |
| Zyphra/ZONOS3-Mini-hf (modelo base) | No disponible en la información | No disponible | Apache 2.0 | PyTorch con `trust_remote_code` | Referencia de equivalencia; requiere 2,39 GB de ficheros del publicador |
| Otras alternativas TTS | No disponible | No disponible | No disponible | No disponible | No se proporcionan datos de modelos comparables en la información disponible |

## Limitaciones y advertencias

- El runner Android no incluye front-end de texto: solo reproduce las seis frases preparadas en `kit/`; para texto libre hay que usar el script de escritorio en un Mac.
- El script de escritorio requiere los ficheros del publicador en el commit e39d30df (2,39 GB) y `trust_remote_code`, lo que implica ejecutar código remoto.
- En GPU la salida no se mostró equivalente; la model card recomienda ejecutar los grafos en CPU.
- El codificador de hablante en esta conversión lee solo los primeros 10 s de una grabación, frente a los 60 s del modelo original, lo que puede degradar la clonación de voz.
- El modelo está declarado únicamente para inglés; la frase en japonés del kit es una prueba, no un soporte multilingüe documentado.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible; al ser un modelo TTS, el riesgo principal es la pronunciación incorrecta o la generación de audio no fiable fuera de las frases validadas.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Zyphra/ZONOS3-Mini-hf y el cumplimiento de las condiciones de `trust_remote_code`.
- El rendimiento aún se está optimizando y las latencias publicadas corresponden a frases preparadas, no a texto arbitrario.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/ZONOS3-Mini
- Modelo base: https://huggingface.co/Zyphra/ZONOS3-Mini-hf/tree/e39d30df560125d9c434acd5cb0e83e4c2d64e0d
- Repositorio LiteRT (runtime): no disponible en la información
- Paper: no disponible en la información
- Blog o demo: no disponible en la información
