# ArifiLabs/SAVA-GGUF

## Resumen

SAVA-GGUF es la conversion a formato GGUF del modelo SAVA de Inworld AI, un detector de actividad de voz (VAD) y de fin de turno (end-of-turn) disenado para audio en streaming. Lo publica ArifiLabs junto a un runtime en C++20 (`llama-voice.cpp`) que ejecuta la inferencia sin PyTorch ni GPU, con 26,4 MiB en cuantizacion Q8_0 y 48,8 MiB en F16.

El modelo base, `inworld/sava`, es una red de 25,5 millones de parametros con arquitectura Mamba-2 combinada con atencion de ventana deslizante (XSA RoPE GQA). Cada 40 ms emite una prediccion de actividad de voz y cuatro horizontes de fin de turno (0, 200, 400 y 800 ms), lo que permite cerrar el turno de forma anticipada en conversaciones de voz naturales.

Su relevancia actual radica en la eficiencia: 1,36 ms por trama en un solo nucleo de CPU con AVX-512 (unas 29,3 veces tiempo real) y 0 MiB de VRAM, lo que lo hace apto para asistentes de voz embebidos, domotica y despliegues en servidor sin acelerador. El autor advierte de que este repositorio quedara como archivo historico cuando se publique el motor sucesor, Sada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba-2 en streaming con atencion de ventana deslizante XSA RoPE GQA |
| Parametros totales | 25.521.558 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa audio en tramas de 40 ms en streaming) |
| Tipos de cuantizacion | Q8_0 y F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (pesos); el runtime y los scripts de conversion de Arifi Labs usan MITNC-1.0 |
| Formato de pesos | GGUF (`sava-q8_0.gguf`, `sava-f16.gguf`) |

## Arquitectura y entrenamiento

SAVA es un modelo de 25,5 millones de parametros basado en Mamba-2 con atencion de ventana deslizante XSA RoPE GQA, disenado para consumir audio en streaming. Cada trama de 40 ms produce simultaneamente una salida de actividad de voz y cuatro salidas de fin de turno en horizontes de 0, 200, 400 y 800 ms, lo que permite anticipar el cierre del turno del usuario antes de que termine de hablar.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de los datos ni si se aplicaron tecnicas de ajuste como RLHF o DPO. La conversion publicada por ArifiLabs es un proceso sin PyTorch que genera dos ficheros GGUF: uno en F16 sin perdida (correlacion 1.000000 respecto al modelo original) y otro en Q8_0 (correlacion 0,99998).

## Capacidades

- Deteccion de actividad de voz (VAD) en audio en streaming, evaluada cada 40 ms.
- Prediccion de fin de turno en cuatro horizontes temporales (0, 200, 400 y 800 ms), con cierre en vivo de 224 ms segun el autor.
- Control de borrador anticipado y revocable (eager-draft) integrado en el runtime, para no cortar pausas naturales a mitad de pensamiento.
- Ejecucion en CPU en un solo nucleo con AVX-512, sin VRAM de GPU.
- Integracion directa en el servidor de `llama-voice.cpp` mediante la opcion `--sava`, combinable con Silero-VAD y modelos STT en GGUF.
- Capacidad de discriminacion en entornos ruidosos (ventiladores, agua corriente, zumbidos), segun el autor.
- No dispone de generacion de texto, vision, tool calling ni capacidades multilingues: es exclusivamente un modelo de audio para VAD y fin de turno.

## Casos de uso

- Asistentes de voz en domotica: el modelo detecta actividad de voz y cierra el turno en 224 ms en entornos con ruido de fondo (ventiladores, electrodomesticos), evitando latencia artificial en la respuesta.
- Servidores de transcripcion en tiempo real: integrar SAVA como etapa previa a un modelo STT GGUF permite segmentar el audio por turnos de habla sin recurrir a VAD independiente ni a GPU.
- Sistemas de telefonia y VoIP: la prediccion de fin de turno en cuatro horizontes permite gestionar pausas naturales del usuario sin cortar la frase, algo critico en atención al cliente automatizada.
- Dispositivos embebidos y edge computing: con 26,4 MiB en Q8_0 y 0 MiB de VRAM, cabe en Raspberry Pi, mini-PC industriales o routers con CPU moderna, habilitando asistentes de voz locales sin nube.
- Pipeline de barge-in en llamadas full-duplex: combinado con un modelo como `Srota-Turn-GGUF`, SAVA puede identificar cuando el usuario interrumpe al asistente en una conversacion de dos canales.
- Prototipado de agentes de voz sin GPU: el runtime C++ permite arrancar un servidor de voz completo desde CPU, util para desarrollo y pruebas antes de escalar a produccion.
- Analitica de audio en lote: procesar horas de grabaciones para extraer segmentos activos de voz y estimar turnos de conversacion sin infraestructura de aceleracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor aporta metricas de runtime en CPU de un solo nucleo con AVX-512:

