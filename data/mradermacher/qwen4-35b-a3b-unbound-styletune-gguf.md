# mradermacher/Qwen4-35B-A3B-Unbound-Styletune-GGUF

## Resumen

`mradermacher/Qwen4-35B-A3B-Unbound-Styletune-GGUF` es la version cuantizada en formato GGUF del modelo `nsrag2030/Qwen4-35B-A3B-Unbound-Styletune`, un merge de la familia Qwen4 con arquitectura MoE (35B parametros totales, 3B activos segun la nomenclatura del nombre) afinado para roleplay, escritura creativa y uso sin censura. Lo publica mradermacher, autor habitual de cuantizaciones GGUF en el ecosistema Hugging Face, y esta pensado para ejecutarse en entornos locales con llama.cpp y derivados.

El modelo base declara 56.376.690.560 parametros en los metadatos del Hub (lo que sugiere que la nomenclatura "35B-A3B" no coincide exactamente con el conteo real de pesos almacenados, posiblemente por incluir embeddings o capas adicionales). El repositorio GGUF ocupa 36,7 GB e incluye tambien ficheros `mmproj` (proyeccion multimodal) en Q8_0 y f16, lo que indica soporte de entrada de imagenes.

Su relevancia radica en ofrecer una variante sin censura y orientada a estilo conversacional de un modelo MoE de gran tamano, cuantizada para consumo en hardware local, algo demandado por la comunidad de roleplay y generacion creativa que prefiere inferencia privada y sin filtros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) de la familia Qwen4; detalles de capas no disponibles |
| Parametros totales | 56.376.690.560 (metadatos del Hub); el nombre indica 35B |
| Parametros activos | 3B (segun la nomenclatura "A3B" del nombre; no confirmado en documentacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS; mmproj en Q8_0 y f16 |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (mas ficheros mmproj para multimodal) |
| Modelo base | nsrag2030/Qwen4-35B-A3B-Unbound-Styletune |
| Tamano del repositorio | 36,7 GB |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo es un merge de la familia Qwen4 con arquitectura MoE, segun las etiquetas `qwen4_moe` y `merge` de la model card. La nomenclatura "35B-A3B" sugiere 35.000 millones de parametros totales con aproximadamente 3.000 millones activos por token, aunque los metadatos del Hub reportan 56,4 mil millones de parametros almacenados, discrepancia que no se aclara en la documentacion disponible.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o similar. Las etiquetas indican que el modelo deriva de un proceso de "styletune" (ajuste de estilo) y "unbound" (sin restricciones de censura), orientado a roleplay y escritura creativa. Tampoco se documentan innovaciones tecnicas concretas como decodificacion especulativa o atencion lineal. La presencia de ficheros `mmproj` indica que el modelo base soporta entrada multimodal (imagen), aunque la model card no lo detalla.

## Capacidades

- Generacion de texto conversacional en ingles, con enfasis en roleplay y escritura creativa.
- Estilo "uncensored": el autor lo presenta como un modelo sin las restricciones habituales de contenido.
- Soporte multimodal de entrada (imagen) inferido de la presencia de ficheros `mmproj` en Q8_0 y f16; no confirmado en texto.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- No se documenta soporte explicito de tool calling, function calling, agentes o razonamiento multi-paso.
- Capacidades multilingues limitadas al ingles segun la etiqueta `language: en`.
- No se menciona modo de razonamiento (etiquetas think) ni capacidades de audio.

## Casos de uso

- Roleplay conversacional local: el modelo esta afinado especificamente para roleplay y escritura creativa, por lo que puede mantener personajes y narrativas multi-turno en inferencia privada con llama.cpp u Ollama, sin depender de APIs externas.
- Escritura creativa y ficcion: generacion de relatos, dialogos y continuaciones narrativas con un estilo ajustado ("styletune") y sin filtros de censura, adecuado para autores que trabajan generos sensibles.
- Prototipado de asistentes conversacionales sin restricciones: util en entornos de investigacion donde se necesita evaluar el comportamiento de un modelo sin capas de rechazo, por ejemplo para estudiar sesgos o seguridad.
- Inferencia en hardware de consumo: al ser un MoE con pocos parametros activos y estar disponible en cuantizaciones desde Q2_K hasta Q8_0, puede ejecutarse en GPUs consumer con VRAM limitada eligiendo la cuantizacion adecuada.
- Experimentacion con merges y ajustes de estilo: investigadores interesados en tecnicas de model merging y styletuning pueden usar esta variante como referencia reproducible en formato GGUF.
- Analisis multimodal exploratorio: si se confirma el soporte de imagen via `mmproj`, podria usarse para describir imagenes o mantener conversaciones sobre contenido visual en local, aunque esta capacidad no esta documentada en la model card.
- Generacion de contenido en ingles para comunidades de ficcion interactiva: el modelo puede integrarse en frontends de chat compatibles con GGUF (por ejemplo, interfaces de roleplay) para generar respuestas de personaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantizacion. Con Q4_K_M (aproximadamente 20-22 GB para un modelo de ~35-56B) se necesitarian del orden de 24 GB de VRAM; con Q2_K o IQ4_XS podria bajar a 12-16 GB. Los ficheros `mmproj` anaden entre 0,7 y 1,0 GB si se usa la entrada multimodal.
- GPU recomendadas: A100 40/80 GB, H100, RTX 4090 (24 GB) para cuantizaciones Q4 o superiores; RTX 3090 (24 GB) similar; GPUs de 12-16 GB solo con cuantizaciones muy agresivas (Q2_K, IQ4_XS) y posible descarga parcial a RAM.
- Cabe en GPU consumer: si, en RTX 4090/3090 con cuantizaciones Q4 y en GPUs de 16 GB con cuantizaciones bajas, asumiendo que el conteo real de parametros activos (3B) reduce el coste por token.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, kobold.cpp y otros runners compatibles con GGUF; los ficheros `mmproj` permiten uso multimodal en llama.cpp.
- Latencia y throughput estimados: no disponibles. Al ser MoE con ~3B parametros activos, el throughput por token deberia ser relativamente alto frente a un modelo denso de 35B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni comparativas con otros modelos, y la naturaleza de merge comunitario sin benchmarks publicados impide establecer una comparacion rigurosa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser un modelo "uncensored" es probable que reproduzca contenido sensible o sesgado sin filtros, lo que exige revision en produccion.
- Riesgo de alucinacion: no cuantificado; como todo modelo generativo, puede inventar hechos, especialmente en contextos largos o dominios especializados.
- Limitaciones de contexto o idioma: solo se declara ingles (`en`); la longitud de contexto no esta disponible, lo que impide planificar aplicaciones que requieran ventanas largas.
- Restricciones de licencia: la licencia no esta disponible en la informacion proporcionada, por lo que no se puede confirmar si permite uso comercial. Es imprescindible verificarla antes de cualquier despliegue productivo.
- Discrepancia en el conteo de parametros: el nombre indica 35B-A3B pero los metadatos reportan 56,4B; conviene validar el modelo real antes de dimensionar hardware.
- Modelo comunitario sin benchmarks: no hay evaluaciones publicadas de calidad, seguridad ni rendimiento, lo que anade riesgo en entornos de produccion.
- Contenido sin censura: el ajuste "unbound" puede generar contenido inapropiado; se recomienda supervisar y aplicar politicas de uso en cualquier despliegue publico.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Unbound-Styletune-GGUF
- Modelo base: https://huggingface.co/nsrag2030/Qwen4-35B-A3B-Unbound-Styletune
- Pagina de descargas del autor: https://hf.tst.eu/model#Qwen4-35B-A3B-Unbound-Styletune-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion (mradermacher): https://huggingface.co/mradermacher/model_requests
- Empresa del autor: https://www.nethype.de/
