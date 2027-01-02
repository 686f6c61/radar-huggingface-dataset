# BeriaLabs/Muse-1.5-Cyber-Gollum

## Resumen

Muse-1.5-Cyber-Gollum es una cuantizacion en formato GGUF del modelo base Muse-Glimmer-1.5-30B de meta-models, publicada por BeriaLabs y orientada a casos de uso de ciberseguridad. El repositorio contiene pesos cuantizados listos para ejecutarse con llama.cpp y herramientas compatibles, con una etiqueta de arquitectura propia (`muse_glimmer`) y soporte declarado para ingles y castellano. La ficha del Hub indica 27.854.794.240 parametros en los metadatos de pesos completos, un tamano de repositorio de 17,0 GB y una licencia Apache 2.0.

El modelo resuelve el problema de desplegar un modelo de ~28-30B parametros en entornos con recursos limitados, ofreciendo versiones cuantizadas de un modelo conversacional afinado para tareas de seguridad. Su relevancia actual radica en que combina un modelo base de gran tamano con cuantizacion GGUF y acceso restringido (gated), lo que permite ejecucion local en GPU de consumo o servidores con VRAM moderada sin depender de APIs propietarias.

No se dispone de informacion publicada en la busqueda sobre el numero de tokens de entrenamiento, la composicion del dataset ni resultados de benchmarks. Los datos tecnicos disponibles proceden exclusivamente de los metadatos del Hub y de las etiquetas del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `muse_glimmer` (según etiquetas del Hub; no se detalla si es transformer denso, MoE o híbrido) |
| Parametros totales | 27.854.794.240 (~27,9B) según metadatos de pesos completos del Hub |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (el repositorio contiene pesos cuantizados; no se detallan los niveles Q4/Q5/Q8 concretos) |
| Idiomas soportados | Ingles y castellano (`en`, `es`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura declarada en las etiquetas del repositorio es `muse_glimmer`, correspondiente al modelo base `meta-models/Muse-Glimmer-1.5-30B`. No se proporciona informacion detallada sobre si se trata de un transformer denso, un modelo de mezcla de expertos (MoE) o una arquitectura hibrida. El recuento de parametros de los metadatos del Hub es de 27.854.794.240, coherente con el nombre comercial "30B" del modelo base.

Este repositorio es una cuantizacion del modelo base, no un entrenamiento desde cero. Las etiquetas indican `base_model:quantized:meta-models/Muse-Glimmer-1.5-30B`, lo que confirma que se trata de una conversion a GGUF. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre tecnicas de decodificacion especulativa o atencion lineal. La especializacion en ciberseguridad se refleja en la etiqueta `cybersecurity`, pero no se documenta el proceso de ajuste fino aplicado.

## Capacidades

- Generacion de texto conversacional (etiqueta `conversational`).
- Especializacion declarada en ciberseguridad (etiqueta `cybersecurity`), orientada a tareas de analisis y asistencia en ese dominio.
- Soporte multilingue limitado a ingles y castellano.
- Ejecucion local mediante llama.cpp y herramientas compatibles con GGUF.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- No se documenta soporte explicito de tool calling, function calling, agentes, modo thinking, vision ni audio.

## Casos de uso

- Asistencia en analisis de vulnerabilidades: el modelo puede ayudar a interpretar informes de seguridad y resumir hallazgos en ingles o castellano, aprovechando su especializacion declarada en ciberseguridad.
- Generacion de documentacion tecnica de seguridad: redaccion de politicas, procedimientos y guias de respuesta a incidentes en entornos donde no se permite enviar datos a APIs externas.
- Analisis de registros y alertas: resumen y clasificacion de eventos de seguridad en pipelines locales gracias a la ejecucion con llama.cpp.
- Formacion y concienciacion: generacion de escenarios y preguntas de simulacion para equipos de seguridad, con despliegue en infraestructura propia.
- Apoyo a equipos SOC: borradores de playbooks y respuestas a incidentes en castellano, con acceso restringido que permite controlar la distribucion del modelo.
- Evaluacion de configuraciones: revision asistida de configuraciones de red y servidores para detectar malas practicas, ejecutandose en local sin exposición de datos sensibles.
- Integracion en herramientas internas: uso mediante endpoints compatibles en aplicaciones de analisis de seguridad con requisitos de confidencialidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con ~27,9B parametros, una cuantizacion de 4 bits requiere aproximadamente 14-16 GB de VRAM; una de 8 bits, alrededor de 28-30 GB. El repositorio ocupa 17,0 GB, lo que sugiere una cuantizacion de 4-5 bits.
- GPU recomendadas: A100 40GB, H100 80GB o L40S para cuantizaciones de mayor precision; RTX 4090 (24 GB) es viable para cuantizaciones de 4 bits.
- GPU de consumo: cabe en RTX 4090, RTX 3090 (24 GB) y, con cuantizaciones agresivas y descarga parcial a RAM, en GPUs de 16 GB.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, servidores compatibles con llama.cpp; vLLM y TGI no son compatibles de forma nativa con GGUF sin conversion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Muse-1.5-Cyber-Gollum | ~27,9B | no disponible | Apache 2.0 | Gated en Hugging Face |
| Muse-Glimmer-1.5-30B (base) | ~30B | no disponible | no disponible | no disponible |
| Alternativas de ~30B en GGUF | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente para comparar con modelos concretos de la misma categoria. El modelo base `meta-models/Muse-Glimmer-1.5-30B` es el referente directo, pero no se han encontrado datos publicados de sus especificaciones completas.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de descargar los pesos.
- Especializacion en ciberseguridad: el ajuste fino declarado puede reducir el rendimiento en tareas generales fuera del dominio.
- Idiomas limitados: solo ingles y castellano; no hay soporte documentado para otros idiomas.
- Riesgo de alucinacion: como cualquier modelo generativo, puede producir informacion incorrecta, especialmente en recomendaciones de seguridad; requiere validacion humana.
- Sesgos: no se documentan evaluaciones de sesgo ni de seguridad del modelo.
- Longitud de contexto desconocida: no se puede garantizar el manejo de conversaciones o documentos largos.
- Cuantizacion: al ser una version GGUF cuantizada, puede existir una perdida de precision respecto al modelo base en tareas sensibles.
- Uso comercial: permitido bajo Apache 2.0, pero sujeto a las condiciones de acceso del repositorio y del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/BeriaLabs/Muse-1.5-Cyber-Gollum
- Modelo base: meta-models/Muse-Glimmer-1.5-30B (referenciado en las etiquetas del Hub; no se proporciona URL directa en la informacion disponible)
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la busqueda web proporcionada.
