# AnyuLabs/Qwen4-35B-A3B-AnyuLabsCanary-KO-GGUF

## Resumen

Qwen4-35B-A3B-AnyuLabsCanary-KO-GGUF es un ajuste fino en coreano del modelo base Qwen/Qwen4-35B-A3B, distribuido en formato GGUF por AnyuLabs. Se trata de una variante orientada a conversacion, generacion de codigo, uso de herramientas y entrada de imagen y texto, cuantizada con el esquema propio AnyuLabs-KLC, que combina una calibracion basada en divergencia de Kullback-Leibler con pesos cuantizados de baja precision en las rutas de inferencia criticas.

El modelo cuenta con 35.896.231.808 parametros segun los metadatos del Hub y una arquitectura MoE (mixture of experts) heredada del modelo base. El repositorio pesa 110,4 GB e incluye dos configuraciones de pesos core (IQ3_S e IQ2_XS) y una capa PLE (embeddings por nivel) obligatoria de 10,73 GiB, mas un proyector multimodal opcional.

Este repositorio es un snapshot de archivo final (`canary-20261222`) de un canal de validacion experimental (canary) en coreano. Segun la model card, el desarrollo continuo de este canal se ha cerrado y se recomienda, para uso estable, emplear la linea Mainline (Edition1.0) o la nueva linea Preview-KO1.0. Su relevancia radica en que documenta el proceso de postentrenamiento en coreano con refuerzo en linea (AnyuSDK) y sirve como referencia de reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) heredada de Qwen4-35B-A3B |
| Parametros totales | 35.896.231.808 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card menciona `-c 32768` como referencia de ejecucion) |
| Tipos de cuantizacion | IQ3_S, IQ2_XS (core); IQ4_NL (PLE obligatoria); BF16 (proyector multimodal); BF16 en la linea Mainline |
| Idiomas soportados | coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, una arquitectura de mezcla de expertos con 35.896.231.808 parametros totales, y le aplica un postentrenamiento en coreano mediante aprendizaje por refuerzo en linea ejecutado con el pipeline interno AnyuSDK de AnyuLabs. El repositorio contiene dos configuraciones de cuantizacion (IQ3_S e IQ2_XS) calibradas mediante AnyuLabs-KLC, un esquema que conserva la precision de las rutas de inferencia criticas para reducir el uso de memoria sin degradar en exceso la salida.

La arquitectura de Qwen4-35B-A3B requiere, ademas de los pesos core, una capa PLE (embeddings por nivel) de 10,73 GiB suministrada como archivo GGUF separado y obligatorio. La model card indica que el snapshot final se selecciono entre varios candidatos de ciclos repetidos de experimentacion, no de un entrenamiento continuo de pasos unicos, por lo que no se reconstruyen numeros de pasos ni se detalla la composicion del dataset de entrenamiento. No se proporcionan datos sobre RLHF, DPO o tokens totales de entrenamiento.

## Capacidades

- Generacion de texto conversacional en coreano, con soporte de multi-turno.
- Generacion de codigo y razonamiento asociado a tareas de programacion (segun tags y model card).
- Uso de herramientas y function calling (tag `tool-use`).
- Entrada de imagen y texto (pipeline `image-text-to-text`), mediante el proyector multimodal BF16 opcional.
- Razonamiento multietapa y uso de agentes, inferido de las capacidades de tool-use y conversacional del modelo base.
- Capacidad multilingue limitada de facto al coreano en este ajuste; la model card indica `language: ko`.
- Modo de carga con PLE en RAM y proyector multimodal optativo, disenado para reduzir el consumo de VRAM en GPU externas.

## Casos de uso

- Atencion al cliente en coreano: el modelo gestiona conversaciones multi-turno y, segun la model card, se valido con 16 turnos y recuperacion de 3 elementos de estado, adecuado para bots de soporte en coreano.
- Generacion de codigo asistida: con soporte de tool-use y razonamiento de codigo, puede integrarse en entornos de desarrollo para completar y revisar fragmentos.
- Asistentes conversacionales en movil o escritorio Apple: la variante GGUF con PLE offload y las cuantizaciones IQ2_XS/IQ3_S permiten ejecucion local en 16-24 GB de VRAM o en memoria unificada de 32-48 GB.
- Analisis de imagenes con texto en coreano: usando el proyector `mmproj-Qwen4-35B-A3B-BF16.gguf` se pueden realizar tareas de descripcion o extraccion de informacion de imagenes acompanadas de instrucciones en coreano.
- Pipelines de agentes con llamadas a herramientas: el tag `tool-use` y el formato GGUF compatible con llama.cpp permiten orquestar acciones desde un harness local.
- Evaluacion y reproducibilidad de investigacion: al ser un snapshot archivado con etiquetas Git (`canary-20261222`, `canary-20261214`, `canary-20261211`), resulta util como referencia reproducible de experimentos de RL en linea sobre Qwen4-35B-A3B.
- Prototipado de aplicaciones coreanas con requisitos de privacidad: la ejecucion local en llama.cpp evita el envio de datos a APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card menciona unicamente evaluaciones internas deterministas sobre `Q8_0` de referencia y binarios de despliegue cuantizados, incluyendo una metrica de coherencia en coreano con 20 preguntas de un solo turno y una conversacion de 16 turnos con recuperacion de 3 elementos de estado, pero los valores numericos no aparecen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia:
  - Configuracion IQ2_XS: core de 13,24 GiB; con proyector multimodal, aproximadamente 24,81 GiB totales considerando tambien la PLE.
  - Configuracion IQ3_S: core de 17,19 GiB; con proyector multimodal, aproximadamente 28,76 GiB totales considerando la PLE.
  - PLE (obligatoria): 10,73 GiB en formato IQ4_NL, recomendada su descarga aunque se offloadee a RAM.
  - Proyector multimodal (opcional): 861 MiB en BF16.
