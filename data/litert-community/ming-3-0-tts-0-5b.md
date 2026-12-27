# litert-community/Ming-3.0-tts-0.5B

## Resumen

Ming-3.0-tts-0.5B en LiteRT es la version convertida a grafos LiteRT/TFLite del modelo de sintesis de voz inclusionAI/Ming-3.0-tts-0.5B, publicada por la comunidad litert-community. El objetivo es ejecutar texto-a-voz de forma totalmente local en dispositivos Android, sin conexion de red, generando audio a 44,1 kHz mediante la API CompiledModel de LiteRT.

El paquete divide el modelo en cinco grafos (language model, flow head, aggregator, stop head y decoder) que se reparten entre GPU y NPU segun el dispositivo. El componente de lenguaje es Qwen2.5-0.5B de 24 capas y el decoder es un transformer causal de 24 capas que convierte 16 latentes en un espectro ISTFT. La cuantizacion es float16 para pesos con entradas y salidas float32.

Es relevante porque demuestra inferencia de TTS neuronal de calidad en movil con latencias de tiempo real cercanas (factor 0,93 en un Galaxy S26 con la colocacion por defecto y 1,35 con todos los grafos en NPU), lo que abre casos de uso de asistencia por voz sin nube y con privacidad de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS por latentes: language model Qwen2.5-0.5B (24 capas) + flow head (matcheo/ODE con 10 pasos de solver y classifier-free guidance) + aggregator + stop head + decoder transformer causal de 24 capas sobre 16 latentes por llamada |
| Parametros totales | 0,5B (segun nombre del modelo; desglose por grafo no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el language model procesa un prefill de 64 filas de prompt y despues una fila por paso; KV cache por capa) |
| Tipos de cuantizacion | Pesos en float16, activaciones en float32; variantes de grafo con normalizacion distinta (`lm2_epsdiv_*`) para NPU |
| Idiomas soportados | Ingles, chino, japones, coreano, aleman, frances, espanol |
| Licencia | MIT |
| Formato de pesos | LiteRT/TFLite (`.tflite`), repo de 3,6 GB; modelo base original en PyTorch en inclusionAI/Ming-3.0-tts-0.5B |

## Arquitectura y entrenamiento

Ming-3.0-tts genera el audio un latente de 64 numeros cada vez, donde cada latente representa 80 ms de audio. Para cada latente, el language model (Qwen2.5-0.5B, 24 capas) recibe una fila de entrada y devuelve un estado oculto; el flow head convierte ese estado, el latente anterior y ruido gaussiano en el siguiente latente mediante 10 pasos de solver con classifier-free guidance; el aggregator convierte el latente en la siguiente fila de entrada; una cabecera de parada sobre el estado oculto cierra la frase; y el decoder, un transformer causal de 24 capas, transforma 16 latentes por llamada en un espectro ISTFT que el host convierte en audio a 44,1 kHz.

La conversion a LiteRT se realizo con litert-torch y reparte la carga de computo entre aceleradores: por defecto el language model y el aggregator en GPU en precision FP32, el flow head en NPU Qualcomm (compilado en el dispositivo) y el decoder en GPU; existe una variante de colocacion "faster placement" que ejecuta todos los grafos en NPU a menor precision. El host mantiene el tokenizador, el prompt, la tabla de embeddings, las tablas RoPE, las mascaras de atencion, las dos KV caches, la decision de parada, el ruido y el ISTFT. No se dispone de datos de entrenamiento, numero de tokens del dataset ni proceso de RLHF/DPO del modelo base en la informacion proporcionada.

## Capacidades

- Sintesis de voz (text-to-speech) en castellano, ingles, chino, japones, coreano, aleman y frances.
- Generacion de audio a 44,1 kHz directamente en el dispositivo Android.
- Inferencia totalmente offline, sin red, mediante la API CompiledModel de LiteRT.
- Ejecucion acelerada por hardware repartiendo grafos entre GPU y NPU.
- Control de parada por cabecera dedicada (stop head) y streaming por latentes de 80 ms.
- No se describe soporte de tool calling, agentes ni capacidades de vision en la informacion disponible.
- No se describe soporte de clonacion de voz ni control de emocion/prosodia en la informacion disponible.

## Casos de uso

- Lectura en voz alta de notificaciones y contenidos en apps Android: el modelo cabe en un movil moderno y genera audio local a 44,1 kHz sin enviar texto a servicios externos, lo que mantiene la privacidad del contenido leido.
- Asistentes de accesibilidad: para usuarios con discapacidad visual, integrar el modelo con TalkBack o lectores de pantalla permite sintetizar texto sin latencia de red y sin depender de conectividad.
- Navegacion y conduccion: avisos de giro y alertas de trafico generados en el dispositivo, con un primer fragmento de audio tras 1,10-1,87 s segun la colocacion, adecuado para respuestas breves.
- Aprendizaje de idiomas sin conexion: practicar pronunciacion en castellano, ingles, japones, coreano, aleman o frances con audio generado localmente en el propio telefono.
- Posicionamiento y marketing in-app: anuncios o guias de producto leidos en voz alta con multiples voces e idiomas, con la licencia MIT permitiendo su integracion en aplicaciones comerciales.
- Aplicaciones offline en entornos sin cobertura (montanismo, aviacion, campo): sintesis de instrucciones predefinidas en el propio dispositivo sin necesidad de servidor.
- Prototipado de TTS con LiteRT: usar el paquete como referencia para medir rendimiento de inferencia neuronal en movil y comparar con el modelo PyTorch original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible. Si se documentan metricas de rendimiento de despliegue en movil:

