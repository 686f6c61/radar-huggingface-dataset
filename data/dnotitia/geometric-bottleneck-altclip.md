# dnotitia/geometric-bottleneck-altclip

## Resumen

Geometric-bottleneck-altclip es un ajuste fino del codificador vision-lenguaje multilingue BAAI/AltCLIP, publicado por el equipo de dnotitia como artefacto de investigacion del articulo "Where Do Multilingual Vision-Language Encoders Fail on Low-Resource Languages?" (EMNLP 2026). El modelo parte del AltCLIP original y sustituye unicamente los cinco primeros bloques del codificador de texto por pesos calibrados; la torre de vision, los 19 bloques de texto restantes y la cabeza de proyeccion permanecen identicos byte a byte al modelo publico congelado.

El problema que aborda es la brecha de rendimiento de los codificadores vision-lenguaje multilingues en idiomas de bajos recursos, que supera los 30 puntos porcentuales respecto al ingles en tareas de recuperacion imagen-texto. El articulo localiza esa brecha no en una direccion lineal de idioma en la salida, sino en la deriva de trayectoria por idioma del estado oculto EOS agrupado a medida que aumenta la profundidad de la red. Calibrando solo los cinco primeros bloques se cierra buena parte de esa brecha sin tocar la mitad congelada.

El modelo tiene 864.186.112 parametros (aproximadamente 864 M), un repositorio de 1,8 GB y esta pensado para clasificacion zero-shot de imagenes y recuperacion multimodal en once idiomas: en, fr, de, es, zh, ko, bn, fil, hi, sw y te. Es relevante ahora porque demuestra que una intervencion quirurgica y de bajo coste en las capas iniciales del codificador de texto puede multiplicar el rendimiento en idiomas de bajos recursos manteniendo casi intacto el rendimiento en idiomas de altos recursos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de dos torres (vision + texto) tipo CLIP, base BAAI/AltCLIP; torre de texto bidireccional XLM-R con pooling CLS |
| Parametros totales | 864.186.112 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 77 tokens de texto (max_length del procesador) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor documenta uso en bfloat16) |
| Idiomas soportados | en, fr, de, es, zh, ko, bn, fil, hi, sw, te (11 idiomas) |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors |
| Tamano del repositorio | 1,8 GB |
| Modelo base | BAAI/AltCLIP (revision 17788d7d45af0e41d0f10682fe91d655ac96435c) |
| Bloques calibrados | 5 de 24 bloques de texto (frontales) |
| Libreria | transformers |
| Pipeline | zero-shot-image-classification |

## Arquitectura y entrenamiento

La arquitectura es la de AltCLIP: un codificador de vision y un codificador de texto independientes que se proyectan a un espacio comun para calcular similitudes coseno. La torre de texto es bidireccional, basada en XLM-R, con pooling CLS y un maximo de 77 tokens. En esta variante solo se han reentrenado los cinco primeros bloques del codificador de texto; el resto de la red es identico al modelo base congelado.

El entrenamiento usa una objetivo InfoNCE combinado con un termino de alineamiento lambda·(1 − coseno al centroide de contenido paralelo), con lambda_align = 2.0, learning rate 0.00012, temperatura 0.02, weight decay 0.05 y 14.001 pasos de 20.000 previstos (warmup 500). Los datos son un subconjunto de captions de CC12M traducidos automaticamente a los once idiomas del pool. La precision de entrenamiento es bfloat16. La innovacion tecnica central es la calibracion de trayectoria: en lugar de eliminar una direccion de idioma en la salida (que segun el articulo deja la recuperacion a ~1,5 pp), se corrige la deriva del estado oculto por idioma en las primeras capas, acercando la proyeccion de cada idioma al centroide de su contenido paralelo.

## Capacidades

- Clasificacion zero-shot de imagenes: emparejamiento imagen-etiqueta sin entrenamiento especifico de la tarea.
- Recuperacion imagen-texto y texto-imagen en once idiomas, con mejoras sustanciales en idiomas de bajos recursos.
- Representaciones multimodales alineadas en un espacio comun para busqueda semantica cross-lingue.
- Soporte multilingue nativo para en, fr, de, es, zh, ko, bn, fil, hi, sw y te.
- Capacidad de similitud texto-texto mediante la torre de texto (util para retrieval textual multilingue).
- No dispone de generacion de texto, razonamiento generativo, codigo ni matematicas: es un codificador, no un modelo generativo.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking, vision generativa ni audio.

## Casos de uso

- Busqueda multimodal multilingue: indexar un catalogo de imagenes con embeddings de la torre de vision y consultar en cualquiera de los once idiomas mediante la torre de texto, aprovechando la mejora en recuperacion para idiomas como sw, hi o te.
- Moderacion de contenido visual en mercados emergentes: clasificar imagenes contra listas de etiquetas en bengali, filipino o telugu sin necesidad de un modelo especifico por idioma, gracias a la calibracion de bajos recursos.
- Etiquetado automatico de imagenes para datasets: generar etiquetas zero-shot en varios idiomas a la vez para corpus de entrenamiento posteriores.
- Comercio electronico internacional: emparejar fotos de producto con descripciones o consultas de usuario en el idioma local del comprador, reduciendo la dependencia de traduccion previa.
- Accesibilidad y descripcion de imagenes: recuperar la descripcion textual mas probable de una imagen entre candidatos multilingues, util en herramientas de apoyo a personas con discapacidad visual.
- Investigacion en equidad multilingue: usar el checkpoint como linea base calibrada para estudiar sesgos y brechas de rendimiento entre idiomas de altos y bajos recursos.
- Filtrado y deduplicacion de datos multimodales: detectar pares imagen-texto casi duplicados entre idiomas mediante similitud coseno en el espacio compartido.

