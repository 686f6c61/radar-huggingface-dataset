# internlm/Sage-NCP-Preview-9B-Blender

## Resumen

Sage-NCP-Preview-9B-Blender es un modelo de lenguaje de 8.896.602.394 parametros (aproximadamente 8,9B) desarrollado por InternLM y publicado bajo licencia Apache 2.0. Se trata de un ajuste fino especializado del checkpoint Sage-NCP-Preview-9B orientado a modelado 3D procedural mediante la API de Python de Blender 5.0: a partir de una descripcion en lenguaje natural, genera un script de Python autonomo que construye el objeto solicitado.

El modelo pertenece a la familia Sage-NCP, que introduce el paradigma de "next-concept-prediction" (NCP) como alternativa o complemento a la prediccion clasica de siguiente token, con codigo de modelo personalizado (`custom_code`) y soporte de hasta 262.144 tokens de contexto. En la evaluacion original de 3DCodeBench con vLLM Ascend, genero scripts ejecutables en 173 de 212 tareas (81,60%), de los cuales 172 produjeron geometria valida.

Su relevancia actual radica en que cubre un nicho poco atendido por los modelos generalistas: la generacion de codigo especifico de dominio para herramientas 3D, con un formato de salida estricto (Python plano sin bloques Markdown) y un presupuesto de contexto y tokens de salida bien definido para integrarse en pipelines automatizados de creacion de activos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sage-NCP (next-concept-prediction), con modulos GDN y MLA; no disponible el detalle completo de capas y dimensiones |
| Parametros totales | 8.896.602.394 (aproximadamente 8,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 262.144 tokens; presupuesto de 34.048 tokens en 3DCodeBench |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Sage-NCP, una variante de transformer que incorpora prediccion de siguiente concepto y modulos denominados GDN y MLA (multi-head latent attention). El codigo de referencia menciona el uso de Transformer Engine, FlashAttention 3 y `flash-linear-attention`, lo que apunta a una implementacion optimizada para atencion eficiente en contexto largo. El checkpoint expone variables de entorno para desactivar selectivamente kernels de Transformer Engine y FlashAttention 3, lo que confirma que la implementacion por defecto depende de ellos.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona una seccion de "Training data" enlazada en el indice, pero su contenido no esta incluido en el material disponible. El ajuste fino especifico de esta variante Blender esta orientado a la generacion de scripts para la API de Python de Blender 5.0, con un prompt de sistema propio derivado de las instrucciones de 3DCodeBench.

## Capacidades

- Generacion de codigo Python para la API de Blender 5.0 a partir de descripciones en lenguaje natural.
- Generacion de texto conversacional en ingles y chino.
- Razonamiento y generacion de codigo general, heredados del modelo base Sage-NCP-Preview-9B.
- Modo de pensamiento configurable: la model card recomienda `enable_thinking=False` para la tarea de text-to-3D, lo que implica que el modelo soporta etiquetas think.
- Salida en Python plano sin bloques Markdown ni comentarios, adecuada para ejecucion directa.
- Contexto largo de hasta 262.144 tokens, con un presupuesto recomendado de 34.048 tokens para 3DCodeBench.
- No se menciona soporte de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Generacion automatizada de activos 3D: a partir de una descripcion textual de un objeto (por ejemplo, una silla de madera con respaldo curvado y cinco listones verticales), el modelo produce un script de Python que, ejecutado en Blender 5.0, construye la geometria en el origen. Es adecuado porque su ajuste fino esta especificamente orientado a esta tarea y su salida es codigo ejecutable sin formato adicional.
- Pipelines de prototipado rapido en estudios de diseno: permite convertir especificaciones de producto en scripts parametricos reutilizables, reduciendo el trabajo manual de modelado procedural en Blender.
- Evaluacion y benchmarking de generacion de codigo 3D: el modelo esta disenado para ejecutarse contra 3DCodeBench con un presupuesto de contexto y tokens de salida documentado, lo que facilita comparaciones reproducibles con otros modelos.
- Integracion en herramientas internas de creacion de escenas: el script generado puede incorporarse a un flujo que abra Blender en modo headless, ejecute el script y exporte el objeto resultante, siempre tras revisar el codigo por motivos de seguridad.
- Asistencia a artistas tecnicos: el modelo puede generar borradores de scripts para objetos o ensamblajes coherentes (por ejemplo, muebles con proporciones y detalles especificados), que el artista refina posteriormente.
- Generacion de codigo Python general en entornos con soporte de transformers y `trust_remote_code=True`, aunque para esta tarea existen alternativas mas probadas y sin codigo personalizado.
- Procesamiento de descripciones largas: gracias a su contexto de hasta 262.144 tokens, puede manejar descripciones extensas o prompts de sistema detallados, ajustando `--session-len` o `--max-new-tokens` segun la memoria disponible.

## Benchmarks y rendimiento

| Benchmark | Resultado | Detalles |
|---|---|---|
| 3DCodeBench (evaluacion original con vLLM Ascend) | 173 de 212 tareas con script ejecutable (81,60%) | 172 de ellas produjeron geometria valida |
| 3DCodeBench (contexto) | Presupuesto de 34.048 tokens | Incluye prompt de sistema, descripcion y plantilla de chat; reserva 32.768 tokens de salida |
| Otros benchmarks (MMLU, HumanEval, GSM8K, etc.) | no disponible | No se han publicado resultados en la informacion disponible |

No se han publicado resultados de benchmarks adicionales en la informacion disponible. La model card menciona una seccion de "Additional runs" y una comparativa principal, pero su contenido no esta incluido en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en BF16 (aproximadamente 17,8 GB de repo), se necesita del orden de 18-20 GB de VRAM solo para los pesos, mas memoria para la cache KV; con cuantizacion no se dispone de datos en la informacion proporcionada.
- GPU recomendadas: la model card menciona una GPU CUDA con capacidad BF16 para la implementacion de referencia en Transformers; para el benchmark se uso vLLM Ascend (entorno Ascend). No se especifican modelos concretos de GPU.
- Cabe en GPU de consumo: no disponible; con 8,9B parametros en BF16 probablemente no cabe en GPUs de consumo de 16 GB o menos, pero no hay confirmacion en la informacion proporcionada.
- Opciones de despliegue: LMDeploy (recomendado para benchmarking, con `examples/run_lmdeploy.py`), Transformers 5.18.0 con `trust_remote_code=True` y dependencias `torch==2.9.1`, `accelerate==1.12.0`, `flash-linear-attention==0.5.1`, `fla-core==0.5.1`; vLLM Ascend para el benchmark original. No se menciona soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de comparacion con modelos alternativos en la informacion proporcionada. La model card menciona una comparativa principal en 3DCodeBench, pero no se incluyen los resultados de otros modelos. Como referencia de la misma familia, existen los checkpoints Sage-NCP-Preview-9B-Base, Sage-NCP-Preview-9B-Instruct y Sage-NCP-Preview-9B-Agent, todos de 8,9B parametros y licencia Apache 2.0, pero no se dispone de sus resultados comparativos.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Sage-NCP-Preview-9B-Blender | 8,9B | Hasta 262.144 tokens | Apache 2.0 | Hugging Face (internlm) |
| Sage-NCP-Preview-9B-Base | 8,9B (misma familia) | no disponible | Apache 2.0 | Hugging Face (internlm) |
| Sage-NCP-Preview-9B-Instruct | 8,9B (misma familia) | no disponible | Apache 2.0 | Hugging Face (internlm) |
| Sage-NCP-Preview-9B-Agent | 8,9B (misma familia) | no disponible | Apache 2.0 | Hugging Face (internlm) |

## Limitaciones y advertencias

- Riesgo de alucinacion: el modelo puede generar scripts con sintaxis Python valida pero incompatibles con la API de Blender 5.0 o con comportamiento no deseado; la model card advierte explicitamente que la comprobacion de sintaxis no verifica compatibilidad ni comportamiento, y recomienda revisar el script antes de ejecutarlo.
- Seguridad: el script generado puede borrar la escena actual de Blender; debe ejecutarse en una escena nueva y revisarse previamente.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Limitaciones de contexto: el presupuesto de 34.048 tokens de 3DCodeBench deja solo 1.280 tokens para prompt de sistema, descripcion y plantilla de chat cuando se reservan 32.768 tokens de salida; descripciones mas largas requieren aumentar `--session-len` o reducir `--max-new-tokens`.
- Idiomas: solo ingles y chino; no se garantiza el rendimiento en castellano.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo requiere `trust_remote_code=True`, lo que ejecuta codigo personalizado del checkpoint; la model card recomienda revisar los archivos Python incluidos antes de habilitarlo.
- Dependencias fragiles: la implementacion de referencia en Transformers requiere un entorno Python 3.12 con versiones concretas de torch, transformers, accelerate y flash-linear-attention; diferentes kernels pueden afectar a los resultados numericos.
- Clave inesperada: Transformers puede avisar de `model.concept_vq_pred_norm.weight` como clave inesperada; es un tensor usado solo en entrenamiento y se omite en inferencia.
- Uso en produccion: el modelo esta marcado como "Preview" y no se dispone de datos de estabilidad, latencia o throughput para cargas de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Blender
- Checkpoint Base: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Base
- Checkpoint Instruct: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Instruct
- Checkpoint Agent: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Agent
- Coleccion de checkpoints: https://huggingface.co/collections/internlm/sage-ncp-preview-9b-6b2b82c737ef6b5d09c34811
- Repositorio 3DCodeBench: https://github.com/gaoypeng/3dcodebench
- Prompt de sistema de 3DCodeBench: https://github.com/gaoypeng/3dcodebench/blob/ed9b49432de0b9c0ef3cadcb242f121edfc5acb4/prompts/text_to_3d_system_prompt.txt
- Paper (arXiv): https://arxiv.org/abs/2609.10715
