# mradermacher/orange-27b-GGUF

## Resumen

orange-27b es un modelo de lenguaje conversacional de aproximadamente 27.000 millones de parametros (26.895.998.464 exactamente, segun los pesos en safetensors), desarrollado originalmente por el usuario selfembargo y distribuido aqui en formato GGUF por mradermacher. El modelo esta etiquetado por su autor con los descriptores "personality", "persistent-persona" y "long-horizon", lo que indica que esta disenado para mantener una personalidad coherente y persistente a lo largo de conversaciones extensas y multiples turnos.

La relevancia de esta publicacion concreta reside en su formato: mradermacher ofrece un conjunto completo de cuantizaciones GGUF estaticas (desde Q2_K hasta Q8_0, ademas de IQ4_XS) que permiten ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles, sin necesidad de GPUs de datacenter. El repositorio ocupa 187,8 GB en total, aunque cada cuantizacion individual pesa entre 11,2 GB (Q2_K) y 28,7 GB (Q8_0).

La licencia es Apache 2.0 y el unico idioma declarado es el ingles. No se dispone de informacion publica sobre la arquitectura interna, la longitud de contexto, los datos de entrenamiento ni los resultados de benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer, inferido del uso de transformers y GGUF) |
| Parametros totales | 26.895.998.464 (aproximadamente 27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estaticas); variantes con imatrix en el repo i1 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de cuantizaciones); el modelo base selfembargo/orange-27b se distribuye presumiblemente en safetensors |
| Tamano del repo | 187,8 GB (conjunto completo de cuantizaciones) |
| Modelo base | selfembargo/orange-27b |
| Descargas | 2.717 |
| Fecha de creacion | 2026-11-30 |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo. El identificador y el uso de la libreria transformers, junto con la disponibilidad de cuantizaciones GGUF generadas mediante herramientas tipo llama.cpp, son compatibles con una arquitectura transformer decoder-only convencional, pero no se confirma explicitamente en la informacion disponible. Tampoco se especifica si emplea atencion completa, atencion lineal, mezcla de expertos u otra variante.

Respecto al entrenamiento, la model card no aporta datos sobre el numero de tokens, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF o DPO. Las etiquetas "conversational", "personality", "persistent-persona" y "long-horizon" sugieren un ajuste orientado a mantener consistencia de personaje y coherencia en conversaciones largas, pero se trata de una inferencia a partir de las etiquetas y no de una descripcion tecnica confirmada. La cuantizacion se realizo con quantize_version 2 y output_tensor_quantised 1, y se ofrece tambien un repositorio paralelo con cuantizaciones ponderadas por imatrix (orange-27b-i1-GGUF).

## Capacidades

- Generacion de texto conversacional en ingles, con enfasis declarado en mantener una persona persistente a lo largo del dialogo.
- Coherencia en horizontes largos ("long-horizon"): el modelo esta etiquetado para sostener contexto y personalidad en conversaciones multi-turno extensas.
- Razonamiento y generacion de codigo: no confirmado explicitamente en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma del repositorio.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Companero conversacional con personalidad estable: el modelo puede desplegarse como asistente de chat que mantiene un tono y un personaje consistentes durante sesiones largas, gracias a su orientacion "persistent-persona" y "long-horizon".
- Roleplay y narrativa interactiva: adecuado para generar dialogos de personajes coherentes en ficcion interactiva o juegos de texto, donde la consistencia del personaje a lo largo de multiples turnos es critica.
- Simulacion de entrevistas o entrenamiento conversacional: puede encarnar un rol fijo (entrevistador, cliente, tutor) durante sesiones prolongadas sin perder el registro.
- Prototipado de asistentes personalizados en local: al disponer de cuantizaciones GGUF desde 11,2 GB, permite experimentar con un modelo de 27B en estaciones de trabajo con una sola GPU de consumo.
- Evaluacion de tecnicas de cuantizacion: el conjunto de cuantizaciones (Q2_K a Q8_0 e IQ4_XS) permite comparar degradacion de calidad frente a tamano en un modelo de 27B, util para investigacion sobre cuantizacion.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse en local con llama.cpp, el modelo puede integrarse en aplicaciones donde los datos no deben salir de la infraestructura propia.
- Generacion de dialogos para contenido creativo en ingles: guiones, conversaciones de ejemplo o corpus sinteticos de chat con un registro de personaje definido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 11,2 GB (Q2_K) y 28,7 GB (Q8_0) solo para los pesos; anadir margen para el contexto KV cache (depende de la longitud de contexto, no disponible).
- Cuantizaciones recomendadas por el autor: Q4_K_S (15,7 GB) y Q4_K_M (16,8 GB), marcadas como "fast, recommended"; Q6_K (22,2 GB) como "very good quality"; Q8_0 (28,7 GB) como "fast, best quality".
- GPU recomendadas: no especificadas por el autor. Por tamano, una RTX 4090 (24 GB) puede alojar hasta Q6_K con contexto moderado; Q8_0 requiere 32 GB o mas (A100 40GB, RTX 5090, o reparto entre dos GPUs).
- Cabe en GPU de consumo: si, en modelos con 16-24 GB de VRAM usando cuantizaciones Q3 a Q6; las cuantizaciones mayores requieren hardware profesional o CPU con mucha RAM.
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio, llama-cpp-python), y cualquier runtime compatible con GGUF. El modelo base es compatible con transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo que permitan una comparativa cuantitativa fiable. A continuacion se ofrece una comparacion estructural con alternativas de tamano similar ampliamente conocidas, marcando como "no disponible" los datos que no constan en la informacion proporcionada.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| orange-27b (este) | 26,9B | no disponible | Apache 2.0 | GGUF (y safetensors en el base) | Enfocado a persona persistente; solo ingles |
| Gemma 2 27B | 27B | 8K | Gemma license | safetensors, GGUF | Uso comercial con restricciones de licencia |
| Mistral Small 24B | 24B | 32K | Apache 2.0 | safetensors, GGUF | Multilingue, contexto amplio |
| Qwen2.5 32B | 32,5B | 128K | Apache 2.0 (mayoria de variantes) | safetensors, GGUF | Multilingue, contexto muy amplio |

La comparacion se limita a parametros y licencia; no hay datos de benchmarks de orange-27b que permitan contrastar calidad.

## Limitaciones y advertencias

- Solo soporta ingles segun la etiqueta de idioma; no se debe asumir calidad en castellano u otros idiomas.
- No hay informacion publica sobre sesgos, datos de entrenamiento ni proceso de alineacion, lo que dificulta evaluar riesgos de sesgo y toxicidad.
- Riesgo de alucinacion inherente a los modelos generativos; no se han publicado evaluaciones de fidelidad factual.
- La longitud de contexto no esta documentada, lo que impide planificar despliegues con ventanas largas con garantias.
- Aunque la licencia es Apache 2.0, conviene verificar la procedencia y los terminos del modelo base selfembargo/orange-27b antes de un uso comercial.
- Las cuantizaciones de baja calidad (Q2_K, Q3_K_M marcada como "lower quality") pueden degradar notablemente la coherencia conversacional, especialmente en un modelo cuyo valor esta en la persistencia de persona.
- El repositorio completo ocupa 187,8 GB; descargar solo la cuantizacion necesaria.
- No hay garantias de soporte ni mantenimiento por parte del cuantizador; el modelo base puede cambiar o retirarse.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/orange-27b-GGUF
- Modelo base: https://huggingface.co/selfembargo/orange-27b
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/orange-27b-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#orange-27b-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Empresa del cuantizador: https://www.nethype.de/
