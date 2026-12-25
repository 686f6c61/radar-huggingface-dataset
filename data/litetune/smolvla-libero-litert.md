# litetune/smolvla-libero-litert

## Resumen

SmolVLA LIBERO for LiteRT es la conversión a LiteRT (formato TFLite) del modelo `lerobot/smolvla_libero` de LeRobot, una política Vision-Language-Action (VLA) basada en SmolVLA y ajustada al benchmark de robótica LIBERO. La conversión la firma litetune y empaqueta todo el muestreador de acciones de SmolVLA (pasada de prefijo, caché key/value y cada paso de flow-matching) en un único grafo con firma `serving_default`, en cuatro precisiones distintas.

El modelo resuelve el problema de llevar una política VLA de manipulación robótica a dispositivos sin necesidad de un entorno de inferencia PyTorch completo: recibe dos imágenes de cámara de 512×512, una máscara de cámara, tokens de instrucción en lenguaje natural (padded a 48), el estado del robot (padded a 32) y ruido de arranque del flow-matching, y devuelve un chunk de 50 acciones normalizadas, donde las 7 primeras columnas corresponden a la acción a desnormalizar.

Es relevante ahora porque demuestra que una política VLA puede ejecutarse en CPU x86-64 y en la GPU Metal de un Mac con pérdida de éxito prácticamente nula frente a la política float de referencia, y porque la variante int4 reduce el grafo a unos 283 MB, abriendo la puerta a despliegue on-device en edge y robótica embebida.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (SmolVLA) con flow-matching; grafo LiteRT único (prefijo + KV cache + pasos de flow-matching) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (tokens de instrucción padded a 48) |
| Tipos de cuantizacion | fp32, fp16 (`weight_only_wf16_fc_afp32`), int8 (`dynamic_wi8_flat16_afp32`), int4 (`dynamic_wi4b32_fb8_emb8_afp32` con GPTQ y escalas ajustadas en GPU) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | TFLite (`model.tflite`) dentro de carpetas `fp32/`, `fp16/`, `int8/`, `int4/`; incluye ficheros de pre/post-procesado y `convert.json` |

## Arquitectura y entrenamiento

La arquitectura es SmolVLA, una política VLA de LeRobot ajustada sobre LIBERO, con muestreo de acciones mediante flow-matching. El grafo exportado a LiteRT integra la pasada de prefijo, la caché key/value y todos los pasos de flow-matching en un solo grafo, con firma `serving_default`. El tokenizador asociado a las instrucciones de lenguaje es `HuggingFaceTB/SmolVLM2-500M-Video-Instruct`.

El entrenamiento original corresponde al modelo base `lerobot/smolvla_libero`; no se especifican en la información disponible detalles sobre volumen de tokens, composición del dataset, ni si hubo RLHF o DPO. La conversión realizada por litetune aplica recetas de cuantización diferenciadas: weight-only fp16, int8 dinámico y, para int4, una cuantización GPTQ con escalas ajustadas en GPU. Cada carpeta incluye un `convert.json` con la interfaz del grafo, las reglas aplicadas, la paridad frente a la política PyTorch, una auditoría de dtypes, las versiones de toolchain y el sha256 de cada fichero.

## Capacidades

- Generación de acciones robóticas en chunks de 50 pasos a partir de instrucciones en lenguaje natural y observaciones de cámara.
- Política VLA de manipulación: consume dos cámaras RGB de 512×512, máscara de cámara, estado del robot y tokens de instrucción.
- Flow-matching para el muestreo de trayectorias de acción (incluye modelo de ruido de arranque como entrada).
- Comportamiento validado en las cuatro suites del benchmark LIBERO.
- Ejecución on-device en CPU x86-64 y aceleración Metal GPU en Apple Silicon para fp32, fp16 e int8; int4 ejecuta totalmente acelerado en Metal GPU.
- No hay soporte descrito de tool calling, agentes autónomos ni capacidades multimodales adicionales (audio, vision general): el modelo está enfocado exclusivamente a la política robótica.

## Casos de uso

- Control de robot manipulador en laboratorio con LIBERO: como sustituto directo de la política PyTorch original, ejecutando el loop de evaluación de LeRobot con el grafo TFLite a través del `Interpreter` de `ai_edge_litert`.
- Despliegue en estación de trabajo x86-64 sin GPU: las variantes fp32, fp16 e int8 corren en CPU x86-64 con pérdida de éxito no significativa frente a la referencia.
- Inferencia acelerada en Apple Silicon: uso de los grafos fp16/int8/int4 en la GPU Metal de un Mac para reducir latencia sin reescribir el pipeline.
- Robótica embebida en hardware con memoria limitada: el fichero int4 (unos 283 MB) permite desplegar la política en placas edge con recursos reducidos.
- Evaluación de conversión y paridad: empleo de `convert.json` y de `litetune verify` para auditar dtypes, reglas de cuantización y paridad numérica frente a la política float.
- Investigación reproducible en robótica: comparación controlada de precisiones (fp32 frente a fp16/int8/int4) midiendo éxito en LIBERO con el mismo protocolo.
- Integración en pipelines CI de robótica: validación automática de conversiones frente al modelo base y comprobación de sha256 de los artefactos.

