# mlboydaisuke/gemma-3-270m-it-NPU-LiteRT

## Resumen

`mlboydaisuke/gemma-3-270m-it-NPU-LiteRT` es una conversión del modelo `google/gemma-3-270m-it` al formato `.litertlm` de LiteRT-LM, optimizada para ejecutarse en las NPU Hexagon (HTP) de Qualcomm presentes en dispositivos Android con SoC Snapdragon. No se trata de un modelo nuevo entrenado desde cero, sino de una redistribución cuantizada del Gemma 3 de 270 millones de parámetros, pensada para inferencia local en el propio dispositivo.

El problema que resuelve es concreto: permitir que un móvil Android ejecute un modelo de lenguaje generativo sin depender de la nube, aprovechando el acelerador neuronal en lugar de la CPU o la GPU integrada. El archivo no contiene contexto QNN precompilado; el dispositivo compila el modelo para su propia NPU en tiempo de carga (JIT), de modo que un único fichero sirve para cualquier SoC compatible.

Es relevante porque demuestra la viabilidad de la inferencia en NPU de modelos pequeños con velocidades de decodificación cercanas a los 191 tokens por segundo en un Snapdragon SM8850 (Galaxy S26), aunque con un coste de compilación en el arranque de entre 17,5 y 18,4 segundos por creación de motor. La arquitectura subyacente es la del Gemma 3 original (transformer decoder-only de 270M parámetros), y la ventana de caché KV del artefacto está fijada en 896 tokens por diseño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3), convertido a LiteRT-LM con grafos separados (transformer, embedder, RoPE/mask/cache-update, tokenizer) |
| Parametros totales | 270 millones (modelo base `google/gemma-3-270m-it`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 896 tokens de caché KV por diseño en el artefacto; rango de posición RoPE ampliado a 1.023,97 (32.767/32) |
| Tipos de cuantizacion | Static-range quantization (SRQ) con escalas int16 en los grafos RoPE; cuantización del modelo base etiquetada como `quantized` |
| Idiomas soportados | No disponible |
| Licencia | Gemma (términos de licencia de Google) |
| Formato de pesos | `.litertlm` (LiteRT-LM); fichero de 456.853.286 bytes; repositorio de 0,9 GB |

## Arquitectura y entrenamiento

El modelo subyacente es `google/gemma-3-270m-it`, un transformer decoder-only de 270 millones de parámetros ajustado con instrucciones. Esta conversión no reentrena ni modifica los pesos del transformer: el autor indica que el transformer, el embedder, el tokenizer y los metadatos con la plantilla de chat son idénticos entre las dos variantes publicadas del fichero. La innovación técnica está en el pipeline de exportación: `litert-torch` con su función experimental `npu_export` genera un paquete static-range-quantized (SRQ) que el dispositivo compila para su Hexagon HTP en tiempo de carga mediante JIT.

La partición de grafos es explícita: el transformer se ejecuta íntegramente en la NPU (888/888 operaciones de prefill y 869/869 de decode particionadas a HTP), mientras que los grafos auxiliares (RoPE, máscara, actualización de caché y embedder) se ejecutan en CPU porque el plugin del compilador no acepta el modelo auxiliar. La caché KV se limita a 896 tokens porque, en el SM8850, la concatenación de la máscara de prefill al cruzar 1 MiB provoca que el HTP aplique la máscara a filas incorrectas y la calidad se derrumba (incidencia reportada en litert-torch #1184). Los grafos RoPE cuantizan la posición del token a int16; la variante recomendada eleva el rango a 1.023,97 con escala exacta de 1/32 para representar con exactitud todas las posiciones hasta la 895, con ángulos redondeados a pasos de 1/32 radianes.

## Capacidades

- Generación de texto conversacional con plantilla de chat incluida en los metadatos del bundle.
- Razonamiento básico y respuesta a preguntas factuales (verificado con preguntas como la capital de Francia).
- Resolución de problemas aritméticos de varios pasos: el autor reporta evaluaciones con 40 preguntas de GSM8K y prompts de 388 a 475 tokens.
- Inferencia totalmente local en dispositivo, sin conexión de red.
- Ejecución acelerada por NPU Hexagon con decodificación greedy.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo thinking en la información disponible.
- El soporte multilingüe depende del modelo base Gemma 3, pero no se detalla en esta ficha.

## Casos de uso

- Asistentes conversacionales offline en Android: el modelo puede mantener diálogos multi-turno dentro de la ventana de 896 tokens, suficiente para interacciones breves de asistente personal sin enviar datos a servidores externos.
- Clasificación y extracción de información en el dispositivo: procesar notas, mensajes o formularios localmente para etiquetar contenido sensible sin salir del teléfono, aprovechando la decodificación a 191,4 tokens/s en NPU.
- Respuesta a preguntas sobre documentos cortos: con prompts de hasta 475 tokens (como los usados en la evaluación GSM8K), encaja en escenarios de consulta sobre fragmentos de texto acotados.
- Razonamiento aritmético ligero: resolución de problemas de matemáticas de primaria o secundaria en aplicaciones educativas, con la salvedad de que un modelo de 270M tiene capacidad limitada.
- Generación de texto en aplicaciones de accesibilidad: autocompletado, reformulación o resumen de frases cortas en tiempo real gracias a la baja latencia de decodificación en NPU.
- Prototipado e investigación en inferencia on-device: banco de pruebas para medir el rendimiento de LiteRT-LM y NPU Hexagon en modelos pequeños, con métricas reproducibles de prefill y decode.
- Filtrado y moderación local de contenido: clasificación rápida de textos generados por el usuario antes de enviarlos a un servicio remoto, reduciendo coste y latencia.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| Decodificacion en NPU | 191,4 tokens/s | Galaxy S26 (Snapdragon SM8850), LiteRT-LM 0.19.1, fichero `rope1024` |
| Decodificacion en NPU (fichero anterior) | 191,3 tokens/s | Mismas condiciones |
| Decodificacion sin compilacion NPU | 2,50 tokens/s | LiteRT-LM 0.20.1, sin `--litert_compiler_lib_dir`, prefill 256 y 128 tokens decodificados |
| Decodificacion con compilacion NPU | 44,26 tokens/s | LiteRT-LM 0.20.1, con `--litert_compiler_lib_dir`, mismas condiciones |
| Decodificacion en app Android sin flags | 2,37 tokens/s | `benchmark()` en la misma telefonía, sin los cuatro flags |
| Tiempo de compilacion en carga | 17,5–18,4 s por creacion de motor | SM8850, CLI LiteRT-LM 0.19.1, tiempo de reloj |
| GSM8K, 40 preguntas | 24 mejores, 4 peores, 12 iguales | Fichero `rope1024` frente a modelo fp32; test de signos p = 0,00018 |
| Respuestas vacias | 0 con `rope1024` frente a 5 con el fichero anterior | Mismas 40 preguntas |
| Verificacion de 45 prompts | 27/45 en ambas variantes | Misma prueba |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K completo) en la información disponible.

## Requisitos de hardware

- SoC verificado: Snapdragon SM8850 (Hexagon v81), con QAIRT 2.47 y LiteRT-LM 0.19.1 con backend NPU. Otros SoC y versiones de runtime no están probados.
- VRAM: no aplica; el modelo se ejecuta en memoria del dispositivo. El repositorio ocupa 0,9 GB y el fichero principal pesa 456.853.286 bytes.
- GPU: no requiere GPU dedicada; el transformer corre en la NPU Hexagon y los grafos auxiliares en CPU.
- Consumer GPU: no aplica, el destino es Android con Snapdragon.
- Despliegue: LiteRT-LM con backend NPU; se requiere incluir diez librerías de runtime Qualcomm/LiteRT en el APK y dos opciones de entorno. En LiteRT-LM 0.20.0 y 0.20.1 hay que pasar los flags `--use_hw_ple_for_npu=true`, `--use_hw_masking_for_npu=true`, `--use_hw_cache_update_for_npu=true` y `--enable_neon_for_npu_greedy_sampling=true`, además de `--litert_compiler_lib_dir` en 0.20.1.
- Latencia: compilación JIT de 17,5–18,4 s por arranque de proceso; la decodificación posterior alcanza 191,4 tokens/s en NPU.
- Trampa conocida: sin el flag del compilador, la ejecución parece exitosa pero cae silenciosamente a CPU a 2,37–2,50 tokens/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mlboydaisuke/gemma-3-270m-it-NPU-LiteRT` | 270M | 896 tokens (caché KV) | `.litertlm`, LiteRT-LM NPU | Gemma | Hugging Face, 186 descargas |
| `google/gemma-3-270m-it` | 270M | No disponible en esta ficha | Safetensors / transformers | Gemma | Hugging Face (modelo base) |
| Conversiones LiteRT-LM para CPU/GPU de Gemma 3 | 270M | No disponible | `.litertlm` | Gemma | Referenciadas en la receta del autor |

No se dispone de datos de benchmarks comparativos con alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La ventana de contexto efectiva es de 896 tokens, no de 1024, por una limitación del HTP en SM8850; prompts más largos degradan la calidad.
- Cada arranque de proceso recompila el modelo en el dispositivo, con 17,5–18,4 s de espera; no es adecuado para escenarios que creen motores con frecuencia.
- Solo está verificado en Snapdragon SM8850 con QAIRT 2.47 y LiteRT-LM 0.19.1; otros SoC y versiones no están probados.
- Sin el flag `--litert_compiler_lib_dir`, la ejecución cae silenciosamente a CPU y el rendimiento se reduce unas 76 veces (2,50 frente a 191,4 tokens/s) sin error visible.
- La librería Kotlin de LiteRT-LM 0.20.1 no permite configurar la carpeta del plugin del compilador, lo que limita el despliegue en apps Android.
- Riesgo de alucinación inherente a un modelo de 270M parámetros; no se han publicado evaluaciones de sesgo ni de robustez.
- Los grafos RoPE cuantizan la posición a int16 con ángulos redondeados a 1/32 radianes, lo que introduce error numérico frente al modelo fp32.
- La licencia Gemma impone restricciones de uso comercial que deben revisarse antes de distribuir el modelo en producción.
- No se documentan idiomas soportados ni capacidades de tool calling, agentes o multimodalidad.
- El repositorio no incluye contexto QNN precompilado; el rendimiento depende del compilador del dispositivo y de la versión del runtime.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlboydaisuke/gemma-3-270m-it-NPU-LiteRT
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Receta para Android NPU: https://github.com/john-rocky/hf-to-litertlm/blob/main/docs/android-npu.md
- Sección de exportación de bundles NPU SRQ: https://github.com/john-rocky/hf-to-litertlm/blob/main/docs/android-npu.md#4-exporting-an-npu-srq-llm-bundle-yourself
- Notas de la versión LiteRT-LM 0.20.0: https://github.com/google-ai-edge/LiteRT-LM/releases/tag/v0.20.0
- Código de la librería Kotlin LiteRT-LM 0.20.1: https://github.com/google-ai-edge/LiteRT-LM/blob/v0.20.1/kotlin/java/com/google/ai/edge/litertlm/jni/litertlm.cc#L765-L798
- Incidencia litert-torch #1184: https://github.com/google-ai-edge/litert-torch/issues/1184
