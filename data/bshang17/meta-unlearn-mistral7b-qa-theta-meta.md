# bshang17/meta-unlearn-mistral7b-qa-theta-meta

## Resumen

meta-unlearn-mistral7b-qa-theta-meta es un checkpoint derivado de Mistral-7B-Instruct-v0.1, publicado por el usuario bshang17 en Hugging Face. No se trata de un modelo nuevo entrenado desde cero, sino del resultado de un proceso de "unlearning" (desaprendizaje) orientado a reducir la tasa de alucinacion en tareas de respuesta a preguntas con contexto (QA). El punto de partida es un checkpoint intermedio denominado theta_meta, obtenido tras un meta-unlearning sobre respuestas de resumen del dataset RAGTruth con 20 pasos externos de 10 pasos internos de desaprendizaje cada uno.

Sobre esa base, el autor aplica un desaprendizaje en tiempo de test (test-time unlearning) especificamente sobre las respuestas del subconjunto QA Baseless de RAGTruth, es decir, respuestas que no estan respaldadas por el pasaje de contexto. El checkpoint publicado corresponde al paso de desaprendizaje en tiempo de test con la menor tasa de alucinacion en el subconjunto QA Conflict (respuestas que contradicen el pasaje), evaluado sobre datos reservados y dentro de una ventana de 50 pasos.

El modelo conserva la arquitectura y el tokenizador de Mistral-7B-Instruct-v0.1, con 7.241.732.096 parametros en pesos bf16 y un repositorio de 14,5 GB. Su interes es fundamentalmente de investigacion: ilustra una tecnica de mitigacion de alucinaciones mediante ajuste selectivo de pesos, no un modelo listo para produccion. No hay pipeline declarado, ni licencia, ni idiomas documentados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Mistral-7B-Instruct-v0.1) |
| Parametros totales | 7.241.732.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la de Mistral-7B-Instruct-v0.1 es 8.192 tokens, no confirmado en esta ficha) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Mistral-7B-Instruct-v0.1: un transformer decoder-only de 7.241.732.096 parametros con atencion de ventana deslizante y atención completa combinadas, aunque la model card no detalla estos aspectos y se heredan del modelo base. El tokenizador y la plantilla de chat son tambien los de Mistral-7B-Instruct-v0.1, por lo que la interfaz de uso coincide con la del modelo original.

El entrenamiento no es un preentrenamiento ni un ajuste instructivo al uso, sino un procedimiento de desaprendizaje en dos fases. Primero, un meta-unlearning sobre respuestas de resumen de RAGTruth, con 20 pasos externos compuestos de 10 pasos internos cada uno, que produce el checkpoint theta_meta. Segundo, un desaprendizaje en tiempo de test sobre las respuestas QA Baseless de RAGTruth, ejecutado durante hasta 50 pasos; el checkpoint publicado es el que minimiza la tasa de alucinacion en el conjunto QA Conflict reservado. No se documentan el numero de tokens de entrenamiento, la composicion completa del dataset ni el uso de RLHF o DPO. La innovacion tecnica es precisamente el esquema de meta-unlearning combinado con ajuste en tiempo de test para suprimir respuestas no fundamentadas.

## Capacidades

