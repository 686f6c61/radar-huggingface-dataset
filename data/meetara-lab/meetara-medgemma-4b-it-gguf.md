# meetara-lab/meetara-medgemma-4b-it-gguf

## Resumen

meeTARA MedGemma 4B IT GGUF es una distribucion cuantizada en formato GGUF del modelo multimodal `google/medgemma-4b-it` de Google DeepMind, empaquetada por el proyecto meeTARA (Mental & Emotional Empathetic Technology for Adaptive Response & Assistance). Incluye el modelo de lenguaje cuantizado a 4 bits junto con un proyector de vision (`mmproj`) que habilita el procesamiento conjunto de texto e imagenes medicas como radiografias, tomografias o lesiones cutaneas.

El modelo esta disenado para tareas de salud: respuesta a preguntas medicas en texto, educacion sanitaria y descripcion de hallazgos en imagenes clinicas. Su relevancia practica radica en que permite ejecutar un modelo vision-language de ~3.880 millones de parametros en hardware de consumo gracias a la cuantizacion Q4_K_M (2,32 GB) y al proyector de vision (0,79 GB), con integracion directa en `llama.cpp` y `llama-cpp-python`.

La distribucion esta orientada a un publico angloparlante (idioma declarado: ingles) y se publica bajo una licencia "other" que remite a los terminos del modelo base, combinando Apache 2.0 y los Health AI Terms de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (base: google/medgemma-4b-it); arquitectura interna detallada no disponible |
| Parametros totales | 3.880.263.168 (~3,88 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de uso emplea `n_ctx=4096`) |
| Tipos de cuantizacion | Q4_K_M (GGUF, 4 bits) |
| Idiomas soportados | Ingles (en) |
| Licencia | other (Apache 2.0 / Health AI Terms del modelo base) |
| Formato de pesos | GGUF (LLM + mmproj de vision) |

## Arquitectura y entrenamiento

El modelo es una exportacion cuantizada de `google/medgemma-4b-it`, un modelo vision-language instruction-tuned de Google DeepMind orientado al dominio medico. La distribucion consta de dos artefactos: el LLM cuantizado en Q4_K_M (`meetara-medgemma-4b-it-Q4_K_M.gguf`, 2,32 GB) y el proyector multimodal (`meetara-vl-medgemma-4b-it.gguf`, 0,79 GB), que se carga como `mmproj` para habilitar la entrada de imagenes.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas especificas del modelo base en la informacion proporcionada. La contribucion del autor es la conversion a GGUF, el empaquetado multimodal y la inclusion de "meeTARA system guidance" (directrices de sistema embebidas), cuyo contenido concreto no se detalla.

## Capacidades

- Generacion de texto en ingles con enfoque en dominio medico y sanitario.
- Comprension de imagenes medicas (image-text-to-text): radiografias, tomografias, lesiones cutaneas y otras imagenes clinicas.
- Descripcion de hallazgos en imagenes acompanadas de prompts en texto.
- Respuesta a preguntas medicas en modo solo texto (Q&A medico, educacion sanitaria, explicacion de sintomas).
- Modelo instruction-tuned, con soporte de formato conversacional (`conversational`).
- Compatible con endpoints de inferencia (`endpoints_compatible`).
- Capacidades de tool calling, agentes, razonamiento multi-paso o modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso

