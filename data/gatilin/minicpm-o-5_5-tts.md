# gatilin/minicpm-o-5_5-tts

## Resumen

`gatilin/minicpm-o-5_5-tts` es un componente aislado del modelo multimodal MiniCPM-o 5.5 de OpenBMB, extraido por el usuario gatilin bajo el marco "VisionScope" como pieza independiente de generacion de voz (TTS). Concretamente, el repositorio contiene la totalidad de la rama de decodificacion de tokens de habla: los 198 tensores con prefijo `tts.` del checkpoint original, que suman 418.343.074 parametros almacenados en BF16 (0,8 GB en Safetensors).

El componente resuelve un problema muy concreto para quien quiere investigar o reutilizar el submodulo de voz de MiniCPM-o sin cargar el modelo completo: permite ejecutar en CPU y en FP32 el decodificador de tokens acusticos a partir de IDs de texto y estados ocultos del modelo de lenguaje. No es un TTS autonomo: no incluye el backbone de lenguaje, ni la gestion de sesiones full-duplex, ni el vocoder (que se distribuye por separado como assets `token2wav` en el repositorio de OpenBMB).

Su relevancia ahora es acotada y experimental: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y su licencia Apache 2.0 sobre una extraccion no oficial de un modelo de terceros exige revisar la procedencia antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador de habla Llama de 20 capas con tabla de condicionamiento de texto (248.144 entradas), tabla de audio (6.562 entradas), cabeza de salida con normalizacion de pesos y proyecciones de hablante y semantica |
| Parametros totales | 418.343.074 (198 tensores BF16, 836.709.020 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (depende del numero de pasos de prefijo de audio y de la secuencia de texto introducida) |
| Tipos de cuantizacion | BF16 en los pesos publicados; inferencia por defecto en FP32 sobre CPU |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (con wrapper Python local `component.py` y carga estricta de state dict) |

## Arquitectura y entrenamiento

El componente es un decodificador autoregresivo de tokens de habla basado en Llama con 20 capas, extraido del prefijo `tts.` del checkpoint `openbmb/MiniCPM-o-5_5` (revision `b2edea78`). Recibe dos entradas alineadas por paso temporal: IDs de texto en el rango [0, 248143] con forma [B, T] y estados ocultos del modelo de lenguaje con forma [B, T, 2048]. El wrapper anade internamente el EOS de texto y el BOS de audio, y devuelve logits de forma [B, A+1, 6562] cuando se le pasa un `audio_prefix` con teacher forcing de forma [B, A]; en cada llamada recalcula el contexto.

Un detalle relevante: la configuracion upstream desactiva el condicionamiento por hablante, de modo que el wrapper opera con texto mas estados de lenguaje proyectados y normalizados en L2. Esto implica que el componente no controla la identidad de la voz por si mismo. Tampoco se publican datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) en la informacion disponible; la model card solo documenta la extraccion y las pruebas de causalidad del prefijo y cuatro pasos greedy con IDs reales del tokenizador upstream y estados ocultos sinteticos.

## Capacidades

- Generacion de secuencias de tokens de habla (logits sobre un vocabulario de 6.562 entradas) condicionadas por texto y por estados ocultos de un LM de dimension 2048.
- Decodificacion autoregresiva con prefijo de audio forzado por profesor (teacher forcing), util para evaluar la rama TTS aislada.
- Causalidad de prefijo verificada en tests deterministas (`verify.py`).
- Soporte de procesamiento por lotes (dimension B en todas las entradas).
- No implementa el modelo de lenguaje, ni el estado de sesion full-duplex, ni la politica de muestreo upstream, ni la sintesis de forma de onda.
- No incluye tool calling, agentes, vision, audio de entrada ni capacidades multilingues declaradas.

## Casos de uso

- Investigacion de la rama TTS de MiniCPM-o: permite cargar solo los 198 tensores `tts.` y estudiar el comportamiento del decodificador de tokens acusticos sin descargar ni ejecutar el modelo completo, gracias a la carga estricta de state dict y a las pruebas deterministas incluidas.
- Evaluacion de causalidad y fidelidad de extraccion: los tests de `verify.py` y los ficheros `validation.json` e `input_test.json` permiten reproducir comprobaciones de causalidad de prefijo y de cuatro pasos greedy sobre IDs reales del tokenizador upstream.
- Auditoria de checkpoints: el repositorio publica SHA-256 de pesos, inventario de tensores (`tensors.json`), rangos HTTP (`ranges.json`) y manifiesto de checksums, lo que facilita verificar la integridad de una extraccion parcial de un modelo grande.
- Prototipado de tuberias de habla en CPU: al ejecutarse por defecto en FP32 sobre CPU con un wrapper Python minimo, sirve para validar interfaces de entrada (IDs de texto y estados de 2048 dimensiones) antes de integrarse con un backbone de lenguaje real.
- Analisis de vocabulario acustico: la tabla de audio de 6.562 entradas y la tabla de condicionamiento de texto de 248.144 entradas permiten estudiar la cobertura del espacio de tokens de habla del modelo original.
- Referencia para reimplementaciones: el codigo adapta `modeling_minicpmo.py` de OpenBMB a una carga independiente, por lo que sirve como base para portar la rama TTS a otros frameworks de inferencia, siempre que se aporte el vocoder `token2wav` por separado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los estados ocultos usados en las pruebas son sinteticos y que no se implica ninguna afirmacion sobre calidad de voz.

