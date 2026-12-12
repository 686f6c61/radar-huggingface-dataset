# AndrPixel/DeepSeek-R1-0528-Qwen3-8B-GGUF-mirror

## Resumen

DeepSeek-R1-0528-Qwen3-8B es un modelo de lenguaje de 8.190.735.360 parametros (aproximadamente 8,19 mil millones) desarrollado por DeepSeek y destilado sobre la base de Qwen3-8B. El modelo combina la capacidad de razonamiento de la familia DeepSeek-R1 (en su version de mayo de 2025, "0528") con la arquitectura densa de Qwen3-8B, lo que lo convierte en una opcion compacta para tareas de razonamiento paso a paso, matematicas y generacion de codigo en entornos con recursos limitados.

La ficha que nos ocupa, sin embargo, no es la publicacion oficial: se trata de un espejo no oficial creado por el usuario AndrPixel que copia byte a byte el archivo `DeepSeek-R1-0528-Qwen3-8B-Q4_K_M.gguf` del repositorio de Unsloth. El espejo mantiene el mismo SHA-256 que el original y se distribuye bajo licencia MIT. Su relevancia es limitada: sirve como copia de verificacion y para pruebas de infraestructura, no como fuente canonica del modelo.

Al ser una copia de un archivo GGUF cuantizado en Q4_K_M, las capacidades reales del modelo son las del original de DeepSeek/Unsloth, no las de este repositorio. Cualquier evaluacion tecnica debe remitirse al repositorio original de Unsloth o a la publicacion de DeepSeek.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (basado en Qwen3-8B, con destilacion de razonamiento de DeepSeek-R1-0528) |
| Parametros totales | 8.190.735.360 (aproximadamente 8,19 B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen3-8B soporta contextos largos, pero el dato no se confirma aqui) |
| Tipos de cuantizacion | Q4_K_M (unico archivo presente en este espejo) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer denso de aproximadamente 8,19 mil millones de parametros construido sobre Qwen3-8B. La version "DeepSeek-R1-0528" hace referencia a la iteracion de mayo de 2025 de la familia DeepSeek-R1, en la que DeepSeek mejoro las capacidades de razonamiento del modelo original. En este caso, el conocimiento de razonamiento se transfiere a un modelo mas pequeno mediante destilacion, un enfoque habitual para llevar cadenas de razonamiento a modelos que caben en hardware de consumo.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. Tampoco se detalla si el modelo emplea tecnicas como decodificacion especulativa o atencion lineal. El unico artefacto tecnico verificable de este repositorio es el archivo GGUF cuantizado en Q4_K_M, cuya integridad se garantiza mediante el SHA-256 `a86349a4180c4e6bb43f874c29c404fa2be3f90b15509bd6d86f697dba724ec1`, identico al del repositorio de Unsloth en la revision `eb48357c179d34dbf515983f798dfb8752a0f261`.

## Capacidades

- Generacion de texto y razonamiento paso a paso, heredadas de la destilacion de DeepSeek-R1-0528; el modelo produce cadenas de razonamiento con etiquetas think.
- Resolucion de problemas matematicos y de logica, orientada a tareas que requieren descomposicion en pasos.
- Generacion y explicacion de codigo en lenguajes habituales, aunque sin datos de benchmarks en esta ficha.
- Conversacion multi-turno (tag `conversational` en el repositorio).
- Compatibilidad con endpoints de inferencia (tag `endpoints_compatible`).
- Uso de tecnicas de cuantizacion con imatrix (tag `imatrix`), lo que sugiere que la cuantizacion Q4_K_M se genero con matrices de importancia.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Capacidades multimodales (vision, audio): no disponibles.
- Idiomas: no disponibles; el modelo base Qwen3 tiene cobertura multilingue amplia, pero no se confirma en esta ficha.

## Casos de uso

