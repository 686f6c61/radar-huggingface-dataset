# electroglyph/Qwen4-35B-A3B-uncensored4-GGUF

## Resumen

Qwen4-35B-A3B-uncensored4-GGUF es una distribucion en formato GGUF del modelo electroglyph/Qwen4-35B-A3B-uncensored4, un fine-tuning sin censura ("uncensored") sobre la familia Qwen4 de Alibaba, en su variante MoE de 35.000 millones de parametros totales con aproximadamente 3.000 millones activos por token (denominacion A3B). El autor del artefacto es el usuario electroglyph, que publica unicamente los pesos cuantizados del backbone linguistico en llama.cpp, usando las recetas de cuantizacion por tensor e importance matrix de Unsloth.

El modelo resuelve el caso de uso de inferencia local y despliegue ligero de un MoE grande: al mantener solo unos 3.000 millones de parametros activos, el coste computacional por token es propio de un modelo de 3B, mientras que la calidad potencial se acerca a la de un 35B. La publicacion incluye dos cuantizaciones (UD-Q3_K_XL y UD-Q4_K_XL) y requiere una tabla "engram" externa, un componente auxiliar del formato Qwen4 que debe descargarse por separado desde el repositorio de Unsloth.

Es relevante ahora porque ejemplifica una practica emergente: fine-tunings comunitarios sin censura de modelos MoE de gran tamano, empaquetados en GGUF para consumo en hardware de consumo. No obstante, la informacion publicada es muy escasa: no hay model card detallada, ni idiomas declarados, ni benchmarks, ni descripciones del dataset de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer (tag `qwen4_moe`); detalles internos no disponibles |
| Parametros totales | 35.037.607.040 (35,04 B) |
| Parametros activos | aproximadamente 3 B (por la denominacion A3B; cifra exacta no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-Q3_K_XL y UD-Q4_K_XL (recetas Unsloth con importance matrix) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); requiere tabla engram externa en GGUF |
| Tamano del repo | 43,4 GB |
| Modelo base | electroglyph/Qwen4-35B-A3B-uncensored4 |
| Libreria | llama.cpp |

## Arquitectura y entrenamiento

La arquitectura es un transformer con mezcla de expertos (MoE), segun el tag `qwen4_moe` y la nomenclatura A3B del nombre. El backbone linguistico se distribuye como pesos GGUF cuantizados con las recetas por tensor de Unsloth y una importance matrix (tag `imatrix`), lo que suele preservar mejor la calidad en cuantizaciones agresivas que la cuantizacion uniforme. Un detalle tecnico relevante es que la inferencia exige una tabla "engram" separada (`--ple` en llama.cpp), un componente auxiliar del ecosistema Qwen4 que no va incluido en estos ficheros y debe descargarse del directorio `engram` del repositorio unsloth/Qwen4-35B-A3B-GGUF.

No hay informacion publicada sobre el numero de tokens de entrenamiento, la composicion del dataset, el proceso de alineamiento (RLHF, DPO) ni las modificaciones concretas que hacen que este fine-tuning sea "uncensored". Tampoco se documenta si el ajuste se hizo sobre el modelo instruct oficial de Qwen4 ni que tecnicas de decodificacion especulativa o atencion lineal incorpora la familia base. Todos estos puntos deben considerarse no disponibles.

## Capacidades

- Generacion de texto conversacional multi-turno (tag `conversational`).
- Razonamiento y respuesta a instrucciones, heredados de la familia Qwen4 (nivel exacto no verificado).
- Generacion de codigo y matematicas: plausible por la familia base, pero sin datos publicados que lo confirmen en este fine-tuning.
- Comportamiento sin censura: el autor declara explicitamente que el modelo es "uncensored", lo que implica menor rechazo a peticiones sensibles.
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere uso con APIs de inferencia tipo OpenAI.
- Soporte de tool calling y function calling: no disponible en la informacion publicada.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Multilingue: no disponible (la familia Qwen suele ser multilingue, pero no se declara en esta ficha).
- Vision, audio o modo thinking: no disponible.

## Casos de uso

