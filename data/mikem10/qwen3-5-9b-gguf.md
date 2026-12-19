# MikeM10/Qwen3.5-9B-GGUF

## Resumen

Qwen3.5-9B-GGUF es la distribucion en formato GGUF del modelo Qwen3.5-9B, desarrollado por el equipo Qwen (Alibaba) y cuantizado por el usuario MikeM10 siguiendo la metodologia Unsloth Dynamic 2.0. Se trata de un modelo causal de lenguaje con codificador de vision, orientado a tareas multimodales (image-text-to-text), con 8.953.803.264 parametros y una longitud de contexto nativa de 262.144 tokens, extensible hasta 1.010.000 tokens.

El modelo emplea una arquitectura hibrida que combina Gated Delta Networks (atencion lineal) con atencion completa con compuerta (Gated Attention), lo que reduce el coste computacional en contextos largos manteniendo capacidad expresiva. Segun la model card, Qwen3.5 integra fusion temprana de tokens multimodales, entrenamiento con RL a escala de millones de agentes y soporte para 201 idiomas y dialectos.

Su relevancia practica radica en que ofrece capacidades de vision, razonamiento y agentes en un tamano de 9B parametros, con licencia Apache 2.0 y pesos en GGUF, lo que permite ejecucion local en hardware de consumo mediante llama.cpp u Ollama. El repositorio ocupa 147,8 GB, lo que indica la presencia de multiples niveles de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con Vision Encoder; hibrida Gated DeltaNet + Gated Attention; layout 8 x (3 x (Gated DeltaNet -> FFN) -> 1 x (Gated Attention -> FFN)) |
| Parametros totales | 8.953.803.264 (9B) |
| Parametros activos | no disponible (la model card no declara configuracion MoE para esta variante de 9B) |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.010.000 tokens |
| Tipos de cuantizacion | GGUF con cuantizacion dinamica Unsloth Dynamic 2.0 (niveles concretos no detallados en la informacion disponible) |
| Idiomas soportados | 201 idiomas y dialectos segun la model card; lista concreta no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio derivado); el modelo base Qwen/Qwen3.5-9B se distribuye en formato Hugging Face Transformers |
| Dimension oculta | 4096 |
| Vocabulario (embedding) | 248.320 (padded) |
| Numero de capas | 32 |
| Cabezas Gated DeltaNet | 32 para V y 16 para QK; dimension de cabeza 128 |
| Cabezas Gated Attention | 16 para Q y 4 para KV; dimension de cabeza 256; RoPE dim 64 |
| Dimension intermedia FFN | 12.288 |
| MTP | Entrenado con multi-steps |
| Tamano del repositorio | 147,8 GB |

## Arquitectura y entrenamiento

Qwen3.5-9B es un modelo causal de lenguaje con codificador de vision, entrenado en dos fases: pre-entrenamiento y post-entrenamiento. La arquitectura combina capas de Gated DeltaNet (un mecanismo de atencion lineal) con capas de Gated Attention clasica en un patron repetido de 8 bloques, cada uno con tres sub-bloques de Gated DeltaNet seguidos de uno de Gated Attention. Esta hibridacion busca alto rendimiento en inferencia con baja latencia y coste reducido, especialmente en ventanas de contexto muy largas. El modelo incluye Multi-Token Prediction (MTP) entrenado con multiples pasos, lo que habilita decodificacion especulativa.

Segun la model card, el entrenamiento emplea fusion temprana sobre tokens multimodales, logrando paridad con Qwen3 y superando a los modelos Qwen3-VL en benchmarks de razonamiento, codigo, agentes y comprension visual. El post-entrenamiento incluye RL escalado a entornos de millones de agentes con distribuciones de tareas progresivamente complejas. La infraestructura de entrenamiento reporta cerca del 100% de eficiencia en entrenamiento multimodal respecto al entrenamiento solo de texto. No se detallan en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO de forma explicita.

## Capacidades

- Generacion de texto y razonamiento multimodal (image-text-to-text) mediante codificador de vision integrado.
- Razonamiento avanzado, codigo y matematicas, con paridad declarada frente a Qwen3 y mejora sobre Qwen3-VL.
- Comprension visual: descripcion de imagenes, respuesta a preguntas sobre imagenes y tareas de vision-lenguaje.
- Capacidades de agente y razonamiento multi-paso, respaldadas por entrenamiento con RL en entornos de agentes.
- Soporte multilingue amplio: 201 idiomas y dialectos segun la model card.
- Contexto largo nativo de 262.144 tokens, extensible hasta 1.010.000 tokens, adecuado para documentos extensos y conversaciones multi-turno largas.
- Compatibilidad con tool calling y function calling: la model card menciona compatibilidad con endpoints y con frameworks de despliegue (Transformers, vLLM, SGLang, KTransformers), aunque no detalla el formato exacto de llamadas a herramientas.
- Modo de razonamiento: la model card menciona variantes Thinking en la familia Qwen3.5; no se confirma en la informacion disponible si esta variante de 9B expone etiquetas think de forma explicita.
- Multi-Token Prediction (MTP) para decodificacion especulativa.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a sus 262.144 tokens nativos, manteniendo el historial completo de la interaccion sin truncar.
- Analisis de documentos extensos con imagenes: al combinar codificador de vision y contexto de 262K tokens, permite procesar informes, contratos o articulos con figuras y tablas en una sola pasada.
- Generacion de codigo en produccion: su rendimiento declarado en benchmarks de codigo y su compatibilidad con vLLM y SGLang lo hacen apto para integrarse en pipelines de CI/CD y asistentes de programacion.
- Agentes autonomos multi-paso: el entrenamiento con RL en entornos de agentes y el soporte de tool calling permiten construir flujos de automatizacion que encadenan llamadas a herramientas y razonamiento intermedio.
- Despliegue local en estaciones de trabajo: al estar en formato GGUF, puede ejecutarse con llama.cpp u Ollama en equipos con GPU de consumo, habilitando asistentes privados sin conexion a la nube.
- Procesamiento multilingue global: con 201 idiomas y dialectos, es adecuado para sistemas de traduccion, moderacion de contenido y atencion al cliente en mercados internacionales.
- Extraccion de informacion de imagenes y documentos escaneados: el pipeline image-text-to-text permite tareas de OCR asistido, resumen de capturas y clasificacion visual.
- Fine-tuning local: la model card indica que el modelo puede ajustarse localmente con Unsloth, lo que facilita adaptaciones a dominios especificos con recursos limitados.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa de benchmarks de lenguaje que enfrenta a Qwen3.5-9B con GPT-OSS-120B, GPT-OSS-20B, Qwen3-Next-80B-A3B-Thinking y Qwen3-30BA3B-Thinking-2507, ademas de Qwen3.5-4B. Sin embargo, en la informacion proporcionada solo aparece la cabecera y la fila de categoria "Knowledge & STEM" con la metrica MMLU-Pro, sin los valores numericos asociados. Por tanto, no es posible reproducir cifras concretas.