- Razonamiento matematico asistido: el modelo puede emplearse para resolver problemas de algebra, calculo o estadistica mostrando el desarrollo paso a paso, gracias a la destilacion de DeepSeek-R1-0528. Es adecuado para entornos educativos o de analisis tecnico donde se requiere trazabilidad del razonamiento.
- Generacion de codigo en local: al ser un GGUF Q4_K_M de unos 5 GB, puede ejecutarse en estaciones de trabajo con GPU de consumo para autocompletar funciones, generar tests o explicar fragmentos de codigo sin depender de la nube.
- Asistente de documentacion tecnica: con capacidad conversacional multi-turno, puede integrarse en herramientas de consulta interna para responder preguntas sobre APIs o guias, manteniendo el contexto de la conversacion.
- Prototipado de agentes de razonamiento: util para experimentar con pipelines de multi-step reasoning en local antes de escalar a modelos mayores, ya que el coste de inferencia es bajo.
- Verificacion de integridad de artefactos: el propio repositorio sirve como caso de uso para validar descargas mediante SHA-256 en pipelines de MLOps, comprobando que el archivo GGUF coincide con el original de Unsloth.
- Educacion e investigacion: apropiado para estudiar el comportamiento de modelos destilados de razonamiento en tamano compacto, comparando sus cadenas de pensamiento con las de modelos mayores.
- Despliegue en entornos con recursos limitados: al caber en GPUs de consumo y en CPU con llama.cpp, puede usarse en laboratorios o dispositivos sin acceso a aceleradores de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa aproximadamente 5 GB, por lo que se necesitan al menos 6-7 GB de VRAM para cargarlo con margen para el contexto.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090; en el ambito profesional, A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM (RTX 3060 Ti, RTX 3070, RTX 4060, RTX 4070, entre otras).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, vLLM (con soporte GGUF limitado), TGI (con conversion a safetensors), y endpoints compatibles con la API de Hugging Face.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DeepSeek-R1-0528-Qwen3-8B (este espejo) | 8,19 B | no disponible | MIT | GGUF Q4_K_M | Copia no oficial de Unsloth |
| DeepSeek-R1-Distill-Qwen-7B | 7,6 B | 128 K (segun model card oficial) | MIT | safetensors, GGUF | Destilado previo de R1 sobre Qwen2.5 |
| Qwen3-8B | 8,2 B | 128 K (segun model card oficial) | Apache 2.0 | safetensors, GGUF | Modelo base sin destilacion de razonamiento |
| Llama-3.1-8B-Instruct | 8,0 B | 128 K | Llama 3.1 Community License | safetensors, GGUF | Alternativa generalista con licencia restrictiva |

La comparacion se basa en caracteristicas publicas de los modelos citados; los datos de contexto de este espejo no se confirman en la informacion proporcionada.

## Limitaciones y advertencias

- Es un espejo no oficial: no ha sido publicado por DeepSeek ni por Unsloth, por lo que no debe citarse como fuente canonica del modelo.
- El repositorio solo contiene un archivo GGUF en Q4_K_M; no hay safetensors ni otras cuantizaciones, lo que limita su uso a inferencia y no a fine-tuning.
- La cuantizacion Q4_K_M introduce perdida de precision respecto al modelo original en fp16/bf16; los resultados pueden diferir de los reportados para el modelo completo.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede generar razonamientos plausibles pero incorrectos, especialmente en matematicas y codigo; se recomienda verificacion humana en produccion.
- Sesgos conocidos: no se documentan en la informacion disponible; el modelo hereda los sesgos de los datos de entrenamiento de DeepSeek y Qwen, no auditados en esta ficha.
- Idiomas soportados: no confirmados; el rendimiento en castellano no esta verificado.
- Licencia MIT: permite uso comercial, pero al ser una copia de un modelo derivado conviene revisar la licencia del modelo base original (Qwen3-8B, Apache 2.0) y la de DeepSeek-R1 para asegurar el cumplimiento.
- El tag `region:us` y la fecha de creacion (2026-12-12) sugieren un repositorio reciente y con pocas descargas (0), sin validacion comunitaria.
- No se dispone de informacion sobre tool calling, agentes o modo thinking explicito en esta ficha; debe verificarse en el repositorio original de Unsloth.

## Enlaces

- Repositorio de este espejo: https://huggingface.co/AndrPixel/DeepSeek-R1-0528-Qwen3-8B-GGUF-mirror
- Repositorio original de Unsloth: https://huggingface.co/unsloth/DeepSeek-R1-0528-Qwen3-8B-GGUF
- Repositorio de DeepSeek-R1 (familia): https://huggingface.co/deepseek-ai/DeepSeek-R1
- Repositorio de Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Paper de DeepSeek-R1: https://arxiv.org/abs/2501.12948
