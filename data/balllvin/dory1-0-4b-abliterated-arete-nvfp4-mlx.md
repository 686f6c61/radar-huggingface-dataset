# balllvin/Dory1.0-4B-abliterated-Arete-NVFP4-MLX

## Resumen

Dory1.0-4B-abliterated-Arete-NVFP4-MLX es una cuantizacion en formato MLX de 4 bits (NVFP4) del modelo Dory1.0-4B-abliterated-Arete, un ajuste fino de tipo "abliterated" sobre una base de aproximadamente 4.000 millones de parametros. El autor del repositorio es el usuario de Hugging Face balllvin, que publica tanto el modelo intermedio en NVFP4 como esta version empaquetada para la libreria MLX de Apple, pensada para ejecutarse de forma nativa en hardware Apple Silicon (chips M-series). El modelo esta etiquetado con el pipeline text-generation y orientado a conversacion en ingles.

La relevancia de esta ficha es doble. Por un lado, documenta un ejemplo tipico de la cadena de publicacion actual en la comunidad open source: modelo base, ajuste fino con datos propios (en este caso el dataset NousResearch/arete-data-pairs), eliminacion de rechazos ("abliteration") y cuantizacion para despliegue en hardware de consumo. Por otro, la informacion publica disponible es muy limitada: no hay model card detallada, no se han publicado benchmarks y el acceso esta restringido mediante gating, lo que obliga a marcar numerosos campos como "no disponible".

