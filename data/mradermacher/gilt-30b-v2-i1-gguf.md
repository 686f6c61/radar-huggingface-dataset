# mradermacher/Gilt-30B-v2-i1-GGUF

## Resumen

Gilt-30B-v2-i1-GGUF es la version cuantizada en formato GGUF del modelo Gilt-30B-v2, desarrollado por meepen y cuantizado por mradermacher. Se trata de un modelo de lenguaje de aproximadamente 27.850 millones de parametros orientado a generacion creativa, roleplay y prosa, afinado con DPO (Direct Preference Optimization) y con las capas de seguridad eliminadas mediante la tecnica de "abliteration" (etiquetado como uncensored y decensored). El modelo base esta disponible en transformers, y esta version proporciona cuantizaciones GGUF con calibracion imatrix para su uso en llama.cpp y entornos de inferencia local.

El modelo es relevante para desarrolladores e investigadores que necesitan un modelo grande de proposito creativo que pueda ejecutarse en hardware local mediante cuantizacion. Con cuantizaciones que van desde 6,6 GB (IQ1_S) hasta 23,0 GB (Q6_K), ofrece un rango amplio de compromisos entre calidad y requisitos de memoria. La model card indica que es un modelo con capacidad de vision (menciona archivos mmproj), aunque los archivos mmproj, si existen, se alojan en el repositorio estatico separado.

La licencia es Apache 2.0, lo que permite uso comercial, aunque el caracter "uncensored" y "abliterated" implica que el modelo puede generar contenido sin los filtros habituales, lo que exige responsabilidad adicional en despliegues de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se especifica variante concreta; el modelo base usa transformers) |
| Parametros totales | 27.854.794.240 (~27,85 mil millones) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (todas con calibracion imatrix i1) |
| Idiomas soportados | Ingles, frances, italiano, japones, coreano y ruso (segun metadatos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); el modelo base en transformers |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de que el modelo base (meepen/Gilt-30B-v2) se distribuye en formato transformers y que esta version es una cuantizacion GGUF generada con llama.cpp y calibracion imatrix. Los metadatos indican que el modelo ha sido afinado mediante DPO (Direct Preference Optimization), lo que sugiere un proceso de alineacion basado en preferencias humanas o sinteticas. Las etiquetas "abliterated", "uncensored" y "decensored" indican que se han aplicado tecnicas de eliminacion de direcciones de rechazo en el espacio de activaciones, un procedimiento conocido como abliteration que modifica los pesos para reducir la tendencia del modelo a negarse a responder.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. La model card menciona que es un modelo de vision y que los archivos mmproj, si existen, estan en el repositorio estatico (mradermacher/Gilt-30B-v2-GGUF), pero no se detalla la arquitectura del componente visual.

## Capacidades

- Generacion de texto creativo y prosa: el modelo esta etiquetado para roleplay, creative-writing y prose, lo que indica un afinado especifico para narrativa y conversacion creativa.
- Escritura de ficcion y dialogo: adecuado para generar historias, personajes y conversaciones multi-turno en contextos de roleplay.
- Capacidades multilingues: soporta al menos ingles, frances, italiano, japones, coreano y ruso, segun los metadatos de la model card.
- Modo conversacional: etiquetado como "conversational", con soporte para interacciones multi-turno.
- Capacidad de vision: la model card indica que es un modelo de vision, con archivos mmproj en el repositorio estatico, aunque no se detallan las capacidades visuales concretas.
- Sin filtros de seguridad: al estar "abliterated" y "uncensored", el modelo no aplica los rechazos habituales de seguridad, lo que permite generar contenido que otros modelos rechazarian.
- Compatibilidad con vLLM: la etiqueta "vllm" sugiere soporte para despliegue con vLLM.
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes o razonamiento multi-paso.

## Casos de uso

