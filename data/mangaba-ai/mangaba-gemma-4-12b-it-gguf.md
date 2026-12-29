# mangaba-ai/Mangaba-Gemma-4-12B-it-GGUF

## Resumen

Mangaba-Gemma-4-12B-it-GGUF es la cuantizacion en formato GGUF del modelo instructivo google/gemma-4-12B-it, publicada por mangaba-ai (Mangaba AI, Brasil) para su ejecucion local con llama.cpp, LM Studio, Ollama o Mangaba Gateway. El modelo base tiene 11.907.350.576 parametros (cerca de 12B) y esta orientado a generacion de texto conversacional en portugues (pt) e ingles (en).

La relevancia de esta ficha radica en que ofrece los pesos base en un formato directamente consumible por llama.cpp con cuantizacion asistida por imatrix, reduciendo el requisito de memoria frente a los pesos originales y facilitando el despliegue en CPU, Apple Silicon o GPU consumer. El repositorio ocupa 7,4 GB en el Hub y acumula 644 descargas desde su creacion el 29 de julio de 2026, con ultima actualizacion el 26 de diciembre de 2026.

La ficha documenta las especificaciones del repositorio, las capacidades atribuibles al modelo base y las limitaciones derivadas de la cuantizacion; los datos que el autor no publica se marcan explicitamente como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada del modelo base google/gemma-4-12B-it; no se detalla en la model card de la cuantizacion) |
| Parametros totales | 11.907.350.576 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE según la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF cuantizado con imatrix (variantes concretas Q4_K_M, Q5_K_M, Q8_0, etc. no listadas en la informacion proporcionada) |
| Idiomas soportados | Portugues (pt) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La cuantizacion hereda la arquitectura del modelo base google/gemma-4-12B-it, de tipo transformer decoder-only con ajuste instructivo (sufijo -it). La model card del repositorio no documenta la arquitectura interna, el numero de capas, la dimension de atencion ni el mecanismo de atencion empleado; tampoco detalla el proceso de entrenamiento del modelo base (datos, tokens, RLHF/DPO o tecnicas de decodificacion especulativa).

La contribucion tecnica de este repositorio es la cuantizacion GGUF con ficheros de importancia (imatrix), que permite reducir el numero de bits por peso manteniendo una perdida de calidad controlada. Segun la propia model card, la cuantizacion deriva del trabajo del equipo Unsloth y la curaduria y publicacion corresponden a Mangaba AI. El tamano del repositorio (7,4 GB) es coherente con un conjunto de variantes GGUF de un modelo de 12B, aunque la model card no especifica los niveles de cuantizacion incluidos.

## Capacidades

- Generacion de texto conversacional en portugues e ingles (pipeline text-generation, tag conversational).
- Ajuste instructivo derivado del modelo base -it, apto para tareas de instruccion y dialogo.
- Ejecucion local con llama.cpp, LM Studio, Ollama y Mangaba Gateway, segun la model card.
- Compatible con endpoints (tag endpoints_compatible).
- Razonamiento, codigo, matematicas, vision, tool calling, agentes multistep o modo de razonamiento (etiquetas think): no se documentan en la informacion proporcionada para este repositorio.
- Capacidades multilingues mas alla de pt y en: no disponible.

## Casos de uso

- Atencion al cliente en portugues: el modelo puede servir como generador de respuestas conversacionales en un bot de soporte para el mercado brasileno, ejecutado en local con llama.cpp u Ollama para mantener los datos en infraestructura propia.
- Asistente interno on-premises: empresas que necesitan un asistente de texto sin salida a la nube pueden desplegar esta cuantizacion en servidores con CPU o Apple Silicon, reduciendo el coste de inferencia frente a los pesos completos.
- Generacion de borradores de documentacion en portugues: util para redactar emails, resumenes y textos administrativos en pt-br en flujos de trabajo internos.
- Prototipado de aplicaciones conversacionales: el formato GGUF y la integracion con llama.cpp permiten construir demos y pruebas de concepto rapidamente en portatiles sin GPU dedicada.
- Traduccion basica ingles-portugues en tareas auxiliares: al soportar ambos idiomas, puede emplearse como pieza de pipelines de preprocesado linguistico, siempre con revision humana.
- Evaluacion comparativa de cuantizaciones: investigadores pueden usar este repositorio para medir la degradacion de calidad de las cuantizaciones GGUF frente al modelo base en tareas en portugues.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: el repositorio ocupa 7,4 GB en total; una cuantizacion de 4 bits de un modelo de 12B requiere aproximadamente 7-8 GB de memoria, y una de 8 bits en torno a 12-13 GB (estimaciones basadas en el numero de parametros, no confirmadas por el autor).
- GPU recomendadas: no documentadas por el autor. Por tamano, cabria en GPU consumer con 8-16 GB de VRAM (RTX 4060 Ti 16 GB, RTX 4070 Ti, RTX 4090) y en GPU de datacenter (A100, H100) con holgura, aunque son estimaciones no verificadas.
- Ejecucion en CPU y Apple Silicon: explicitamente recomendada en la model card para inferencia local en CPU/Apple Silicon.
- Opciones de despliegue: llama.cpp (comando llama-cli con -hf), LM Studio, Ollama y Mangaba Gateway; descarga directa con hf download.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mangaba-Gemma-4-12B-it-GGUF | 11,9B | No disponible | GGUF (imatrix) | Apache 2.0 | Hugging Face (644 descargas) |
| google/gemma-4-12B-it (base) | 11,9B | No disponible | Pesos originales (no GGUF) | Apache 2.0 | Hugging Face (referenciado como base) |
| Otras cuantizaciones GGUF de Gemma 4 12B (p. ej. Unsloth) | 11,9B | No disponible | GGUF | Apache 2.0 | Hugging Face (citado como origen de la cuantizacion) |

No se dispone de datos de rendimiento para establecer comparaciones cuantitativas mas alla de parametros, formato y licencia.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de precision; el autor no publica evaluaciones que cuantifiquen la degradacion respecto al modelo base.
- La model card no documenta longitud de contexto, niveles de cuantizacion incluidos, datos de entrenamiento ni sesgos conocidos.
- Idiomas soportados limitados a portugues e ingles segun las etiquetas; el rendimiento en otros idiomas o en variantes del portugues no esta documentado.
- Riesgo de alucinacion inherente a los modelos generativos; no hay informacion sobre mitigaciones en este repositorio.
- El titular de la cuantizacion reclama propiedad intelectual sobre el repositorio y el card (Mangaba AI / Dheiver Santos), aunque la licencia declarada es Apache 2.0, que permite uso comercial. Conviene revisar las condiciones de atribucion al reutilizarlo.
- La cuantizacion deriva del trabajo de Unsloth segun el propio autor; la atribucion debe mantenerse conforme a la licencia.
- Para produccion, no hay datos publicados de latencia, throughput ni estabilidad en cargas concurrentes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-Gemma-4-12B-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Coleccion de modelos GGUF de Mangaba AI: https://huggingface.co/collections/mangaba-ai/mangaba-ai-modelos-gguf-6a6a8fc2cabb2789295976f6
- Perfil de Mangaba AI en Hugging Face: https://huggingface.co/mangaba-ai
- Web de Mangaba AI: https://mangaba.ia.br
- Banner del repositorio: https://huggingface.co/spaces/mangaba-ai/README/resolve/main/faixa-gguf.png
