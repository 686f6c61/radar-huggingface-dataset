# ArifiLabs/Srota-Turn-GGUF

## Resumen

Srota-Turn-GGUF es la conversion a formato GGUF del modelo Suraj527/srota-turn, un clasificador neuronal de deteccion de fin de turno (end-of-turn) disenado para conversacion full-duplex en estereo. Lo desarrolla ArifiLabs a partir del modelo original de Suraj527, y su proposito es decidir en tiempo real si el usuario ha terminado de hablar o si solo esta haciendo una pausa, modelando conjuntamente el canal del microfono del usuario y el canal de reproduccion del asistente (audio de ida y vuelta).

El modelo resuelve el problema clasico de los sistemas de voz interactivos: distinguir entre "barge-in" (el usuario interrumpe al asistente) y "backchannel" (el usuario emite sonidos de asentimiento mientras el asistente habla), algo que los detectores de actividad vocal (VAD) de un solo canal no pueden hacer. Con 199.815.938 parametros, el modelo cuantizado ocupa tan solo 123,3 MiB en Q4_K y puede ejecutarse en CPU sin VRAM, lo que lo hace apto para despliegues locales y de baja latencia.

Su relevancia actual radica en que se integra en el runtime C++20 llama-voice.cpp (v0.7.3) y expone la deteccion de turno mediante los endpoints `/v1/realtime` y Wyoming EOS, con un coste de 8,35 ms por tick de 80 ms en Vulkan. El autor ha anunciado que este repositorio quedara como archivo historico cuando se publique el nuevo motor Sada, que usara pesos F16/F32 sin cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador neuronal de audio para deteccion de turno (detalles de capas no disponibles) |
| Parametros totales | 199.815.938 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa ticks de audio de 80 ms en streaming causal) |
| Tipos de cuantizacion | Q4_K, Q5_0, F16 (y referencia Q8_0 de 240 MiB) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (pesos); runtime y scripts de conversion MITNC-1.0 |
| Formato de pesos | GGUF (safetensors del modelo base no disponible en este repo) |

## Arquitectura y entrenamiento

El modelo base Suraj527/srota-turn es un modelo de pesos abiertos para turn-taking estereo full-duplex que modela de forma conjunta el canal del microfono del usuario y el canal de reproduccion de la IA. Segun la model card, alcanza un AUC de 0,894 en el benchmark Sesame TurnBench v2, donde se presenta como el modelo numero 1 de su categoria. No se dispone de detalles sobre el numero de capas, tipo de bloques (transformer, CNN o hibrido) ni composicion del dataset de entrenamiento en la informacion proporcionada.

La conversion a GGUF realizada por ArifiLabs incluye decodificacion causal en streaming con cache: el modelo procesa ventanas de 80 ms y emite una decision de fin de turno en 8,35 ms por tick en Vulkan o 22,2 ms por tick en CPU (3,6 veces mas rapido en CPU que versiones anteriores). Se ofrecen tres variantes: F16 sin cuantizar (381,7 MiB), Q5_0 (137,4 MiB) y Q4_K (123,3 MiB, recomendada por defecto). No se documenta si el modelo original se entreno con RLHF, DPO ni tecnicas de refinamiento similares.

## Capacidades

- Clasificacion de fin de turno (end-of-turn) en audio estereo con dos canales simultaneos (microfono del usuario y reproduccion del asistente).
- Distincion entre barge-in (interrupcion real del usuario) y backchannel (asentimiento o ruido de fondo).
- Procesamiento causal en streaming con ventanas de 80 ms y latencia de 8,35 ms por tick en GPU Vulkan.
- Ejecucion en CPU sin consumo de VRAM mediante el flag `--aux-cpu` (0 MiB de GPU).
- Integracion nativa con los endpoints `/v1/realtime` y Wyoming EOS del runtime llama-voice.cpp.
- No realiza generacion de texto, codigo ni razonamiento; es exclusivamente un clasificador de audio.

## Casos de uso