El modelo tiene 3.975.229.440 parametros segun los pesos en safetensors, un tamano de repositorio de 3,2 GB y licencia openmdw-1.1. Su unico idioma declarado es el ingles. Es importante subrayar que esta es una variante cuantizada a 4 bits para MLX, no el modelo original en precision completa, por lo que cualquier evaluacion de calidad debe tener en cuenta la perdida asociada a la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer decoder-only, inferido por la categoria del modelo; no confirmado en la informacion) |
| Parametros totales | 3.975.229.440 (aproximadamente 4B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit NVFP4 (variante MLX); el modelo base intermedio tambien es NVFP4 |
| Idiomas soportados | en (ingles) |
| Licencia | openmdw-1.1 (etiquetada como license:other en Hugging Face) |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |
| Tamano del repositorio | 3,2 GB |
| Acceso | restringido (gated): requiere aceptar condiciones |
| Modelo base | balllvin/Dory1.0-4B-abliterated-Arete-NVFP4 |
| Dataset de ajuste | NousResearch/arete-data-pairs |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo en la informacion proporcionada. Por el tamano (aproximadamente 4B parametros) y la categoria text-generation, se trata casi con certeza de un transformer decoder-only, pero no se confirma el numero de capas, dimensiones ocultas, tipo de atencion ni si emplea alguna variante como GQA. Tampoco se documenta la longitud de contexto nativa ni el tokenizador utilizado.

Respecto al entrenamiento, lo unico verificable es que el modelo deriva de un ajuste fino sobre el dataset NousResearch/arete-data-pairs y que ha pasado por un proceso de "abliteration", una tecnica de modificacion de pesos orientada a reducir los comportamientos de rechazo aprendidos durante el alineamiento. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO. La cuantizacion a NVFP4 de 4 bits para MLX es la innovacion tecnica principal documentada en este repositorio, y su objetivo es reducir el peso en memoria para permitir inferencia en equipos Apple Silicon.

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta conversational del repositorio.
- Razonamiento y respuesta multi-turno: el pipeline declarado es text-generation, aunque no hay evaluacion publicada de calidad.
- Comportamiento "abliterated": se espera una menor tasa de rechazos ante peticiones que un modelo alineado rechazaria, si bien no se documenta el alcance exacto de la modificacion.
- Soporte de tool calling / function calling: no disponible (no se menciona en la informacion).
- Soporte de agentes y razonamiento multi-paso: no disponible (no se menciona).
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Ejecucion nativa en Apple Silicon mediante la libreria MLX.

## Casos de uso

- Prototipado local en Mac: el formato MLX y los 3,2 GB de pesos permiten cargar el modelo en un Mac con Apple Silicon y memoria unificada suficiente para experimentar con generacion de texto sin depender de la nube.
- Experimentacion con modelos sin rechazos: investigadores que estudian el efecto de la abliteration sobre el comportamiento del modelo pueden usar esta variante cuantizada para comparaciones rapidas en local.
- Generacion de texto creativo en ingles: el modelo puede emplearse para redaccion asistida y lluvia de ideas en entornos donde no se requiere una precision factual alta.
- Chatbots de proposito general en ingles para demos: con 4B parametros y cuantizacion de 4 bits, es adecuado para demos interactivas en un portatil Apple.
- Evaluacion comparativa de cuantizaciones: sirve como punto de comparacion frente al modelo NVFP4 sin empaquetar y frente a otras cuantizaciones del mismo modelo base para medir la perdida de calidad.
- Fines educativos: util para estudiar el flujo completo de publicacion (ajuste fino, abliteration, cuantizacion y empaquetado MLX) en un caso real y de tamano manejable.
- No se recomienda para produccion con requisitos de exactitud, cumplimiento normativo o soporte multilingue, dado que no hay benchmarks ni documentacion de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: los pesos ocupan 3,2 GB en el repositorio; en inferencia con MLX hay que sumar la cache KV y el overhead del runtime, por lo que se recomienda un minimo de 8 GB de memoria unificada, y 16 GB para contextos largos o uso concurrente.
- GPU recomendadas: no aplica en el sentido tradicional; el formato MLX esta disenado para Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). No es un formato para CUDA.
- Cabe en GPU de consumo: si, en equipos Apple con memoria unificada de 8 GB o mas; no es directamente utilizable en GPUs NVIDIA o AMD mediante MLX.
- Opciones de despliegue: libreria MLX y mlx-lm en macOS; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI para este formato concreto.
- Latencia y throughput: no disponibles (no se publican mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dory1.0-4B-abliterated-Arete-NVFP4-MLX | ~4B | no disponible | NVFP4 4-bit MLX | openmdw-1.1 | gated en Hugging Face |
| balllvin/Dory1.0-4B-abliterated-Arete-NVFP4 (base de esta variante) | ~4B | no disponible | NVFP4 4-bit | openmdw-1.1 | segun repositorio del autor |
| Alternativas de ~4B en MLX | no disponible | no disponible | varias | varias | no disponible |

No se dispone de informacion suficiente para comparar rendimiento con modelos de la misma categoria; los campos no documentados se marcan como no disponibles.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no hay evidencia cuantitativa de calidad, razonamiento o codigo.
- Model card inexistente o minima: se desconoce la arquitectura exacta, el contexto nativo y los datos de entrenamiento.
- Cuantizacion agresiva a 4 bits: es esperable cierta degradacion respecto al modelo en mayor precision, aunque no se cuantifica.
- Proceso de abliteration: reduce los rechazos del modelo, lo que implica un mayor riesgo de generar contenido inapropiado, sesgado o danino; no es apto para aplicaciones orientadas al publico sin filtros adicionales.
- Solo ingles: no hay soporte multilingue declarado.
- Riesgo de alucinacion: sin evaluacion publicada, debe asumirse un riesgo estandar o superior en un modelo de 4B ajustado con un dataset de pares.
- Licencia openmdw-1.1: es necesario revisar sus terminos antes de uso comercial; ademas, el acceso esta restringido (gated) y requiere aceptar condiciones en Hugging Face.
- Dependencia de hardware Apple: el formato MLX limita el despliegue a equipos Apple Silicon.
- Fecha de creacion futura en los metadatos (2026): conviene verificar la vigencia y el estado del repositorio antes de integrarlo en un proyecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/balllvin/Dory1.0-4B-abliterated-Arete-NVFP4-MLX
- Modelo base intermedio: https://huggingface.co/balllvin/Dory1.0-4B-abliterated-Arete-NVFP4
- Dataset de ajuste: https://huggingface.co/datasets/NousResearch/arete-data-pairs
- Libreria MLX: https://github.com/ml-explore/mlx
- No se han encontrado papers, blogs ni demos adicionales en la informacion proporcionada.
