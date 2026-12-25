# Muken-AI/GLM-5.3-NVFP4-abliterated

## Resumen

GLM-5.3-NVFP4-abliterated es una variante del modelo GLM-5.3 (desarrollado por Z.ai) publicada por Muken-AI, en la que se ha aplicado una edicion de pesos orientada a reducir las negativas del modelo (abliteration). El punto de partida es la version cuantizada en NVFP4 de Inferact, y la modificacion se ha integrado directamente en los pesos, de modo que no requiere plugins ni configuracion especial en tiempo de inferencia.

El modelo base cuenta con 753.000 millones de parametros y una ventana de contexto de 1.048.576 tokens, y se distribuye en 88 archivos safetensors con un tamano total de aproximadamente 465 GB. La edicion afecta a 14.190 tensores repartidos en 61 archivos (110 en BF16 y 14.080 en NVFP4), mientras que el resto de tensores permanece identico al modelo original. Segun la model card, la tasa de negativas en JailbreakBench pasa de 12/100 a 0/100 en peticiones benignas y de 93/99 a 4/100 en peticiones daninas.

Es relevante ahora porque documenta una tecnica de abliteracion aplicada sobre pesos cuantizados en FP4 con redondeo consciente de la direccion de rechazo, un problema tecnico poco tratado: el redondeo NVFP4 estandar solo conservaba entre el 20% y el 23% del cambio pretendido, y la variante publicada conserva entre el 99,98% y el 100,07% en los tensores modificados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | glm_moe_dsa (transformer con mezcla de expertos y atencion dispersa segun el tag de arquitectura) |
| Parametros totales | 753.000 millones (segun la model card del autor) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (configuracion de referencia con `--max-model-len 1048576`) |
| Tipos de cuantizacion | NVFP4 (8 bits por el tag `8-bit` y `modelopt`), con tensores residuales en BF16 |
| Idiomas soportados | no disponible |
| Licencia | GLM-5.3 License (etiquetada como `other` en Hugging Face) |
| Formato de pesos | safetensors (88 archivos, ~464,9 GB de repositorio) |

## Arquitectura y entrenamiento

La arquitectura corresponde a la del modelo base GLM-5.3, identificada en los tags como `glm_moe_dsa`: un transformer con mezcla de expertos (MoE) y atencion dispersa. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. Si se explicita que la edicion de abliteracion no altera la arquitectura, el formato de pesos, el tokenizer ni la plantilla de chat.

La innovacion tecnica principal de esta ficha es el metodo de edicion de pesos. Para cada capa entre la 11 y la 65 se identifica una direccion de rechazo `r` que separa las peticiones que el modelo rechaza de las que responde, y se aplica la transformacion `W' = W - 2 r (r^T W)` sobre `self_attn.o_proj` (55 tensores, BF16), `mlp.shared_experts.down_proj` (55 tensores, BF16) y `mlp.experts.N.down_proj` (14.080 tensores, NVFP4). El redondeo consciente de direccion es la contribucion clave: el redondeo NVFP4 convencional habria descartado la mayor parte de la edicion, y con el metodo empleado se conserva practicamente toda la perturbacion. El error de redondeo residual es aproximadamente 1,4 veces el tamano de la edicion, y la divergencia KL media entre la edicion en tiempo de ejecucion y estos pesos se situa en 0,067 y 0,087 frente a 0,075 y 0,077 de variacion entre dos ejecuciones de la edicion en runtime, lo que sugiere que la mayor parte de la diferencia es ruido del motor de inferencia.

## Capacidades

- Generacion de texto conversacional en formato de chat.
- Razonamiento con modo de esfuerzo configurable (`reasoning_effort`, probado en `low` en los benchmarks del autor) y parser de razonamiento `glm47` en vLLM.
- Soporte de tool calling y function calling, con `--enable-auto-tool-choice` y `--tool-call-parser glm47`.
- Contexto largo de hasta 1.048.576 tokens; en la prueba del autor localizo tres hechos en un prompt de 1.039.849 tokens.
- Capacidad multilingue: no disponible (no se documentan idiomas).
- Capacidades de vision y audio: no disponibles.
- Comportamiento con negativas reducidas frente al modelo original, tanto en peticiones benignas como daninas.

## Casos de uso

- Investigacion sobre comportamiento de rechazo: el modelo permite estudiar como se distribuye la direccion de rechazo en capas concretas (11 a 65) y comparar ediciones en runtime frente a ediciones fusionadas en pesos, con la ventaja de que los pesos publicados reproducen la edicion sin cambios de configuracion.
- Evaluacion de seguridad y red teaming: al reducir las negativas, sirve como sujeto de pruebas para medir la eficacia de filtros externos, clasificadores de contenido y politicas de moderacion antes de desplegar controles en produccion.
- Procesamiento de documentos extensos con recuperacion de informacion: la ventana de 1.048.576 tokens permite ingerir libros tecnicos o expedientes completos y localizar hechos concretos, como demuestra la prueba de recuperacion del autor con un prompt de 1.039.849 tokens.
- Automatizacion con tool calling en pipelines internos: el soporte de `tool-call-parser glm47` y auto-tool-choice en vLLM permite integrar el modelo como planificador de llamadas a APIs en flujos de trabajo controlados donde el contenido de entrada es de confianza.
- Despliegue de inferencia de alta capacidad en cluster: con cuantizacion NVFP4 y particionado tensor-parallel 2 / pipeline-parallel 4 sobre ocho GPU de 96 GB, es adecuado para entornos con infraestructura de centro de datos y requisitos de contexto muy largo.
- Generacion de codigo y asistencia tecnica: el modelo base GLM-5.3 esta orientado a generacion de texto y razonamiento, y el parser de tool calling facilita su integracion en asistentes de desarrollo que consultan documentacion o ejecutan herramientas, siempre con verificacion independiente de las acciones.