- Inferencia local en estaciones de trabajo con GPU de consumo: gracias a los aproximadamente 3.000 millones de parametros activos, el modelo puede ejecutarse con llama.cpp y cuantizacion Q3/Q4 en GPUs con 16-24 GB de VRAM, algo inviable con un denso de 35B.
- Experimentacion en investigacion sobre alineamiento y censura: el caracter "uncensored" lo hace util para estudiar como cambia el comportamiento de rechazo tras un fine-tuning, comparandolo con el modelo base oficial.
- Prototipado de asistentes conversacionales sin filtros editoriales: para entornos controlados donde se necesita que el modelo no rechace temas sensibles (ficcion, roleplay, redaccion creativa adulta), con las salvaguardas delegadas al sistema que lo envuelve.
- Servicio de inferencia con API compatible OpenAI: el tag `endpoints_compatible` y `llama-server` permiten montar un endpoint local para integrarlo en aplicaciones existentes sin cambiar el cliente.
- Evaluacion de cuantizaciones Unsloth: los ficheros UD-Q3_K_XL y UD-Q4_K_XL sirven para medir la perdida de calidad frente al modelo en precision completa en tareas concretas del usuario.
- Desarrollo de pipelines de generacion de texto por lotes en hardware modesto: el bajo numero de parametros activos reduce el coste por token frente a alternativas densas del mismo tamano total.
- Base para fine-tunings adicionales en dominio: al ser Apache 2.0 y estar en GGUF, puede servir como referencia, aunque para reentrenar haria falta el modelo original en safetensors.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo completo ocupa 43,4 GB, pero cada fichero individual es menor. UD-Q3_K_XL deberia rondar los 15-17 GB y UD-Q4_K_XL los 20-22 GB (estimacion por tamano tipico de cuantizacion; cifra exacta no disponible). Hay que sumar la tabla engram, de la que no se especifica tamano.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 para Q4; GPUs de 16 GB (RTX 4080, 4060 Ti 16 GB) para Q3. Para mayor margen de contexto, A100 40 GB o H100.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con Q4 y en GPUs de 16 GB con Q3, siempre que el contexto no sea muy largo.
- Opciones de despliegue: llama.cpp (`llama-server` con `--ple` y `-ngl 999`), y por extension cualquier frontend compatible con llama.cpp (Ollama, LM Studio) siempre que soporte Qwen4 y el flag de engram. vLLM y TGI no estan documentados para este artefacto.
- Latencia y throughput: no disponibles. Por los aproximadamente 3 B activos, el throughput deberia ser notablemente superior al de un denso de 35B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| electroglyph/Qwen4-35B-A3B-uncensored4-GGUF | 35,04 B | ~3 B | no disponible | Apache 2.0 | GGUF | Fine-tuning sin censura, requiere engram |
| unsloth/Qwen4-35B-A3B-GGUF | 35,04 B (misma base) | ~3 B | no disponible | Apache 2.0 | GGUF | Version oficial de referencia con engram incluido |
| Qwen4-35B-A3B oficial (familia base) | 35,04 B | ~3 B | no disponible | Apache 2.0 | safetensors | Modelo original alineado, con censura estandar |

La comparacion con otras familias (Mixtral, DeepSeek MoE) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Ausencia total de model card detallada: no se documentan datos de entrenamiento, idiomas, contexto ni evaluaciones. No es recomendable para produccion sin una evaluacion propia previa.
- Riesgo de alucinacion: inherente a los modelos generativos; sin benchmarks no puede acotarse.
- El caracter "uncensored" implica que el modelo puede generar contenido sensible, ofensivo o inseguro. Requiere filtros y politicas de uso en cualquier despliegue con usuarios finales.
- Dependencia de un componente externo (tabla engram) alojado en el repositorio de Unsloth; si ese fichero cambia o desaparece, el modelo deja de ser ejecutable tal como se documenta.
- Requiere una build de llama.cpp con soporte especifico de Qwen4 y `--ple`; las versiones estandar pueden no cargarlo.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni asume responsabilidad sobre el comportamiento del fine-tuning.
- Idiomas y cobertura multilingue no declarados: no asumir buen rendimiento en castellano sin probarlo.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion de la comunidad.
- No hay informacion sobre sesgos especificos introducidos por el fine-tuning.

## Enlaces

- Repositorio GGUF: https://huggingface.co/electroglyph/Qwen4-35B-A3B-uncensored4-GGUF
- Modelo base: https://huggingface.co/electroglyph/Qwen4-35B-A3B-uncensored4
- Directorio de tablas engram de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/main/engram
- Repositorio de referencia de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
