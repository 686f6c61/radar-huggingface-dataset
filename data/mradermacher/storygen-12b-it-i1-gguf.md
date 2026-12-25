# mradermacher/StoryGen-12B-It-i1-GGUF

## Resumen

StoryGen-12B-It-i1-GGUF es la version cuantizada en formato GGUF del modelo StoryGen-12B-It, un modelo de lenguaje de 11.907.350.576 parametros (~12B) afinado para instrucciones y orientado a generacion de historias, escritura creativa y guiones para YouTube Shorts. El modelo base original ha sido desarrollado por el usuario turtle0001 y esta etiquetado con licencia Gemma, lo que sugiere que deriva de la familia Gemma de Google, aunque la model card no lo confirma explicitamente. La cuantizacion la realiza mradermacher mediante el metodo imatrix (i1), con conversion desde pesos Hugging Face a GGUF.

El modelo resuelve el problema de ejecutar un LLM de ~12B especializado en narrativa en hardware de consumo: los pesos cuantizados permiten desplegar el modelo en GPUs con entre 4 GB y 10 GB de VRAM segun el nivel de cuantizacion, desde IQ1_S (3,1 GB) hasta Q6_K (9,9 GB). La relevancia actual radica en que ofrece una alternativa local y privada para tareas de storytelling y generacion de contenido corto, sin depender de APIs externas, y con soporte para el ecosistema llama.cpp/Ollama mediante el formato GGUF.

La model card solo documenta el proceso de cuantizacion; no aporta detalles sobre contexto, datos de entrenamiento ni benchmarks. Toda la informacion tecnica adicional debe considerarse no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no confirmado en detalle; derivado de pesos de 12B con licencia Gemma) |
| Parametros totales | 11.907.350.576 |
| Parametros activos | No es un modelo MoE segun la informacion disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-IQ4_NL, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K |
| Idiomas soportados | Ingles (tag `en` en la model card) |
| Licencia | Gemma |
| Formato de pesos | GGUF (imatrix); pesos originales en safetensors disponibles en el modelo base |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base: no se especifica tipo de atencion, ponderacion de sinptic, capas, etc. Se conoce unicamente el conteo total de parametros (11.907.350.576), lo que situa al modelo en la categoria de ~12B. La licencia Gemma y el hecho de ser un modelo "merged" (fusionado) apuntan a que probablemente deriva de un modelo de la familia Gemma, aunque esto no se afirma de forma explicita en la model card. El modelo esta etiquetado como `instruction-tuned` y se menciona `unsloth` en los tags, lo que sugiere un proceso de ajuste fino realizado con la libreria Unsloth, pero no hay documentacion sobre el dataset, numero de tokens de entrenamiento, ni si hubo RLHF o DPO.

La model card de esta version se centra exclusivamente en la cuantizacion: los pesos se cuantizan con el metodo imatrix (i1), generando una amplia gama de niveles de cuantizacion desde ~3,1 GB hasta ~9,9 GB. Se incluye un archivo imatrix (0,1 GB) para quien quiera crear sus propias cuantizaciones, y se recomienda IQ4_XS, Q4_K_M o Q5_K_M segun el equilibrio calidad/velocidad. Existe tambien una version con cuantizaciones estaticas en `mradermacher/StoryGen-12B-It-GGUF`.

## Capacidades

- Generacion de texto narrativo y escritura creativa, con especializacion en storytelling.
- Generacion de guiones para YouTube Shorts, segun los tags de la model card.
- Modo conversacional e instrucciones (instruction-tuned), aunque no se detalla el formato de prompt.
- Capacidades multilingues: solo ingles declarado; cualquier otro idioma es no disponible.
- Tool calling / function calling: no disponible.
- Razonamiento agente o multi-step: no disponible.
- Capacidades de vision, audio o thinking mode: no disponible.
- Razonamiento matematico o generacion de codigo: no disponible (sin confirmacion en la informacion).

## Casos de uso

