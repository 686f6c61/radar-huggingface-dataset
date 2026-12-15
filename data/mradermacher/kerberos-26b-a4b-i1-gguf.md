# mradermacher/Kerberos-26B-A4B-i1-GGUF

## Resumen

Kerberos-26B-A4B-i1-GGUF es la version cuantizada en formato GGUF del modelo Kerberos-26B-A4B, un modelo de lenguaje de arquitectura Mixture of Experts (MoE) con 25.971.339.550 parametros totales y aproximadamente 4B parametros activos por token (segun indica el sufijo A4B). El modelo original fue desarrollado por Naphula mediante tecnicas de merge con mergekit sobre una base de la familia Gemma (los tags mencionan gemma y gemma4), y esta version ha sido cuantizada por mradermacher usando el metodo imatrix con cuantizaciones de la familia i1 (IQ1 a Q6_K).

El modelo esta orientado a generacion creativa: escritura de ficcion, narrativa, roleplay, generacion de tramas y sub-tramas, terror, romance, ciencia ficcion y escritura sin censura (uncensored). Su proposito principal es la generacion de texto creativo de alta calidad en ingles, con enfasis en prosa vivida y continuacion de escenas.

Es relevante ahora porque ofrece una alternativa MoE de ~26B parametros con solo ~4B activos, lo que reduce el coste computacional de inferencia frente a modelos densos del mismo tamano, y porque mradermacher publica un espectro amplio de cuantizaciones (desde IQ1_S de 8,6 GB hasta Q6_K de 23,3 GB) que permiten ejecutarlo en hardware de consumo. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) basada en la familia Gemma; detalles de capas y expertos no disponibles |
| Parametros totales | 25.971.339.550 (~26B) |
| Parametros activos | ~4B (indicado por el sufijo A4B; numero exacto no disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, Q2_K_S, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_1, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K (familia i1/imatrix) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); modelo base en safetensors/transformers |
| Tamano del repositorio | 309,0 GB (incluye todos los ficheros GGUF) |
| Modelo base | Naphula/Kerberos-26B-A4B |
| Metodo de cuantizacion | imatrix / weighted (i1) |

## Arquitectura y entrenamiento

Kerberos-26B-A4B es un modelo de arquitectura Mixture of Experts (MoE) construido probablemente sobre una base de la familia Gemma (los tags incluyen gemma y gemma4) y combinado mediante mergekit (los tags mencionan merge, mergekit y mergekit-exp, con un metodo denominado "della" y "moe_della"). El modelo tiene 25.971.339.550 parametros totales y, segun el sufijo A4B, aproximadamente 4B parametros activos por token, lo que lo situa en la categoria de MoE disperso con una relacion de activacion de aproximadamente 1:6,5.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detallan innovaciones tecnicas especificas mas alla del propio proceso de merge MoE. La model card de esta version cuantizada no incluye informacion sobre el entrenamiento del modelo base; unicamente indica que se trata de cuantizaciones weighted/imatrix del modelo Naphula/Kerberos-26B-A4B.

## Capacidades

- Generacion de texto creativo en ingles: ficcion, narrativa, cuentos, novelas y prosa vivida.
- Roleplay y conversacion multi-turno con personajes (tags: roleplay, roleplaying, rp, conversational).
- Generacion de tramas y sub-tramas (plot generation, sub-plot generation, scene continue).
- Generos especificos: terror (horror), romance, ciencia ficcion, suspense, escritura oscura (dark writing).
- Escritura sin censura (uncensored) y con lenguaje soez permitido (swearing).
- Continuacion de escenas y expansión narrativa.
- Capacidades de vision: la model card indica que es un modelo de vision y que los ficheros mmproj, si existen, estan en el repositorio estatico (mradermacher/Kerberos-26B-A4B-GGUF).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos (language: en).

## Casos de uso

