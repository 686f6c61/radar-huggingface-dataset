# MikeM10/Qwen3.8-27B-GGUF

## Resumen

Qwen3.8-27B-GGUF es la distribucion en formato GGUF del modelo Qwen3.8-27B, un modelo de lenguaje causal denso de 27.320.697.856 parametros desarrollado por el equipo Qwen y cuantizado por el usuario MikeM10 siguiendo la metodologia Unsloth Dynamic 3.1. Se trata de un modelo nativo de vision-lenguaje que entiende imagenes y videos, con una longitud de contexto nativa de 262.144 tokens extensible hasta 1.000.000, y que incorpora control flexible de razonamiento (modo thinking activado por defecto, desactivable por peticion y ajustable mediante `reasoning_effort`).

El modelo se apoya en la base arquitectonica de Qwen3.5 y sustituye la atencion clasica por un layout hibrido de 16 bloques compuestos por tres capas de Gated DeltaNet (atencion lineal) seguidas de una capa de Gated Attention, lo que reduce el coste computacional en contextos largos. Incluye Multi-Token Prediction (MTP) entrenado en varios pasos y un codificador de vision acoplado al LM. La relevancia de esta ficha concreta es que ofrece pesos cuantizados listos para ejecutar en llama.cpp, Ollama y otros runners GGUF, con un repositorio de 480,4 GB que agrupa multiples niveles de cuantizacion, bajo licencia Apache 2.0.

Es importante senalar que el repositorio no registra descargas ni likes en el momento de la consulta y que la model card esta heredada de la documentacion de Unsloth para Qwen3.8, sin resultados de benchmarks propios del autor de la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido con Vision Encoder: 16 x (3 x (Gated DeltaNet -> FFN) -> 1 x (Gated Attention -> FFN)); atencion lineal + atencion completa |
| Parametros totales | 27.320.697.856 (27B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos, extensible hasta 1.000.000 |
| Tipos de cuantizacion | GGUF con imatrix; niveles concretos no disponibles (el repo agrupa multiples variantes, 480,4 GB en total) |
| Idiomas soportados | No disponibles en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base Qwen/Qwen3.8-27B) |
| Dimension oculta | 5120 |
| Numero de capas | 64 |
| Token embedding | 248.320 (padded) |
| Gated DeltaNet | 48 cabezas lineales para V, 16 para QK; head dim 128 |
| Gated Attention | 24 cabezas Q, 4 KV; head dim 256; RoPE dim 64 |
| FFN intermedio | 17.408 |
| MTP | Multi-Token Prediction entrenado en varios pasos |
| Pipeline | No disponible |
| Tamano del repo | 480,4 GB |

## Arquitectura y entrenamiento

El modelo es un LM causal denso con codificador de vision, entrenado en dos fases declaradas: pre-entrenamiento y post-entrenamiento. La innovacion estructural principal es el layout hibrido de 64 capas organizadas en 16 bloques, cada uno con tres subcapas de Gated DeltaNet (atencion lineal con 48 cabezas para V y 16 para QK, dimension de cabeza 128) seguidas de una capa de Gated Attention clasica (24 cabezas Q, 4 cabezas KV, dimension de cabeza 256, RoPE de 64 dimensiones). Esta combinacion permite mantener calidad de atencion completa mientras se reduce el coste cuadratico en secuencias largas, lo que explica la ventana nativa de 262.144 tokens y la extension hasta 1.000.000.

El entrenamiento incorpora Multi-Token Prediction (MTP) en varios pasos, tecnica que acelera la decodificacion y que suele emplearse para decodificacion especulativa. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni el uso concreto de RLHF, DPO u otras tecnicas de alineamiento, por lo que esos datos deben considerarse no disponibles. La cuantizacion GGUF de este repositorio emplea imatrix y la metodologia Unsloth Dynamic 3.1, que segun la documentacion citada reporta entre un 5 y un 10 % mas de precision media que otras cuantizaciones frontier.

## Capacidades

