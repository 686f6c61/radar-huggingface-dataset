# darrellbest/Inkling-2-Mini-Heretic-BF16

## Resumen

Inkling-2-Mini-Heretic-BF16 es una distribucion en precision completa (BF16) del modelo multimodal Inkling-2-Mini-Heretic, publicado por el usuario darrellbest. Se trata de una variante "abliterated" (con los rechazos reducidos mediante edicion de pesos) del modelo base Inkling 2 Mini, que emplea una arquitectura de mezcla de expertos (MoE) y acepta entradas de imagen y texto. El repositorio contiene los pesos completos en safetensors BF16, sin configuracion de cuantizacion, con un total de 26.386.412.544 parametros y un tamano de 53,5 GB.

La relevancia de esta ficha radica en que es la version del modelo pensada explicitamente para transformers y ajuste fino, no para servir en produccion. El autor indica que vLLM y SGLang solo ejecutan los expertos de Inkling 2 en NVFP4 o MXFP8, por lo que para despliegue recomienda los repositorios original o MXFP8. La abliteracion se calculo y midio sobre estos pesos BF16, de modo que las proyecciones de atencion modificadas coinciden exactamente con las del repositorio principal, mientras que los expertos son los valores originales NVFP4/MXFP8 reescalados a BF16.

El modelo conserva la cabeza DSpark/MTP en su fichero original y mantiene el razonamiento del modelo de partida segun las mediciones del autor (MATH 30/40 frente a 29/40). La licencia es Apache 2.0. El modelo tiene un volumen de descargas muy bajo (35) y ninguna marca de "me gusta", lo que sugiere un uso incipiente o experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) multimodal image-text-to-text; familia declarada `inkling2_loop` |
| Parametros totales | 26.386.412.544 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Este repositorio: BF16 sin cuantizacion. En la familia: NVFP4/MXFP8 (original), GGUF BF16/Q8_0/NVFP4/Q4_K_M, MXFP8, MLX 8-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), mas `mtp.safetensors` para la cabeza DSpark/MTP |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos con capacidad multimodal de entrada image-text-to-text, construido sobre la familia Inkling 2. La etiqueta `inkling2_loop` sugiere un esquema de procesamiento recurrente o en bucle, aunque la informacion disponible no detalla su funcionamiento interno. Los expertos del modelo original se distribuyen en formatos NVFP4 y MXFP8; en este repositorio se han desconvolucionado y reescalado a BF16, manteniendo las proyecciones de atencion abliteradas tal y como se calcularon durante la busqueda de Heretic, que carga el modelo en BF16 para medir.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada. La innovacion tecnica destacable de esta variante es el proceso de abliteracion medido sobre pesos BF16, con un resultado declarado de 4/100 rechazos con KL 0.0456 en respuesta directa y 9/100 con modo thinking activado, manteniendo el rendimiento en razonamiento matematico (MATH 30/40 frente a 29/40 del modelo de referencia). Se indica compatibilidad probada con transformers 5.24.1 para carga y generacion.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Entrada multimodal de imagen y texto (pipeline image-text-to-text).
- Razonamiento matematico, con resultados medidos en MATH (30/40).
- Modo thinking opcional, segun las mediciones de rechazos del autor.
- Comportamiento con rechazos reducidos por diseno (abliterated/uncensored).
- Cabeza DSpark/MTP incluida para decodificacion especulativa o multi-token prediction.
- Soporte de tool calling y function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponible en la informacion.
- Capacidades de audio: no disponible en la informacion.

## Casos de uso

- Ajuste fino supervisado o por preferencias: al estar en BF16 sin configuracion de cuantizacion, es el formato adecuado para entrenar con transformers y herramientas de fine-tuning, evitando los problemas de precision de los expertos cuantizados.
- Investigacion sobre abliteracion y alineacion: permite reproducir y auditar el proceso de Heretic sobre los pesos exactos en los que se midio, comparando tasas de rechazo y deriva de KL.
- Evaluacion de modelos multimodales en laboratorio: sirve para probar pipelines image-text-to-text en transformers 5.24.1 antes de pasar a variantes optimizadas para serving.
- Desarrollo de prototipos de asistentes conversacionales con entrada de imagen: util en entornos de investigacion donde se requiere control total de los pesos y no se depende de APIs externas.
- Experimentacion con decodificacion especulativa: la cabeza MTP original incluida permite investigar aceleracion de generacion en el marco de transformers.
- Generacion de datos sinteticos y destilacion: el modelo sin censura y en BF16 puede emplearse para producir corpus de entrenamiento en tareas donde los rechazos del modelo base serian un obstaculo.
- Analisis de robustez y seguridad: util para estudiar el comportamiento de un modelo con guardarrailes reducidos en condiciones controladas.

