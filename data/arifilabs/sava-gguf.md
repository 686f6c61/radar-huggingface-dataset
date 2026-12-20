# ArifiLabs/SAVA-GGUF

## Resumen

SAVA-GGUF es la conversion a formato GGUF del modelo inworld/sava, un detector de actividad de voz (VAD) y de fin de turno (end-of-turn) desarrollado originalmente por Inworld AI. El modelo base es una arquitectura Mamba-2 en streaming combinada con atencion sliding-window XSA RoPE GQA, con 25,5 millones de parametros, que predice simultaneamente la actividad de voz y el fin de turno en cuatro horizontes temporales (0, 200, 400 y 800 ms) con una resolucion de 40 ms por paso.

La relevancia de esta ficha radica en que ArifiLabs ha construido un conversor GGUF sin dependencias de PyTorch y un runtime en C++20 (llama-voice.cpp) que ejecuta el modelo en un solo nucleo a 1,35 ms por ventana de 40 ms (29,3 veces tiempo real con AVX-512), sin consumir VRAM de GPU. Esto convierte un modelo de VAD con prediccion prosodica de fin de turno en una pieza ligera y desplegable en entornos de produccion de voz, como asistentes conversacionales locales o sistemas de atencion al cliente en tiempo real.

El repositorio ofrece dos cuantizaciones: F16 (48,8 MiB, referencia bit-exacta) y Q8_0 (26,4 MiB, recomendada por defecto). La licencia del modelo base es Apache-2.0, mientras que el runtime y los conversores de ArifiLabs usan la licencia MITNC-1.0 (MIT con exclusion para Anthropic/Claude).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba-2 en streaming + atencion sliding-window XSA RoPE GQA |
| Parametros totales | 25.521.558 (25,5 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana deslizante; procesa ventanas de 40 ms en streaming) |
| Tipos de cuantizacion | F16 (48,8 MiB) y Q8_0 (26,4 MiB) |
| Idiomas soportados | no disponible (modelo de audio, no de texto) |
| Licencia | Apache-2.0 (pesos); runtime y conversores MITNC-1.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base inworld/sava emplea una arquitectura hibrida de Mamba-2 (state space model) en modo streaming con atencion de ventana deslizante XSA RoPE GQA. Procesa audio en ventanas de 40 ms y produce dos salidas por ventana: una prediccion de actividad de voz y cuatro predicciones de fin de turno en horizontes de 0, 200, 400 y 800 ms. Esta combinacion permite detectar no solo si hay voz, sino tambien el momento prosodico natural en que el hablante ha terminado su turno, evitando cortes prematuros en pausas internas.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion destacable de esta version GGUF es el conversor sin PyTorch y el runtime C++20 lock-free de un solo nucleo, que alcanza 1,35 ms por ventana de 40 ms (29,3x tiempo real) con Q8_0 y AVX-512, con una correlacion de 0,99998 respecto a la referencia F16. El runtime se integra con Wyoming EOS y control de turno con borrador anticipado revocable.

## Capacidades

- Deteccion de actividad de voz (VAD) en streaming con resolucion de 40 ms.
- Prediccion de fin de turno (end-of-turn) en cuatro horizontes: 0, 200, 400 y 800 ms.
- Deteccion prosodica de fin de turno: cierre natural en 224 ms en vivo sin cortar pausas internas del hablante.
- Funcionamiento robusto en entornos ruidosos (ventiladores, agua corriente, zumbidos) segun la model card.
- Ejecucion en CPU sin VRAM de GPU (0 MiB), con runtime C++20 de un solo nucleo.
- Integracion con Wyoming EOS y control de turno con borrador anticipado revocable.
- No es un modelo de generacion de texto ni soporta tool calling, agentes ni capacidades multilingues de texto.

## Casos de uso

