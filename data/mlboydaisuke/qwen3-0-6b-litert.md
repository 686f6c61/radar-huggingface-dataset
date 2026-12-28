# mlboydaisuke/Qwen3-0.6B-LiteRT

## Resumen

Qwen3-0.6B-LiteRT es una cuantizacion en 8 bits del modelo Qwen/Qwen3-0.6B, empaquetada en el formato `.litertlm` para su ejecucion con LiteRT-LM, el runtime de inferencia on-device de Google AI Edge. El modelo lo publica el usuario mlboydaisuke y deriva del modelo base de Qwen, con licencia Apache 2.0. Su proposito es ejecutar un LLM de 0,6 mil millones de parametros directamente en dispositivos moviles y ordenadores personales, sin depender de la nube.

El fichero emplea cuantizacion `dynamic_wi8_afp32` (pesos int8 con activaciones en punto flotante de 32 bits) y se ha validado con LiteRT-LM 0.21.0 en un Galaxy S26 (Snapdragon 8 Elite Gen 5), un Mac Studio con M4 Max y Linux en CPU. El autor reporta 74 tokens por segundo de generacion en el GPU del telefono y 359 tokens por segundo en el Mac, con una ventana de contexto de 4096 tokens (2048 en el telefono para este fichero).

Es relevante porque demuestra que un modelo de razonamiento con modo "thinking" puede correr a velocidad interactiva en hardware de consumo, y porque el autor publica tanto el procedimiento de exportacion con LiteRT Torch como las cifras de rendimiento comparadas con la version de litert-community.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3), no disponible el detalle de capas y dimensiones en la informacion proporcionada |
| Parametros totales | 0,6 mil millones (modelo base Qwen/Qwen3-0.6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens en el fichero (2048 en el telefono); el export se genero con `--cache_length=32768` |
| Tipos de cuantizacion | dynamic_wi8_afp32 (pesos int8, activaciones fp32); el repo de litert-community incluye tambien dynamic_wi4b32_afp32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); tamano del repo 0,6 GB |

## Arquitectura y entrenamiento

El modelo es una conversion del Qwen3-0.6B original, un transformer denso de la familia Qwen3. No se ha entrenado desde cero: el autor aplica cuantizacion post-entrenamiento con LiteRT Torch 0.11.1 mediante el comando `litert_torch.generative.export_hf` con la receta `dynamic_wi8_afp32`, longitudes de prefill de 128 y 1024, cache de 32768 y las opciones `--apply_gpu_composites=True`, `--externalize_weights=True` y `--bundle_litert_lm=True`.

Los metadatos de chat (plantilla de conversacion, tokens de parada y sampler) se toman del fichero `dynamic_wi4b32_afp32` de litert-community/Qwen3-0.6B y se inyectan mediante `LlmMetadataProto.pbtext`, que se incluye en el repositorio. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens vistos ni si hubo fases de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto en modo conversacional con plantilla de chat incluida en los metadatos.
- Modo de razonamiento con etiquetas think: el modelo piensa antes de responder; se puede desactivar con `--thinking false` para respuestas directas.
- Ejecucion on-device en GPU y CPU mediante LiteRT-LM (`--backend gpu` o `--backend cpu`).
- Razonamiento matematico basico, evaluado en GSM8K (171 aciertos de 300 en modo greedy sin thinking).
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Vision y audio: no disponibles; el pipeline es text-generation.

## Casos de uso

- Asistente conversacional offline en movil: el modelo corre en el GPU de un Snapdragon 8 Elite Gen 5 a 74 tokens por segundo con contexto de 2048 tokens, suficiente para un chatbot local sin conexion ni coste de API.
- Razonamiento matematico en el dispositivo: con el modo thinking activado puede resolver problemas aritmeticos de varios pasos; en GSM8K logra 171/300 en modo directo, y el modo thinking esta pensado para mejorar ese tipo de tareas.
- Prototipado rapido de aplicaciones LiteRT-LM: el comando `litert-lm run --from-huggingface-repo=...` permite probar el modelo en una linea, util para desarrolladores que evaluan el runtime de Google AI Edge antes de integrarlo en una app.
- Clasificacion y extraccion de texto en el borde: con 0,6 GB de peso y 74 tok/s en telefono, es viable procesar lotes de textos cortos (etiquetado, resumenes de una frase) localmente sin enviar datos a servidores.
- Generacion de codigo asistida en entornos sin red: el modelo base Qwen3 tiene capacidad de codigo; en un portatil con GPU integrada o en un Mac con M4 Max (359 tok/s) se puede usar como autocompletado o generador de fragmentos cortos.
- Evaluacion de cuantizacion y rendimiento: el repositorio documenta el pipeline de exportacion completo y las cifras de latencia frente a la version de litert-community, lo que lo convierte en referencia para comparar recetas de cuantizacion (wi8 frente a wi4) en LiteRT-LM.
- Demostraciones en ferias o entornos aislados: al no requerir red ni GPU dedicada, sirve para mostrar inferencia de LLM en un telefono o un portatil durante presentaciones.