| Metrica | Galaxy S26 (Snapdragon SM8850, 12 GB) | Galaxy S26 (todos los grafos en NPU) |
|---|---|---|
| Factor de tiempo real (audio / tiempo de generacion) | 0,93 (0,928 / 0,931 / 0,917) | 1,35 |
| Primer audio (desde la entrada de texto) | 1,87 s | 1,10 s |
| Frame de 80 ms (LM + flow + aggregator) | 78 ms (LM 31 + flow 37 + aggregator 10) | No disponible |
| Llamada al decoder (16 latentes) | 111 ms | No disponible |
| Underruns de reproduccion | 6 de 6 | No disponible |

Otras medidas: en la demo de 57 palabras el primer fragmento aparece a 1,31 s y se generan 17,0 s de habla en 14,7 s. El prefill del prompt consumio 386-396 ms del tiempo hasta el primer audio. La primera compilacion del grafo de flow para NPU tarda 49-63 s (pico de 1,6 GiB) y la forma compilada (213 MB) se carga en 0,35 s despues. Los grafos de GPU cargan en 5,3 s, 1,5 s y 4,4 s. La memoria pico de la app (VmHWM) fue de 4,6 GB. Las mediciones se realizaron en un Galaxy S26 con LiteRT 2.2.0 y fecha 2026-10-27; en Pixel 8a (Tensor G3) no hay NPU Qualcomm y la ejecucion se detuvo.

## Requisitos de hardware

- VRAM/RAM: pico de 4,6 GB (VmHWM) en Galaxy S26 con 12 GB de RAM; la compilacion del flow en NPU alcanza 1,6 GiB. El repositorio de pesos ocupa 3,6 GB.
- GPU recomendada: hardware Android con GPU compatible con LiteRT (Snapdragon en Galaxy S26). No se mencionan GPUs de escritorio ni A100/H100 porque es un paquete para movil.
- NPU: se recomienda NPU Qualcomm para el flow head; en Pixel 8a (Tensor G3, Mali-G715) el flow se mueve a GPU porque no hay NPU Qualcomm y la ejecucion no completo la prueba de velocidad.
- Si cabe en GPU de consumo: si, en telefono con Snapdragon SM8850 y 12 GB de RAM. No se evalua en GPUs de escritorio en la informacion proporcionada.
- Opciones de despliegue: LiteRT / TFLite en Android mediante la API CompiledModel; el sample app incluido controla la asignacion de grafos. No se describe soporte para vLLM, llama.cpp, Ollama ni TGI (son paquetes para servidor, no para este despliegue movil).
- Latencia y throughput: primer audio en 1,10-1,87 s; frame de 80 ms en 78 ms; factor de tiempo real entre 0,93 y 1,35 segun la colocacion.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Contexto/capacidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ming-3.0-tts-0.5B (litert-community) | 0,5B | TTS por latentes en LiteRT para Android (GPU + NPU) | 7 idiomas (en, zh, ja, ko, de, fr, es), 44,1 kHz, offline | MIT | HF litert-community/Ming-3.0-tts-0.5B |
| inclusionAI/Ming-3.0-tts-0.5B | 0,5B | TTS PyTorch original (referencia) | Los mismos 7 idiomas; sin reparto GPU/NPU de LiteRT | MIT | HF inclusionAI/Ming-3.0-tts-0.5B |
| Alternativas TTS open source de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada para construir una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Riesgo de alucinacion en el texto sintetizado: puede pronunciar mal, omitir o repetir fragmentos del texto de entrada, aunque en TTS el riesgo es menor que en modelos generativos de texto.
- Sesgos de voz: no se documentan caracteristicas de la voz generada ni rangos de hablante en la informacion disponible.
- Contexto limite: el language model opera con un prefill de 64 filas de prompt; frases muy largas pueden requerir segmentacion por parte del host.
- Rendimiento: en Galaxy S26 el modelo genera ligeramente mas lento que reproduce (0,93), lo que produce 6 underruns por frase en la configuracion por defecto; se recomienda la colocacion en NPU (1,35) para streaming sin cortes.
- Dispositivos: la ejecucion en Pixel 8a (Tensor G3) no completo la prueba, ya que no hay NPU Qualcomm y el flow se mueve a GPU. No se garantiza el rendimiento en todos los Android.
- Memoria: el consume de VmHWM (4,6 GB) y la compilacion NPU (1,6 GiB) pueden ser problemáticos en dispositivos con 8 GB o menos.
- Restricciones de licencia: la licencia MIT permite uso comercial, pero debe revisarse la licencia del modelo base inclusionAI/Ming-3.0-tts-0.5B para confirmar condiciones adicionales.
- Calidad de audio: la salida se genera en float16 y se recomienda verificar contra el modelo PyTorch original; la informacion disponible muestra correlaciones de 1.000000 en algunas pruebas, pero no se documenta evaluacion perceptual MOS.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litert-community/Ming-3.0-tts-0.5B
- Modelo base original: https://huggingface.co/inclusionAI/Ming-3.0-tts-0.5B
- Demo en video: https://huggingface.co/litert-community/Ming-3.0-tts-0.5B/resolve/main/assets/demo.mp4
- Contrato de entradas/salidas: https://huggingface.co/litert-community/Ming-3.0-tts-0.5B/resolve/main/contract.json
- Libreria LiteRT: no se proporciona URL en la documentacion disponible; busqueda recomendada en la web oficial de Google AI Edge
- Documentacion de LiteRT / CompiledModel: no se proporciona URL en la informacion disponible
- Paper tecnico del modelo Ming-3.0-tts: no se proporciona URL en la informacion disponible
