# ASUS-OCIS/Gemma-4-26B-A4B-ZenniAgent-GGUF

## Resumen

Gemma-4-26B-A4B-ZenniAgent-GGUF es un ajuste fino del modelo google/gemma-4-26B-A4B-it, desarrollado por ASUS-OCIS, orientado a tareas de agente, uso de herramientas (tool use), analisis de archivos de gran tamano, codigo y matematicas. Se distribuye en formato GGUF, lo que facilita su despliegue en entornos de inferencia local y servidores compatibles con llama.cpp y derivados.

El modelo parte de una arquitectura Gemma 4 de tipo Mixture of Experts (MoE) con 26B parametros nominales y aproximadamente 4B activos por token, segun la nomenclatura "A4B". El ajuste combina tecnicas de SFT, RL y GRPO, ademas de on-policy distillation (OPD) y fusion de modelos (model merging), segun las etiquetas del repositorio.

Su relevancia actual radica en que ofrece un agente multimodal (entrada de imagen y texto) con licencia propietaria de ASUS, acceso restringido en Hugging Face y soporte limitado a ingles y chino. El repositorio ocupa 36,0 GB y los pesos completos suman 25.233.142.046 parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), segun etiquetas "gemma4" y "moe" |
| Parametros totales | 25.233.142.046 (aprox. 26B, segun metadatos del Hub) |
| Parametros activos | Aproximadamente 4B (segun nomenclatura "A4B") |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (repositorio en formato GGUF; cuantizaciones concretas no especificadas) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | asus-zenni-agent-proprietary (licencia propietaria de ASUS) |
| Formato de pesos | GGUF |
| Pipeline | image-text-to-text |
| Modelo base | google/gemma-4-26B-A4B-it |
| Acceso | Restringido (gated), requiere aceptar condiciones |
| Tamano del repositorio | 36,0 GB |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture of Experts (MoE) de la familia Gemma 4, con 26B parametros totales y aproximadamente 4B activos por token. Esta configuracion reduce el coste computacional por token frente a un modelo denso equivalente, manteniendo una capacidad de representacion asociada al total de parametros. El pipeline declarado es image-text-to-text, lo que indica soporte multimodal de entrada (imagen y texto).

El proceso de ajuste, segun las etiquetas del repositorio, incluye SFT (supervised fine-tuning), RL (reinforcement learning), GRPO (Group Relative Policy Optimization), on-policy distillation (OPD) y model merging. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni otros detalles del procedimiento. Tampoco se han publicado innovaciones tecnicas adicionales en la informacion disponible.

## Capacidades

- Generacion de texto conversacional y multimodal (entrada de imagen y texto).
- Razonamiento y resolucion de problemas, orientado a tareas de agente.
- Generacion y analisis de codigo.
- Resolucion de problemas matematicos.
- Tool calling / function calling y uso de herramientas.
- Razonamiento multi-paso y flujos de agente.
- Analisis de archivos de gran tamano (large-file-analysis).
- Capacidades multilingues limitadas a ingles y chino.
- Modo de razonamiento con etiquetas think (segun las etiquetas de agente del modelo; no se detalla su funcionamiento).

## Casos de uso

- Agente de automatizacion de tareas: el modelo puede encadenar llamadas a herramientas y razonamiento multi-paso, adecuado para orquestar flujos donde se requiera decidir acciones y ejecutar funciones externas.
- Analisis de archivos de gran tamano: orientado a procesar documentos extensos o repositorios, resumiendo y extrayendo informacion relevante mediante su capacidad de agente.
- Asistencia en programacion: generacion y revision de codigo en pipelines de desarrollo, con soporte de tool calling para integrarse en entornos de CI/CD.
- Resolucion de problemas matematicos: tareas de calculo y razonamiento cuantitativo, aprovechando el ajuste con RL y GRPO.
- Atencion al cliente en ingles y chino: conversaciones multi-turno en esos dos idiomas, con entrada de imagen para casos que requieran interpretar capturas o documentos.
- Automatizacion de soporte tecnico con imagenes: el pipeline image-text-to-text permite interpretar capturas de pantalla o fotografias de errores y responder con instrucciones.
- Despliegue local en entornos con recursos limitados: al ser MoE con ~4B activos y formato GGUF, puede ejecutarse en hardware de consumo o servidores modestos mediante llama.cpp y derivados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta. Con 25.233.142.046 parametros, en cuantizacion de 4 bits los pesos ocuparian aproximadamente 12-13 GB; en 8 bits, aproximadamente 25 GB; en FP16, aproximadamente 50 GB. Estas cifras son estimaciones basadas en el numero de parametros y no en datos publicados del repositorio.
- GPU recomendadas: no disponible. Por tamano, un despliegue en FP16 requeriria GPUs de clase A100/H100 de 80 GB; en cuantizacion de 4 bits podria caber en GPUs de consumo como RTX 4090 (24 GB) o similares.
- Cabe en GPU de consumo: probablemente en cuantizaciones de 4 bits en GPUs con 16-24 GB de VRAM, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: llama.cpp y derivados compatibles con GGUF (Ollama, LM Studio, entre otros). No se confirma soporte de vLLM o TGI en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Gemma-4-26B-A4B-ZenniAgent-GGUF | ~26B totales / ~4B activos (MoE) | No disponible | Propietaria ASUS (asus-zenni-agent-proprietary) | Gated en Hugging Face |
| google/gemma-4-26B-A4B-it (modelo base) | ~26B totales / ~4B activos (MoE) | No disponible | Licencia de Google (no detallada aqui) | Disponible en Hugging Face |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento comparativo ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia propietaria de ASUS (asus-zenni-agent-proprietary): el uso comercial y la redistribucion estan sujetos a condiciones especificas que deben revisarse antes de produccion.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar.
- Idiomas limitados a ingles y chino; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- No se han publicado benchmarks, por lo que el rendimiento real frente al modelo base o a alternativas no esta verificado.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se dispone de datos especificos de mitigacion.
- Sesgos conocidos: no disponible.
- Longitud de contexto no especificada, lo que limita la planificacion de casos de uso con documentos extensos.
- El repositorio ocupa 36,0 GB, lo que implica requisitos de almacenamiento y ancho de banda considerables para su descarga.
- El modelo es un ajuste fino de un modelo base de Google; deben respetarse tambien las condiciones de la licencia del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/ASUS-OCIS/Gemma-4-26B-A4B-ZenniAgent-GGUF
- Modelo base: google/gemma-4-26B-A4B-it (referenciado en los metadatos del Hub; no se proporciona URL directa)
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
