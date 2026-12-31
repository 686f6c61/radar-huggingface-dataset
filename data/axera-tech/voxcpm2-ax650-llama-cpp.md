# AXERA-TECH/VoxCPM2-AX650-llama.cpp

## Resumen

VoxCPM2-AX650-llama.cpp es una adaptacion del modelo de sintesis de voz VoxCPM2 (desarrollado originalmente por OpenBMB / openbmb) para ejecutarse de forma totalmente offline sobre las NPU de los SoC AX650 / AX650N de AXERA. AXERA-TECH distribuye los pesos en formato GGUF cuantizados a 8 bits junto con el modelo acustico y el vocoder de 48 kHz, todo empaquetado para `llama.cpp` con el backend `ggml-axera`. El modelo base VoxCPM2 es un TTS de alta fidelidad (48 kHz) con clonacion de voz zero-shot en chino e ingles.

El problema que resuelve es la ejecucion de TTS neuronal de alta calidad en hardware de borde sin GPU ni conexion a la nube: el paquete completo ocupa unos 2,8 GiB en disco y consume unos 2.935 MiB de CMM en modo recomendado, cabiendo en placas con 4 GiB de CMM. En la AX650N el tiempo end-to-end para 4 segundos de audio de 48 kHz es de 17,7 a 19,2 segundos (RTF de aproximadamente 4,4x), con salida verificada mediante reconocimiento automatico del habla.

La relevancia actual radica en que es una de las primeras integraciones Day-0 de un modelo TTS moderno sobre un backend NPU generico de `llama.cpp`, lo que permite portar el mismo flujo a otros SoC compatibles con `ggml-axera` sin reescribir el pipeline de inferencia. Los pesos completos suman aproximadamente 1.471.744.128 parametros entre el modelo principal (28 capas de backbone mas 8 de Residual LM) y el decodificador acustico mas el AudioVAE de 48 kHz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo autorregresivo de sintesis de voz (backbone de 28 capas + Residual LM de 8 capas) con decodificador acustico LocDiT + LocEnc y vocoder AudioVAE de 48 kHz; ejecutado sobre `llama.cpp` con backend `ggml-axera` para NPU AX650/AX650N |
| Parametros totales | 1.471.744.128 (suma de todos los pesos del repositorio) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | Contexto de ejecucion configurable en `llama-tts`; el ejemplo del autor usa `-c 4096` |
| Tipos de cuantizacion | GGUF `q8_0` (8 bits) para el modelo principal y el `mmproj`; modo acustico opcional de 12 bits controlado por la variable `AX650_VIT_INT8` |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache-2.0 (heredada de openbmb/VoxCPM2) |
| Formato de pesos | GGUF (`VoxCPM2-q8_0.gguf` de 1,46 GiB y `mmproj-VoxCPM2-q8_0.gguf` de 1,16 GiB) |

## Arquitectura y entrenamiento

El pipeline combina un modelo autorregresivo de backbone de 28 capas con un Residual LM de 8 capas, que genera los tokens acusticos; a partir de ellos, un decodificador acustico (LocDiT y LocEnc) y un vocoder AudioVAE reconstruyen la onda a 48 kHz. El codificador de locutor permite extraer un embedding a partir de un WAV de referencia para clonar la voz en modo zero-shot. El modelo se distribuye empaquetado como `mmproj` mas un GGUF estandar, lo que encaja en el flujo multimodelo de `llama.cpp` (el binario `llama-tts` consume ambos ficheros).

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. Tampoco se detalla si el modelo base usa decodificacion especulativa o alguna innovacion concreta de atencion. Lo que si se documenta es la estrategia de despliegue: cuantizacion `q8_0` del modelo principal y del decodificador acustico, con la opcion de mantener el segundo a 12 bits (`AX650_VIT_INT8=0`) para maximizar la fidelidad de la forma de onda.

## Capacidades

- Sintesis de voz (TTS) offline a 48 kHz en chino e ingles.
- Clonacion de voz zero-shot a partir de un WAV de referencia, mediante el codificador de locutor incluido en el `mmproj`.
- Modo de maxima fidelidad con cuantizacion de 12 bits del bloque acustico (SNR de 58,3 dB frente a la referencia F32 en CPU, segun el autor).
- Uso mediante CLI (`llama-tts`) y scripts de conveniencia (`run.sh`, `bench.sh`).
- Integracion con la serie de binarios `llama.cpp` (incluye `llama-server`, `llama-cli`, `llama-bench`, `llama-perplexity` y `llama-embedding` en el paquete ARM64).
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades de vision o audio de entrada mas alla del WAV de referencia para clonacion.

## Casos de uso