- Generacion de texto, razonamiento y tareas de codigo y trabajo profesional, con mejoras declaradas en tareas agente de horizonte largo.
- Vision-lenguaje nativa: comprension de imagenes y videos, incluidos diagramas STEM, documentos y videos de hasta una hora de duracion.
- Control flexible de razonamiento: modo thinking activado por defecto, desactivable por peticion, con profundidad ajustable via `reasoning_effort` y retencion de contexto de razonamiento historico mediante `preserve_thinking`.
- Ejecucion agente: planificacion autonoma y manejo de retroalimentacion del entorno para completar tareas de extremo a extremo.
- Compatibilidad con harnesses y herramientas de desarrollo populares, segun la model card.
- Decodificacion acelerada mediante Multi-Token Prediction.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no se detalla explicitamente en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno extensas gracias a una ventana nativa de 262.144 tokens, con la opcion de desactivar el modo thinking para respuestas mas rapidas y economicas en produccion.
- Generacion de codigo en pipelines de CI/CD: su rendimiento declarado en tareas de codigo y su compatibilidad con harnesses de desarrollo permiten integrarlo en revision de cambios, generacion de tests o correccion automatizada.
- Analisis de documentos y diagramas STEM: al ser un modelo vision-lenguaje nativo, puede extraer informacion de figuras tecnicas, tablas y planos sin necesidad de un pipeline OCR separado.
- Procesamiento de videos largos: la combinacion de contexto de 1M tokens extensible y soporte nativo de video permite resumir o consultar grabaciones de hasta una hora.
- Agentes autonomos de horizonte largo: la planificacion reforzada y el manejo de feedback del entorno lo hacen adecuado para tareas multi-paso como investigacion web, gestion de incidencias o automatizacion de flujos con herramientas.
- Investigacion asistida: el modo thinking con `reasoning_effort` ajustable permite equilibrar profundidad de razonamiento y coste segun la fase del analisis.
- Despliegue local en estaciones de trabajo: al estar en GGUF, puede ejecutarse con llama.cpp u Ollama en equipos con GPU consumer de gama alta, sin depender de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que la cuantizacion Dynamic v3.1 reporta entre un 5 y un 10 % mas de precision media que otras cuantizaciones frontier y cita los benchmarks Terminal Bench, DeepSWE y LiveCodeBench, pero no incluye cifras concretas en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; para un modelo denso de 27B en GGUF, las cuantizaciones de 4 bits suelen requerir del orden de 16-18 GB de VRAM, y las de 8 bits alrededor de 28-30 GB, aunque estos valores son estimaciones orientativas y no aparecen en la informacion proporcionada.
- GPU recomendadas: para cuantizaciones altas o contexto completo, GPU de datacenter como A100 80 GB o H100; para cuantizaciones de 4 bits, GPU consumer de gama alta como RTX 4090 (24 GB) o RTX 5090.
- Cabe en GPU consumer: previsiblemente si en cuantizaciones de 4 bits o inferiores en tarjetas de 24 GB o mas, condicionado a la longitud de contexto efectiva.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF; la model card enlaza una guia de Unsloth para ejecutar Qwen3.8 y menciona Unsloth Desktop para Mac, Windows y Linux. No se confirma soporte de vLLM o TGI para esta variante GGUF concreta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni comparativas con modelos de la misma categoria, por lo que no es posible construir una tabla comparativa rigurosa sin inventar cifras.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni evaluaciones de seguridad; deben asumirse los sesgos habituales de los modelos entrenados con datos web a gran escala.
- Riesgo de alucinacion: no se han publicado tasas de alucinacion ni evaluaciones de fidelidad para esta version.
- La model card advierte de que un `presence_penalty` alto puede provocar mezcla de idiomas y una ligera caida de rendimiento.
- Idiomas soportados no disponibles: no se puede garantizar calidad en castellano ni en otros idiomas distintos del ingles sin verificacion propia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de que las cuantizaciones hayan sido validadas por terceros.
- El tamano del repositorio (480,4 GB) implica que descargar el conjunto completo es costoso; conviene seleccionar unicamente el fichero de cuantizacion necesario.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen/Qwen3.8-27B y de los datos de entrenamiento declarados por el autor original.
- La model card esta heredada de la documentacion de Unsloth y no describe verificaciones especificas del autor de la cuantizacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MikeM10/Qwen3.8-27B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Guia de ejecucion de Qwen3.8 (Unsloth): https://unsloth.ai/docs/models/qwen3.8
- Documentacion de GGUF dinamicos Unsloth: https://unsloth.ai/docs/basics/dynamic-3.0-ggufs
- Repositorio Unsloth en GitHub: https://github.com/unslothai/unsloth
- Unsloth Desktop: https://unsloth.ai/docs/new/desktop
- Discord de Unsloth: https://discord.gg/unsloth