- Asistentes conversacionales locales: SAVA-GGUF actua como puerta de VAD y detector de fin de turno en pipelines de voz que corren en CPU, permitiendo cerrar el turno del usuario en 224 ms sin GPU y sin cortar pausas naturales del habla.
- Atencion al cliente automatizada: el modelo distingue pausas internas de fin real de turno gracias a sus cuatro horizontes (0/200/400/800 ms), lo que reduce interrupciones prematuras en conversaciones multi-turno.
- Domotica y smart-home con ruido de fondo: la model card lo recomienda para habitaciones con ventiladores, agua corriente o zumbidos, donde un VAD binario simple dispararia falsos positivos.
- Sistemas de transcripcion en tiempo real: al integrarse con motores STT como cohere-transcribe-2.0-nano, SAVA-GGUF segmenta el audio y marca el fin de turno para cerrar la transcripcion en el momento adecuado.
- Control de barge-in en llamadas de voz: combinado con el runtime llama-voice.cpp, permite gestionar la interrupcion del usuario en flujos de voz full-duplex (aunque para scoring estereo de dos canales la model card recomienda Srota-Turn-GGUF).
- Despliegue en dispositivos edge sin GPU: con 26,4 MiB en Q8_0 y 0 MiB de VRAM, cabe en Raspberry Pi o mini-PC y ejecuta a 29,3x tiempo real en un nucleo con AVX-512.
- Pipelines de CI/CD de voz: el runtime C++20 sin Python facilita empaquetar el VAD en contenedores ligeros y probar regresiones de deteccion de turno de forma reproducible.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Latencia Q8_0 (1 nucleo AVX-512) | 1,35 ms por ventana de 40 ms (29,3x tiempo real) |
| Latencia F16 (referencia) | 1,72 ms por ventana de 40 ms |
| Correlacion Q8_0 vs F16 | 0,99998 |
| Correlacion F16 vs referencia | 1,000000 (max_err = 0,00000) |
| Velocidad vs PyTorch 4 hilos | 11,4x mas rapido |
| VRAM GPU | 0 MiB |
| Cierre de turno en vivo | 224 ms |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que se trata de un modelo de audio y no de texto.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 MiB (ejecucion en CPU).
- GPU recomendadas: no requiere GPU; funciona en CPU con AVX-512 para el rendimiento maximo.
- Cabe en consumer GPU: si, aunque no es necesario; el modelo ocupa 26,4 MiB (Q8_0) o 48,8 MiB (F16) en disco y memoria.
- Opciones de despliegue: llama-voice.cpp (runtime C++20 nativo), llama-voice-cli y llama-voice-server; no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: 1,35 ms por ventana de 40 ms en Q8_0 con un nucleo AVX-512 (29,3x tiempo real); 1,72 ms por ventana en F16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SAVA-GGUF (este) | 25,5 M | ventana deslizante en streaming (40 ms) | 1,35 ms/40 ms Q8_0, 29,3x RT, 0 MiB VRAM | Apache-2.0 (pesos) / MITNC-1.0 (runtime) | Hugging Face + GitHub |
| Silero-VAD-v5-GGUF | no disponible (1,2 MiB en GGUF) | no disponible | no disponible | no disponible | Hugging Face (coleccion ArifiLabs) |
| Srota-Turn-GGUF | no disponible | no disponible | no disponible | no disponible | Hugging Face (coleccion ArifiLabs) |

Segun la model card, Silero-VAD-v5-GGUF es preferible si solo se necesita una puerta de voz de 1,2 MiB sin prediccion prosodica de fin de turno, mientras que Srota-Turn-GGUF es preferible para scoring estereo de dos canales (usuario + barge-in de IA) en llamadas full-duplex. SAVA-GGUF se posiciona como la opcion intermedia para entornos ruidosos con cierre natural de turno.

## Limitaciones y advertencias

- Es un modelo de audio (VAD y end-of-turn), no un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento multi-paso.
- No se dispone de informacion sobre sesgos conocidos ni sobre la composicion del dataset de entrenamiento.
- La longitud de contexto y el comportamiento fuera de la ventana deslizante no estan documentados.
- Riesgo de alucinacion no aplica en el sentido de generacion de texto, pero si existe riesgo de falsos positivos o negativos en la deteccion de voz y de fin de turno en condiciones acusticas no vistas durante el entrenamiento.
- La licencia de los pesos es Apache-2.0, pero el runtime y los conversores de ArifiLabs usan MITNC-1.0, que excluye a Anthropic/Claude; los equipos con escaneres de cumplimiento que marquen `LicenseRef-MITNC-1.0` deben solicitar confirmacion por correo.
- El rendimiento de 29,3x tiempo real depende de AVX-512 en un solo nucleo; en CPUs sin AVX-512 la latencia sera mayor (no se publican cifras).
- El modelo esta pensado para streaming en ventanas de 40 ms; su uso en modo offline o con ventanas distintas no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/ArifiLabs/SAVA-GGUF
- Modelo base: https://huggingface.co/inworld/sava
- Repositorio upstream: https://github.com/inworld-ai/sava
- Runtime C++20: https://github.com/ArifiLabs/llama-voice.cpp
- Coleccion de 26 Voice GGUFs: https://huggingface.co/collections/ArifiLabs/local-voice-ai-gguf-6b1a2267c1ca6f3c94fb4723
- Product Hub: https://arifilabs.com/llama-voice-cpp/
- Licencia del runtime: https://github.com/ArifiLabs/llama-voice.cpp/blob/main/LICENSE
