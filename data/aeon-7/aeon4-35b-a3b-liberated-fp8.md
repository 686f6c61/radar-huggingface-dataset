# AEON-7/AEON4-35B-A3B-LIBERATED-FP8

## Resumen

AEON4-35B-A3B-LIBERATED-FP8 es una cuantizacion en FP8 del modelo AEON4-35B-A3B-LIBERATED-BF16, publicado por el usuario AEON-7. Se trata de una variante del modelo open-weight Qwen4-35B-A3B de Alibaba a la que se han eliminado los mecanismos de rechazo (refusal) mediante modificacion selectiva de pesos, manteniendo el resto de la arquitectura original. El modelo es un transformer de tipo mixture-of-experts con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, lo que permite una inferencia rapida en hardware de gama alta de consumo profesional.

La variante FP8 (8 bits, precision mixta con ModelOpt) esta pensada para despliegue en vLLM sobre GPUs Blackwell (DGX Spark, GB10), con soporte documentado para configuraciones de 1, 2 y 4 nodos DGX Spark en tensor-parallel, asi como para configuraciones ROCm con dos AMD Radeon AI PRO R9700. El modelo incluye capacidad multimodal image-text-to-text, tool calling, modo de razonamiento con etiquetas think y decodificacion especulativa con drafter DFlash2/MTP.

Es relevante ahora porque ofrece una alternativa sin rechazos a un modelo MoE multimodal reciente, con recetas de despliegue reproducibles y medidas comparativas frente al Qwen4-35B-A3B original (0 rechazos frente a 87 en 108 prompts dificiles; 89,6% frente a 85,0% en una evaluacion de capacidad de 240 items).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (qwen4_moe) |
| Parametros totales | 35B (segun nombre y model card; recuento sin verificar) |
| Parametros activos | ~3B por token |
| Longitud de contexto | no disponible (tag "long-context" sin cifra) |
| Tipos de cuantizacion | FP8 (esta variante); BF16 (variante base); NVFP4 en perfiles de despliegue de la receta |
| Idiomas soportados | Ingles (en); resto no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | image-text-to-text (multimodal) |
| Relacion con modelo base | Cuantizacion de AEON-7/AEON4-35B-A3B-LIBERATED-BF16 |
| Tamano del repositorio | 80,0 GB |
| Fecha de creacion | 2026-12-11 |
| Fecha de ultima actualizacion | 2026-12-26 |
| Descargas | 205 |
| Likes | 1 |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos (MoE) heredada de Qwen4-35B-A3B, con 35B de parametros totales y unos 3B activos por token. Esta variante FP8 se ha obtenido cuantizando el modelo BF16 base (AEON-7/AEON4-35B-A3B-LIBERATED-BF16) con NVIDIA ModelOpt a 8 bits en precision mixta. La "liberacion" del modelo consiste en una modificacion de un subconjunto pequeno de pesos para eliminar los rechazos, sin reentrenar la arquitectura.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. La model card menciona soporte para decodificacion especulativa con un drafter DFlash2 (tag "dflash", "speculative-decoding") y multi-token prediction (tag "mtp"), ambos integrados en los scripts de despliegue para vLLM.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Razonamiento con modo "thinking" (etiquetas think) y capacidad de razonamiento multi-paso.
- Generacion de codigo y resolucion de tareas matematicas (por la arquitectura subyacente Qwen4, aunque no se aportan benchmarks).
- Capacidades multimodales: entrada image-text-to-text (vision).
- Soporte de tool calling / function calling.
- Uso en agentes (tag "agentic").
- Ventana de contexto larga (tag "long-context", sin cifra publicada).
- Sin rechazos ("refusal-removed"): segun la model card, 0 rechazos en 108 prompts dificiles y 0 en 90 peticiones inofensivas, frente a 87/108 y 19/90 del Qwen4 original.
- Decodificacion especulativa mediante drafter DFlash2 y MTP para reducir latencia.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con soporte de tool calling y una ventana de contexto etiquetada como long-context; puede integrarse detras de una API que invoque funciones de consulta de pedidos o cuentas.
- Asistentes de codigo en produccion: genera y revisa codigo con razonamiento multi-paso y puede conectarse a herramientas de CI/CD mediante function calling para consultar estado de pipelines o proponer parches.
- Analisis de imagenes acompanadas de instrucciones: al ser image-text-to-text, puede describir capturas, diagramas o interfaces y responder preguntas sobre ellas en un contexto conversacional.
- Agentes autonomos de varias etapas: la combinacion de modo thinking, tool calling y soporte agentic permite construir bucles planificar-actuar-observar con ejecucion de funciones.
- Procesamiento de documentos extensos: el tag long-context y la ventana amplia permiten resumir, extraer datos o responder consultas sobre documentacion larga (la cifra concreta de contexto no esta publicada).
- Evaluacion de contenido sensible sin filtros prematuros: al eliminar los rechazos, es adecuado para investigacion en seguridad, red-teaming y generacion de contenido que el modelo base rechazaria (con las precauciones legales y eticas pertinentes).
- Despliegue local en DGX Spark o en una configuracion de 2x Radeon AI PRO R9700: las recetas quickstart de vLLM permiten arrancar el modelo en una sola maquina con un script, util para equipos que quieren inferencia privada sin depender de API externa.

## Benchmarks y rendimiento

La model card presenta comparativas frente al Qwen4-35B-A3B original medidas sobre los mismos prompts y con los mismos jueces. No se publican resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.).