## Benchmarks y rendimiento

Rendimiento de inferencia con LiteRT-LM 0.21.0 (medias de dos arranques, 24 de diciembre de 2026; prompt de 1355 tokens y respuesta de 128 en telefono, 1359 y 256 en Mac):

| Dispositivo | Fichero | Lectura de prompt (tok/s) | Respuesta (tok/s) |
|---|---|---:|---:|
| Galaxy S26 (Snapdragon 8 Elite Gen 5) | este fichero | 3.570 | 74 |
| Galaxy S26 (Snapdragon 8 Elite Gen 5) | litert-community Qwen3-0.6B.litertlm | 735 | 28 |
| Mac Studio (M4 Max) | este fichero | 8.860 | 359 |
| Mac Studio (M4 Max) | litert-community Qwen3-0.6B.litertlm | 2.940 | 144 |

Calidad en GSM8K (primeras 300 preguntas, CPU, decodificacion greedy, thinking desactivado):

| Modelo | Aciertos / 300 |
|---|---:|
| Este fichero (int8) | 171 |
| Qwen3-0.6B original en fp32 | 171 |
| litert-community Qwen3-0.6B.litertlm | 178 |

El propio autor advierte que 300 preguntas son pocas para concluir cual es mas preciso.

## Requisitos de hardware

- VRAM/RAM estimada: el fichero pesa aproximadamente 0,6 GB; en movil cabe holgadamente en la memoria compartida del SoC.
- GPU recomendadas: Snapdragon 8 Elite Gen 5 (validado en Galaxy S26), Apple M4 Max (validado en Mac Studio). No se han probado iPhones ni versiones antiguas de LiteRT-LM.
- GPU de consumo: no hay datos de RTX 4090 ni similares en la informacion proporcionada; el backend CPU esta validado en Linux y Mac.
- Opciones de despliegue: LiteRT-LM 0.21.0 (requiere Python 3.11 o superior) con `--backend gpu` o `--backend cpu`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 74 tok/s de generacion en Galaxy S26 y 359 tok/s en M4 Max; lectura de prompt de 3570 y 8860 tok/s respectivamente.
- Caveat de instalacion: LiteRT-LM anterior a 0.21.0 puede conservar descargas truncadas en `~/.litert-lm/cache/huggingface/`; si el modelo no carga, hay que borrar el fichero indicado en la linea `Using cached model:` y reintentar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K (300, greedy) | Licencia | Formato |
|---|---|---:|---:|---|---|
| Qwen3-0.6B-LiteRT (este) | 0,6B | 4096 (2048 en movil) | 171/300 | Apache 2.0 | .litertlm int8 |
| litert-community/Qwen3-0.6B | 0,6B | no disponible | 178/300 | Apache 2.0 | .litertlm (wi4b32_afp32) |
| Qwen/Qwen3-0.6B original | 0,6B | no disponible | 171/300 | Apache 2.0 | safetensors fp32 |

La ventaja de este fichero frente a la version de litert-community es la velocidad: 2,6 veces mas rapido en respuesta en telefono (74 frente a 28 tok/s) y 2,5 veces en Mac (359 frente a 144 tok/s), con calidad practicamente identica en GSM8K. La version de litert-community usa cuantizacion de 4 bits y obtiene 7 aciertos mas en la muestra de 300, diferencia que el autor considera no concluyente.

## Limitaciones y advertencias

- El modelo base tiene solo 0,6B de parametros: su razonamiento y conocimiento factual son limitados y el riesgo de alucinacion es alto en preguntas abiertas.
- La evaluacion publicada se limita a 300 preguntas de GSM8K; no hay datos de MMLU, HumanEval ni otros benchmarks.
- El contexto efectivo en telefono se reduce a 2048 tokens para este fichero, aunque el export se genero con cache de 32768.
- Solo se ha probado con LiteRT-LM 0.21.0 en Galaxy S26, Mac y Linux CPU; iPhones y versiones anteriores del runtime no estan validados.
- La version de LiteRT-LM anterior a 0.21.0 puede fallar al cargar por descargas truncadas en cache.
- Las apps que configuran `prefillPrefaceOnInit` deben proporcionar un mensaje de sistema o pueden fallar con `undefined value`.
- El autor indica que sigue ajustando el fichero para mejorar la velocidad, por lo que las cifras pueden cambiar en actualizaciones.
- No se dispone de informacion sobre idiomas soportados ni sobre sesgos especificos de esta conversion.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3-0.6B conserva su propia licencia, enlazada en la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mlboydaisuke/Qwen3-0.6B-LiteRT
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3-0.6B/blob/main/LICENSE
- Version de litert-community: https://huggingface.co/litert-community/Qwen3-0.6B
- LiteRT-LM (GitHub): https://github.com/google-ai-edge/LiteRT-LM
- LiteRT Torch (GitHub): https://github.com/google-ai-edge/litert-torch