## Requisitos de hardware

- VRAM estimada: el peso en BF16 ocupa 0,8 GB (836.709.020 bytes); en FP32, aproximadamente 1,6 GB. La memoria adicional depende de la longitud de secuencia de texto y de prefijo de audio.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU con 2 GB o mas de VRAM es suficiente, incluidas GTX 1650, RTX 3050, RTX 4060 y superiores.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna de consumo, y tambien en CPU (configuracion por defecto del wrapper, FP32).
- Opciones de despliegue: el repositorio proporciona un punto de entrada Python local (`component.load_model`) con carga estricta de state dict; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI. La model card indica usar la version de Transformers fijada en `requirements.txt`.
- Latencia y throughput: no disponibles. El componente no sintetiza audio, por lo que las metricas de tiempo real dependen del LM y del vocoder externos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| gatilin/minicpm-o-5_5-tts | 418.343.074 (solo rama TTS) | no disponible | Apache 2.0 | Hugging Face, 0 descargas | Extraccion no oficial de la rama `tts.` de MiniCPM-o 5.5 |
| openbmb/MiniCPM-o-5_5 | no disponible en la informacion | no disponible | Apache 2.0 | Hugging Face (upstream) | Modelo completo multimodal con LM, rama de voz y sesion full-duplex |
| openbmb token2wav causal vocoder | no disponible | no disponible | Apache 2.0 (segun repo upstream) | Assets de Hugging Face | Vocoder necesario para convertir tokens en forma de onda |

No se dispone de datos de benchmarks ni de otros componentes TTS comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El componente no es un TTS utilizable de extremo a extremo: falta el modelo de lenguaje, la politica de muestreo upstream, el estado de sesion full-duplex y el vocoder `token2wav`, que se distribuye aparte.
- La configuracion upstream desactiva el condicionamiento por hablante, por lo que no hay control de identidad vocal en el wrapper.
- Las pruebas publicadas usan estados ocultos sinteticos; no hay evaluacion de calidad de habla.
- Es una extraccion no oficial ("VisionScope") realizada por un tercero; aunque la licencia declarada es Apache 2.0 y se cita el copyright de OpenBMB, conviene revisar la procedencia y los checksums antes de uso comercial o en produccion.
- La extraccion no descarga ni rehashea los shards completos del upstream: solo se reconstruyeron cabeceras y offsets de Safetensors, lo que limita la garantia de integridad al ambito documentado en `manifest.json`.
- Sesgos conocidos: no disponibles; al no incluir el LM, los sesgos del componente dependen de los estados ocultos que se le inyecten.
- Riesgo de alucinacion en el sentido habitual de generacion de texto: no aplica directamente, pero los logits de tokens de habla pueden degradarse si los estados de lenguaje no provienen del LM original.
- Idiomas soportados: no disponibles; no se declara cobertura multilingue.
- No se documenta soporte para aceleradores de inferencia de alto rendimiento (vLLM, TGI) ni formatos cuantizados (GGUF, AWQ, GPTQ).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/gatilin/minicpm-o-5_5-tts
- Checkpoint upstream: https://huggingface.co/openbmb/MiniCPM-o-5_5/tree/b2edea784972888c43d42ce5c76d97ea5814d4b9
- Implementacion fuente upstream: https://huggingface.co/openbmb/MiniCPM-o-5_5/blob/b2edea784972888c43d42ce5c76d97ea5814d4b9/modeling_minicpmo.py
- Assets del vocoder token2wav: https://huggingface.co/openbmb/MiniCPM-o-5_5/tree/b2edea784972888c43d42ce5c76d97ea5814d4b9/assets/token2wav_causal_vocoder
- Ficheros de verificacion del repositorio: `validation.json`, `input_test.json`, `extraction.json`, `tensors.json`, `ranges.json`, `manifest.json`, `verify.py`, `requirements.txt` (en la raiz del repositorio)