- **Atencion al cliente con voz full-duplex**: el modelo detecta cuando el usuario termina de hablar mientras el asistente sigue emitiendo audio, permitiendo interrupciones naturales sin cortes bruscos. Su baja latencia (8,35 ms/tick) evita sensacion de retardo en conversaciones telefonicas.
- **Asistentes de voz locales en CPU**: con `--aux-cpu` el modelo corre en 0 MiB de VRAM y 22,2 ms por tick en CPU, lo que permite desplegar deteccion de turno en Raspberry Pi o portatiles sin GPU junto a un STT como cohere-transcribe-2.0-nano.
- **Telefonia VoIP y call centers**: al analizar ambos canales (microfono y reproduccion) distingue interrupciones reales de asentimientos ("si", "ajá"), reduciendo falsos positivos de barge-in en llamadas con ruido de fondo.
- **Agentes conversacionales multi-paso**: integrado en `/v1/realtime`, el modelo alimenta la logica de turno de agentes que encadenan STT, LLM y TTS, decidiendo cuando ceder el turno al usuario en flujos de soporte tecnico o reservas.
- **Sistemas de dictado y transcripcion interactiva**: evita que el asistente responda antes de que el usuario acabe una frase larga con pausas, mejorando la precision de transcripciones en tiempo real.
- **Pruebas A/B de politicas de turno**: el comparador live de ArifiLabs permite evaluar este modelo frente a 25 alternativas con audio real, util para calibrar umbrales de EOT en produccion antes de desplegar.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Sesame TurnBench v2 (AUC) | 0,894 |
| Latencia por tick (Vulkan, Q4_K) | 8,35 ms / 80 ms |
| Latencia por tick (CPU, Q4_K) | 22,2 ms / 80 ms |
| Latencia verificada llama-voice.cpp v0.7.3 (GPU) | 8,0 ms/tick |
| Latencia verificada llama-voice.cpp v0.7.3 (CPU) | 22,2 ms/tick (3,6x mas rapido) |
| VRAM con `--aux-cpu` | 0 MiB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el modelo no es de generacion de texto.

## Requisitos de hardware

- VRAM estimada: 0 MiB en CPU con `--aux-cpu`; en GPU, Q4_K ocupa 123,3 MiB y Q8_0 240 MiB.
- GPU recomendadas: cualquier GPU con soporte Vulkan (no se especifican modelos concretos en la documentacion).
- Cabe en cualquier GPU de consumo e incluso en equipos sin GPU gracias al modo CPU.
- Opciones de despliegue: llama-voice.cpp v0.7.3 (CLI y servidor), con endpoints `/v1/realtime` y Wyoming EOS. No se menciona compatibilidad con vLLM, Ollama ni TGI.
- Latencia y throughput: 8,35 ms por tick de 80 ms en Vulkan; 22,2 ms por tick en CPU; 3,6 veces mas rapido en CPU que versiones previas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Srota-Turn-GGUF | 199,8 M | no disponible (ticks de 80 ms) | AUC 0,894 en TurnBench v2 | Apache-2.0 | GGUF en HF, runtime llama-voice.cpp |
| SAVA-GGUF | no disponible | no disponible | no disponible | no disponible | GGUF en HF, 26,4 MiB, VAD + EOT en CPU |
| Suraj527/srota-turn (original) | 199,8 M | no disponible | AUC 0,894 en TurnBench v2 | Apache-2.0 | Pesos originales en HF |

SAVA-GGUF es el modelo hermano de un solo canal (VAD + EOT rapido) recomendado para escenarios sin audio de reproduccion del asistente; Srota-Turn-GGUF es preferible cuando se dispone de ambos canales. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio tiene una nota de deprecacion: cuando se publique el motor Sada, los ficheros Q8_0 y Q5_0 quedaran obsoletos y este repo pasara a ser un archivo historico.
- Requiere audio estereo con dos canales separados (microfono y reproduccion); no funciona como VAD de un solo canal (para eso el autor recomienda SAVA-GGUF).
- No se documentan idiomas soportados ni sesgos conocidos; el rendimiento en idiomas distintos del entrenado es desconocido.
- Riesgo de alucinacion no aplicable al ser un clasificador, pero si existe riesgo de falsos positivos/negativos en la deteccion de EOT con ruido de fondo.
- La licencia Apache-2.0 cubre los pesos, pero el runtime llama-voice.cpp y los scripts de conversion usan MITNC-1.0, que conviene revisar antes de uso comercial.
- Los detalles de arquitectura interna y entrenamiento no estan disponibles, lo que limita la auditabilidad tecnica del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/ArifiLabs/Srota-Turn-GGUF
- Modelo original: https://huggingface.co/Suraj527/srota-turn
- Runtime llama-voice.cpp v0.7.3: https://github.com/ArifiLabs/llama-voice.cpp/releases/tag/v0.7.3
- Comparador live de audio: https://arifilabs.com/llama-voice-cpp/benchmarks.html
- Space interactivo: https://huggingface.co/spaces/ArifiLabs/llama-voice-showcase
- Coleccion de 26 GGUFs de voz: https://huggingface.co/collections/ArifiLabs/local-voice-ai-gguf-6b1a2267c1ca6f3c94fb4723
- Product hub: https://arifilabs.com/llama-voice-cpp/