No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card remite a una imagen externa (`qwen3.5_small_size_score.png`) y al blog oficial de Qwen3.5 para consultar los resultados completos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Como referencia orientativa basada en el tamano de 9B parametros, las cuantizaciones GGUF de 4 a 8 bits suelen requerir entre aproximadamente 5 y 10 GB de VRAM, pero estos valores no estan confirmados en la ficha del autor.
- GPU recomendadas: no especificadas en la informacion disponible. El modelo base declara compatibilidad con vLLM, SGLang y KTransformers, orientados a GPUs de datacenter (A100, H100) para despliegues de alto throughput.
- Cabe en GPU de consumo: si, al distribuirse en GGUF con cuantizacion dinamica Unsloth Dynamic 2.0, esta pensado para ejecucion local en GPUs de consumo mediante llama.cpp u Ollama. Los modelos concretos de GPU no se detallan.
- Opciones de despliegue: llama.cpp, Ollama y otros runners compatibles con GGUF para la variante cuantizada; vLLM, SGLang, KTransformers y Hugging Face Transformers para el modelo base en formato original.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. La model card menciona que la arquitectura hibrida ofrece "alto throughput con minima latencia", pero sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-9B-GGUF (este) | 9B | 262.144 (extensible a 1.010.000) | Apache 2.0 | GGUF | Multimodal, hibrido Gated DeltaNet + Gated Attention |
| Qwen3.5-4B | no disponible | no disponible | Apache 2.0 (segun modelo base de la familia) | no disponible | Version menor de la misma familia, incluida en la tabla comparativa de la model card |
| Qwen3-30BA3B-Thinking-2507 | 30B (MoE, activos no disponibles) | no disponible | no disponible | no disponible | Comparado en la tabla de benchmarks de la model card |
| Qwen3-Next-80B-A3B-Thinking | 80B (MoE, 3B activos segun nomenclatura) | no disponible | no disponible | no disponible | Comparado en la tabla de benchmarks de la model card |
| GPT-OSS-20B | 20B | no disponible | no disponible | no disponible | Comparado en la tabla de benchmarks de la model card |
| GPT-OSS-120B | 120B | no disponible | no disponible | no disponible | Comparado en la tabla de benchmarks de la model card |

Los datos de rendimiento comparativo no estan disponibles en la informacion proporcionada, ya que la tabla de benchmarks de la model card aparece truncada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible. Como modelo entrenado con datos web a gran escala, es esperable la presencia de sesgos culturales y linguisticos no cuantificados.
- Riesgo de alucinacion: no se reportan tasas de alucinacion. En tareas de vision-lenguaje y contexto largo, el riesgo de generar contenido incorrecto con apariencia de certeza debe mitigarse con verificacion externa.
- Limitaciones de contexto o idioma: aunque se declaran 201 idiomas, el rendimiento por idioma no esta desglosado; los idiomas de baja representacion pueden degradarse. El contexto maximo practico depende de la cuantizacion y de la VRAM disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion. La licencia se hereda del modelo base Qwen/Qwen3.5-9B; conviene revisar el archivo LICENSE enlazado en la model card.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes y fue creado en diciembre de 2026, por lo que es una cuantizacion reciente sin validacion comunitaria extensa. El tamano de 147,8 GB sugiere multiples ficheros GGUF; verificar la integridad de los archivos antes de desplegar. Al ser una cuantizacion de terceros, puede introducir perdidas de precision respecto al modelo base original.
- La tabla de benchmarks de la model card esta incompleta en la informacion disponible, por lo que las afirmaciones de rendimiento no pueden verificarse con cifras.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MikeM10/Qwen3.5-9B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
- Guia de ejecucion local de Qwen3.5 (Unsloth): https://unsloth.ai/docs/models/qwen3.5
- Guia de fine-tuning de Qwen3.5 (Unsloth): https://unsloth.ai/docs/models/qwen3.5/fine-tune
- Documentacion de Unsloth Dynamic 2.0 GGUF: https://unsloth.ai/docs/basics/unsloth-dynamic-v2.0-gguf
- Repositorio Unsloth en GitHub: https://github.com/unslothai/unsloth/
- Comunidad Discord de Unsloth: https://discord.gg/unsloth
- Blog oficial de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