- Generacion de guiones para YouTube Shorts: el modelo esta explicitamente orientado a este proposito y puede producir guiones breves con giros narrativos a partir de una premisa en ingles.
- Escritura creativa y brainstorming narrativo: util para generar borradores de cuentos, tramas, personajes y dialogos de forma local sin enviar propuestas a servidores externos.
- Prototipado de videojuegos de texto o narrativos: generacion on-the-fly de descripciones, respuestas de NPCs o eventos narrativos en tiempo real, ejecutandose en una GPU de consumo.
- Asistentes narrativos en linea sin conexion: aplicaciones de escritura o journaling que sugieren continuaciones o desarrollos de historia en dispositivos locales con cuantizaciones IQ2/IQ3.
- Storytelling educativo: creacion de historias y ejercicios de escritura en ingles para plataformas educativas, desplegable en infraestructura propia.
- Generacion de contenido para redes sociales: produccion rapida de microrelatos o guiones cortos que luego se revisan y adaptan manualmente.
- Experimentacion con LLMs por investigadores: comparacion de cuantizaciones GGUF (i1 vs estaticas) sobre un modelo de ~12B para estudiar el impacto de la cuantizacion en calidad narrativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: aproximadamente entre 4 GB (i1-IQ1_S, 3,1 GB de pesos) y 12 GB (i1-Q6_K, 9,9 GB de pesos), sumando el overhead de contexto y activaciones.
- Cuantizaciones de calidad recomendada (i1-Q4_K_M, 7,5 GB; i1-Q5_K_M, 8,6 GB) requieren GPUs con 8-12 GB de VRAM.
- GPUs de consumo compatibles: RTX 3060 12 GB, RTX 4070 12 GB, RTX 4080, RTX 4090 pueden ejecutar las cuantizaciones Q4/Q5/Q6 con comodidad. GPUs de 8 GB pueden ejecutar IQ3/IQ4 con contexto moderado o descarga de capas a RAM.
- GPUs de datacenter: A100, H100 y similares pueden cargar el modelo en fp16 o bf16 (pesos originales de ~12B), aunque no es necesario para el formato GGUF.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, KoboldCpp, text-generation-webui (oobabooga) y cualquier frontend compatible con GGUF. Tambien es compatible con `transformers` en su version original (no GGUF).
- Latencia y throughput: no disponibles; dependen del hardware y del nivel de cuantizacion. Como referencia general, las cuantizaciones Q4_K_M en una RTX 4090 suelen alcanzar decenas de tokens por segundo, pero no hay datos oficiales para este modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmark | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| StoryGen-12B-It-i1-GGUF | ~12B | No disponible | No disponible | Gemma | Hugging Face (GGUF) |
| Alternativa 1 (modelos despues del corte) | No disponible | No disponible | No disponible | No disponible | No disponible |
| Alternativa 2 | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion comparativa fiable en la documentacion proporcionada sobre modelos de la misma categoria (storytelling/creative writing ~12B). Se recomienda comparar con otros modelos de 12B con licencia permisiva y cuantizaciones GGUF disponibles, pero no hay datos numericos que permitan una comparativa rigurosa.

## Limitaciones y advertencias

- Sesgos: no documentados en la informacion disponible; al ser un modelo afinado en ingles y orientado a storytelling, puede introducir sesgos culturales o narrativos propios del dataset no publicado.
- Riesgo de alucinacion: como todo LLM generativo, puede inventar hechos, personajes o continuaciones no deseadas; especialmente relevante en guiones de contenido que deban ser factuales.
- Limitaciones de idioma: la model card solo declara ingles; el uso en castellano u otros idiomas no esta garantizado y puede degradar la calidad.
- Restricciones de licencia: la licencia Gemma implica terminos de uso especificos (Gemma Terms of Use) que deben revisarse antes de uso comercial; incluye politicas de uso aceptable y requisitos de atribucion/ redistribucion.
- Cuantizaciones extremas (IQ1, IQ2, Q2_K_S) sacrifican notablemente la calidad; la propia model card advierte "very low quality" en Q2_K_S y "for the desperate" en IQ1_S.
- Ausencia de documentacion: no hay datos de contexto, benchmark ni dataset de entrenamiento, lo que dificulta evaluar su idoneidad para produccion.
- Al ser un modelo "merged" y cuantizado por un tercero (mradermacher), la trazabilidad del afinado original (turtle0001) no esta documentada en detalle.
- No se ha confirmado soporte de tool calling ni de razonamiento agente; no debe asumirse para pipelines automatizados.

## Enlaces

- Repositorio GGUF (esta ficha): https://huggingface.co/mradermacher/StoryGen-12B-It-i1-GGUF
- Modelo base: https://huggingface.co/turtle0001/StoryGen-12B-It
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/StoryGen-12B-It-GGUF
- Pagina de resumen de cuantizaciones: https://hf.tst.eu/model#StoryGen-12B-It-i1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- README de referencia para GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