## Benchmarks y rendimiento

Resultados en XM3600 (Crossmodal-3600), subconjunto fijo de 1.000 imagenes, recuperacion imagen-a-texto R@1, bfloat16. La columna "congelado" es el modelo base sin modificar medido en el mismo arnes.

| Idioma | Nivel | Congelado | Este modelo | Delta |
|---|---|---|---|---|
| Ingles (en) | HRL | 63,8 | 62,4 | -1,4 |
| Frances (fr) | HRL | 58,9 | 69,4 | +10,5 |
| Aleman (de) | HRL | 44,5 | 65,6 | +21,1 |
| Espanol (es) | HRL | 53,4 | 62,2 | +8,8 |
| Chino (zh) | HRL | 70,7 | 70,3 | -0,4 |
| Coreano (ko) | HRL | 3,6 | 57,8 | +54,2 |
| Bengali (bn) | LRL | 1,9 | 50,1 | +48,2 |
| Filipino (fil) | LRL | 16,2 | 47,7 | +31,5 |
| Hindi (hi) | LRL | 4,8 | 39,0 | +34,2 |
| Suajili (sw) | LRL | 6,4 | 41,3 | +34,9 |
| Telugu (te) | LRL | 3,4 | 41,3 | +37,9 |
| Media HRL-6 | | 49,15 | 64,62 | +15,47 |
| Media LRL-5 | | 6,54 | 43,88 | +37,34 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,7 GB en bfloat16 (864 M parametros) para los pesos, mas memoria para activaciones y el procesador; en la practica, 3-4 GB son suficientes para lotes pequenos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 funcionan sin problema.
- Cabe holgadamente en GPU de consumo, incluidas las integradas de gama baja con suficiente memoria compartida.
- Opciones de despliegue: transformers con AutoModel y AutoProcessor (documentado por el autor), exportacion a ONNX, y servidores de inferencia compatibles con modelos transformers; no se documenta soporte especifico de vLLM, llama.cpp, Ollama ni TGI, aunque al ser un codificador CLIP podria adaptarse mediante exportacion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto texto | Idiomas | Licencia | Rendimiento LRL |
|---|---|---|---|---|---|
| geometric-bottleneck-altclip | 864 M | 77 tokens | 11 | creativeml-openrail-m | Media LRL-5 de 43,88 R@1 en XM3600 |
| BAAI/AltCLIP (base) | 864 M | 77 tokens | multilingue | creativeml-openrail-m | Media LRL-5 de 6,54 R@1 en XM3600 |
| CLIP original (OpenAI) | ~150 M | 77 tokens | principalmente ingles | MIT | no disponible |
| SigLIP (Google) | ~400 M | 64 tokens | principalmente ingles | Apache 2.0 (segun variante) | no disponible |

La comparacion directa mas fiable es con el propio AltCLIP congelado, del que se diferencia solo en los cinco primeros bloques de texto. Frente a CLIP o SigLIP, la ventaja principal es la cobertura multilingue nativa y la calibracion para idiomas de bajos recursos; no se dispone de datos de benchmarks comparativos con esos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Especifico de idioma: la calibracion se entrena solo para los once idiomas listados; no se transfiere a idiomas no vistos y puede degradar su rendimiento.
- Alcance de vocabulario visual: las mejoras se miden en captions de imagen; en prosa abstracta el beneficio es mucho menor.
- No alcanza la paridad: el nivel LRL mejora sustancialmente pero sigue por debajo del HRL (43,88 frente a 64,62 de media).
- Ejecucion unica: no se reporta varianza entre semillas para este checkpoint, por lo que la robustez estadistica de las cifras no esta cuantificada.
- Ligera regresion en algunos idiomas de altos recursos: ingles -1,4 pp y chino -0,4 pp en XM3600.
- Riesgo de alucinacion: al ser un codificador y no un generador, no produce texto libre, pero las etiquetas zero-shot pueden ser incorrectas en imagenes fuera de distribucion.
- Restricciones de licencia: creativeml-openrail-m incluye clausulas de uso aceptable y restricciones sobre usos daninos; conviene revisar los terminos antes de un despliegue comercial.
- Es un artefacto de investigacion: no se documenta su validacion en produccion ni su comportamiento fuera del arnes de evaluacion del articulo.
- Longitud de contexto limitada a 77 tokens de texto, insuficiente para documentos o descripciones largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dnotitia/geometric-bottleneck-altclip
- Modelo base BAAI/AltCLIP: https://huggingface.co/BAAI/AltCLIP
- Codigo del proyecto: https://github.com/dnotitia/geometric-bottleneck
- Articulo: Han, Donghoon; Moon, SungHyun; Zhakatayev, Aidyn; Cha, Junghun; Lee, SeungJae. "Where Do Multilingual Vision-Language Encoders Fail on Low-Resource Languages?". Proceedings of EMNLP 2026, pp. 19474-19505.
