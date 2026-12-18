# Modcall/DeepSeek-V4.1-Flash-1214-UNCENSORED-F2-FITQ-t3

## Resumen

DeepSeek-V4.1-Flash-1214-UNCENSORED-F2-FITQ-t3 es una variante cuantizada y podada del modelo dealignai/DeepSeek-V4.1-Flash-1214-UNCENSORED, publicado por el usuario Modcall en Hugging Face. Se trata de un modelo de arquitectura MoE (Mixture of Experts) orientado a generacion de texto, razonamiento, tool calling y flujos agenticos, derivado de la familia DeepSeek V4.1 Flash. La variante concreta aplica tecnicas de pruning (etiqueta "reap"), cuantizacion mixta en FP8 y MXFP4 (etiqueta "fitq") y una capa de "uncensoring" heredada del modelo base.

El modelo se distribuye en formato safetensors con un tamano de repositorio de 154,2 GB y acceso restringido (gated), lo que obliga a aceptar condiciones en Hugging Face antes de la descarga. Su relevancia radica en que ofrece una version optimizada para despliegue en hardware SM80 (Ampere) mediante cuantizacion de precision mixta, manteniendo las capacidades de razonamiento y uso de herramientas de la familia DeepSeek V4.1. Los idiomas declarados son ingles, coreano y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), familia deepseek_v41 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8, MXFP4 (precision mixta), FITQ |
| Idiomas soportados | en, ko, zh |
| Licencia | dealignai-community-v0.3 (etiquetada como "other") |
| Formato de pesos | safetensors |
| Tamano del repositorio | 154,2 GB |
| Acceso | Restringido (gated) |
| Hardware objetivo | SM80 (NVIDIA Ampere) |
| Modelo base | dealignai/DeepSeek-V4.1-Flash-1214-UNCENSORED |

## Arquitectura y entrenamiento

La arquitectura corresponde a un transformer con capas MoE, identificado en los metadatos como `deepseek_v41`. El modelo ha sido sometido a un proceso de pruning (etiqueta "reap") y a cuantizacion de precision mixta combinando FP8 y MXFP4 (etiqueta "fitq"), lo que reduce el peso del repositorio hasta 154,2 GB y permite ejecucion en GPUs SM80. La etiqueta "dspark" sugiere la inclusion de alguna tecnica propietaria de decodificacion o atencion, aunque no se dispone de detalles tecnicos en la informacion proporcionada.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. El modelo deriva de una version "uncensored" de DeepSeek-V4.1-Flash-1214, lo que implica que se han eliminado o relajado las capas de rechazo y alineamiento de seguridad del modelo original.

## Capacidades

- Generacion de texto conversacional en ingles, coreano y chino.
- Razonamiento multi-paso (etiqueta "reasoning"), con soporte de modo de pensamiento.
- Tool calling y function calling para integracion en pipelines agenticos.
- Flujos agenticos con razonamiento multi-paso (etiqueta "agentic").
- Capacidades de generacion de codigo y matematicas (inferidas de la familia DeepSeek V4.1, no confirmadas en la informacion proporcionada).
- Comportamiento "uncensored": menor tasa de rechazo ante solicitudes sensibles.
- No se declara soporte de vision ni audio en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada multilingue: el modelo puede gestionar conversaciones multi-turno en ingles, coreano y chino, aprovechando su soporte de tool calling para consultar sistemas internos (pedidos, tickets, CRM) durante la conversacion.
- Agentes autonomos de investigacion: gracias a las etiquetas "agentic" y "reasoning", puede encadenar pasos de busqueda, sintesis y verificacion en pipelines de agentes con llamadas a herramientas externas.
- Generacion de codigo en produccion: el soporte de function calling permite integrarlo en pipelines de CI/CD para generar parches, tests o documentacion tecnica a partir de especificaciones.
- Asistentes de razonamiento tecnico: su modo de pensamiento lo hace adecuado para tareas de analisis de causa raiz, depuracion de logs o revision de arquitectura en entornos de desarrollo.
- Procesamiento de documentacion tecnica en coreano y chino: util para equipos que trabajan con documentacion en esos idiomas y necesitan resumenes, extraccion de entidades o traduccion asistida.
- Investigacion en seguridad y alineamiento: al ser una variante "uncensored", sirve como objeto de estudio para evaluar comportamientos de modelos sin capas de rechazo en entornos controlados.
- Despliegue en infraestructura Ampere existente: la cuantizacion FP8/MXFP4 y el objetivo SM80 permiten ejecutar el modelo en clusters con A100 o A10G sin necesidad de migrar a Hopper.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta. El repositorio ocupa 154,2 GB en precision mixta FP8/MXFP4; la VRAM necesaria dependera del numero de parametros activos (no disponible) y del backend de inferencia.
- GPU recomendadas: NVIDIA SM80 (Ampere), es decir, A100, A10G, A30, A40 o RTX 3090/4090 (esta ultima solo si el modelo activo cabe en 24 GB, dato no confirmado).
- Cabe en consumer GPU: no confirmado; el tamano del repositorio (154,2 GB) sugiere que no cabe completo en una RTX 4090, aunque el caracter MoE podria permitir ejecucion parcial con offloading.
- Opciones de despliegue: no disponibles en la informacion proporcionada; por la familia DeepSeek y el formato safetensors, son plausibles vLLM, TGI y SGLang, pero no se confirma.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| Modcall/DeepSeek-V4.1-Flash-1214-UNCENSORED-F2-FITQ-t3 | no disponible | no disponible | dealignai-community-v0.3 | Gated | Cuantizado FP8/MXFP4, podado, SM80 |
| dealignai/DeepSeek-V4.1-Flash-1214-UNCENSORED | no disponible | no disponible | no disponible | no disponible | Modelo base sin cuantizar |
| DeepSeek-V4.1-Flash (familia original) | no disponible | no disponible | no disponible | no disponible | Version no "uncensored" de la familia |

No se dispone de datos suficientes para una comparativa numerica con alternativas de la misma categoria.

## Limitaciones y advertencias

- El modelo es "uncensored": no aplica capas de rechazo de seguridad, lo que incrementa el riesgo de generar contenido danino, sesgado o ilegal. No es adecuado para despliegues publicos sin filtros adicionales.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; los modelos de razonamiento de gran tamano suelen alucinar en tareas factuales sin verificacion externa.
- Cobertura idiomatica limitada: solo se declaran en, ko y zh; no se garantiza un rendimiento correcto en castellano u otros idiomas.
- Licencia "dealignai-community-v0.3" (etiquetada como "other"): las restricciones de uso comercial no estan detalladas en la informacion proporcionada; es obligatorio revisar el texto completo de la licencia antes de cualquier uso en produccion.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede limitar la distribucion automatizada en pipelines.
- Repositorio sin descargas ni likes (0/0) en el momento de la consulta: no hay evidencia publica de validacion por la comunidad.
- El proceso de pruning y cuantizacion mixta puede degradar capacidades respecto al modelo base; no se han publicado metricas de degradacion.
- No se dispone de informacion sobre longitud de contexto efectiva, lo que impide garantizar el rendimiento en tareas de contexto largo.

## Enlaces

- Hugging Face: https://huggingface.co/Modcall/DeepSeek-V4.1-Flash-1214-UNCENSORED-F2-FITQ-t3
- Modelo base: https://huggingface.co/dealignai/DeepSeek-V4.1-Flash-1214-UNCENSORED
