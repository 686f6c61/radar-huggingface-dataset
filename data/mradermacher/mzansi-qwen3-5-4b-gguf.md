# mradermacher/Mzansi-Qwen3.5-4B-GGUF

## Resumen

Mzansi-Qwen3.5-4B es un modelo de lenguaje multilingue de 4.326 millones de parametros, afinado a partir de la familia Qwen3.5 y orientado especificamente al contexto linguistico sudafricano. Lo desarrolla el autor independiente mrDayz (bajo el identificador mrDayz/Mzansi-Qwen3.5-4B), y esta version GGUF la publica mradermacher, conocido por distribuir cuantizaciones estaticas de modelos open source. El modelo aborda un problema concreto: la mayoria de los LLM genericos rinden de forma deficiente en las once lenguas oficiales de Sudafrica y en el fenomeno del code-switching (alternancia de idiomas dentro de una misma conversacion), habitual en el habla cotidiana del pais.

La ficha tecnica disponible indica que se trata de un modelo de 4.326 millones de parametros derivado de Qwen3.5, con etiquetas que apuntan a un proceso de cuantizacion consciente del entrenamiento (QAT) y a un ajuste fino sobre lenguaje coloquial y mezcla de idiomas. El repositorio GGUF incluye doce cuantizaciones distintas, desde Q2_K (2,1 GB) hasta f16 (8,8 GB), lo que permite desplegarlo en hardware muy modesto.

Su relevancia actual reside en la combinacion de tamano reducido (apto para GPU de consumo), licencia Apache 2.0 (uso comercial sin restricciones) y cobertura de diez idiomas ademas del ingles, entre ellos zulu, xhosa, sesotho, setsuana y venda. Es una opcion practica para aplicaciones de atencion al ciudadano, educacion o comercio en el sur de Africa, donde los modelos generalistas suelen fallar por falta de datos de entrenamiento en esas lenguas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3.5); detalles no disponibles |
| Parametros totales | 4.326.350.848 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en, af, zu, xh, ss, nr, nso, tn, st, ts, ve |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); pesos originales en safetensors en el modelo base |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna en la model card proporcionada. El modelo base es mrDayz/Mzansi-Qwen3.5-4B, construido sobre la familia Qwen3.5, lo que implica una arquitectura transformer decoder-only con atencion por causalidad. Las etiquetas del repositorio mencionan "unsloth" y "qat", lo que sugiere que el ajuste fino se realizo con las herramientas de Unsloth y que se aplico cuantizacion consciente del entrenamiento (quantization-aware training) para preservar calidad en los formatos comprimidos.

El enfasis del entrenamiento, segun las etiquetas, esta en el multilingue sudafricano, el lenguaje coloquial y el code-switching. No se han publicado en la informacion disponible datos sobre volumen de tokens, composicion del dataset, ni si hubo fases de RLHF o DPO. Tampoco se detalla si se emplearon tecnicas como decodificacion especulativa o atencion lineal. Todo ello debe considerarse no disponible.

## Capacidades

- Generacion de texto conversacional en ingles, afrikaans y nueve lenguas bantu de Sudafrica (zulu, xhosa, suazi, ndebele del sur, sesotho sa leboa, setsuana, sesotho, tsonga y venda).
- Manejo de code-switching, es decir, alternancia entre idiomas dentro de una misma frase o turno de conversacion, algo frecuente en el habla real sudafricana.
- Registro coloquial e informal, segun las etiquetas del modelo.
- Conversacion multi-turno (etiqueta "conversational").
- Compatibilidad con endpoints de inferencia (etiqueta "endpoints_compatible").
- No consta soporte explicito de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido (etiquetas think). Estas capacidades deben considerarse no disponibles salvo verificacion empirica.

## Casos de uso