- Generacion de ficcion y narrativa larga: el modelo puede continuar escenas, desarrollar tramas y mantener coherencia narrativa en ingles, gracias a su entrenamiento especifico en escritura creativa y su ventana de contexto (no disponible). Adecuado para autores que necesitan borradores o asistencia en prosa.
- Roleplay interactivo: con soporte conversacional y tags de roleplay/rp, puede gestionar dialogos multi-turno con personajes, manteniendo personalidad y estilo a lo largo de la conversacion.
- Generacion de tramas y sub-tramas para guiones o novelas: util para desbloquear bloqueos creativos generando arcos argumentales, giros y subtramas a partir de una premisa.
- Escritura de generos especificos (terror, romance, ciencia ficcion, suspense): el modelo esta afinado para estos generos, por lo que puede producir textos con el tono y las convenciones adecuadas sin necesidad de prompts muy elaborados.
- Continuacion de escenas en proyectos colaborativos: integrado en una herramienta de escritura, puede sugerir continuaciones de una escena existente respetando el estilo previo.
- Prototipado de narrativa sin censura para proyectos editoriales adultos: su caracter uncensored permite generar contenido que otros modelos rechazan, util para generos como terror extremo o ficcion adulta.
- Asistente de escritura en local: al estar disponible en GGUF con cuantizaciones desde 8,6 GB, puede ejecutarse en un PC con GPU de consumo para generar texto sin depender de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion y tamano del fichero GGUF):
  - IQ1_S (8,6 GB): ~10-11 GB de VRAM con overhead de contexto.
  - IQ2_M (10,8 GB): ~12-13 GB.
  - IQ3_S (12,6 GB): ~14-15 GB.
  - Q4_K_M (17,3 GB, recomendado): ~19-20 GB.
  - Q5_K_M (19,7 GB): ~21-22 GB.
  - Q6_K (23,3 GB): ~25 GB.
- GPU recomendadas: para Q4_K_M o superiores, una RTX 4090 (24 GB) o A100/H100 de 40-80 GB; para cuantizaciones IQ2/IQ3, una RTX 3090/4080 de 16-24 GB es suficiente.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o mas con cuantizaciones IQ2/IQ3, y en tarjetas de 24 GB con Q4_K_M o Q5_K_M. En tarjetas de 8-12 GB solo caben las cuantizaciones IQ1/IQ2 de menor calidad.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. El modelo base (safetensors) puede servirse con vLLM o TGI, aunque esta version concreta es GGUF.
- Latencia y throughput estimados: no disponibles. Al ser un MoE con ~4B parametros activos, el throughput deberia ser superior al de un modelo denso de 26B, pero no hay datos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Kerberos-26B-A4B-i1-GGUF | ~26B | ~4B | No disponible | Apache 2.0 | GGUF | Enfoque en ficcion creativa, uncensored |
| Mixtral 8x7B | ~46,7B | ~12,9B | 32K | Apache 2.0 | safetensors, GGUF | MoE generalista, mas grande y con mas activos |
| Qwen2.5-32B | ~32B | ~32B (denso) | 128K | Apache 2.0 | safetensors, GGUF | Denso, mas contexto, generalista |
| Gemma 2 27B | ~27B | ~27B (denso) | 8K | Gemma license (uso comercial con restricciones) | safetensors, GGUF | Denso, base probable de Kerberos, licencia mas restrictiva |

La comparativa se basa en caracteristicas publicas conocidas; no hay benchmarks disponibles para Kerberos-26B-A4B que permitan comparar rendimiento numerico.

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado sesgos especificos, pero al ser un modelo de ficcion sin censura puede producir contenido sesgado o inapropiado si no se filtra.
- Riesgo de alucinacion: alto en tareas factuales, ya que el modelo esta orientado a generacion creativa y no a precision factual.
- Limitaciones de contexto o idioma: solo ingles; la longitud de contexto no esta disponible, lo que impide planificar aplicaciones que requieran ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base (Naphula/Kerberos-26B-A4B) puede heredar restricciones de la familia Gemma si su licencia original es la de Gemma; conviene verificar la licencia del modelo base antes de uso comercial.
- Caveat para produccion: el contenido uncensored y el lenguaje soez requieren filtrado adicional en aplicaciones orientadas al publico general. Las cuantizaciones IQ1 e IQ2 tienen calidad degradada (la propia model card las etiqueta como "for the desperate", "very low quality" o "lower quality"); para produccion se recomienda Q4_K_M o superior.
- La model card indica que es un modelo de vision, pero los ficheros mmproj no estan en este repositorio, por lo que las capacidades de vision requieren descargar los ficheros adicionales del repositorio estatico.

## Enlaces

- Repositorio Hugging Face (esta version): https://huggingface.co/mradermacher/Kerberos-26B-A4B-i1-GGUF
- Modelo base: https://huggingface.co/Naphula/Kerberos-26B-A4B
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/Kerberos-26B-A4B-GGUF
- Pagina de overview de cuantizaciones: https://hf.tst.eu/model#Kerberos-26B-A4B-i1-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