| Metrica | Valor |
|---|---|
| Latencia por trama (Q8_0) | 1,35-1,36 ms por trama de 40 ms |
| Factor de tiempo real (Q8_0) | 29,3x RT en CPU de 1 nucleo |
| Latencia por trama (F16) | 1,72 ms por trama de 40 ms |
| Correlacion respecto al original (Q8_0) | 0,99998 |
| Correlacion respecto al original (F16) | 1,000000 |
| Cierre de turno en vivo | 224 ms |
| Uso de VRAM | 0 MiB |

## Requisitos de hardware

- VRAM para inferencia: 0 MiB. Toda la ejecucion es en CPU.
- Memoria en RAM: en torno a 27,9 MiB con Q8_0 y 48,8 MiB con F16, segun cifras del autor.
- GPU recomendadas: ninguna; el modelo no requiere GPU. En un servidor con GPU puede compartir maquina con otros modelos.
- Compatible con CPU consumer: si, procesadores de escritorio y mini-PC con AVX-512; en CPUs sin AVX-512 el rendimiento sera inferior al reportado.
- Opciones de despliegue: `llama-voice.cpp` v0.7.3 (runtime nativo C++20, servidor y CLI), y descarga de ficheros GGUF mediante `llama-voice-cli --download sava`. No se menciona soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 1,36 ms por trama de 40 ms en un nucleo AVX-512, equivalente a 29,3x tiempo real; 11,4x mas rapido que PyTorch en 4 hilos, segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto/ventana | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SAVA-GGUF (ArifiLabs) | 25,5 M | VAD + fin de turno en 4 horizontes (40 ms) | ventana deslizante, streaming | Apache-2.0 (pesos) | HF: ArifiLabs/SAVA-GGUF |
| Silero-VAD-v5-GGUF | no disponible | VAD binario (1,2 MiB) | streaming | no disponible | GGUF en coleccion ArifiLabs |
| Srota-Turn-GGUF | no disponible | fin de turno en llamadas full-duplex (2 canales) | no disponible | no disponible | GGUF en coleccion ArifiLabs |
| inworld/sava (original) | 25,5 M | VAD + fin de turno (referencia en PyTorch) | streaming | Apache-2.0 | HF: inworld/sava |

El autor recomienda SAVA-GGUF para habitaciones domesticas ruidosas y cierre rapido de turno, Silero-VAD-v5-GGUF si solo se necesita una puerta de voz ligera sin fin de turno prosodico, y Srota-Turn-GGUF para scoring barge-in en dos canales.

## Limitaciones y advertencias

- Las cuantizaciones Q8_0 y Q5_0 (esta ultima mencionada en el aviso de deprecacion) quedaran obsoletas cuando se publique Sada; el repositorio pasara a ser archivo historico. Los usuarios de `llama-voice.cpp` v0.7.3 seguiran teniendo acceso a los ficheros.
- El modelo solo genera senales de VAD y fin de turno; no transcribe, no comprende idiomas ni genera texto. Los "idiomas soportados" figuran como no disponibles, ya que el modelo opera sobre la senal acustica.
- No hay datos de sesgos, benchmarks cuantitativos sobre datasets publicos ni evaluacion independiente del rendimiento del modelo mas alla del lại correccion en tareas de VAD.
- Riesgo de falsos positivos o negativos en entornos acusticos atipicos no descritos por el autor; no se detallan tasas de error.
- La licencia Apache-2.0 de los pesos permite uso comercial, pero el runtime y los scripts de Arifi Labs usan MITNC-1.0; conviene revisar las condiciones de esa licencia antes de distribuirlo en produccion.
- El autor proporciona ficheros sha256 (SHA256SUMS.txt) para verificar integridad; es recomendable comprobarlos antes de desplegar.
- No se ha documentado latencia en CPUs sin AVX-512 ni en plataformas ARM; el rendimiento real puede degradarse notablemente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ArifiLabs/SAVA-GGUF
- Modelo original: https://huggingface.co/inworld/sava
- Repositorio GitHub del modelo original: https://github.com/inworld-ai/sava
- Runtime `llama-voice.cpp` v0.7.3: https://github.com/ArifiLabs/llama-voice.cpp/releases/tag/v0.7.3
- Comparador de audio en vivo: https://arifilabs.com/llama-voice-cpp/benchmarks.html
- Space interactivo: https://huggingface.co/spaces/ArifiLabs/llama-voice-showcase
- Coleccion de modelos de voz GGUF: https://huggingface.co/collections/ArifiLabs/local-voice-ai-gguf-6b1a2267c1ca6f3c94fb4723
- Hub de producto: https://arifilabs.com/llama-voice-cpp/
