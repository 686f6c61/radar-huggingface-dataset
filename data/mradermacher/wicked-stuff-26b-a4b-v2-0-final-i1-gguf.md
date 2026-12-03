# mradermacher/Wicked-Stuff-26B-A4B-v2.0-Final-i1-GGUF

## Resumen

Wicked-Stuff-26B-A4B-v2.0-Final-i1-GGUF es una cuantizacion en formato GGUF del modelo ReadyArt/Wicked-Stuff-26B-A4B-v2.0-Final, publicada por el usuario mradermacher. Se trata de un modelo de lenguaje de ~25.233 millones de parametros (25,2 B) afinado para roleplay conversacional, narrativa explicita y contenido para adultos, con etiquetas declaradas de NSFW, horror, violencia y ERP (Erotic Roleplay). El sufijo "A4B" del nombre sugiere una arquitectura de mezcla de expertos (MoE) con aproximadamente 4 mil millones de parametros activos por token, aunque la model card no lo confirma explicitamente.

La relevancia de esta publicacion es practica: mradermacher genera cuantizaciones con imatrix (importance matrix) que permiten ejecutar un modelo de 25 B en hardware de consumo, desde ~8,4 GB en IQ1_S hasta ~22,7 GB en Q6_K. El repositorio incluye 24 variantes de cuantizacion, lo que cubre desde GPUs de gama baja hasta estaciones de trabajo con 24 GB de VRAM.

El modelo esta pensado exclusivamente para ingles, no declara capacidades de tool calling ni de agentes, y su licencia es Apache 2.0 segun los metadatos, aunque el contenido que genera esta explicitamente marcado como no apto para todas las audiencias. La model card original del modelo base no esta incluida en la informacion disponible, por lo que muchos detalles tecnicos (datos de entrenamiento, contexto, benchmarks) quedan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con presumible mezcla de expertos (MoE), segun el sufijo "A4B" del nombre; no confirmado en la model card |
| Parametros totales | 25.233.142.046 (25,2 B) |
| Parametros activos | No disponible (el nombre sugiere ~4 B activos, sin confirmar) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, Q2_K_S, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_1, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); el modelo base en safetensors |
| Tamano del repositorio | 301,0 GB |
| Vision | El autor indica que es un modelo de vision; los ficheros mmproj estarian en el repositorio estatico |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la documentacion proporcionada. El nombre "26B-A4B" sigue la convencion de modelos MoE (por ejemplo, la nomenclatura "A4B" usada por familias como Qwen3-MoE), lo que apunta a un transformer con mezcla de expertos y del orden de 4 mil millones de parametros activos por token, pero la model card no lo confirma ni detalla el numero de expertos, la estrategia de enrutamiento ni el tipo de atencion.

Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO o fine-tuning supervisado. Lo unico verificable es que se trata de un fine-tune del modelo ReadyArt/Wicked-Stuff-26B-A4B-v2.0-Final, orientado a conversacion y roleplay explicito, y que mradermacher ha aplicado cuantizacion con imatrix (importance matrix) generada a partir de datos de calibracion, lo que mejora la calidad de las cuantizaciones de baja precision frente a las cuantizaciones estaticas equivalentes.

## Capacidades

- Generacion de texto conversacional en ingles, con enfasis en roleplay multi-turno y narrativa inmersiva.
- Contenido explicito para adultos (ERP), horror y violencia, segun las etiquetas declaradas por el autor.
- Modo instruct/conversacional: el modelo esta etiquetado como "conversational" e "instruct", por lo que acepta instrucciones y mantiene personajes.
- Capacidad de vision declarada por el autor de la cuantizacion, con ficheros mmproj en el repositorio estatico (no incluidos en este repositorio).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles declarado.
- Modo thinking explicito: no disponible.

## Casos de uso

- Roleplay conversacional de larga duracion: el modelo esta afinado especificamente para mantener personajes coherentes en conversaciones multi-turno con contenido adulto, lo que lo hace adecuado para plataformas de ficcion interactiva y novelas visuales.
- Generacion de ficcion explicita: escritura asistida de relatos eroticos, terror y violencia narrativa, donde el modelo evita los filtros de seguridad de modelos alineados convencionales.
- Motores de personajes para videojuegos narrativos: integracion via llama.cpp u Ollama en un servidor local para generar dialogos dinamicos de NPCs en titulos para adultos, con la cuantizacion Q4_K_M (~16,9 GB) como punto de equilibrio.
- Prototipado de chatbots de compania: despliegue en una unica GPU de 24 GB (RTX 3090/4090) con la cuantizacion Q5_K_M (~19,2 GB) para experimentar con personalidades y guiones antes de pasar a produccion.
- Investigacion sobre alineacion y contenido: uso como caso de estudio de modelos "unaligned" para analizar como responden los fine-tunes sin RLHF restrictivo ante prompts sensibles, en entornos controlados.
- Generacion de guiones para contenido audiovisual para adultos: redaccion de dialogos y escenas con coherencia de personaje, ejecutando la cuantizacion IQ3_M (~12,5 GB) en GPUs de 16 GB.
- Despliegue en hardware modesto: la variante IQ2_M (~10,5 GB) permite ejecutar el modelo en GPUs de 12 GB (RTX 3060 12 GB, RTX 4070) para pruebas y demos locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (el modelo completo + overhead de contexto, aproximadamente 1-2 GB adicionales):
  - IQ1_S: ~8,4 GB de pesos.
  - IQ2_M: ~10,5 GB.
  - IQ3_M: ~12,5 GB.
  - IQ4_XS: ~14,0 GB.
  - Q4_K_M: ~16,9 GB (recomendado por el autor como "fast, recommended").
  - Q5_K_M: ~19,2 GB.
  - Q6_K: ~22,7 GB.