- **Asistentes de voz en placas empotradas sin conexion**: el modelo se ejecuta integramente en la NPU de la AX650N con un pico de 2.935 MiB de CMM, por lo que puede dar respuesta vocal en dispositivos IoT sin depender de la nube.
- **Lectura de avisos o noticias en chino e ingles**: con el script `run.sh` y la CLI `llama-tts`, un sistema empotrado puede sintetizar mensajes de texto a 48 kHz y reproducirlos por audio de alta calidad.
- **Clonacion de voz de un locutor concreto para interfaz de dispositivo**: el flujo `--clone reference.wav` permite fijar la voz de un asistente en fabrica usando una muestra del propietario del dispositivo.
- **Sistemas de accesibilidad con salida de voz personalizada**: al soportar clonacion zero-shot, una aplicacion puede generar avisos con la voz del propio usuario en un dispositivo de bajo coste.
- **Generacion de locuciones para contenido en produccion offline**: con un RTF de 4,4x, un servicio interno puede generar noticieros o audiolibros en lotes sin GPU, siempre que la latencia no sea critica.
- **Prototipos academicos de TTS en chip**: el paquete incluye los binarios y scripts de medicion para caracterizar rendimiento y calidad sobre NPU, utiles para investigacion sobre despliegue de modelos de audio en borde.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad tipo MMLU o HumanEval en la informacion disponible (no aplican a un modelo TTS). El autor si publica mediciones de rendimiento end-to-end en la AX650N (build `63208608e`, comando `llama-tts -t 4 -c 4096 -n 45 ...`):

| Escenario | Audio (frames) | Prompt | Generacion acustica | Vocoder 48 kHz | Total (RTF) | Pico CMM | Fidelidad |
|---|---:|---:|---:|---:|---:|---:|---|
| Modo recomendado `AX650_VIT_INT8=1`, ingles | 4,00 s (25f) | 0,65 s | 12,72 s | 4,36 s | 17,73 s (4,4x) | 2.935 MiB | cos 0,9999 / SNR 36,0 dB |
| Modo recomendado `AX650_VIT_INT8=1`, chino | 4,32 s (27f) | 0,75 s | 13,76 s | 4,68 s | 19,19 s (4,4x) | 2.935 MiB | cos 0,9996 / SNR 30,9 dB |
| Modo recomendado, clonacion zero-shot | 4,16 s (26f) | 1,44 s | 13,18 s | 4,22 s | 18,84 s (4,5x) | 3.111 MiB | clonado; ASR 100% |
| 12-bit (`AX650_VIT_INT8=0`), ingles | 4,00 s (25f) | 0,76 s | 14,27 s | 4,42 s | 19,45 s (4,9x) | 3.217 MiB | cos 0,999998 / SNR 58,3 dB |

El autor indica que la generacion acustica supone aproximadamente el 72% del tiempo total y que la fase de vocoder incluye un coste inicial de unos 1,3 s por empaquetado de pesos.

## Requisitos de hardware

- **Hardware objetivo**: SoC AXERA AX650 o AX650N, en placas con 4 GiB de CMM o mas (recomendado), y con al menos 1,8 GiB de memoria del sistema anfitrion (VmHWM medido: 1.446 a 1.553 MiB).
- **CMM**: 2.935 MiB en modo recomendado (`AX650_VIT_INT8=1`), 3.217 MiB en el modo 12-bit y 3.111 MiB en clonacion de voz.
- **Almacenamiento**: unos 2,8 GiB para pesos y binarios; se recomienda reservar 4 GiB libres.
- **GPU**: no se requiere GPU; la inferencia se realiza sobre la NPU del propio SoC mediante `ggml-axera`. No se documenta soporte en GPUs de consumo tipo RTX 4090 ni en A100/H100 en esta ficha.
- **Opciones de despliegue**: `llama.cpp` con backend `ggml-axera` (binario `llama-tts`, servidor `llama-server`, `llama-cli`, `llama-bench`, etc.). No se indica soporte de vLLM, TGI ni Ollama.
- **Latencia y throughput**: RTF de aproximadamente 4,4 a 4,9x medido en AX650N; es decir, se tarda entre 17 y 19 segundos en producir 4 segundos de audio de 48 kHz.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros modelos TTS, como VITS, XTTS, CosyVoice, Kokoro u otros, ni con otras adaptaciones del modelo del mismo autor. La unica referencia disponible es el modelo base openbmb/VoxCPM2 del que deriva este paquete.

## Limitaciones y advertencias

- Solo soporta chino e ingles; no hay informacion sobre otros idiomas.
- La clonacion de voz entraña riesgos de uso indebido (suplantacion, fraude). Aunque la licencia es Apache-2.0, conviene aplicar controles de consentimiento y trazabilidad en produccion.
- El RTF de 4,4x implica que no es adecuado para aplicaciones en tiempo real interactivas; sirve para generacion por lotes o respuestas con latencia aceptable.
- El paquete de binarios y las mediciones estan ligados al SoC AX650/AX650N y a la build `63208608e`; otros SoC o builds requeriran adaptaciones.
- La cuantizacion `q8_0` y el modo 12-bit cambian la fidelidad del audio (SNR de 30,9 a 58,3 dB), por lo que el resultado en el modo recomendado no es identico a la referencia FP32 del modelo base.
- No hay datos publicados sobre sesgos, alucinaciones o calidad en frases largas fuera de los ejemplos del autor.
- El repositorio no presenta descargas ni likes en el momento de la consulta; la ausencia de comunidad activa es una advertencia de soporte pero no de licencia.
- No se detalla la composicion del dataset de entrenamiento del modelo base, lo que dificulta evaluar sesgos de voz y acento.

## Enlaces

- [Hugging Face: AXERA-TECH/VoxCPM2-AX650-llama.cpp](https://huggingface.co/AXERA-TECH/VoxCPM2-AX650-llama.cpp)
- [Modelo base: openbmb/VoxCPM2](https://huggingface.co/openbmb/VoxCPM2)
- Repositorio GitHub y paper del modelo base: no disponibles en la informacion consultada.
