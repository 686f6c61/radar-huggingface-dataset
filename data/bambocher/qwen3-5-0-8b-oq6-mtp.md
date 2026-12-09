# bambocher/Qwen3.5-0.8B-oQ6-mtp

## Resumen

Qwen3.5-0.8B-oQ6-mtp es una cuantización mixta del modelo Qwen3.5-0.8B, un transformer multimodal de la familia Qwen3.5 desarrollada por Alibaba. El checkpoint ha sido producido por el usuario bambocher mediante oQ (oMLX v0.7.3), una herramienta de cuantización de precisión mixta orientada al ecosistema MLX de Apple Silicon. El resultado es un artefacto de 873,4 millones de parámetros lógicos que ocupa 1,7 GB en el repositorio y 0,792 GiB de almacenamiento efectivo de pesos.

La particularidad del modelo es su esquema de cuantización heterogéneo: el 79,8% de los pesos se almacena en affine 6-bit con grupo de 64, un 8,4% en affine 8-bit y un 11,8% se mantiene en BF16, lo que da una media efectiva de 7,790 bits por peso. Incluye además una cabeza MTP (multi-token prediction) de 20 millones de parámetros y un codificador visual de 101 millones, lo que confirma que el modelo base es multimodal.

El interés de esta ficha es acotado: se trata de un checkpoint derivado, con 21 descargas y sin model card completa por parte del autor original. Resulta relevante para quienes necesitan ejecutar un modelo Qwen3.5 de menos de mil millones de parámetros en hardware Apple con MLX, sacrificando algo de compresión (frente a un 4-bit puro) para preservar capas sensibles en mayor precisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (lenguaje + vision + cabeza MTP), familia Qwen3.5 |
| Parametros totales | 873.438.784 (0,873B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: affine 6-bit grupo 64 (79,819%), affine 8-bit grupo 64 (8,366%), BF16 (11,815%); media efectiva 7,790 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria mlx) |
| Tamano del repo | 1,7 GB |
| Almacenamiento efectivo de pesos | 0,792 GiB (0,850 GB) |
| Desglose: modelo de lenguaje | 0,752B parametros, 0,587 GiB |
| Desglose: vision | 0,101B parametros, 0,187 GiB |
| Desglose: cabeza MTP | 0,020B parametros, 0,018 GiB |
| Herramienta de cuantizacion | oQ / oMLX v0.7.3 |
| Fecha de creacion | 2026-10-20 |
| Ultima actualizacion | 2026-11-01 (recuantizado) |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna del modelo base ni su proceso de entrenamiento; solo describe el esquema de cuantizacion aplicado. Por los componentes declarados se deduce una arquitectura transformer con tres bloques diferenciados: un modelo de lenguaje de 752 millones de parametros, un codificador visual de 101 millones (lo que implica capacidades de vision-lenguaje) y una cabeza de prediccion multi-token (MTP) de 20 millones de parametros. La presencia de MTP sugiere decodificacion especulativa o entrenamiento con objetivos de prediccion de varios tokens por paso, aunque el autor no detalla su uso en inferencia.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base paso por RLHF, DPO u otras etapas de alineamiento. La innovacion tecnica documentada es exclusivamente la cuantizacion: oQ asigna precision por capa o por tensor en lugar de aplicar una tasa uniforme, manteniendo en BF16 el 11,8% de los pesos (probablemente embeddings, normas y capas sensibles) y en 8-bit otro 8,4%, mientras comprime el grueso a 6-bit. Esto eleva la media a 7,790 bits/peso, un valor notablemente superior a un 4-bit tipico, con el coste de tamano correspondiente.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo base Qwen3.5-0.8B (no verificadas en esta ficha).
- Procesamiento de vision: el checkpoint incluye un codificador visual de 101 millones de parametros, por lo que se espera soporte de entrada de imagenes, aunque la model card no lo detalla.
- Prediccion multi-token (MTP): cabeza dedicada de 20 millones de parametros, potencialmente usable para decodificacion especulativa.
- Ejecucion en Apple Silicon mediante MLX, con pesos en safetensors compatibles con la libreria mlx.
- Soporte de tool calling, agentes, modo thinking o capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponible.

## Casos de uso