## Benchmarks y rendimiento

| Precisión | Task success en LIBERO (400 episodios por lado, 4 suites, CPU x86-64) | Referencia float en torch |
|---|---|---|
| fp32 | 0.8175 | 0.8200 |
| fp16 | 0.8375 | 0.8200 |
| int8 | 0.8025 | 0.8200 |

No se ha encontrado coste de conversión resuelto para fp32, fp16 ni int8 según las mediciones publicadas. Para int4 se indica que el fichero ajustado está más cerca de las acciones de la política float en 127 frames held-out que el fichero de desarrollo de la misma receta, que obtuvo 0.8425 en LIBERO frente a una referencia de 0.8350 (coste sin resolver). No hay resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks de lenguaje o matemáticas: el modelo no es de texto generalista.

## Requisitos de hardware

- VRAM/RAM estimada por precisión según el tamaño de `model.tflite`: fp32 ~1,58 GB, fp16 ~890 MB, int8 ~437 MB, int4 ~283 MB. Hay que sumar el overhead del runtime LiteRT y de las entradas/salidas del grafo.
- CPU x86-64: validado como plataforma de ejecución para fp32, fp16 e int8 en el protocolo de 400 episodios por lado del benchmark LIBERO.
- Apple Silicon: fp32, fp16 e int8 se ejecutan en CPU y acelerados en Metal GPU (medido en un Mac con M5 Pro); int4 se ejecuta totalmente acelerado en Metal GPU.
- GPU dedicada (A100, H100, RTX 4090): no se reporta soporte ni mediciones específicas para estas tarjetas en el material disponible; el formato LiteRT está orientado a edge y dispositivos móviles.
- Opciones de despliegue: `ai_edge_litert.interpreter.Interpreter` con `get_signature_runner("serving_default")`, más verificación con `litetune verify` integrado en el loop de LIBERO de LeRobot. vLLM, llama.cpp, Ollama o TGI no están soportados: no son runtimes de LiteRT.
- Latencia y throughput: no se reportan cifras concretas más allá de la ejecución acelerada en Metal GPU y en CPU x86-64.

## Comparativa con modelos similares

| Modelo | Formato | Precisión | Tamaño de pesos | Licencia | Notas |
|---|---|---|---|---|---|
| litetune/smolvla-libero-litert (este) | TFLite/LiteRT | fp32, fp16, int8, int4 | 1,58 GB / 890 MB / 437 MB / 283 MB | Apache 2.0 | Grafo único de todo el sampler; validado en LIBERO |
| lerobot/smolvla_libero | PyTorch | float | no disponible | Apache 2.0 | Política float de referencia (task success 0.8200 en LIBERO) |
| Otros SmolVLA convertidos a LiteRT | TFLite | no disponible | no disponible | no disponible | no disponible en la información proporcionada |

## Limitaciones y advertencias

- Es un modelo de política robótica entrenado sobre LIBERO, no un modelo de lenguaje generalista: no sirve para generación de texto, código, matemáticas ni visión fuera del dominio de manipulación.
- Los resultados de éxito en LIBERO son una medida del benchmark, no una garantía de generalización a otros robots, tareas o entornos reales; la validación se ha hecho contra el simulador y el protocolo de LeRobot.
- El coste de conversión para int4 está sin resolver: el fichero de desarrollo dio una diferencia respecto a la referencia que no se ha cuantificado definitivamente.
- La cuantización int4 depende de escalas ajustadas en GPU y de GPTQ; cualquier cambio de calibración puede degradar la fidelidad de las acciones.
- El modelo base no documenta sesgos, composición del dataset ni procedencia de las instrucciones de lenguaje; no se puede evaluar sesgo ni cobertura lingüística.
- No se especifican idiomas soportados ni longitud de contexto del tokenizador más allá del padding a 48 tokens para la instrucción.
- Requiere pre y post-procesado (normalización de estado y de acciones) incluidos en cada carpeta; omitirlos invalida las acciones producidas.
- Licencia Apache 2.0 en el modelo base y en los ficheros derivados, con atribución a `lerobot/smolvla_libero` y a litetune como autora de la conversión.
- El repo ocupa 3,2 GB en total; si solo se necesita una precisión conviene descargar únicamente la carpeta correspondiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litetune/smolvla-libero-litert
- Modelo base: https://huggingface.co/lerobot/smolvla_libero
- litetune: https://litetune.dev
- Repositorio litetune: https://github.com/DenisovAV/litetune
- Mediciones: https://github.com/DenisovAV/litetune/blob/main/MEASUREMENTS.md#a-robot-policy-smolvla-in-libero
- Task success en LIBERO: https://github.com/DenisovAV/litetune/blob/main/MEASUREMENTS.md#task-success-in-libero
- Mismos ficheros en un Mac: https://github.com/DenisovAV/litetune/blob/main/MEASUREMENTS.md#the-same-files-on-a-mac-cpu-and-metal-gpu
- int4 ajustado en GPU: https://github.com/DenisovAV/litetune/blob/main/MEASUREMENTS.md#int4-tuned-on-a-gpu
- Robot actions: https://github.com/DenisovAV/litetune/blob/main/docs/tasks.md#robot-actions-a-vla-policy