- Atencion al ciudadano en Sudafrica: un asistente que responda consultas administrativas en la lengua materna del usuario (zulu, xhosa, sesotho, etc.) o en mezcla de ingles y lengua local, aprovechando la cobertura multilingue del modelo y su licencia Apache 2.0 para despliegue institucional.
- Chatbots de comercio minorista: atender clientes que escriben en afrikaans, ingles o una combinacion de ambos con expresiones coloquiales, un escenario donde los modelos genericos suelen producir respuestas rigidas o cambiar de idioma de forma incorrecta.
- Traduccion asistida y adaptacion cultural: generar borradores de contenido en varias lenguas sudafricanas para campanas de marketing o comunicacion interna, con revision humana posterior.
- Educacion y alfabetizacion: tutoria conversacional en lenguas locales para estudiantes de primaria y secundaria, con un modelo lo bastante pequeno (2,9 GB en Q4_K_M) para ejecutarse en equipos modestos de aulas o laboratorios.
- Investigacion linguistica: generar corpus sinteticos o ejemplos de code-switching para estudios de linguistica computacional en lenguas de bajos recursos.
- Despliegue en el borde (edge): al caber en 2,1-2,9 GB en cuantizaciones Q2_K a Q4_K_M, puede ejecutarse en portatiles sin GPU dedicada o en dispositivos con 8 GB de RAM, util para aplicaciones de campo sin conectividad.
- Prototipado rapido de productos multilingues: gracias a su tamano y licencia permisiva, sirve como base para experimentar antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): aproximadamente 2,1 GB en Q2_K, 2,9 GB en Q4_K_M, 3,7 GB en Q6_K, 4,7 GB en Q8_0 y 8,8 GB en f16.
- Con overhead de contexto y cache KV, anadir entre 0,5 y 2 GB segun la longitud de contexto configurada.
- GPU de consumo: cabe holgadamente en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 y en GPUs integradas con memoria unificada (Apple Silicon de 16 GB o mas). En tarjetas de 8 GB funciona en Q4_K_M o Q5_K_M con contexto moderado.
- GPU de datacenter: A100, H100 y L40S lo ejecutan sin problema, aunque estan sobredimensionadas para este tamano; su uso tendria sentido para servir muchas instancias concurrentes.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python, y servidores compatibles con la API de OpenAI (la etiqueta endpoints_compatible sugiere integracion con plataformas de inferencia gestionada). vLLM y TGI requeririan los pesos originales en safetensors del modelo base, no los GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada. En terminos orientativos, un modelo de 4B en Q4_K_M suele generar decenas de tokens por segundo en GPU de consumo moderna, pero no se aportan cifras verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Mzansi-Qwen3.5-4B (este) | 4,33 B | no disponible | en + 10 lenguas sudafricanas | Apache 2.0 | GGUF, safetensors (base) |
| Qwen3.5-4B (base generico) | ~4 B | no disponible | principalmente en y zh | segun variante | safetensors, GGUF |
| Gemma 3 4B | ~4 B | no disponible | amplio multilingue, sin lenguas sudafricanas especificas | Gemma license | safetensors, GGUF |
| Llama 3.2 3B | 3,2 B | no disponible | multilingue general | Llama license | safetensors, GGUF |

La ventaja diferencial de Mzansi-Qwen3.5-4B frente a los modelos genericos de tamano similar es su cobertura explicita de once lenguas sudafricanas y su entrenamiento en registro coloquial y code-switching, ademas de una licencia Apache 2.0 mas permisiva que las de Gemma o Llama. No se dispone de datos de rendimiento comparativo para cuantificar la diferencia.

## Limitaciones y advertencias

- No se han publicado evaluaciones de sesgo, toxicidad o alucinacion para este modelo; debe validarse en el dominio de uso previsto antes de produccion.
- Al ser un ajuste fino de un modelo de 4B, su capacidad de razonamiento complejo, matematicas avanzadas y generacion de codigo es limitada en comparacion con modelos de mayor tamano.
- La cobertura de las lenguas sudafricanas puede ser desigual: las etiquetas no indican volumen de datos por idioma, y las lenguas con menos hablantes (venda, tsonga, ndebele del sur) probablemente tengan menor calidad.
- El registro coloquial es una caracteristica buscada, pero puede ser inadecuado para contextos formales, legales o medicos sin instrucciones de sistema que fuercen un tono formal.
- Las cuantizaciones bajas (Q2_K, Q3_K_S, Q3_K_M) degradan la calidad de forma notable, especialmente en lenguas de bajos recursos; se recomienda Q4_K_M o superior para produccion.
- Aunque la licencia es Apache 2.0, conviene verificar que los pesos del modelo base (Qwen3.5) no impongan restricciones adicionales heredadas.
- No consta soporte verificado de tool calling ni de modo de razonamiento extendido; no debe asumirse su disponibilidad.
- El modelo fue publicado en diciembre de 2026 y cuenta con 3.683 descargas y 0 likes, lo que indica una adopcion aun muy temprana y escasa validacion por la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Mzansi-Qwen3.5-4B-GGUF
- Modelo base: https://huggingface.co/mrDayz/Mzansi-Qwen3.5-4B
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/Mzansi-Qwen3.5-4B-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Mzansi-Qwen3.5-4B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
