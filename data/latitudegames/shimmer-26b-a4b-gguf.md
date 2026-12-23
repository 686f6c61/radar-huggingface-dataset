# LatitudeGames/Shimmer-26B-A4B-GGUF

## Resumen

Shimmer-26B-A4B-GGUF es la distribucion en cuantizacion GGUF del modelo Shimmer-26B-A4B, desarrollado por LatitudeGames. Se trata de un ajuste de estilo (style-tune) orientado a ficcion interactiva, aventuras de texto y roleplay, construido sobre una arquitectura de la familia Gemma 4 con 25.971.339.550 parametros totales y un esquema de activacion dispersa (la nomenclatura A4B sugiere aproximadamente 4.000 millones de parametros activos, aunque el dato exacto no esta confirmado en la informacion disponible).

El interes practico de esta publicacion es que ofrece pesos ya cuantizados en formato GGUF con calibracion imatrix, lo que permite ejecutar un modelo de ~26.000 millones de parametros en hardware de consumo y en entornos de despliegue ligeros como llama.cpp u Ollama, sin necesidad de GPU de datacenter. El modelo esta especializado en generacion narrativa conversacional en ingles y se distribuye bajo licencia Apache 2.0.

La relevancia actual radica en la combinacion de tamano, licencia permisiva y formato listo para inferencia local: es un candidato directo para proyectos de juegos de texto, motores narrativos y asistentes de roleplay que necesitan coherencia estilistica y no pueden depender de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Gemma 4 (MoE segun la nomenclatura A4B; detalles de capas no disponibles) |
| Parametros totales | 25.971.339.550 (~26B) |
| Parametros activos | No disponible (la nomenclatura A4B sugiere ~4B activos, sin confirmar) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF con calibracion imatrix (niveles concretos no listados en la informacion disponible) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 184,2 GB con multiples ficheros cuantizados) |

## Arquitectura y entrenamiento

El modelo base Shimmer-26B-A4B pertenece a la familia Gemma 4 y emplea una arquitectura transformer con activacion dispersa, coherente con el sufijo A4B de su denominacion. Esta publicacion concreta no es un entrenamiento nuevo, sino una conversion a GGUF del modelo base, realizada con calibracion imatrix para mejorar la fidelidad de las cuantizaciones de baja precision.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El autor lo describe como un style-tune orientado a aventuras de texto y roleplay, lo que implica un ajuste fino sobre el modelo base para especializar el tono y el formato narrativo, pero los detalles del procedimiento no estan publicados en la informacion disponible.

## Capacidades

- Generacion de texto narrativo y conversacional en ingles, con especializacion en ficcion interactiva y aventuras de texto.
- Roleplay multi-turno con mantenimiento de personajes y estilo, segun la especializacion declarada por el autor.
- Generacion de prosa estilizada (style-tune), orientada a la coherencia de tono en sesiones largas.
- Conversacion general en ingles (tag `conversational`).
- Compatibilidad con endpoints de inferencia (tag `endpoints_compatible`).
- No se documentan capacidades de vision, audio, tool calling, function calling ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Motores de aventuras de texto: el modelo puede generar descripciones de escena, respuestas de personajes no jugadores y transiciones narrativas coherentes en sesiones multi-turno, gracias a su ajuste de estilo especifico para este dominio.
- Juegos de rol por chat: integrado en un backend local con llama.cpp u Ollama, puede sostener conversaciones con personajes consistentes en ingles sin coste por token ni dependencia de la nube.
- Prototipado de narrativa interactiva: para escritores y disenadores que necesitan generar variantes de dialogo y ramas argumentales con un tono controlado, la licencia Apache 2.0 permite uso comercial sin restricciones de atribucion complejas.
- Asistentes de escritura creativa: generacion de borradores de ficcion y continuaciones estilisticas en ingles, ejecutandose en una unica GPU de consumo gracias a la cuantizacion GGUF.
- Modding y juegos indie: su inclusion en pipelines de videojuegos narrativos es viable por el formato GGUF y la ausencia de requisitos de servidor dedicado, permitiendo distribucion junto al propio juego.
- Investigacion sobre ajuste de estilo: como referencia reproducible de un style-tune sobre Gemma 4 cuantizado con imatrix, util para estudiar la degradacion de calidad narrativa segun el nivel de cuantizacion.
- Evaluacion comparativa de cuantizaciones: el repositorio con multiples ficheros GGUF permite medir el impacto de la cuantizacion en coherencia narrativa y perplejidad en un dominio concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el autor recomienda tomar el 80 % de la capacidad de VRAM como guia para el fichero elegido, reservando el 20 % restante para el contexto. Para un modelo de ~26B, las cuantizaciones de 4 bits rondarian los 15-16 GB de pesos, las de 5 bits los 18-19 GB y las de 8 bits los 26-28 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 para cuantizaciones de 4-5 bits con contexto moderado; A100 40/80 GB o H100 para cuantizaciones de 8 bits y contextos amplios.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB con cuantizaciones de 4 bits; en tarjetas de 16 GB solo con cuantizaciones mas agresivas y contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; el tag `endpoints_compatible` indica compatibilidad con endpoints de inferencia estandar.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| Shimmer-26B-A4B-GGUF | ~26B (MoE, ~4B activos segun nomenclatura) | No disponible | Aventura de texto y roleplay (ingles) | Apache 2.0 | GGUF |
| Gemma 4 base (familia) | No disponible | No disponible | Proposito general | Terminos de Google (no confirmado aqui) | Safetensors y GGUF |
| Mistral Small / modelos 24B de proposito general | ~24B | No disponible | Proposito general | Apache 2.0 en algunas variantes | Safetensors y GGUF |

La comparativa detallada con alternativas concretas no esta disponible en la informacion proporcionada; los datos de modelos de terceros no se han verificado en esta busqueda.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- Es un style-tune de dominio especifico (aventura de texto y roleplay): su rendimiento en tareas generales de codigo, matematicas o razonamiento formal puede degradarse respecto al modelo base.
- Riesgo de alucinacion inherente a los modelos generativos de ~26B, especialmente en contextos largos y sin datos de evaluacion publicados.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de calidad frente a alternativas.
- La cuantizacion GGUF introduce perdida de precision respecto a los pesos originales; el nivel de degradacion no esta medido en la informacion disponible.
- El repositorio ocupa 184,2 GB por contener multiples cuantizaciones; es necesario seleccionar un unico fichero segun la VRAM disponible.
- Aunque la licencia Apache 2.0 es permisiva para uso comercial, el modelo base pertenece a la familia Gemma 4, por lo que conviene revisar los terminos del modelo original antes de desplegar en produccion.
- No se documentan capacidades de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/LatitudeGames/Shimmer-26B-A4B-GGUF
- Modelo base: https://huggingface.co/LatitudeGames/Shimmer-26B-A4B