- Prototipado local en Mac: el checkpoint esta pensado para cargarse con MLX en equipos Apple Silicon, lo que permite probar un modelo Qwen3.5 multimodal de menos de mil millones de parametros sin GPU dedicada ni servicios en la nube.
- Experimentacion con cuantizacion mixta: util para investigar el impacto de mantener capas en BF16 y 8-bit frente a una cuantizacion uniforme de 4-bit, comparando calidad y tamano en un mismo modelo.
- Pruebas de decodificacion especulativa: la cabeza MTP incluida permite experimentar con generacion multi-token y medir aceleraciones frente a decodificacion autoregresiva clasica.
- Tareas de vision-lenguaje de baja exigencia: descripcion de imagenes, extraccion de texto o respuesta a preguntas sobre capturas, en entornos de desarrollo y no en produccion con SLA estrictos.
- Evaluacion de pipelines oMLX: sirve como caso de prueba para validar el flujo de cuantizacion, publicacion y recarga de checkpoints con la herramienta oQ v0.7.3.
- Educacion y demostraciones: su tamano reducido (0,792 GiB de pesos) facilita talleres y demos en portatiles, sin necesidad de infraestructura de servidor.
- Fine-tuning ligero o adaptadores: al ser un checkpoint pequeno, es viable experimentar con LoRA sobre el modelo de lenguaje, aunque la licencia no confirmada exige precaucion antes de uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/espacio de pesos: 0,792 GiB para los pesos cuantizados; el repositorio completo ocupa 1,7 GB.
- Memoria en ejecucion: no disponible de forma oficial; como referencia, un modelo de 0,873B en 6-8 bits suele requerir del orden de 1-2 GB adicionales para cache KV y activaciones, pero no hay medicion publicada para este checkpoint.
- GPU recomendadas: no aplica de forma nativa; el formato es MLX, orientado a Apple Silicon (series M1, M2, M3, M4 y superiores).
- Cabe en GPU de consumo: si, en cualquier Mac con memoria unificada de 8 GB o mas; en GPU NVIDIA o AMD requeriria conversion previa a otro formato, no documentada.
- Opciones de despliegue: libreria mlx y el ecosistema oMLX; no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-oQ6-mtp (este) | 0,873B | no disponible | Mixta 6/8-bit + BF16, 7,790 bits/peso | no disponible | safetensors (MLX) |
| Qwen3.5-0.8B (base) | no disponible | no disponible | BF16 original | no disponible | no disponible |
| Qwen2.5-0.5B-Instruct | 0,49B | 32.768 tokens | BF16, GGUF, AWQ | Apache 2.0 | safetensors, GGUF |
| Qwen2.5-1.5B-Instruct | 1,54B | 32.768 tokens | BF16, GGUF, AWQ | Apache 2.0 | safetensors, GGUF |

La comparativa con Qwen2.5 se incluye como referencia de la generacion anterior de la familia, ya que no se dispone de datos verificados de Qwen3.5-0.8B en la informacion proporcionada. No se conocen otros checkpoints comparables de Qwen3.5 en formato MLX con cuantizacion mixta.

## Limitaciones y advertencias

- Licencia no declarada: no se puede confirmar si el uso comercial esta permitido; hay que consultar la licencia del modelo base Qwen3.5-0.8B antes de cualquier despliegue en produccion.
- Checkpoint derivado y no oficial: el autor es un usuario independiente (bambocher), no el equipo de Qwen; no hay garantia de soporte ni de mantenimiento.
- Model card incompleta: no documenta contexto, idiomas, arquitectura interna ni proceso de entrenamiento del modelo base.
- Rendimiento no verificado: no hay benchmarks publicados para esta cuantizacion; la perdida de calidad frente al modelo original es desconocida.
- Riesgo de alucinacion: inherente a modelos de este tamano, previsiblemente mayor que en modelos de decenas de miles de millones de parametros; no apto para tareas que exijan alta fiabilidad factual sin verificacion.
- Sesgos: no documentados; se heredan los del modelo base, que no se describen.
- Ecosistema restringido: el formato MLX limita su uso a Apple Silicon; no hay conversion documentada a GGUF u otros formatos.
- Recuantizacion reciente: la version del 2026-11-01 sustituye a copias anteriores; es necesario descargar de nuevo para evitar inconsistencias.
- Idiomas: sin confirmacion oficial; no asumir cobertura multilingue amplia sin pruebas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bambocher/Qwen3.5-0.8B-oQ6-mtp
- Herramienta de cuantizacion oQ / oMLX: https://github.com/jundot/omlx
