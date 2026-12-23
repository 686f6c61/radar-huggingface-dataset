# AXERA-TECH/Qwen3.5-9B-AX8860-llama.cpp

## Resumen

Qwen3.5-9B-AX8860-llama.cpp es una distribucion en formato GGUF del modelo Qwen3.5-9B, publicada por AXERA-TECH y orientada a la ejecucion en el chip AX8860 mediante llama.cpp. El modelo base, Qwen/Qwen3.5-9B, lo desarrolla el equipo Qwen (Alibaba) y es un modelo causal multimodal con codificador de vision, pensado para tareas de texto e imagen-a-texto. La ficha se centra en esta version cuantizada y adaptada para hardware AXERA, aunque conserva la licencia Apache 2.0 del modelo original.

Qwen3.5-9B integra una arquitectura hibrida que combina Gated DeltaNet (atencion lineal) con atencion con compuertas y una red feed-forward, lo que reduce el coste de inferencia en contextos largos. El modelo declara 9.000 millones de parametros (8.953.803.264 segun los metadatos del Hub), una longitud de contexto nativa de 262.144 tokens extensible hasta 1.010.000, y soporte para 201 idiomas y dialectos. La version de AXERA-TECH se distribuye como GGUF y esta etiquetada como image-text-to-text, lo que la hace relevante para despliegues en borde con capacidades multimodales.

La relevancia actual radica en que permite ejecutar un modelo multimodal de 9B con contexto muy largo en hardware especializado (AX8860) usando el ecosistema llama.cpp, sin depender de GPUs de datacenter. El repositorio ocupa 42,0 GB, coherente con multiples variantes de cuantizacion, y acumula 3.650 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con Vision Encoder; hibrida Gated DeltaNet + Gated Attention + FFN |
| Parametros totales | 9B (8.953.803.264 segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.010.000 |
| Tipos de cuantizacion | GGUF (Unsloth Dynamic 2.0); variantes concretas no detalladas |
| Idiomas soportados | 201 idiomas y dialectos (segun model card del modelo base) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo etiquetado tambien como transformers) |

Datos adicionales de arquitectura del modelo base: dimension oculta 4096, 32 capas, layout 8 x (3 x (Gated DeltaNet -> FFN) -> 1 x (Gated Attention -> FFN)), embedding de tokens 248.320 (padded), dimension intermedia FFN 12.288, 32 cabezas de atencion lineal para V y 16 para QK (dimension 128), 16 cabezas de atencion para Q y 4 para KV (dimension 256), dimension de RoPE 64 y MTP entrenado con multi-steps.

## Arquitectura y entrenamiento

El modelo base es un transformer causal multimodal con un codificador de vision acoplado mediante fusion temprana ("early fusion") sobre tokens multimodales. La columna vertebral del lenguaje alterna bloques de Gated DeltaNet, un mecanismo de atencion lineal, con bloques de Gated Attention clasica en una proporcion 3:1 dentro de cada grupo de 4 subcapas, seguidos de una FFN de dimension intermedia 12.288. Esta combinacion busca mantener calidad de atencion completa mientras reduce el coste computacional y de memoria en secuencias muy largas, lo que explica el contexto nativo de 262.144 tokens y su extension hasta 1.010.000.

El entrenamiento consta de pre-entrenamiento y post-entrenamiento. La model card menciona escalado de aprendizaje por refuerzo (RL) en entornos con millones de agentes y distribuciones de tareas progresivamente complejas, asi como una infraestructura de entrenamiento multimodal con eficiencia cercana al 100% respecto al entrenamiento solo de texto. No se detallan en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas concretas de RLHF o DPO. El modelo incorpora MTP (multi-token prediction) entrenado con multi-steps, una innovacion util para decodificacion especulativa.

## Capacidades

- Generacion de texto y razonamiento en contextos muy largos (hasta 262.144 tokens nativos).
- Comprension de imagenes y generacion de texto a partir de imagen (pipeline image-text-to-text).
- Razonamiento, codigo, matematicas y tareas de agentes, segun los benchmarks declarados por el autor del modelo base.
- Soporte multilingue amplio: 201 idiomas y dialectos.
- Capacidades de agente y razonamiento multi-paso, respaldadas por el entrenamiento con RL en entornos multi-agente.
- Modo de razonamiento con etiquetas think (heredado de la familia Qwen3.5).
- Compatibilidad con endpoints y despliegue en llama.cpp (tag endpoints_compatible).
- Capacidad de ajuste fino local mediante Unsloth, segun la model card.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con historiales muy extensos gracias a su ventana de 262.144 tokens, manteniendo coherencia en sesiones largas sin truncar contexto.
- Analisis de documentos e imagenes en borde: al combinar vision y contexto largo, puede procesar capturas, formularios o paginas escaneadas y responder preguntas sobre ellos en dispositivos con chip AX8860.
- Asistente de codigo en entornos locales: con soporte de razonamiento y generacion de codigo, puede integrarse en IDE o pipelines de revision en maquinas sin GPU de datacenter.
- Agentes autonomos multi-paso: su entrenamiento con RL en entornos multi-agente y su capacidad de razonamiento lo hacen adecuado para orquestar tareas encadenadas con tool calling, siempre que el runtime lo soporte.
- Traduccion y atencion multilingue: con 201 idiomas declarados, sirve para sistemas de traduccion o soporte en multiples regiones desde un unico modelo.
- Procesamiento de series largas de logs o transcripciones: la extension hasta 1.010.000 tokens permite analizar corpus extensos en una sola pasada.
- Despliegue en hardware especializado de bajo consumo: la version GGUF para AX8860 esta pensada para inferencia en dispositivos de borde, reduciendo coste energetico frente a GPUs dedicadas.

