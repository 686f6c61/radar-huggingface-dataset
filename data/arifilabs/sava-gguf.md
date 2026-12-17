# ArifiLabs/SAVA-GGUF

## Resumen

SAVA-GGUF es la conversión a formato GGUF del modelo Inworld SAVA, un detector unificado de actividad de voz (VAD) y de fin de turno (end-of-turn, EOT) desarrollado originalmente por Inworld AI y convertido por ArifiLabs para su runtime nativo en C++20 `llama-voice.cpp`. Con 25,5 millones de parámetros, el modelo procesa audio en streaming y emite cada 40 ms tanto una decisión de VAD con 0 ms de retardo más 120 ms de lookahead como cuatro horizontes de EOT (0, 200, 400 y 800 ms).

Su relevancia radica en que sustituye la combinación habitual de un VAD externo (como Silero VAD) y temporizadores heurísticos de fin de turno por un único modelo causal de 25,5 M de parámetros que corre íntegramente en CPU con 0 MiB de VRAM. En la model card se reportan 1,35 ms por frame de 40 ms en un núcleo de Ryzen 7 7840HS con AVX-512 (29,3x tiempo real) y una correlación de 0,99998 frente a la implementación de referencia en PyTorch para la cuantización Q8_0.

La ficha se centra en la versión GGUF publicada por ArifiLabs; el modelo original es `inworld/sava`, bajo licencia Apache-2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida: 128-bin log-mel causal Slaney + 3x Mamba-2 + 3x XSA RoPE GQA con ventana deslizante |
| Parámetros totales | 25.521.558 (25,5 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de streaming por frames de 40 ms; ventana deslizante en las capas de atención) |
| Tipos de cuantización | Q8_0 y F16 |
| Idiomas soportados | No disponible (modelo acústico independiente del idioma) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`sava-q8_0.gguf`, `sava-f16.gguf`) |

## Arquitectura y entrenamiento

El modelo combina un front-end de características log-mel causal de 128 bins (escala Slaney) con un backbone de 3 bloques Mamba-2 y 3 bloques de atención XSA con RoPE y GQA de ventana deslizante. Esta mezcla de state-space models (Mamba-2) y atención local permite procesar audio en streaming con estado recurrente acotado, sin necesidad de buffers de contexto largos, lo que explica el bajo coste computacional por frame (1,35 ms para Q8_0 en AVX-512, 1,72 ms para F16).

La salida es doble: una probabilidad de actividad de voz por frame (con 0 ms de retardo y 120 ms de lookahead) y cuatro cabezas de fin de turno a horizontes de 0, 200, 400 y 800 ms. No se dispone en la información proporcionada de detalles sobre el dataset de entrenamiento, el número de tokens o frames vistos, ni sobre si se aplicó RLHF, DPO u otro tipo de ajuste. La model card menciona que el modelo es "noise-proof" y reporta resultados comparativos frente a Silero VAD v5, pero no describe el proceso de entrenamiento.

La conversión a GGUF la realiza ArifiLabs mediante `tools/convert_sava_to_gguf.py` y el runtime `src/models/sava.cpp` de `llama-voice.cpp`, con verificación de paridad numérica frente a PyTorch (correlación 0,99998 en Q8_0 y 1,000000 con error máximo 0,00000 en F16).

## Capacidades

- Detección de actividad de voz (VAD) en streaming con 0 ms de retardo y 120 ms de lookahead, cada 40 ms.
- Detección de fin de turno (EOT) con cuatro horizontes temporales: 0, 200, 400 y 800 ms.
- Robustez declarada frente a ruido: mantiene el 88,2 % de habla bajo ruido de ventilador a 0 dB, frente al 52,0 % de Silero VAD v5; rechaza zumbido de 60 Hz y ruido de ducha con probabilidad pico de 0,000-0,001.
- Cierre de comandos en vivo a 224 ms de silencio final, 770 ms más rápido que temporizadores Smart-EOS fijos, manteniendo pausas a mitad de frase.
- Ejecución en CPU pura con 0 MiB de VRAM, sin contención de mutex entre streams concurrentes.
- Integración con el servidor HTTP + Wyoming de `llama-voice.cpp` junto a modelos STT (por ejemplo, `cohere-transcribe-2.0-nano-q5_0.gguf`).
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.

## Casos de uso

- Atención al cliente por voz: el modelo detecta cuándo el usuario ha terminado de hablar (EOT a 224 ms de silencio) para disparar la respuesta del asistente sin cortar pausas naturales a mitad de frase, lo que reduce la latencia percibida en conversaciones multi-turno.
- Asistentes de voz en dispositivos embebidos: al ejecutarse en CPU con 0 MiB de VRAM y 1,35 ms por frame, es adecuado para Raspberry Pi, portátiles o servidores sin GPU que necesitan VAD y detección de turno en tiempo real.
- Transcripción en streaming con Whisper o Cohere Transcribe: el VAD filtra segmentos sin habla antes de enviarlos al modelo STT, reduciendo el coste computacional y evitando alucinaciones del transcriptor sobre silencios o ruido.
- Grabación y diarización de reuniones: los timestamps de turno generados por el modelo permiten segmentar automáticamente intervenciones en grabaciones WAV, FLAC o MP3 procesadas con `llama-voice-cli`.
- Telefonía y call centers: el rechazo de zumbido de 60 Hz y ruido de fondo a 0 dB lo hace apto para líneas telefónicas con ruido ambiental, donde VAD genéricos fallan.
- Pipelines de agentes de voz con interrupciones (barge-in): los cuatro horizontes de EOT permiten decidir si el usuario ha terminado o solo ha hecho una pausa, evitando respuestas prematuras en asistentes conversacionales.
- Servidores multi-stream concurrentes: la ausencia de contención de mutex permite atender decenas de conexiones simultáneas en un único proceso C++ sin GPU.

