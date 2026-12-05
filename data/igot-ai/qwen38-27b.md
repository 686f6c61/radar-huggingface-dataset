# igot-ai/qwen38-27b

## Resumen

igot-ai/qwen38-27b es un ajuste fino (fine-tuning) mediante LoRA del modelo base unsloth/Qwen3.8-27B, publicado por el usuario igot-ai en Hugging Face. El modelo esta especializado en la respuesta a preguntas sobre documentos (document-question-answering) y, en concreto, en el analisis de estados financieros (financial-statements) en vietnamita (vi). Se distribuye como un adaptador LoRA sobre el modelo base, con pesos en formato safetensors y compatibilidad con la libreria transformers.

El modelo resuelve el problema de extraer y razonar sobre informacion contenida en documentos financieros en vietnamita, incluyendo documentos con componente visual (image-text-to-text, pipeline docvqa). Al estar construido sobre Qwen3.8-27B, hereda la arquitectura y capacidades del modelo base, pero el ajuste LoRA lo orienta a un dominio muy concreto: la comprension de estados financieros en vietnamita.

Es relevante por su especializacion vertical: frente a modelos generalistas, un ajuste de dominio sobre un modelo de 27.000 millones de parametros puede ofrecer mayor precision en tareas de extraccion financiera, a costa de perder generalidad. Su licencia Apache 2.0 y su naturaleza de adaptador LoRA facilitan su integracion en pipelines existentes que ya usen el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada del modelo base Qwen3.8-27B, tag qwen3_5) |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | vietnamita (vi) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA sobre el modelo base) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (low-rank adaptation) construido sobre unsloth/Qwen3.8-27B. La arquitectura subyacente corresponde a la familia Qwen3.5 (tag qwen3_5), un transformer de 27.356.728.560 parametros totales segun los pesos en safetensors. Al tratarse de un adaptador, no se redistribuye el modelo completo, sino las matrices de bajo rango que modifican el comportamiento del modelo base.

No se dispone de informacion detallada sobre el dataset de entrenamiento, el numero de tokens utilizados, la composicion de los datos ni si se emplearon tecnicas de RLHF o DPO. Los tags indican que el ajuste se orienta a document-question-answering, docvqa, finanzas, estados financieros y conversacion en vietnamita. El tamano del repositorio (55,2 GB) sugiere que se incluyen pesos del adaptador y posiblemente artefactos adicionales, aunque no se detalla su contenido.

## Capacidades

- Respuesta a preguntas sobre documentos (document-question-answering), incluyendo documentos con componente visual (image-text-to-text).
- Analisis de estados financieros (financial-statements) en vietnamita.
- Comprension de documentos financieros con posible contenido visual (docvqa).
- Generacion de texto conversacional en vietnamita.
- Capacidades heredadas del modelo base Qwen3.8-27B (razonamiento, codigo, matematicas), aunque el ajuste LoRA puede haber reducido su generalidad.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al vietnamita segun los tags del modelo.

## Casos de uso

- Extraccion de datos de estados financieros: el modelo puede procesar documentos financieros en vietnamita y responder preguntas sobre partidas concretas (ingresos, gastos, balances), aprovechando su ajuste especifico en financial-statements.
- Analisis de informes anuales: dado un informe anual en vietnamita, el modelo puede responder consultas sobre cifras clave y tendencias, adecuado por su entrenamiento en document-question-answering.
- Procesamiento de documentos con tablas e imagenes: al soportar image-text-to-text, puede manejar documentos financieros escaneados o con formato visual, util en digitalizacion de archivos contables.
- Asistencia a analistas financieros: como herramienta conversacional en vietnamita para consultar rapidamente datos de estados financieros sin revisar manualmente el documento completo.
- Automatizacion de due diligence: el modelo puede responder preguntas repetitivas sobre multiples estados financieros, reduciendo el tiempo de revision manual en procesos de auditoria.
- Integracion en pipelines de transformers: al ser compatible con la libreria transformers y distribuirse como adaptador LoRA, puede cargarse sobre el modelo base en flujos existentes de procesamiento documental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica para el adaptador; al requerir el modelo base Qwen3.8-27B (27.356.728.560 parametros), la inferencia en precision completa (fp16/bf16) requiere aproximadamente 55 GB de VRAM, y en cuantizacion de 8 bits alrededor de 27-28 GB.
- GPU recomendadas: para el modelo base en fp16 se requieren GPUs como A100 80 GB o H100 80 GB; en cuantizacion 8 bits podria caber en A100 40 GB o RTX 6000 Ada.
- ¿Cabe en consumer GPU? En cuantizacion de 4 bits (aproximadamente 14-16 GB) podria caber en RTX 4090 (24 GB) o RTX 3090 (24 GB), aunque no se dispone de datos oficiales de cuantizacion para este adaptador.
- Opciones de despliegue: transformers (libreria indicada en los tags); compatibilidad con vLLM, llama.cpp, Ollama o TGI no disponible en la informacion proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Especializacion | Disponibilidad |
|---|---|---|---|---|---|
| igot-ai/qwen38-27b | 27.356.728.560 | no disponible | apache-2.0 | Document QA financiero en vietnamita (LoRA) | Gated en Hugging Face |
| unsloth/Qwen3.8-27B (base) | 27.356.728.560 | no disponible | no disponible | Modelo generalista | Hugging Face |
| Qwen3.5 (familia base) | no disponible | no disponible | no disponible | Modelo generalista | Hugging Face |

La comparativa se limita al modelo base del que deriva, ya que no se dispone de informacion sobre otros ajustes especializados en document QA financiero en vietnamita con los que contrastarlo.

## Limitaciones y advertencias

- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar el modelo.
- Especializacion estrecha: el ajuste LoRA esta orientado a document QA financiero en vietnamita, por lo que su rendimiento en otras tareas o idiomas puede degradarse respecto al modelo base.
- Idioma limitado: los tags solo indican vietnamita (vi); no se garantiza buen rendimiento en castellano u otros idiomas.
- Riesgo de alucinacion: como todo modelo generativo, puede producir cifras o datos financieros incorrectos; en dominio financiero esto es especialmente critico y requiere verificacion humana.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Limitaciones de contexto: no se ha publicado la longitud de contexto del modelo base ni del adaptador.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al ser un adaptador sobre un modelo base, deben respetarse tambien las condiciones del modelo base unsloth/Qwen3.8-27B.
- Caveat para produccion: al ser un adaptador LoRA, requiere cargar el modelo base; verificar la compatibilidad de versiones de transformers y la integridad del adaptador antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/igot-ai/qwen38-27b
- Modelo base: https://huggingface.co/unsloth/Qwen3.8-27B