## Benchmarks y rendimiento

| Benchmark | Inkling-2-Mini-Heretic-BF16 | Referencia indicada |
|---|---|---|
| MATH | 30/40 | 29/40 |
| Rechazos (respuesta directa) | 4/100 | no disponible |
| Rechazos (thinking activado) | 9/100 | no disponible |
| KL de divergencia | 0.0456 | no disponible |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 53 GB solo de pesos, mas memoria para activaciones y cache KV; en la practica requiere varias GPU o una GPU de 80 GB con margen limitado.
- GPU recomendadas para BF16: A100 80 GB, H100 80 GB, o configuraciones multi-GPU.
- No cabe en GPU de consumo convencionales en BF16; para equipos de consumo se recomienda la variante GGUF Q4_K_M (17,5 GB) o MLX 8-bit (18 GB).
- Opciones de despliegue: transformers (probado con 5.24.1) y fine-tuning. Para serving, el autor recomienda el repositorio original (NVFP4/MXFP8) con vLLM o SGLang, o la variante MXFP8 en GPU sin soporte FP4; llama.cpp con la variante GGUF; mlx-lm con la variante MLX.
- Latencia y throughput: no disponible en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Tamano | Uso previsto | Licencia |
|---|---|---|---|---|---|
| Inkling-2-Mini-Heretic-BF16 | 26,4 B | BF16 safetensors | 52 GB | transformers, fine-tuning | Apache 2.0 |
| Inkling-2-Mini-Heretic (original) | 26,4 B | NVFP4/MXFP8 | 20 GB | vLLM, SGLang, transformers | Apache 2.0 |
| Inkling-2-Mini-Heretic-MXFP8 | 26,4 B | MXFP8 | 29 GB | vLLM, SGLang sin FP4 | Apache 2.0 |
| Inkling-2-Mini-Heretic-GGUF | 26,4 B | GGUF BF16/Q8_0/NVFP4/Q4_K_M | 52/28/17,6/17,5 GB | llama.cpp | Apache 2.0 |
| Inkling-2-Mini-Heretic-MLX-8bit | 26,4 B | MLX 8-bit | 18 GB | mlx-lm | Apache 2.0 |

No se dispone de datos de rendimiento frente a modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- Guardarrailes de seguridad reducidos por diseno: el modelo es abliterated y puede producir contenido que el modelo base rechazaria; la responsabilidad de uso recae en el operador.
- No apto para serving en vLLM o SGLang en este formato: el autor indica explicitamente que estas herramientas solo ejecutan los expertos en NVFP4 o MXFP8.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Sesgos conocidos: no disponibles en la informacion.
- Idiomas soportados y limitaciones de contexto: no disponibles.
- Licencia Apache 2.0 permite uso comercial, pero la reduccion de rechazos puede implicar obligaciones adicionales de moderacion en productos dirigidos al publico.
- El proceso de abliteracion puede degradar capacidades en tareas sensibles; el autor solo reporta mediciones de MATH y tasa de rechazos.
- Repositorio con muy poca traccion (35 descargas), lo que limita la validacion comunitaria.
- Fecha de creacion futura (2026-12-01) en los metadatos, lo que conviene verificar antes de integrarlo en pipelines.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/darrellbest/Inkling-2-Mini-Heretic-BF16
- Modelo base: https://huggingface.co/darrellbest/Inkling-2-Mini-Heretic
- Variante MXFP8: https://huggingface.co/darrellbest/Inkling-2-Mini-Heretic-MXFP8
- Variante GGUF: https://huggingface.co/darrellbest/Inkling-2-Mini-Heretic-GGUF
- Variante MLX 8-bit: https://huggingface.co/darrellbest/Inkling-2-Mini-Heretic-MLX-8bit
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