## Benchmarks y rendimiento

Datos reportados en la model card (un núcleo de CPU, Ryzen 7 7840HS, 0 MiB de VRAM):

| Métrica | sava-q8_0.gguf | sava-f16.gguf |
|---|---|---|
| Tamaño | 26,4 MiB | 48,8 MiB |
| Latencia por frame de 40 ms | 1,35 ms | 1,72 ms |
| Velocidad relativa (AVX-512) | 29,3x tiempo real | 23,0-23,7x tiempo real |
| Velocidad relativa (AVX2) | 16,0x tiempo real | No disponible |
| Paridad frente a PyTorch | corr = 0,99998 | corr = 1,000000, max_err = 0,00000 |

Comparativas declaradas:

| Métrica | SAVA | Silero VAD v5 |
|---|---|---|
| Retención de habla con ruido de ventilador a 0 dB | 88,2 % | 52,0 % |
| Rechazo de zumbido de 60 Hz y ruido de ducha | 0,000-0,001 de probabilidad pico | No disponible |

| Métrica | SAVA EOT | Smart-EOS fijo |
|---|---|---|
| Cierre de comandos en vivo | 224 ms de silencio final | 994 ms (770 ms más lento) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada: 0 MiB (ejecución íntegra en CPU).
- RAM estimada: aproximadamente 26,4 MiB para Q8_0 y 48,8 MiB para F16, más el estado del runtime.
- GPU recomendadas: no aplica; el modelo no requiere GPU. Cualquier GPU puede coexistir con el runtime sin consumir VRAM.
- Cabe en cualquier CPU moderna; el rendimiento escala con el conjunto de instrucciones: AVX-512 da 29,3x tiempo real y AVX2 da 16,0x tiempo real en Q8_0.
- Opciones de despliegue: `llama-voice.cpp` (CLI `llama-voice-cli` y servidor `llama-voice-server` con endpoints HTTP y Wyoming). No se mencionan soportes para vLLM, llama.cpp estándar, Ollama ni TGI.
- Latencia y throughput: 1,35 ms por frame de 40 ms en Q8_0 con AVX-512 (29,3x tiempo real); 11,4x más rápido que PyTorch CPU con 4 hilos (1,35 ms frente a 15,38 ms por frame de 40 ms).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / ventana | Función | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SAVA-GGUF (ArifiLabs) | 25,5 M | Streaming por frames de 40 ms, ventana deslizante | VAD + EOT en 4 horizontes | Apache-2.0 | GGUF en Hugging Face, runtime `llama-voice.cpp` |
| Silero VAD v5 | No disponible | Streaming | VAD únicamente | No disponible en la información | No disponible en la información |
| Smart-EOS (temporizadores fijos) | No aplica (heurística) | No aplica | EOT por silencio fijo | No disponible en la información | No disponible en la información |

SAVA se diferencia de Silero VAD v5 por añadir detección de fin de turno con cuatro horizontes y por su robustez declarada frente a ruido (88,2 % frente a 52,0 % de retención de habla a 0 dB). Frente a los temporizadores Smart-EOS fijos, reduce el tiempo de cierre de turno en 770 ms. No se dispone de comparativas con otros modelos VAD o EOT en la información proporcionada.

## Limitaciones y advertencias

- Modelo no generativo: no produce texto ni respuestas; solo emite probabilidades de VAD y EOT. No debe usarse como sustituto de un modelo de reconocimiento de voz.
- Sesgos conocidos: no se reportan sesgos específicos en la información disponible; el rendimiento puede degradarse en idiomas o acentos no representados en el conjunto de entrenamiento original, cuyo detalle no se publica.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de falsos positivos o falsos negativos en la detección de voz y de turno, especialmente en condiciones acústicas no cubiertas por las pruebas reportadas.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución y conservación de avisos; el modelo original es de Inworld AI y la conversión GGUF de ArifiLabs.
- Dependencia del runtime: la versión GGUF está pensada para `llama-voice.cpp`; no se garantiza compatibilidad con otros runtimes GGUF como llama.cpp estándar u Ollama.
- Los benchmarks reportados provienen de la model card del conversor y se han medido en un único hardware (Ryzen 7 7840HS); el rendimiento en otras CPU puede variar según el conjunto de instrucciones disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el 2026-12-17; se trata de una conversión reciente sin validación comunitaria amplia.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ArifiLabs/SAVA-GGUF
- Modelo original: https://huggingface.co/inworld/sava
- Repositorio del modelo original: https://github.com/inworld-ai/sava
- Runtime y conversor: https://github.com/ArifiLabs/llama-voice.cpp
- Hub de producto: https://arifilabs.com/llama-voice-cpp/
