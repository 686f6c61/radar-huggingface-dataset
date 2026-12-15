# mradermacher/LOrE-RL-27B-GGUF

## Resumen

LOrE-RL-27B-GGUF es la version cuantizada en formato GGUF del modelo LOrE-RL-27B, desarrollado por HerrHruby y convertida por mradermacher. El modelo base es un transformer de 27.320.697.856 parametros (aproximadamente 27,3 mil millones) orientado a tareas de razonamiento, orquestacion y aprendizaje por refuerzo, segun las etiquetas de la model card. La model card del repositorio cuantizado no incluye informacion sobre la arquitectura interna, la longitud de contexto ni los datos de entrenamiento del modelo original.

El interes de esta publicacion reside en que ofrece cuantizaciones GGUF estaticas listas para usar con llama.cpp y herramientas compatibles, con 12 variantes de cuantizacion que van desde Q2_K (11,4 GB) hasta Q8_0 (29,2 GB), ademas de dos ficheros mmproj (Q8_0 y f16) que indican soporte multimodal. El repositorio acumula 871 descargas y esta publicado bajo licencia Apache 2.0, lo que facilita su uso comercial. La informacion disponible sobre el modelo base es escasa: la model card solo declara el idioma ingles, los datasets utilizados (HerrHruby/LOrE-RL-Data y HerrHruby/LOrE-RL-Buffer) y las etiquetas lore, reasoning, orchestration y reinforcement-learning.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base etiquetado como transformers; pipeline reinforcement-learning) |
| Parametros totales | 27.320.697.856 (aproximadamente 27,3 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base HerrHruby/LOrE-RL-27B. Los metadatos del Hub indican que se trata de un modelo de 27.320.697.856 parametros, con pipeline de reinforcement-learning y etiquetas que apuntan a razonamiento, orquestacion y aprendizaje por refuerzo. La model card del repositorio cuantizado no especifica si la arquitectura es un transformer denso, un MoE o un modelo hibrido, ni proporciona el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

Los unicos datos de entrenamiento declarados son los datasets HerrHruby/LOrE-RL-Data y HerrHruby/LOrE-RL-Buffer, referenciados en los metadatos del modelo base. No se documenta ninguna innovacion tecnica concreta (decodificacion especulativa, atencion lineal, etc.) en la informacion proporcionada. La presencia de ficheros mmproj (Q8_0 y f16) sugiere que el modelo base incorpora algun componente multimodal, pero la model card no lo describe ni detalla que modalidades cubre.

## Capacidades

- Generacion de texto en ingles, segun el campo language de la model card.
- Razonamiento y orquestacion, segun las etiquetas lore, reasoning y orchestration del repositorio.
- Aprendizaje por refuerzo como pipeline declarado del modelo base.
- Posible soporte multimodal: el repositorio incluye ficheros mmproj-Q8_0 y mmproj-f16, aunque la model card no detalla que modalidades (vision, audio u otras) cubre.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (la etiqueta orchestration sugiere capacidad de orquestacion, sin detalles).
- Capacidades multilingues: solo ingles declarado.
- Modo thinking: no disponible.

## Casos de uso

- Orquestacion de agentes: el modelo esta etiquetado como orchestration y reasoning, por lo que puede emplearse como planificador central en pipelines de agentes que descomponen tareas en subtareas y coordinan llamadas a herramientas, siempre que se valide su comportamiento real con pruebas propias.
- Razonamiento en entornos de investigacion: su pipeline de reinforcement-learning y los datasets LOrE-RL lo hacen adecuado para experimentos academicos sobre aprendizaje por refuerzo y razonamiento, ejecutandose en local mediante llama.cpp con cuantizaciones Q4_K_M o Q5_K_M.
- Despliegue en hardware de consumo: las cuantizaciones Q2_K (11,4 GB) y Q3_K_S (12,4 GB) permiten ejecutar el modelo en GPUs consumer de 12-16 GB de VRAM, lo que facilita prototipado sin infraestructura de datacenter.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 12 variantes de cuantizacion con tamanos desde 11,4 GB hasta 29,2 GB, lo que permite medir el impacto de la cuantizacion en calidad y latencia sobre una misma tarea de razonamiento.
- Integracion en aplicaciones conversacionales en ingles: el tag conversational y el formato GGUF permiten servirlo con llama.cpp o Ollama como backend de chat en ingles, aunque no hay datos de contexto que confirmen ventanas largas.
- Experimentacion multimodal: los ficheros mmproj-Q8_0 y mmproj-f16 permiten probar capacidades multimodales en llama.cpp, si bien la model card no documenta que modalidades soporta ni con que calidad.
- Fine-tuning posterior: al estar bajo licencia Apache 2.0 y disponible en safetensors en el modelo base, puede servir como punto de partida para ajuste fino en tareas de razonamiento en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun la cuantizacion elegida: Q2_K 11,4 GB; Q3_K_S 12,4 GB; Q3_K_M 13,8 GB; Q3_K_L 15,1 GB; IQ4_XS 15,8 GB; Q4_K_S 16,0 GB; Q4_K_M 17,1 GB; Q5_K_S 19,1 GB; Q5_K_M 19,8 GB; Q6_K 22,6 GB; Q8_0 29,2 GB. A estos tamanos hay que sumar el overhead de contexto y el fichero mmproj (0,7 GB en Q8_0 o 1,0 GB en f16) si se usa el componente multimodal.
- GPU recomendadas: para Q8_0 o Q6_K, GPUs de 24-32 GB como RTX 3090, RTX 4090 o A6000; para Q4_K_M y Q5_K_M, GPUs de 16-24 GB; para Q2_K y Q3_K_S, GPUs de 12-16 GB.
- Cabe en GPU consumer: si, en RTX 3060 12 GB con Q2_K o Q3_K_S; en RTX 4070 Ti, RTX 4080 y RTX 4090 con cuantizaciones Q4_K_M o superiores segun VRAM disponible.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, y servidores compatibles con GGUF; el modelo base en safetensors es compatible con transformers y, por tanto, con vLLM o TGI si se dispone de VRAM suficiente (no confirmado en la informacion disponible).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas del modelo base que permitan una comparativa rigurosa con alternativas de la misma categoria. La informacion disponible solo permite comparar el propio modelo consigo mismo en distintas cuantizaciones:

| Variante | Tamano (GB) | Nota de la model card |
|---|---|---|
| Q2_K | 11,4 | - |
| Q3_K_S | 12,4 | - |
| Q3_K_M | 13,8 | lower quality |
| Q3_K_L | 15,1 | - |
| IQ4_XS | 15,8 | - |
| Q4_K_S | 16,0 | fast, recommended |
| Q4_K_M | 17,1 | fast, recommended |
| Q5_K_S | 19,1 | - |
| Q5_K_M | 19,8 | - |
| Q6_K | 22,6 | very good quality |
| Q8_0 | 29,2 | fast, best quality |

Comparativa con modelos externos: no disponible.

## Limitaciones y advertencias

- La model card del repositorio cuantizado no documenta la arquitectura, la longitud de contexto, los datos de entrenamiento ni los benchmarks del modelo base, lo que impide evaluar su calidad con rigor antes de desplegarlo.
- Solo se declara soporte de ingles; no hay evidencia de capacidades multilingues.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; al tratarse de un modelo de 27B orientado a razonamiento, conviene validar sus salidas en tareas criticas.
- Sesgos conocidos: no disponible.
- Las cuantizaciones Q2_K y Q3_K_M tienen menor calidad segun la propia model card (Q3_K_M marcada como lower quality); para produccion se recomienda Q4_K_M o superior.
- No se ofrecen cuantizaciones con imatrix o ponderadas en el momento de la publicacion, segun indica el autor.
- El componente multimodal (mmproj) no esta documentado en la model card; su uso en produccion requiere validacion previa.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base HerrHruby/LOrE-RL-27B por si impone requisitos adicionales.
- El repositorio tiene 0 likes y 871 descargas, por lo que la comunidad de usuarios y el soporte son limitados.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/LOrE-RL-27B-GGUF
- Modelo base: https://huggingface.co/HerrHruby/LOrE-RL-27B
- Dataset de entrenamiento: https://huggingface.co/datasets/HerrHruby/LOrE-RL-Data
- Dataset buffer: https://huggingface.co/datasets/HerrHruby/LOrE-RL-Buffer
- Pagina de descargas del autor: https://hf.tst.eu/model#LOrE-RL-27B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
