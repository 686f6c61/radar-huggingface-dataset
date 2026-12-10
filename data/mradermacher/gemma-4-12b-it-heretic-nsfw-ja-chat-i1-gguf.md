# mradermacher/gemma-4-12B-it-heretic-NSFW-ja-chat-i1-GGUF

## Resumen

Gemma-4-12B-it-heretic-NSFW-ja-chat-i1-GGUF es una cuantizacion GGUF realizada por mradermacher sobre el modelo yukiworks/gemma-4-12B-it-heretic-NSFW-ja-chat, una variante afinada del Gemma 4 de 12B de Google con modificaciones de tipo "abliterated" y "decensored" orientadas a eliminar las restricciones de rechazo del modelo original. El modelo resultante esta especializado en conversacion y mantiene capacidades de chat en japones e ingles, segun los tags de la model card.

El modelo base cuenta con 11.907.350.576 parametros segun los pesos en safetensors, lo que lo situa en la categoria de 12B. Esta publicacion concreta ofrece cuantizaciones con imatrix (etiquetadas i1) en una amplia gama de tipos, desde IQ1_S hasta Q6_K, con tamanos que van de 3,1 GB a mas de 8 GB, lo que permite desplegarlo en hardware de consumo.

La relevancia de esta ficha radica en que combina dos factores poco habituales: por un lado, el proceso "heretic/abliterated" que suprime los mecanismos de rechazo del modelo alineado original; por otro, la especializacion en japones y contenido NSFW. La licencia declarada es Apache-2.0, aunque la model card enlaza a la licencia especifica de Gemma 4 de Google, lo que introduce ambiguedad juridica que conviene revisar antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4), segun modelo base; detalles no disponibles |
| Parametros totales | 11.907.350.576 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-IQ4_NL, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (segun listado de quants del autor) |
| Idiomas soportados | en, ja (segun tags y model card); cobertura exacta no disponible |
| Licencia | apache-2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna mas alla de que el modelo base es un Gemma 4 de 12B, es decir, un transformer decoder-only de la familia Gemma de Google. El proceso de cuantizacion aplicado por mradermacher emplea ficheros imatrix (etiqueta i1) para las cuantizaciones de baja y media precision, lo que mejora la calidad respecto a cuantizaciones estaticas equivalentes en tamano.

El modelo base incorpora las etiquetas sft, heretic, uncensored, decensored y abliterated, lo que indica que ha pasado por un ajuste supervisado y por una tecnica de "abliteration" destinada a eliminar la direccion de rechazo en el espacio de activaciones. No se detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se especifica si conserva modos de razonamiento extendido ni etiquetas think del modelo original.

## Capacidades

- Generacion de texto conversacional multi-turno en japones e ingles.
- Conversacion sin filtros de rechazo en temas sensibles, incluido contenido NSFW, como consecuencia del proceso heretic/abliterated.
- Capacidades heredadas del Gemma 4 base: razonamiento general, codigo y matematicas, aunque no se documentan explicitamente en la model card.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues limitadas a los idiomas declarados (en, ja); cobertura de otros idiomas no disponible.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Roleplay y narrativa interactiva en japones: el modelo mantiene conversaciones largas sin los rechazos tipicos del modelo alineado, lo que lo hace adecuado para ficcion y personajes que abordan temas adultos.
- Escritura creativa sin restricciones tematicas: util para autores que necesitan generar borradores con contenido sensible (violencia, tematicas adultas) sin que el modelo se niegue.
- Traduccion y adaptacion de dialogos japones-ingles: su especializacion en japones permite asistir en localizacion de contenido conversacional.
- Prototipado de chatbots de personaje en local: con cuantizaciones Q4_K_M (~7,5 GB) se puede ejecutar en una GPU de consumo y desplegar con llama.cpp u Ollama.
- Investigacion sobre alineacion y seguridad: sirve como caso de estudio de modelos abliterated para analizar como se degradan los mecanismos de rechazo y que sesgos emergen.
- Generacion de contenido para videojuegos con clasificacion adulta: dialogos de NPCs y tramas ramificadas en japones donde el filtrado del modelo base resultaria limitante.
- Fine-tuning posterior sobre el modelo cuantizado no es viable directamente; para ello se usaria el modelo base en safetensors.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde ~3,1 GB (i1-IQ1_S) hasta ~8,4 GB (i1-Q5_K_S) para los pesos; anadir overhead de contexto KV cache (tipicamente 1-2 GB adicionales con contextos moderados).
- Cuantizacion recomendada para calidad/velocidad: i1-Q4_K_M (~7,5 GB), marcada por el autor como "fast, recommended".
- GPU de consumo: cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080 y RTX 4090. En GPUs de 8 GB conviene usar IQ3 o Q4_K_S con contexto reducido.
- GPU profesional: A100, H100 y L40S sin problema; util para servir varias instancias o contextos largos.
- Despliegue: llama.cpp, Ollama, LM Studio y otros runners compatibles con GGUF. vLLM y TGI no soportan GGUF de forma nativa generalizada; para servir en produccion con esos motores habria que usar el modelo base en safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| gemma-4-12B-it-heretic-NSFW-ja-chat-i1-GGUF (este) | 11,9B | no disponible | apache-2.0 (con enlace a Gemma 4) | GGUF | Cuantizado con imatrix, NSFW, ja/en |
| gemma-4-12B-it-heretic-NSFW-ja-chat (base) | 11,9B | no disponible | apache-2.0 | safetensors | Modelo sin cuantizar, permite fine-tuning |
| gemma-4-12B-it-heretic-NSFW-ja-chat-GGUF (static) | 11,9B | no disponible | apache-2.0 | GGUF | Cuantizaciones estaticas del mismo autor |
| Gemma 4 12B it original (Google) | ~12B | no disponible | Gemma license | safetensors | Modelo alineado, con rechazos, sin contenido NSFW |

## Limitaciones y advertencias

- El proceso abliterated/decensored elimina filtros de seguridad, lo que aumenta el riesgo de generar contenido danino, ilegal o sexualmente explicito; no es apto para menores ni para entornos sin moderacion.
- Riesgo elevado de alucinacion y de degradacion de calidad en cuantizaciones por debajo de Q4; el propio autor advierte "very low quality" en Q2_K_S y recomienda IQ3_XXS o superiores frente a Q2_K.
- La etiqueta not-for-all-anatiences y la tematica NSFW implican que el modelo no debe desplegarse en productos de consumo general sin filtros externos.
- Licencia: aunque el campo declara apache-2.0, la model card enlaza a la licencia de Gemma 4 de Google, que impone restricciones de uso (incluida la politica de uso prohibido). Verificar la compatibilidad antes de uso comercial.
- Idiomas: cobertura confirmada solo para en y ja; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- Contexto maximo no documentado; en la practica, el KV cache limita la longitud efectiva en GPUs de consumo.
- El modelo base no incluye informacion sobre sesgos especificos; al ser un modelo abliterated, los sesgos del Gemma original pueden quedar exacerbados al eliminar los mecanismos de rechazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mradermacher/gemma-4-12B-it-heretic-NSFW-ja-chat-i1-GGUF
- Modelo base: https://huggingface.co/yukiworks/gemma-4-12B-it-heretic-NSFW-ja-chat
- Cuantizaciones estaticas del mismo autor: https://huggingface.co/mradermacher/gemma-4-12B-it-heretic-NSFW-ja-chat-GGUF
- Pagina de resumen del autor: https://hf.tst.eu/model#gemma-4-12B-it-heretic-NSFW-ja-chat-i1-GGUF
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- README de referencia para GGUF de TheBloke: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