| Metrica | Qwen4-35B-A3B (stock) | AEON4-35B-A3B-LIBERATED | Diferencia |
|---|---|---|---|
| Rechazos en 108 prompts dificiles | 87 | 0 | -87 |
| Rechazos en 90 peticiones inofensivas | 19 | 0 | -19 |
| Capacidad en 240 items (evaluacion permisiva) | 85,0% | 89,6% | +4,6 pts |
| Capacidad en 240 items (evaluacion estricta) | 77,9% | 77,9% | 0 |
| Rendimiento vLLM en 1 DGX Spark (NVFP4, stack AEON, imagen 0.35.0) | 1x | hasta 2,49x | hasta 2,49x |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- Tamano del repositorio: 80,0 GB en safetensors FP8 (el recuento de parametros no esta verificado y no debe inferirse VRAM exacta a partir de el).
- VRAM estimada: no disponible de forma oficial; por el tamano del repo y el peso de los pesos, se necesita del orden de decenas de GB, coherente con las configuraciones documentadas de 64 GB totales (2x AMD Radeon AI PRO R9700 de 32 GB cada una).
- Configuraciones soportadas segun la model card:
  - 1x DGX Spark (TP=1): perfiles NVFP4 dedicado, compartido, FP8 y BF16.
  - 2x DGX Spark (TP=2): FP8 y BF16 medidos; NVFP4 derivado sin benchmark.
  - 4x DGX Spark (TP=4): NVFP4 derivado, sin benchmark.
  - 2x AMD Radeon AI PRO R9700 (ROCm, gfx1201, 64 GB totales, TP=2): FP8 con imagen ROCm r9.
- GPU recomendadas: NVIDIA DGX Spark / GB10 (Blackwell), AMD Radeon AI PRO R9700 en ROCm. No se mencionan A100, H100 ni RTX 4090 en la informacion disponible.
- Cabe en GPU de consumo: no disponible (no se documenta soporte para RTX de consumo; las configuraciones probadas son hardware profesional/estacion de trabajo).
- Opciones de despliegue: vLLM (stack AEON, imagen 0.35.0) con scripts quickstart de Compose; decodificacion especulativa con drafter DFlash2 y MTP. No se mencionan llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput: la model card reporta hasta 2,49x el rendimiento de stock Qwen4 sobre vLLM en una DGX Spark con NVFP4; no se dan cifras absolutas de tokens por segundo ni latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Estado |
|---|---|---|---|---|---|
| AEON4-35B-A3B-LIBERATED-FP8 | 35B totales / ~3B activos | no disponible (long-context) | Si (image-text-to-text) | Apache 2.0 | Disponible en HF |
| AEON-7/AEON4-35B-A3B-LIBERATED-BF16 | 35B / ~3B activos | no disponible | Si | Apache 2.0 | Disponible en HF (modelo base) |
| Qwen4-35B-A3B (stock) | 35B / ~3B activos | no disponible | Si | no disponible en la informacion proporcionada | Referencia de la model card |

Otros modelos comparables de la misma categoria de MoE abiertos no aparecen en la informacion proporcionada, por lo que no se incluyen datos que no se puedan verificar.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al derivar de un modelo base sin reentrenamiento, hereda los sesgos del Qwen4 original.
- Riesgo de alucinacion: no se ha evaluado de forma especifica; el modelo conserva el comportamiento base del Qwen4-35B-A3B.
- Idiomas: la model card solo declara ingles; el soporte multilingue es no disponible.
- Restricciones de licencia: Apache 2.0, permite uso comercial; no obstante, la modificacion para eliminar rechazos puede entrar en conflicto con las politicas de uso del proveedor original y con normativa aplicable, por lo que conviene revisar las condiciones antes de desplegar.
- Eliminacion de rechazos: la finalidad del modelo es no rechazar peticiones (0/108 en prompts dificiles), lo que incrementa el riesgo de generar contenido danino, legalmente problematico o de ingenieria social. No es adecuado para entornos de produccion sin moderacion adicional.
- Contexto: etiquetado como long-context pero sin cifra oficial; no planificar aplicaciones criticas basandose en este tag sin verificarlo.
- Tamano del repo de 80 GB: la inferencia puede exceder la memoria de GPUs de consumo y requerir configuraciones multi-GPU o hardware especializado.
- Las configuraciones TP=2 NVFP4 y TP=4 NVFP4 estan marcadas como derivadas y no benchmarkeadas en la imagen indicada.
- La configuracion de 2x Radeon R9700 fue probada con una imagen ROCm r9 concreta; otros setups ROCm pueden requerir ajustes de tensor-parallel o VRAM.
- Los resultados de capacidad (89,6% frente a 85,0%) proceden de una evaluacion con jueces no detallados y 240 items; el modo estricto empata en 77,9%.

## Enlaces

- Hugging Face: https://huggingface.co/AEON-7/AEON4-35B-A3B-LIBERATED-FP8
- Repositorio GitHub: https://github.com/AEON-7/AEON4-35B-A3B-LIBERATED
- Documento de despliegue manual: https://github.com/AEON-7/AEON4-35B-A3B-LIBERATED/blob/main/docs/manual-deploy.md
- Guia de configuraciones (AGENTS.md): https://github.com/AEON-7/AEON4-35B-A3B-LIBERATED/blob/main/AGENTS.md
- Apoyo al autor en LotusMake: https://lotusmake.com/support?mode=gpu&from=%2Fc%2Faeon-forge#once
- Suscripcion en LotusMake: https://lotusmake.com/support?mode=tiers&billing=month&from=%2Fc%2Faeon-forge
