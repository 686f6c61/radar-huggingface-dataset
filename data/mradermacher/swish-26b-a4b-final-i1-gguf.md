# mradermacher/Swish-26B-A4B-Final-i1-GGUF

## Resumen

Swish-26B-A4B-Final-i1-GGUF es una cuantizacion GGUF del modelo ReadyArt/Swish-26B-A4B-Final, publicada por mradermacher. El modelo base es una variante de 25.233.142.046 parametros (aproximadamente 25,2 mil millones) orientada a generacion conversacional e instrucciones, con un enfoque explicito en contenido para adultos (roleplay, ERP, horror y violencia). La cuantizacion i1 emplea ficheros imatrix para preservar la calidad en tasas de bits bajas, lo que permite ejecutar un modelo de este tamano en hardware de consumo.

La relevancia de esta ficha radica en que documenta una de las pocas rutas practicas para desplegar un modelo de ~25B en local mediante llama.cpp u Ollama, con un abanico de cuantizaciones que va desde 8,4 GB (IQ1_S) hasta 22,7 GB (Q6_K). El autor del modelo base no publica arquitectura detallada, datos de entrenamiento ni benchmarks en la informacion disponible, por lo que muchos campos tecnicos quedan como "no disponible".

El modelo esta etiquetado como vision (segun la model card del cuantizador, que menciona ficheros mmproj en el repositorio estatico) y declara licencia Apache 2.0, lo que facilita su uso comercial, aunque el contenido que genera esta explicitamente marcado como no apto para todas las audiencias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre "A4B" sugiere Mixture of Experts con ~4B parametros activos, no confirmado en la informacion) |
| Parametros totales | 25.233.142.046 (~25,2B) |
| Parametros activos | no disponible (posiblemente ~4B por el sufijo A4B; sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | imatrix, IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, Q2_K_S, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_1, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); safetensors en el modelo base |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base en la documentacion proporcionada. El identificador "26B-A4B" sugiere un diseno Mixture of Experts con aproximadamente 4 mil millones de parametros activos sobre un total de ~25B, pero este dato no esta confirmado en la informacion disponible. El cuantizador indica que el modelo base se distribuye en formato transformers (safetensors) y que la version GGUF se genera mediante conversion desde ese formato.

Tampoco se detallan los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. La model card del cuantizador unicamente documenta el proceso de cuantizacion: uso de ficheros imatrix (version 2, con output_tensor_quantised activado) para generar las variantes i1, y referencia a un repositorio estatico separado con cuantizaciones no ponderadas. La model card menciona que se trata de un modelo de vision y que los ficheros mmproj, si existen, estarian en el repositorio estatico.

## Capacidades