- Generacion de texto y respuesta a preguntas con contexto, heredadas de Mistral-7B-Instruct-v0.1.
- Razonamiento basico y generacion de codigo, limitados por el modelo base de 7B.
- Capacidad de seguir la plantilla de chat de Mistral-7B-Instruct-v0.1.
- Mitigacion de alucinaciones en QA: el objetivo declarado del checkpoint es reducir respuestas no respaldadas o contradictorias respecto al pasaje.
- Soporte de tool calling: no disponible de forma explicita en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Investigacion sobre mitigacion de alucinaciones: sirve como checkpoint de referencia para comparar tecnicas de unlearning frente a metodos de prompting o RAG, dado que el autor documenta el paso concreto con menor tasa de alucinacion en QA Conflict.
- Evaluacion de robustez en QA con contexto: util para medir como responde el modelo cuando el pasaje no respalda o contradice la pregunta, usando el subconjunto QA Baseless y QA Conflict de RAGTruth.
- Reproduccion de experimentos de meta-unlearning: el checkpoint theta_meta y el paso de test-time permiten replicar la curva de desaprendizaje descrita en la model card.
- Estudio de degradacion de capacidades: permite analizar si el desaprendizaje selectivo afecta a tareas generales del modelo base, comparando contra Mistral-7B-Instruct-v0.1.
- Base para pipelines de RAG con control de fidelidad: puede integrarse como variante de evaluacion para analizar la tasa de respuestas no fundamentadas en sistemas de recuperacion aumentada.
- Analisis de seguridad y sesgos en modelos ajustados: al ser un checkpoint experimental sin licencia documentada, es adecuado para entornos de laboratorio y no para despliegues comerciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona la metrica interna de tasa de alucinacion en QA Conflict dentro de una ventana de 50 pasos de test-time unlearning, sin cifras numericas concretas.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 14,5 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 20-24 GB.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 8-9 GB para pesos, aunque no se publican variantes cuantizadas.
- VRAM estimada en cuantizacion de 4 bits: alrededor de 4-5 GB para pesos, si se generan pesos GGUF o GPTQ a partir del checkpoint bf16.
- GPU recomendadas: A100 40/80 GB, H100 para mayor throughput; RTX 4090 (24 GB) para inferencia en bf16; RTX 3090/4080 (16-24 GB) en cuantizacion.
- Cabe en GPU de consumo: si, en RTX 4090 en bf16 y en GPUs de 8-16 GB con cuantizacion.
- Opciones de despliegue: transformers con el tokenizador y plantilla de chat de Mistral-7B-Instruct-v0.1; vLLM, TGI o llama.cpp tras conversion a los formatos correspondientes.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| meta-unlearn-mistral7b-qa-theta-meta | 7.241.732.096 | no disponible | Desaprendizaje de alucinaciones en QA | no disponible | Hugging Face (0 descargas) |
| Mistral-7B-Instruct-v0.1 | 7.241.732.096 | 8.192 tokens (segun documentacion del modelo base) | Modelo instructivo general | Apache 2.0 (segun el modelo base) | Hugging Face |
| Mistral-7B-v0.1 | 7.241.732.096 | 8.192 tokens (segun documentacion del modelo base) | Modelo base de lenguaje | Apache 2.0 (segun el modelo base) | Hugging Face |

No se dispone de datos de rendimiento comparativo en benchmarks para el checkpoint analizado, por lo que la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Modelo experimental de investigacion: no hay pipeline declarado ni documentacion de uso en produccion.
- Licencia no disponible: no se puede confirmar si se permite uso comercial; debe tratarse como restringido hasta verificacion.
- Idiomas no documentados: se desconoce el soporte multilingue real.
- Riesgo de alucinacion residual: el desaprendizaje reduce la tasa en QA Conflict, pero no la elimina; el propio autor reporta una ventana de evaluacion de 50 pasos.
- Posible degradacion de capacidades generales: el ajuste selectivo sobre QA puede afectar al rendimiento en otras tareas del modelo base, algo no cuantificado en la informacion disponible.
- Sesgos: no documentados; se heredan los del modelo base Mistral-7B-Instruct-v0.1.
- Contexto maximo: no confirmado en la model card; debe verificarse antes de usarlo con entradas largas.
- Repositorio sin descargas ni likes: no hay evidencia de validacion por parte de la comunidad.
- Fecha de creacion futura respecto a la fecha actual: el checkpoint figura creado el 2026-12-09, lo que conviene tener en cuenta al evaluar su vigencia.

## Enlaces

- Hugging Face: https://huggingface.co/bshang17/meta-unlearn-mistral7b-qa-theta-meta
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.1
- Dataset RAGTruth: no disponible en la informacion proporcionada
- Paper o blog del autor: no disponible en la informacion proporcionada
- Repositorio de codigo: no disponible en la informacion proporcionada
