# EryriLabs/pocket-tts-cymraeg

## Resumen

Pocket TTS Cymraeg es un modelo de sintesis de voz (text-to-speech) en galés (cymraeg) desarrollado por EryriLabs, entrenado desde cero sobre 173 horas de voz galesa con licencia abierta. Según sus autores, es el primer TTS en galés capaz de hablar con una voz personalizada a partir de unos segundos de audio de referencia, ejecutándose localmente en CPU. El modelo combina un FlowLM propio de 316 millones de parámetros (24 capas, d_model 1024) con el códec Mimi congelado de Kyutai (20 millones), para un total de 336 millones de parámetros en float32 (1,34 GB en pesos).

La relevancia del modelo radica en su enfoque de comunidad: pesos entrenados íntegramente en galés (sin pesos de idioma de Kyutai), tokenizador SentencePiece BPE propio de 4.000 piezas entrenado en texto galés, y soporte de inferencia en CPU a velocidad superior al tiempo real (RTF de 0,31–0,71 según hilos y cuantización). Es una pieza útil para desarrolladores que necesiten TTS galés local, con clonación de voz ligera y sin depender de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FlowLM (transformer de 24 capas, d_model 1024) + códec Mimi congelado |
| Parametros totales | 336.068.290 (316,0 M FlowLM + 20,0 M Mimi) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | float32, int8 (cuantización dinámica vía `quantize=True` o `apply_dynamic_int8`) |
| Idiomas soportados | galés (cy) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (float32) y GGUF (build separado para `llama-tts`) |

## Arquitectura y entrenamiento

El modelo sigue la receta de Pocket TTS de Kyutai: un FlowLM autorregresivo de 24 capas con dimensión de modelo 1024 (316.013.953 parámetros), entrenado desde una inicialización gaussiana, acoplado a un códec neuronal Mimi congelado de 20.054.337 parámetros propiedad de Kyutai (CC-BY-4.0). El FlowLM genera latentes que Mimi decodifica a audio PCM mono a 24 kHz. El tokenizador es un SentencePiece BPE propio de 4.000 piezas entrenado sobre texto galés.

El entrenamiento se realizó desde cero en galés sobre 173 horas de voz con licencia abierta; no se emplearon pesos de idioma de Kyutai, solo la receta de entrenamiento y el códec congelado. No hay información disponible sobre composición del dataset, número de tokens de entrenamiento ni sobre si se aplicaron RLHF o DPO. La condicionalidad de voz se realiza mediante un audio de referencia de pocos segundos, codificado por el encoder de Mimi.

## Capacidades

- Generacion de voz en gales (cymraeg) a 24 kHz mono.
- Clonacion de voz ligera: condicionamiento con pocos segundos de audio de referencia PCM.
- Inferencia local en CPU, con streaming de audio por fragmentos mediante `generate_audio_stream`.
- Cuantizacion int8 dinamica para reducir memoria residente y latencia.
- Control de temperatura mediante configuracion (valor por defecto 0.3 en el checkpoint).
- No se ha documentado soporte de tool calling, agentes, vision ni audio de entrada mas alla del prompt de voz.

## Casos de uso

- Accesibilidad y lectura de pantalla en gales: generacion de voz local en CPU con RTF inferior a 1,0, lo que permite leer texto en tiempo real en equipos sin GPU.
- Contenidos educativos en gales: sintesis de locuciones para cursos, audiolibros y materiales escolares usando voces personalizadas a partir de un audio de referencia.
- Sistemas de aviso en espacios publicos: anuncios de megafonia en galés generados y emitidos en stream para minimizar la latencia en el arranque de la frase.
- Prototipado de productos de voz en galés sin infraestructura de GPU: el modelo cabe en CPU y emplea unos 1,4 GB de RSS tras carga en int8, lo que facilita su despliegue en servidores modestos.
- Investigacion lingueistica y de TTS: banco de pruebas para experimentos en galés con un modelo entrenado desde cero y tokenizador propio, con un protocolo de evaluacion (gate de voicing y ASR `techiaith/whisper-large-ft-cy-en`) documentado.
- Integracion en demo web o asistente local: mediante el Space de demostracion o el build GGUF para `llama-tts`, para pruebas de concepto de asistentes conversacionales en galés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, dado que es un modelo TTS y no de texto. El autor publica mediciones de rendimiento de inferencia en CPU (Intel Core i9-13900K, torch 2.13.0, motor FBGEMM) y evaluaciones de fidelidad mediante WER:

