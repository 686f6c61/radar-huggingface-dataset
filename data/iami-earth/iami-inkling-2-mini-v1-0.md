# IamI-Earth/IamI-Inkling-2-Mini-v1.0

## Resumen

IamI-Inkling-2-Mini-v1.0 es un modelo derivado por ajuste fino (fine-tuning) del modelo base `thinkingmachines/Inkling-2-Mini`, publicado por el usuario IamI-Earth el 27 de diciembre de 2026 en Hugging Face. Segun las etiquetas del repositorio, el ajuste se orienta a alineacion basada en identidad (identity-based alignment) y seguridad de IA, y emplea una arquitectura de tipo MoE en bucle (looped MoE) segun la etiqueta `looped-moe`.

El modelo se distribuye en formato GGUF dentro de un repositorio de aproximadamente 0,1 GB, lo que sugiere un despliegue orientado a inferencia local con llama.cpp u Ollama. Declara soporte para ingles, chino y espanol, y se publica bajo licencia Apache 2.0. El acceso es restringido (gated): es necesario aceptar las condiciones en la pagina de Hugging Face antes de descargar los pesos.

La relevancia actual del modelo radica en su enfoque en alineacion por identidad aplicada sobre un modelo base pequeno de tipo MoE en bucle, una combinacion poco frecuente en la comunidad open source. No obstante, la documentacion publica es muy limitada y no se han publicado datos de benchmarks ni especificaciones completas de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped MoE (segun etiqueta `looped-moe`); detalles del transformer no disponibles |
| Parametros totales | No disponible (el recuento de parametros del repositorio no esta verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (formato GGUF; niveles concretos no especificados) |
| Idiomas soportados | Ingles (en), chino (zh), espanol (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo se presenta como un ajuste fino del modelo base `thinkingmachines/Inkling-2-Mini`. La etiqueta `looped-moe` indica una arquitectura de mezcla de expertos con capas o bloques en bucle (reutilizacion iterativa de parametros), aunque la model card no detalla el numero de capas, expertos, dimension oculta ni el mecanismo exacto de enrutamiento. Tampoco se especifica si el modelo base es un transformer denso o hibrido.

En cuanto al entrenamiento, las etiquetas indican objetivos de "identity-based-alignment" y "ai-safety", lo que apunta a un ajuste orientado a reforzar una identidad o persona consistente y a comportamientos de seguridad, probablemente mediante tecnicas de ajuste por preferencias (RLHF/DPO) o ajuste supervisado especifico. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, la mezcla de idiomas ni la existencia de etapas de RLHF o DPO. La model card no documenta innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en ingles, chino y espanol, segun los idiomas declarados en el repositorio.
- Alineacion basada en identidad: el modelo esta ajustado para mantener una identidad o persona coherente en las respuestas, segun las etiquetas del repositorio.
- Comportamientos orientados a seguridad de IA (ai-safety), segun las etiquetas declaradas.
- Capacidad de razonamiento y codigo: no confirmada en la documentacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas a los tres idiomas declarados (en, zh, es).
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Despliegue local en entornos con recursos limitados: al distribuirse en GGUF y ocupar aproximadamente 0,1 GB el repositorio, el modelo puede ejecutarse con llama.cpp u Ollama en equipos de consumo, lo que facilita prototipos de inferencia offline sin GPU dedicada.
- Experimentacion en alineacion por identidad: investigadores interesados en tecnicas de identity-based alignment pueden usar el modelo como referencia o punto de partida para estudiar como el ajuste fino modifica el comportamiento de un modelo base pequeno.
- Investigacion en seguridad de IA: el enfoque declarado en ai-safety permite evaluar respuestas del modelo ante prompts adversarios y comparar su comportamiento con el del modelo base `Inkling-2-Mini`.
- Asistentes conversacionales multilingues ligeros: con soporte para ingles, chino y espanol, el modelo puede emplearse en prototipos de chat de bajo coste donde la latencia y el consumo de memoria sean criticos.
- Evaluacion comparativa de modelos MoE en bucle: al ser un ajuste fino de un modelo `looped-moe`, sirve para analizar el impacto del fine-tuning en arquitecturas con reutilizacion de parametros.
- Integracion en pipelines de investigacion reproducibles: el formato GGUF y la licencia Apache 2.0 permiten incluirlo en entornos de evaluacion automatica y benchmarks internos sin restricciones comerciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repositorio (aproximadamente 0,1 GB) sugiere pesos muy pequenos, pero la informacion del repositorio advierte de que el recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- GPU recomendadas: no disponible. Por el formato GGUF y el tamano del repositorio, es probable que pueda ejecutarse en CPU o en GPU de consumo, pero no hay datos oficiales que lo confirmen.
- Compatibilidad con GPU de consumo: no confirmada; el formato GGUF es compatible con llama.cpp y Ollama, que permiten ejecucion en CPU y GPU de gama media.
- Opciones de despliegue: llama.cpp y Ollama (por el formato GGUF). vLLM y TGI no estan confirmados para este repositorio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IamI-Inkling-2-Mini-v1.0 | No disponible | No disponible | Sin benchmarks publicados | Apache 2.0 | Gated en Hugging Face |
| thinkingmachines/Inkling-2-Mini (modelo base) | No disponible | No disponible | No disponible | No disponible | No disponible |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con modelos similares. El unico modelo directamente relacionado es el modelo base `thinkingmachines/Inkling-2-Mini`, del que no se han proporcionado especificaciones en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles. No hay documentacion sobre sesgos del modelo base ni del ajuste fino.
- Riesgo de alucinacion: no evaluado; no se han publicado benchmarks ni evaluaciones de fidelidad.
- Limitaciones de contexto o idioma: el contexto maximo no esta documentado; el soporte multilingue se limita a ingles, chino y espanol segun las etiquetas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el acceso al repositorio es restringido (gated) y requiere aceptar condiciones en Hugging Face; conviene revisar los terminos del modelo base `thinkingmachines/Inkling-2-Mini`, cuya licencia no se ha especificado.
- Caveat de parametros: el recuento de parametros del repositorio no esta verificado; no deben inferirse tamanos de pesos ni requisitos de VRAM a partir de el.
- Documentacion insuficiente para produccion: no hay model card detallada, benchmarks, ni especificaciones de entrenamiento, por lo que el modelo no esta validado para entornos de produccion.
- Etiquetas de razonamiento: la informacion disponible no menciona etiquetas think; si la model card del modelo base las emplea, no se ha confirmado su comportamiento en este ajuste.

## Enlaces

- Hugging Face: https://huggingface.co/IamI-Earth/IamI-Inkling-2-Mini-v1.0
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Resultados de busqueda web relevantes: los resultados encontrados corresponden a entidades no relacionadas con el modelo (IAMI Solutions, AmiAmi, IAMI de angiologia del HUG, IAMI maritime institutions, pagina de homonimia de Wikipedia), por lo que no se incluyen como enlaces utiles.