- Generacion de texto conversacional e instrucciones en ingles.
- Roleplay y conversacion multi-turno orientada a personajes.
- Contenido explicito para adultos (ERP, erotico), horror y violencia, segun las etiquetas del autor.
- Comportamiento "unaligned" (sin alineamiento restrictivo declarado por el autor).
- Posible soporte de vision (la model card del cuantizador indica que es un modelo de vision y remite a ficheros mmproj), aunque no se detalla en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Roleplay conversacional en local: el modelo esta disenado para mantener personajes y conversaciones multi-turno; las cuantizaciones Q4_K_M (16,9 GB) o Q5_K_M (19,2 GB) ofrecen un equilibrio razonable entre calidad y requisitos de VRAM para sesiones de chat largas.
- Narrativa interactiva y ficcion de genero: las etiquetas de horror y violencia indican uso en generacion de relatos y aventuras de texto donde se requiere contenido explicito o atmosferas oscuras, sin filtros de alineamiento.
- Prototipado de aplicaciones de entretenimiento para adultos: la licencia Apache 2.0 permite integrar el modelo en productos comerciales de ficcion interactiva, siempre que se gestionen las advertencias de contenido.
- Experimentacion con cuantizaciones imatrix: util para investigadores que quieran comparar la degradacion de calidad entre IQ1_S (8,4 GB) y Q6_K (22,7 GB) en un modelo de ~25B con posible arquitectura MoE.
- Despliegue en hardware de consumo: las variantes IQ3_S (12,3 GB) e IQ4_XS (14,0 GB) permiten ejecutar el modelo en GPUs con 12-16 GB de VRAM o en configuraciones CPU+GPU con llama.cpp.
- Evaluacion de modelos "unaligned" en entornos controlados: sirve para estudiar el comportamiento de modelos sin alineamiento restrictivo en tareas de generacion creativa, con las salvaguardas adecuadas.
- Generacion de dialogos para videojuegos narrativos: la naturaleza conversacional y el soporte de personajes permiten generar arboles de dialogo ramificados en ingles para prototipos de juegos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion): desde ~8,4 GB (IQ1_S, calidad muy baja) hasta ~22,7 GB (Q6_K). La opcion recomendada por el autor, Q4_K_M, ocupa 16,9 GB; Q4_K_S ocupa 15,6 GB.
- GPUs recomendadas: para Q6_K o Q5_K_M, una GPU de 24 GB (RTX 3090, RTX 4090, A10G) o superior. Para Q4_K_M, 16-20 GB de VRAM (RTX 4080, RTX 4090 con margen, A100 40GB). Para IQ3_S o IQ4_XS, GPUs de 12-16 GB (RTX 3060 12GB, RTX 4070 Ti, RTX 4080).
- Cabe en GPU de consumo: si, en RTX 3060 12GB con IQ3_S o IQ4_XS; en RTX 4090 24GB con Q6_K o Q5_K_M.
- Opciones de despliegue: llama.cpp, Ollama (a partir de GGUF), y servidores compatibles con endpoints GGUF. El autor referencia el ecosistema de TheBloke para el uso de ficheros GGUF multiparte.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Swish-26B-A4B-Final-i1-GGUF | ~25,2B | no disponible | Apache 2.0 | GGUF (i1) | Enfoque roleplay/ERP, solo ingles |
| Swish-26B-A4B-Final-GGUF (estatico) | ~25,2B | no disponible | Apache 2.0 | GGUF (estatico) | Mismo modelo base, cuantizaciones no ponderadas; incluye mmproj de vision |
| ReadyArt/Swish-26B-A4B-Final (base) | ~25,2B | no disponible | Apache 2.0 | safetensors | Modelo original sin cuantizar |

No se dispone de datos de rendimiento ni de modelos alternativos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Contenido para adultos: el modelo esta etiquetado como nsfw, explicit, ERP, horror y violencia, y marcado como "not-for-all-audiences". No es adecuado para aplicaciones dirigidas a menores ni para entornos sin moderacion.
- Solo ingles: el unico idioma declarado es en; el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; al ser un modelo "unaligned", puede generar contenido sin las salvaguardas habituales de modelos alineados.
- Sesgos: no disponibles en la informacion; previsiblemente hereda los sesgos del dataset de entrenamiento del modelo base, no documentado.
- Licencia Apache 2.0: permite uso comercial, pero el contenido generado (explicito, violento) puede incumplir las politicas de plataformas de distribucion o las normativas locales; el integrador asume la responsabilidad legal.
- Calidad en cuantizaciones bajas: el propio autor advierte que IQ1_S es "for the desperate" y Q2_K_S es de "very low quality"; para produccion se recomienda Q4_K_M o superior.
- Arquitectura y contexto sin confirmar: la ausencia de datos sobre contexto maximo y parametros activos impide planificar cargas de trabajo con ventanas largas.
- Modelo de vision no confirmado en detalle: la mencion a mmproj sugiere capacidades multimodales, pero no se especifica que tareas de vision soporta.

## Enlaces

- Repositorio Hugging Face (cuantizacion i1): https://huggingface.co/mradermacher/Swish-26B-A4B-Final-i1-GGUF
- Repositorio estatico de cuantizaciones: https://huggingface.co/mradermacher/Swish-26B-A4B-Final-GGUF
- Modelo base: https://huggingface.co/ReadyArt/Swish-26B-A4B-Final
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Swish-26B-A4B-Final-i1-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion (mradermacher): https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