- Roleplay conversacional: el modelo esta afinado especificamente para roleplay y prosa, por lo que puede mantener personajes consistentes en conversaciones multi-turno. Su tamano de ~27,85B parametros le permite generar respuestas matizadas y creativas, y la ausencia de filtros de seguridad facilita escenarios narrativos sin restricciones tematicas.
- Generacion de ficcion y narrativa: adecuado para escritores que necesitan un asistente de escritura que genere prosa creativa sin las limitaciones de contenido de modelos alineados. Las cuantizaciones Q5_K_M o Q6_K ofrecen calidad cercana al modelo original para este uso.
- Desarrollo de personajes y dialogos para videojuegos: el modelo puede generar arboles de dialogo y respuestas de NPCs con personalidad definida, aprovechando su afinado en prosa y su capacidad multilingue para localizacion en ingles, frances, italiano, japones, coreano y ruso.
- Investigacion sobre alineacion y seguridad: al ser un modelo abliterated, es util para estudiar el comportamiento de modelos sin filtros de rechazo, comparar respuestas con versiones alineadas y analizar sesgos y riesgos en entornos controlados de investigacion.
- Generacion de contenido multilingue: con soporte para seis idiomas, puede emplearse en la creacion de contenido creativo en distintos mercados linguisticos, aunque la calidad por idioma no esta documentada.
- Despliegue local en hardware de consumo: las cuantizaciones IQ4_XS (15,3 GB) o Q4_K_M (17,0 GB) permiten ejecutar el modelo en GPUs de consumo de gama alta (24 GB de VRAM) o en configuraciones con RAM del sistema, lo que facilita prototipado y uso personal sin infraestructura en la nube.
- Analisis de imagenes (si se usa con los archivos mmproj): la model card indica capacidad de vision, por lo que podria emplearse para descripcion de imagenes o tareas multimodales, aunque no se detallan las capacidades concretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion):
  - IQ1_S (6,6 GB): ~7-8 GB de VRAM.
  - IQ2_M (9,9 GB): ~10-11 GB de VRAM.
  - IQ3_M (12,9 GB): ~13-14 GB de VRAM.
  - IQ4_XS (15,3 GB): ~16 GB de VRAM.
  - Q4_K_M (17,0 GB): ~17-18 GB de VRAM.
  - Q5_K_M (19,9 GB): ~20-21 GB de VRAM.
  - Q6_K (23,0 GB): ~23-24 GB de VRAM.
- GPU recomendadas: para cuantizaciones Q4_K_M o superiores, se recomienda una GPU con 24 GB de VRAM (RTX 4090, RTX 3090) o GPUs de datacenter como A100 (40/80 GB) o H100. Para cuantizaciones IQ2 o IQ3, GPUs de 12-16 GB (RTX 4070 Ti, RTX 4080) pueden ser suficientes.
- Cabe en GPU de consumo: si, en GPUs de 24 GB con cuantizaciones hasta Q5_K_M o Q6_K; en GPUs de 12-16 GB con cuantizaciones IQ2/IQ3.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), Ollama (puede importar GGUF), vLLM (etiqueta vllm presente, aunque la compatibilidad con GGUF en vLLM puede requerir conversion), y potencialmente otros runners compatibles con GGUF.
- Latencia y throughput estimados: no disponibles. Dependeran de la GPU, la cuantizacion y la longitud de contexto, que no esta documentada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de informacion detallada sobre modelos comparables en la documentacion proporcionada. Como referencia estructural, el modelo tiene ~27,85B parametros, lo que lo situa en la categoria de modelos de 27-34B (como las familias Mistral/Mixtral de ese rango o modelos como Gemma 2 27B), pero no hay datos de rendimiento que permitan una comparacion rigurosa.

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Gilt-30B-v2-i1-GGUF | ~27,85B | No disponible | Apache 2.0 | Afinado DPO, abliterated, roleplay/prosa |
| Alternativas de ~27-34B | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la informacion |

## Limitaciones y advertencias

- Modelo "uncensored" y "abliterated": la eliminacion de filtros de seguridad implica que el modelo puede generar contenido sensible, ofensivo o inapropiado sin restricciones. Es responsabilidad del desplegador implementar controles y moderacion externos si el caso de uso lo requiere.
- Riesgo de alucinacion: como cualquier modelo de lenguaje de este tamano, puede generar informacion falsa o inventada, especialmente en tareas factuales. Su afinado para prosa y roleplay no garantiza precision factual.
- Longitud de contexto no documentada: se desconoce la ventana de contexto soportada, lo que limita la planificacion de casos de uso que requieran contexto largo.
- Idiomas: aunque se listan seis idiomas, no hay evaluacion de calidad por idioma; el rendimiento en japones, coreano o ruso puede ser inferior al de ingles.
- Capacidad de vision no verificada: la model card menciona que es un modelo de vision y que los archivos mmproj estan en el repositorio estatico, pero no se detallan las capacidades ni se confirma su disponibilidad en este repositorio.
- Cuantizaciones de baja calidad: las cuantizaciones IQ1 e IQ2 (6,6-9,9 GB) tienen degradacion significativa de calidad, segun las propias notas del cuantizador ("for the desperate", "very low quality"). Para uso en produccion se recomienda Q4_K_M o superior.
- Licencia Apache 2.0: permite uso comercial, pero el caracter abliterated puede entrar en conflicto con politicas de contenido de plataformas o con requisitos regulatorios en determinados contextos.
- Sin datos de benchmarks: no hay evidencia publicada de rendimiento en tareas estandar, lo que dificulta la evaluacion objetiva frente a alternativas.

## Enlaces

- Repositorio Hugging Face (cuantizaciones i1): https://huggingface.co/mradermacher/Gilt-30B-v2-i1-GGUF
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/Gilt-30B-v2-GGUF
- Modelo base: https://huggingface.co/meepen/Gilt-30B-v2
- Pagina de resumen del modelo: https://hf.tst.eu/model#Gilt-30B-v2-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de modelos (mradermacher): https://huggingface.co/mradermacher/model_requests