- GPU recomendadas: segun la model card, IQ3_S requiere 24 GB o mas de VRAM (con 24 GB o mas de RAM, recomendada 32 GB) o 48 GB o mas de memoria unificada; IQ2_XS requiere 16 GB (contexto corto y KV cuantizada) hasta 24 GB de VRAM.
- Compatibilidad con GPU de consumo: IQ2_XS puede caber en GPUs de 16-24 GB (por ejemplo, RTX 4090 de 24 GB) con KV cuantizada y contexto corto; IQ3_S esta en el limite de 24 GB y requiere offload de la PLE a RAM del sistema.
- Memoria RAM del sistema: minimo 24 GB, recomendado 32 GB o mas para el pico de carga con `mmap` y margen del sistema operativo.
- Opciones recomendadas de despliegue: llama.cpp con `--ple Qwen4-35B-A3B-PLE-IQ4_NL.gguf` y `-ot per_layer_token_embd.weight=CPU` para offload de PLE; anadir `--mmproj mmproj-Qwen4-35B-A3B-BF16.gguf` solo si se usan imagenes; `-c 32768` como referencia de contexto.
- Apple Silicon: la variante hermana Canary-KO-MLX-3bit esta disponible para entornos Metal/MLX.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-AnyuLabsCanary-KO-GGUF (este) | 35.896.231.808 | no disponible | Apache 2.0 | GGUF en Hugging Face | Snapshot archivado, ajuste coreano, cuantizacion KLC |
| Qwen/Qwen4-35B-A3B (base) | 35.896.231.808 | no disponible | Apache 2.0 | Modelo base en Hugging Face | Referencia original, sin ajuste especifico en coreano |
| AnyuLabs Qwen4-35B-A3B-AnyuLabsEdition1.0 (Mainline) | 35.896.231.808 | no disponible | Apache 2.0 | BF16 en Hugging Face | Linea recomendada para uso estable segun la model card |
| AnyuLabs Qwen4-35B-A3B-AnyuLabsPreview-KO1.0-GGUF | 35.896.231.808 | no disponible | Apache 2.0 | GGUF (Q8_0, Q4_K_M, IQ3_S, IQ2_XS + PLE + mmproj) | Linea de vista previa posterior recomendada para coreano |

## Limitaciones y advertencias

- Es un checkpoint experimental archivado; la model card indica que no se realizaran nuevas actualizaciones ni snapshots de este canal.
- No usar en produccion, ambitos medicos, legales, financieros o sistemas criticos para la seguridad, ni en ejecucion autonoma sin supervision humana, segun la advertencia de la model card.
- Riesgo de alucinacion y de codigo defectuoso o con vulnerabilidades; la model card exime a AnyuLabs de responsabilidad por la salida generada.
- Soporte linguistico limitado al coreano en este ajuste; el comportamiento en otros idiomas no esta documentado.
- La capa PLE es obligatoria y anade 10,73 GiB; sin ella el modelo no funciona correctamente. El offload a CPU puede introducir penalizacion de latencia.
- La cuantizacion IQ2_XS puede degradar la calidad; la model card recomienda contexto corto y KV cuantizada en configuraciones de baja memoria.
- La licencia Apache 2.0 no impone restricciones adicionales de uso, pero las advertencias tecnicas y de responsabilidad de la model card deben tenerse en cuenta.
- La evaluacion publicada es interna y no comparable con benchmarks externos; los numeros concretos no estan disponibles en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsCanary-KO-GGUF
- Discussions del repositorio: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsCanary-KO-GGUF/discussions
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Mainline BF16: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0
- Mainline GGUF: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0-GGUF
- Preview-KO1.0-GGUF: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsPreview-KO1.0-GGUF
- Canary-JA-GGUF (archivado): https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsCanary-JA-GGUF
- Canary-KO-MLX-3bit (archivado): https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsCanary-KO-MLX-3bit
- Coleccion Preview Spins: https://huggingface.co/collections/AnyuLabs/qwen4-35b-a3b-anyulabs-preview-spins-6b302a840999d687a0243d63
- Perfil de AnyuLabs: https://huggingface.co/AnyuLabs
