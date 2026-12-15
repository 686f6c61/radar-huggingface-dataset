# mradermacher/2B-ad-i1-GGUF

## Resumen

2B-ad-i1-GGUF es un repositorio de cuantizaciones en formato GGUF del modelo 2B-ad, publicado por el usuario mradermacher. El modelo original, 2B-ad, es un fine-tune de SicariusSicariiStuff orientado a escritura creativa, ficcion, generacion de historias y roleplay, con un enfoque explicitamente "uncensored" y sin filtros de contenido. Los metadatos del Hub indican que el modelo base tiene 2.614.348.800 parametros, lo que lo situa en la categoria de modelos pequenos de ~2.600 millones de parametros.

Este repositorio concreto no contiene un modelo nuevo, sino versiones cuantizadas con imatrix (etiquetadas como i1) del modelo original, disenadas para ejecutarse en hardware de consumo mediante llama.cpp y herramientas compatibles con GGUF. La relevancia de este tipo de publicacion es practica: permite desplegar un modelo de escritura creativa de 2.600 millones de parametros en GPUs de gama media o incluso en CPU, con tamanos de archivo que van desde 0,9 GB (IQ1_S) hasta 2,3 GB (Q6_K).

La licencia declarada es "gemma", heredada del modelo base, y el unico idioma soportado segun los metadatos es el ingles. El repositorio tiene 594 descargas y 1 like en el momento de la consulta, y fue creado el 26 de septiembre de 2024.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla la variante exacta en la informacion disponible) |
| Parametros totales | 2.614.348.800 (segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF i1 (imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, Q2_K, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0_4_4, Q4_0_4_8, Q4_0_8_8, Q4_0, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | Ingles (en) |
| Licencia | gemma |
| Formato de pesos | GGUF (cuantizaciones); el modelo base se distribuye en safetensors/bfloat16 segun los tags |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo 2B-ad original. Los metadatos indican que es un transformer de 2.614.348.800 parametros, con dtype bfloat16 en el modelo base, y que se trata de un fine-tune de un modelo previo (tags "fine tune", "base_model:SicariusSicariiStuff/2B-ad"). No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

El repositorio actual es obra de mradermacher y contiene cuantizaciones GGUF generadas con el metodo i1 (imatrix), que utiliza una matriz de importancia para mejorar la calidad de las cuantizaciones de baja precision. La model card indica que las cuantizaciones estaticas (sin i1) estan disponibles en un repositorio separado. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa, atencion lineal u otras.

## Capacidades

- Generacion de texto creativo en ingles: ficcion, narrativa, historias y escritura creativa en general.
- Roleplay y conversacion de personajes, segun los tags "roleplay", "roleplaying", "rp", "adventure" y "conversational".
- Generacion de historias ("story generation") con estilo narrativo.
- Modelo "uncensored": segun la model card, no incorpora filtros de contenido, lo que permite generar material que otros modelos rechazarian.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidades multilingues: solo ingles segun los metadatos; no se declara soporte de otros idiomas.
- No se documentan capacidades de codigo ni matematicas.

## Casos de uso

- Escritura creativa asistida: el modelo puede generar borradores de relatos, capitulos o escenas de ficcion en ingles, aprovechando su fine-tune especifico en narrativa y su naturaleza sin filtros para generos como terror, romance o ficcion adulta.
- Roleplay conversacional: integrado en un frontend de chat (por ejemplo, con plantillas de personaje), sirve para mantener conversaciones de rol multi-turno con personajes ficticios, gracias a su orientacion explicita a "roleplaying".
- Generacion de aventuras de texto: los tags "adventure" y "story generation" sugieren su uso en juegos de texto o narrativa interactiva, donde el modelo genera respuestas y descripciones de escena a partir de las acciones del jugador.
- Prototipado local en hardware modesto: las cuantizaciones IQ2/IQ3 (1,0-1,7 GB) permiten ejecutar el modelo en portatiles o GPUs de gama baja con llama.cpp, ideal para pruebas de concepto de aplicaciones narrativas sin coste de API.
- Fine-tuning posterior o experimentacion: al ser un modelo pequeno de 2.600 millones de parametros, puede servir como base para experimentos de ajuste fino en generacion creativa con recursos limitados.
- Despliegue en entornos sin conexion: al distribuirse en GGUF, puede ejecutarse en local sin dependencia de servicios en la nube, util para aplicaciones de escritura offline o con requisitos de privacidad.
- Generacion de contenido para juegos indie: guiones, dialogos de personajes y descripciones de mundo para proyectos de videojuego con presupuesto reducido, ejecutando el modelo en la propia maquina del desarrollador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,9 GB (IQ1_S) y 2,3 GB (Q6_K) solo para los pesos; hay que anadir el espacio para el contexto KV, que depende de la longitud de contexto configurada (no documentada).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM puede ejecutar las cuantizaciones Q4_K_M (1,8 GB) o Q5_K_M (2,0 GB) con margen para contexto; tarjetas como RTX 3060, RTX 4060 o superiores son adecuadas. En GPUs de datacenter (A100, H100) el modelo es sobredimensionado para su tamano y no aprovechara la capacidad.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4 GB o mas; las cuantizaciones IQ1/IQ2 pueden ejecutarse incluso en GPUs integradas o en CPU.
- Opciones de despliegue: llama.cpp, Ollama (importando el GGUF), y cualquier runtime compatible con GGUF como text-generation-webui o LM Studio. No se menciona soporte de vLLM ni TGI para este formato.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. La model card indica que las variantes Q4_0_4_4, Q4_0_4_8 y Q4_0_8_8 son "fast on arm" (rapidas en ARM), lo que sugiere optimizaciones para CPU ARM, pero sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| 2B-ad-i1-GGUF (este) | 2.614 M | No disponible | Escritura creativa / roleplay uncensored, ingles | gemma | GGUF (i1) |
| 2B-ad-GGUF (mradermacher) | 2.614 M | No disponible | Mismas capacidades, cuantizaciones estaticas | gemma | GGUF |
| SicariusSicariiStuff/2B-ad (base) | 2.614 M | No disponible | Modelo original en bfloat16 | gemma | safetensors |

No se dispone de datos de benchmarks ni de otros modelos comparables documentados en la informacion proporcionada, por lo que no es posible establecer comparaciones de rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- Modelo "uncensored": no incorpora filtros de contenido, lo que implica riesgo de generar material ofensivo, explicito o inapropiado; no es adecuado para aplicaciones orientadas al publico general sin moderacion adicional.
- Solo ingles: no se declara soporte de castellano ni de otros idiomas; su uso en espanol producira resultados de baja calidad.
- Riesgo de alucinacion: como modelo de 2.600 millones de parametros orientado a ficcion, no es fiable para tareas factuales, tecnicas o de razonamiento preciso.
- Licencia "gemma": heredada del modelo base; es necesario revisar los terminos de la licencia Gemma para uso comercial, que incluyen restricciones y obligaciones especificas (uso prohibido, requisitos de atribucion y politicas de uso aceptable).
- Cuantizaciones de muy baja precision (IQ1, IQ2): la propia model card las etiqueta como "for the desperate" o "mostly desperate", indicando perdida notable de calidad; para produccion se recomienda Q4_K_M o superior.
- Longitud de contexto no documentada: no se puede garantizar el rendimiento en conversaciones largas o documentos extensos.
- Repositorio de cuantizaciones, no modelo original: los usuarios deben confiar en el proceso de cuantizacion de mradermacher; para aplicaciones criticas conviene validar la calidad frente al modelo base.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente a alternativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/2B-ad-i1-GGUF
- Modelo base: https://huggingface.co/SicariusSicariiStuff/2B-ad
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/2B-ad-GGUF
- Pagina de resumen y descargas: https://hf.tst.eu/model#2B-ad-i1-GGUF
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafica de comparacion de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Ejemplo de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