- GPU recomendadas:
  - 8-12 GB: IQ1_S a IQ2_M (RTX 3060 12 GB, RTX 4070, RTX 4060 Ti 16 GB).
  - 16 GB: IQ3_M a IQ4_XS (RTX 4060 Ti 16 GB, RTX 4080, A4000).
  - 24 GB: Q4_K_M a Q6_K (RTX 3090, RTX 4090, A10G, L4 24 GB).
  - 40-80 GB: cuantizaciones altas con contexto largo (A100 40/80 GB, H100).
- Cabe en GPU de consumo: si, desde una RTX 3060 de 12 GB con cuantizaciones IQ2, y con comodidad en RTX 3090/4090 de 24 GB usando Q5_K_M o Q6_K.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, koboldcpp y cualquier runtime compatible con GGUF. vLLM y TGI no soportan GGUF de forma nativa generalizada, por lo que para esos motores habria que usar el modelo base en safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada. Como referencia estructural, un MoE de ~4 B activos suele ofrecer un throughput notablemente superior al de un denso de 25 B con el mismo hardware, pero no hay mediciones publicadas para este modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Wicked-Stuff-26B-A4B-v2.0-Final (i1-GGUF) | 25,2 B totales, ~4 B activos (segun nombre) | No disponible | Apache 2.0 | GGUF | Fine-tune NSFW/ERP, solo ingles, cuantizaciones con imatrix |
| Modelo base ReadyArt/Wicked-Stuff-26B-A4B-v2.0-Final | 25,2 B | No disponible | Apache 2.0 | safetensors | Version sin cuantizar del mismo modelo |
| Cuantizaciones estaticas de mradermacher (Wicked-Stuff-26B-A4B-v2.0-Final-GGUF) | 25,2 B | No disponible | Apache 2.0 | GGUF | Mismas variantes sin imatrix; menor calidad en bits bajos |

No se dispone de datos de benchmarks ni de modelos comparables de la misma categoria (roleplay NSFW de ~25 B) en la informacion proporcionada, por lo que no es posible establecer una comparativa de rendimiento cuantitativa.

## Limitaciones y advertencias

- Contenido no apto para todas las audiencias: el modelo genera material explicito, violento y de horror; requiere moderacion y control de acceso en cualquier despliegue publico.
- Modelo "unaligned": no ha pasado por un proceso de alineacion restrictiva, por lo que puede producir respuestas que violen politicas de contenido de plataformas comerciales.
- Riesgo de alucinacion: no hay datos de evaluacion; como todo modelo generativo sin benchmarks publicados, la fiabilidad factual no esta garantizada.
- Solo ingles: no se declara soporte de castellano ni de otros idiomas; el rendimiento fuera del ingles sera degradado.
- Contexto no documentado: se desconoce la ventana de contexto, lo que impide planificar conversaciones largas con garantias.
- Licencia: Apache 2.0 segun los metadatos, lo que permitiria uso comercial, pero el contenido generado puede incumplir los terminos de servicio de plataformas de terceros y las legislaciones sobre contenido adulto.
- Calidad de cuantizaciones bajas: las variantes IQ1 e IQ2 degradan notablemente la coherencia; el propio autor marca IQ1_S como "for the desperate" y Q2_K_S como "very low quality".
- Vision: los ficheros mmproj no estan en este repositorio, sino en el estatico; sin ellos no hay capacidad multimodal.
- Repositorio de 301 GB: descargar el conjunto completo es inviable para la mayoria de entornos; conviene bajar solo la cuantizacion necesaria.

## Enlaces

- Repositorio Hugging Face (esta cuantizacion): https://huggingface.co/mradermacher/Wicked-Stuff-26B-A4B-v2.0-Final-i1-GGUF
- Modelo base: https://huggingface.co/ReadyArt/Wicked-Stuff-26B-A4B-v2.0-Final
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Wicked-Stuff-26B-A4B-v2.0-Final-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Wicked-Stuff-26B-A4B-v2.0-Final-i1-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