## Benchmarks y rendimiento

La model card del modelo base incluye una tabla comparativa (GPT-OSS-120B, GPT-OSS-20B, Qwen3-Next-80B-A3B-Thinking, Qwen3-30BA3B-Thinking-2507, Qwen3.5-9B y Qwen3.5-4B) con categorias como Knowledge & STEM y la metrica MMLU-Pro. Sin embargo, en la informacion proporcionada la tabla aparece truncada y no se incluyen los valores numericos completos. Por tanto:

No se han publicado resultados de benchmarks completos en la informacion disponible. Los unicos datos cualitativos indicados son que Qwen3.5 declara paridad con Qwen3 y superioridad frente a Qwen3-VL en razonamiento, codigo, agentes y comprension visual, segun el autor del modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia orientativa para un modelo de 9B en GGUF, las cuantizaciones de 4 bits suelen requerir del orden de 5-6 GB y las de 8 bits en torno a 9-10 GB, pero estas cifras no estan confirmadas en la informacion proporcionada.
- GPU recomendadas: no disponible. La version esta orientada especificamente al chip AXERA AX8860 mediante llama.cpp.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; al ser GGUF y compatible con llama.cpp, es plausible su ejecucion en GPUs de consumo con VRAM suficiente, pero no se detalla.
- Opciones de despliegue: llama.cpp (objetivo principal, segun el nombre del repositorio); el modelo base es compatible con Hugging Face Transformers, vLLM, SGLang y KTransformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.5-9B-AX8860-llama.cpp | 9B | 262.144 (extensible a 1.010.000) | apache-2.0 | GGUF en Hugging Face |
| Qwen3.5-4B | 4B | no disponible | no disponible | Hugging Face (modelo base) |
| Qwen3-30BA3B-Thinking-2507 | 30B (MoE) | no disponible | no disponible | Hugging Face |
| GPT-OSS-20B | 20B | no disponible | no disponible | no disponible |

La comparativa se limita a los modelos mencionados en la tabla de benchmarks del modelo base; no se dispone de datos de rendimiento numerico para establecer diferencias cuantitativas. Frente a Qwen3.5-4B, esta version duplica aproximadamente el tamano de parametros; frente a Qwen3-30BA3B-Thinking-2507 y GPT-OSS-20B, es un modelo denso de menor tamano pero con contexto nativo muy largo.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al ser un modelo entrenado con datos web multilingues, es esperable la presencia de sesgos habituales, pero no se detalla.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como todo modelo generativo, requiere verificacion en tareas factuales.
- Limitaciones de contexto o idioma: el contexto nativo es de 262.144 tokens; la extension hasta 1.010.000 puede degradar la calidad y aumentar el coste de memoria. El soporte de 201 idiomas es una declaracion del modelo base y no se detalla el rendimiento por idioma.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin restricciones copyleft, pero conviene revisar la licencia del modelo base y de los pesos GGUF derivados.
- Caveats para produccion: esta es una cuantizacion GGUF orientada a AX8860; el rendimiento puede diferir del modelo en precision completa. No se detallan las variantes de cuantizacion incluidas en el repo de 42,0 GB. La model card no documenta el proceso de cuantizacion especifico ni validaciones de calidad frente al modelo original. El pipeline declarado es image-text-to-text, pero no se confirma el soporte multimodal completo en el runtime AX8860.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AXERA-TECH/Qwen3.5-9B-AX8860-llama.cpp
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Guia de Unsloth para Qwen3.5: https://unsloth.ai/docs/models/qwen3.5
- Guia de ajuste fino de Qwen3.5 en Unsloth: https://unsloth.ai/docs/models/qwen3.5/fine-tune
- Documentacion de Unsloth Dynamic 2.0 GGUF: https://unsloth.ai/docs/basics/unsloth-dynamic-v2.0-gguf
- Repositorio de Unsloth: https://github.com/unslothai/unsloth/
- Comunidad Discord de Unsloth: https://discord.gg/unsloth