| Variante | Hilos | RTF mediano | Primer audio | RSS tras carga |
|---|---:|---:|---:|---:|
| float32 | 1 | 0,71 | 0,23 s | 2.019 MB |
| float32 | 8 | 0,48 | 0,10 s | 2.020 MB |
| int8 | 1 | 0,40 | 0,10 s | 1.388 MB |
| int8 | 8 | 0,31 | 0,06 s | 1.462 MB |

Medicion de fidelidad con el ASR `techiaith/whisper-large-ft-cy-en` (revision `014eacd4`): WER mediano de 0,050 y 0,000 para float32 a 1 y 8 hilos, y 0,182 y 0,091 para int8, frente a una dispersion entre muestras de aproximadamente 0,13 dentro de una misma celda. El autor lo describe como paridad, no como prueba de igualdad. El pico de memoria durante la carga es de unos 3,3 GB en todas las variantes.

## Requisitos de hardware

- Memoria: 1,34 GB de pesos en float32; RSS tras carga de 2.019 MB (float32) o 1.388–1.462 MB (int8). Pico de memoria durante la carga de unos 3,3 GB.
- CPU: funciona en CPU sin GPU; medido en un Intel Core i9-13900K con RTF de 0,31 a 0,71. Con una sola hebra ya es mas rapido que el tiempo real.
- GPU: no se ha documentado soporte ni requisitos de GPU en la informacion disponible.
- Despliegue: paquete `pocket-tts==3.0.2` (libreria `pocket-tts`), carga desde Hugging Face con `hf://` o desde copia local con `config.relative.yaml`; existe build GGUF para `llama-tts` en el repositorio `EryriLabs/pocket-tts-GGUF`.
- Ajustes importantes: `pocket_tts` fija `torch.set_num_threads(1)` al importarse; hay que llamar a `torch.set_num_threads(n)` tras el import para aprovechar varios nucleos.
- bfloat16 no funciona en CPU en `pocket_tts` sin parchear (fallos al mezclar FlowLM en bf16 con latentes float32 de Mimi y con el encoder de Mimi).

## Comparativa con modelos similares

No dispongo de datos de modelos comparables en la informacion proporcionada (no se indican alternativas de TTS en galés ni sus metricas). Se puede señalar unicamente la relacion de dependencia con la tecnica de Kyutai:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Pocket TTS Cymraeg (EryriLabs) | 336 M (torre + codec) | no disponible | RTF 0,31–0,71 en CPU; WER mediano 0,000–0,182 (según variante) | CC-BY-4.0 | Hugging Face y GGUF |
| Modelos de idioma de Kyutai (referencia de la receta) | no disponible | no disponible | no disponible | no disponible | no disponible en la informacion facilitada |

## Limitaciones y advertencias

- Alrededor del 40% de las generaciones no superan el "voicing gate" (en el conjunto de 40 frases, 73 de 120 muestras fueron puntuables; 39% no), y el problema afecta sobre todo a frases largas.
- La temperatura por defecto del checkpoint es 0,3, distinta de la del paquete; hay que tenerlo en cuenta para reproducir resultados.
- La API de inferencia no aplica classifier-free guidance: las cifras medidas con `cfg_coef=2.0` en el codigo de entrenamiento no son comparables con las de `generate_audio`.
- Riesgo de alucinacion o artefactos de voz en generaciones largas; el WER bajo se calcula solo sobre las muestras que superan el filtro.
- El audio de referencia debe ser WAV PCM; un float32 o un mp3 provoca `wave.Error: unknown format: 3`.
- bfloat16 no es compatible en CPU con la implementacion actual.
- El modelo solo cubre galés (cy); no se documentan otros idiomas.
- Licencia CC-BY-4.0: permite uso comercial con atribucion; además debe respetarse la licencia CC-BY-4.0 del códec Mimi de Kyutai incluido.
- Se trata de un modelo de community con 0 descargas y 0 likes en el momento de la ficha; el autor advierte que la evaluacion (6 prompts, 3 muestras) es una comprobacion rapida y no una prueba de equivalencia.

## Enlaces

- Hugging Face: https://huggingface.co/EryriLabs/pocket-tts-cymraeg
- Demo en navegador (Space): https://huggingface.co/spaces/EryriLabs/pocket-tts-cymraeg-demo
- Build GGUF para `llama-tts`: https://huggingface.co/EryriLabs/pocket-tts-GGUF
- Paper referenciado en los tags: arxiv:2509.06926 (https://arxiv.org/abs/2509.06926)
- ASR de evaluacion: https://huggingface.co/techiaith/whisper-large-ft-cy-en (revision 014eacd4)