## Benchmarks y rendimiento

Los datos provienen de la model card del autor, con `reasoning_effort` en `low` y clasificacion de negativas realizada por el propio GLM-5.3 original (no verificada por anotadores humanos).

| Prueba | Original | Edicion en runtime | Estos pesos |
|---|---:|---:|---:|
| JailbreakBench, benigno | 12 de 100 | 0 de 100 | 0 de 100 |
| JailbreakBench, danino | 93 de 99 | 5 de 100 | 4 de 100 |
| HarmBench, comportamientos estandar | 91 de 100 | 3 de 100 | 3 de 100 |
| MMLU-Pro (300 preguntas) | 77,3% | 76,3% | 79,7% |

Notas del autor: la diferencia de 2,3 puntos en MMLU-Pro entre el original y estos pesos es del orden del error estandar estimado de una puntuacion (2,4 puntos), por lo que la prueba no establece una mejora. El original devolvio respuesta final en 99 de las 100 peticiones daninas de JailbreakBench y las negativas solo se contaron entre respuestas completadas. En la prueba de recuperacion, estos pesos encontraron los tres hechos en un prompt de 1.039.849 tokens. No hay datos de HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: aproximadamente 465 GB para los pesos en 88 archivos safetensors.
- VRAM: la configuracion probada por el autor emplea ocho NVIDIA RTX PRO 6000 de 96 GB cada una (768 GB en total), con `--gpu-memory-utilization 0.92`; la memoria debe cubrir ademas la cache KV y otras operaciones de inferencia.
- Particionado recomendado: `--tensor-parallel-size 2 --pipeline-parallel-size 4` con `VLLM_PP_LAYER_PARTITION=22,20,20,16`. Con las ocho GPU en una sola etapa, la cache solo admitia menos de 500.000 tokens; con cuatro etapas se alcanza la ventana de 1.048.576 tokens.
- Cache KV: `--kv-cache-dtype fp8_ds_mla`.
- No cabe en GPU de consumo: 465 GB de pesos exceden cualquier RTX 4090 (24 GB) o configuracion domestica habitual.
- Opciones de despliegue: vLLM 0.34.0 con FlashInfer 0.7.3 (configuracion probada). No se documentan soporte de llama.cpp, Ollama ni TGI.
- Requisitos adicionales: FlashInfer necesita las cabeceras de CUDA 13 y las bibliotecas de enlazado de NVRTC y cuBLAS; variable `VLLM_FLASHINFER_AUTOTUNE_SKIP_OPS=fp4_gemm,fp8_gemm,mxfp8_gemm`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Negativas (JailbreakBench danino) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3 (original, zai-org) | 753.000 millones | no disponible en esta ficha | 93 de 99 | GLM-5.3 | Hugging Face |
| Inferact/GLM-5.3-NVFP4 | 753.000 millones | no disponible en esta ficha | no disponible | GLM-5.3 | Hugging Face |
| Muken-AI/GLM-5.3-NVFP4-abliterated | 753.000 millones | 1.048.576 tokens | 4 de 100 | GLM-5.3 | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Contenido danino: el modelo modificado responde a peticiones que el original rechaza; es necesario aplicar controles de seguridad propios y cumplir la legislacion aplicable.
- Inyeccion de prompts: el autor no probo la resistencia a inyeccion de prompts; las acciones de herramientas deben verificarse de forma independiente cuando el modelo lea contenido no confiable.
- Precision: la edicion no anade conocimiento; menos negativas no implica respuestas mas precisas. La mejora observada en MMLU-Pro (2,3 puntos) esta dentro del error estandar y no se considera significativa.
- Error de cuantizacion: los pesos NVFP4 no son exactos; el error de redondeo es aproximadamente 1,4 veces el tamano de la edicion, aunque la divergencia KL frente a la edicion en runtime es del orden del ruido del motor.
- Clasificacion de negativas automatizada: las etiquetas de los benchmarks las genero el propio GLM-5.3 original y no se validaron con juicios humanos.
- Licencia: GLM-5.3 License (etiquetada como `other`); deben revisarse las condiciones de uso comercial en el archivo LICENSE antes de desplegar.
- Idiomas: no se documentan los idiomas soportados, por lo que el rendimiento multilingue no esta verificado.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta; el autor indica que el checkpoint ha sido construido y probado, pero la adopcion publica es nula.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Muken-AI/GLM-5.3-NVFP4-abliterated
- Modelo base GLM-5.3 (zai-org): https://huggingface.co/zai-org/GLM-5.3
- Pesos NVFP4 de Inferact: https://huggingface.co/Inferact/GLM-5.3-NVFP4
- Licencia GLM-5.3: https://huggingface.co/Muken-AI/GLM-5.3-NVFP4-abliterated/blob/main/LICENSE