- **Apoyo a la lectura de imagenes clinicas**: cargando el LLM junto con el `mmproj` en `llama-mtmd-cli`, el modelo puede generar descripciones de hallazgos en radiografias o tomografias para apoyo a la decision clinica (no diagnostico), gracias a su capacidad image-text-to-text.
- **Educacion sanitaria para pacientes**: en modo solo texto, el modelo responde preguntas sobre sintomas, cuidados basicos y conceptos medicos, adecuado por su ajuste instruccional y su naturaleza de asistente conversacional.
- **Asistente de triaje informativo**: integrado en una aplicacion de salud, puede clasificar consultas textuales y ofrecer orientacion general sobre cuando acudir a urgencias, aprovechando su entrenamiento en dominio medico.
- **Despliegue en entornos con recursos limitados**: al ocupar 2,32 GB en Q4_K_M, puede ejecutarse en equipos de sobremesa o portatiles con GPU de consumo, lo que permite prototipos de asistencia medica local sin infraestructura cloud.
- **Integracion en pipelines de `llama-cpp-python`**: el modelo puede incrustarse en aplicaciones Python mediante `llama_cpp.Llama` con un `chat_handler` multimodal, util para prototipos de investigacion en procesamiento de informes medicos.
- **Generacion de resumenes de imagenes para documentacion**: a partir de una imagen y un prompt, el modelo produce descripciones textuales que pueden almacenarse como notas preliminares en sistemas de gestion documental clinica.
- **Evaluacion comparativa de modelos medicos**: al ser una distribucion GGUF ligera de un modelo medico de 4B, sirve como referencia para experimentos de benchmarking local frente a otros modelos vision-language.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: aproximadamente 2,3 GB para el LLM en Q4_K_M mas 0,8 GB para el proyector de vision, es decir, en torno a 3,1 GB de pesos; con overhead de contexto y KV cache, se recomienda un minimo de 4-6 GB de VRAM para modo multimodal.
- **GPU recomendadas**: cualquier GPU con al menos 6-8 GB de VRAM; para uso profesional, A100, H100 o L40S ofrecerian mayor throughput, aunque el modelo esta claramente orientado a hardware de consumo.
- **Cabe en GPU de consumo**: si, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4070 (12 GB) o RTX 4090 (24 GB); tambien es viable en CPU con `llama.cpp`.
- **Opciones de despliegue**: `llama.cpp` (`llama-mtmd-cli` para multimodal, `llama-cli` para texto), `llama-cpp-python` con `chat_handler` multimodal; compatible con endpoints de inferencia del Hub.
- **Latencia y throughput estimados**: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| meeTARA MedGemma 4B IT GGUF | ~3,88 B | No disponible | Texto + imagen | other (Apache 2.0 / Health AI Terms) | GGUF en Hugging Face |
| google/medgemma-4b-it | ~3,88 B | No disponible | Texto + imagen | other (Health AI Terms) | Pesos originales en Hugging Face |
| meeTARA Gemma 4 E4B IT GGUF | No disponible | No disponible | Texto | other | GGUF en Hugging Face |
| meeTARA EmbeddingGemma 2 GGUF | No disponible | No disponible | Embeddings | other | GGUF en Hugging Face |

La comparativa mas directa es con el modelo base `google/medgemma-4b-it`: misma arquitectura y parametros, pero la version de meeTARA anade cuantizacion Q4_K_M y empaquetado `mmproj` para ejecucion local. Los otros modelos de la familia meeTARA (Gemma 4 E2B/E4B y EmbeddingGemma) son alternativas del mismo autor para tareas de texto o embeddings, no equivalentes en dominio medico multimodal.

## Limitaciones y advertencias

- **No es una herramienta diagnostica**: la propia model card advierte que el modelo ofrece informacion general y resumenes de imagenes con fines educativos y de apoyo a la decision clinica, y no sustituye a un profesional sanitario ni a un radiologo certificado.
- **Riesgo de alucinacion**: como todo modelo de lenguaje, puede generar descripciones o respuestas inexactas, especialmente en interpretacion de imagenes medicas; se requiere supervision humana en cualquier uso clinico.
- **Idioma**: solo soporta ingles; no hay soporte multilingue declarado, lo que limita su uso en castellano.
- **Contexto**: la longitud de contexto no esta documentada en la informacion disponible; el ejemplo de la model card usa 4096 tokens, por lo que no debe asumirse una ventana mayor.
- **Licencia**: la licencia es "other" y remite a los Health AI Terms del modelo base (combinados con Apache 2.0); es necesario revisar dichos terminos antes de un uso comercial o clinico.
- **Cuantizacion Q4_K_M**: la perdida de precision respecto al modelo original puede afectar a tareas medicas sensibles; para evaluaciones rigurosas conviene comparar con los pesos originales.
- **Emergencias medicas**: la model card indica explicitamente que ante urgencias debe contactarse con los servicios de emergencia locales.
- **Directrices meeTARA embebidas**: el autor menciona "meeTARA system guidance" embebida, pero no se documenta su contenido ni su efecto sobre las respuestas, lo que introduce una capa de comportamiento no verificable.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/meetara-lab/meetara-medgemma-4b-it-gguf
- Modelo base: https://huggingface.co/google/medgemma-4b-it
- Busqueda de modelos Gemma: https://huggingface.co/models?search=gemma
- meeTARA Gemma 4 E2B: https://huggingface.co/meetara-lab/meetara-gemma4-e2b-it-gguf
- meeTARA Gemma 4 E4B: https://huggingface.co/meetara-lab/meetara-gemma4-e4b-it-gguf
- meeTARA EmbeddingGemma 2: https://huggingface.co/meetara-lab/meetara-embeddinggemma-2-gguf
- meeTARA EmbeddingGemma for Biomedicine: https://huggingface.co/meetara-lab/meetara-embeddinggemma-biomed-gguf
- Repositorio de la aplicacion meeTARA: https://github.com/rbasina/meetara
- Space de meeTARA: https://huggingface.co/spaces/meetara-lab/meetara
