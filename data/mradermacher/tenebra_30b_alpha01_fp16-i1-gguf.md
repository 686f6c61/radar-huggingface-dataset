# mradermacher/Tenebra_30B_Alpha01_FP16-i1-GGUF

## Resumen
Tenebra_30B_Alpha01 es un modelo de lenguaje de aproximadamente 32.500 millones de parametros, desarrollado por SicariusSicariiStuff y publicado originalmente en Hugging Face. Se trata de un ajuste fino (fine-tune) orientado a escritura creativa, ficcion, generacion de historias y, sobre todo, roleplay y juegos de rol con personajes embebidos (embedded persona). La version descrita en esta ficha es la cuantizacion GGUF realizada por mradermacher bajo el esquema i1 (imatrix), que permite ejecutar el modelo en hardware de consumo.

El modelo no es una arquitectura nueva ni un modelo fundacional: parte de una base de aproximadamente 30B (el nombre comercial indica 30B, aunque el recuento real de parametros en safetensors es de 32.528.943.616) y se especializa en generacion de texto narrativo sin censura (uncensored), con etiquetas que enfatizan usos de rol, personajes y escritura de ficcion. Su relevancia practica radica en que ofrece una alternativa local, cuantizable y con licencia Apache 2.0 para aplicaciones de escritura creativa y simulacion de personajes, sin depender de APIs externas.

La ficha se centra en la distribucion GGUF de mradermacher, que incluye un amplio abanico de cuantizaciones i1 (desde IQ1_S de 7,2 GB hasta Q6_K de 26,8 GB), lo que la hace desplegable desde GPUs de consumo modestas hasta estaciones de trabajo con VRAM abundante. No se dispone de informacion publica sobre la longitud de contexto, el dataset de entrenamiento ni resultados de benchmarks en la informacion proporcionada.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (decoder-only); detalles especificos de la arquitectura base no disponibles |
| Parametros totales | 32.528.943.616 |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones i1); el modelo base esta en bfloat16 |

## Arquitectura y entrenamiento
La informacion disponible no detalla la arquitectura interna del modelo base mas alla de que se trata de un transformer decoder-only de aproximadamente 30B de parametros, con pesos originales en bfloat16. El modelo es un fine-tune de SicariusSicariiStuff orientado a escritura creativa, ficcion, roleplay y personajes embebidos, segun las etiquetas de la model card. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO o similar.

La version de esta ficha es una cuantizacion GGUF realizada por mradermacher mediante el esquema i1 (imatrix), que utiliza una matriz de importancia para mejorar la calidad de las cuantizaciones de baja precision. La model card indica que se generaron cuantizaciones ponderadas/imatrix y que existen tambien cuantizaciones estaticas en un repositorio separado. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa, atencion lineal u otras.

## Capacidades
- Generacion de texto narrativo en ingles: ficcion, relatos, dialogos y escritura creativa en general.
- Roleplay y juegos de rol: soporte para personajes embebidos (embedded persona) y conversaciones multi-turno con mantenimiento de personaje.
- Escritura de ficcion y generacion de historias: adecuado para continuar o generar tramas, escenas y descripciones.
- Modo sin censura (uncensored): el modelo esta etiquetado como tal, lo que implica menor rechazo a contenido sensible, con las advertencias correspondientes.
- Usos generales ("all use cases" segun etiquetas): puede emplearse para tareas genericas de generacion de texto, aunque su especializacion es narrativa.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales (vision, audio, thinking mode): no disponibles en la informacion proporcionada.

## Casos de uso
- Escritura creativa asistida: el modelo puede generar borradores de relatos, capitulos o escenas con coherencia narrativa, aprovechando su ajuste especifico en ficcion y su etiqueta de escritura creativa. Es adecuado para autores que necesitan un asistente local sin dependencia de la nube.
- Roleplay y simulacion de personajes: gracias a su entrenamiento en embedded persona y roleplaying, puede mantener un personaje con voz y estilo consistentes a lo largo de una conversacion multi-turno, util para videojuegos narrativos, prototipos de chatbots de personaje o talleres de escritura.
- Generacion de dialogos para guiones y videojuegos: el modelo puede producir dialogos ramificados y variantes de respuesta para arboles de decision, reduciendo el trabajo manual de guionistas.
- Prototipado de narrativa interactiva: integrado en un motor de ficcion interactiva, puede generar respuestas dinamicas a las acciones del jugador, manteniendo el tono y el personaje definidos en el prompt de sistema.
- Creacion de contenido para comunidades de rol: despliegue local en estaciones de trabajo para partidas de rol por texto, donde la privacidad y la ausencia de censura son requisitos habituales.
- Experimentacion e investigacion en ajuste fino: al estar disponible en GGUF y con licencia Apache 2.0, sirve como base para experimentos de cuantizacion, evaluacion de calidad narrativa o comparacion de esquemas i1 frente a cuantizaciones estaticas.
- Generacion de material de marketing narrativo: creacion de microrelatos, descripciones de producto con tono narrativo o contenido para campanas, siempre con revision humana por el riesgo de alucinacion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia segun cuantizacion (tamano del archivo GGUF, que se aproxima a la VRAM necesaria con overhead adicional):
  - i1-IQ1_S: 7,2 GB (calidad muy baja, "for the desperate" segun el autor).
  - i1-IQ2_M: 11,3 GB.
  - i1-IQ3_S: 14,2 GB (el autor indica que supera a Q3_K*).
  - i1-Q4_K_M: 19,7 GB (etiquetado como "fast, recommended").
  - i1-Q5_K_M: 23,1 GB.
  - i1-Q6_K: 26,8 GB (practicamente como Q6_K estatico).
- GPU recomendadas: para Q4_K_M o superiores se recomienda una GPU con 24 GB o mas de VRAM (RTX 3090, RTX 4090, A10G, L4, A100 40GB, H100). Para cuantizaciones IQ2/IQ3 puede intentarse en GPUs de 12-16 GB (RTX 3060 12GB, RTX 4060 Ti 16GB), aunque con riesgo de desbordamiento a CPU.
- Cabe en GPU de consumo: si, en configuraciones de 24 GB para Q4_K_M y en 12-16 GB para cuantizaciones IQ2/IQ3, con posibles offloads parciales a RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y otros runners compatibles con GGUF. vLLM y TGI no soportan GGUF de forma nativa en el momento de redactar esta ficha, por lo que para esos motores habria que usar el modelo base en bfloat16 o convertir los pesos.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Dependeran del hardware, de la cuantizacion y de la longitud de contexto efectiva.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenebra_30B_Alpha01 (esta ficha, GGUF i1) | ~32,5B | no disponible | Apache 2.0 | GGUF (multiples cuantizaciones) | Fine-tune para roleplay y ficcion, sin censura, solo ingles |
| Modelo base SicariusSicariiStuff/Tenebra_30B_Alpha01 | ~32,5B | no disponible | Apache 2.0 | bfloat16 (safetensors) | Version original sin cuantizar |
| Cuantizaciones estaticas de mradermacher (Tenebra_30B_Alpha01_FP16-GGUF) | ~32,5B | no disponible | Apache 2.0 | GGUF estatico | Misma base, esquema de cuantizacion distinto |

No se dispone de informacion sobre benchmarks ni de modelos comparables de la misma categoria en la informacion proporcionada, por lo que no es posible establecer una comparativa de rendimiento con alternativas como otros fine-tunes de rol de tamano similar.

## Limitaciones y advertencias
- Modelo solo en ingles: no se declaran capacidades multilingues, por lo que su uso en castellano producira resultados de calidad inferior.
- Contenido sin censura: la etiqueta "uncensored" implica que el modelo puede generar contenido sensible o inapropiado; es responsabilidad del desplegador aplicar filtros y moderacion si el caso de uso lo requiere.
- Riesgo de alucinacion: como todo modelo generativo, puede inventar hechos, nombres o detalles; en ficcion esto es tolerable, pero en usos informativos requiere verificacion.
- Longitud de contexto desconocida: no se ha publicado la ventana de contexto, lo que dificulta planificar conversaciones largas o documentos extensos.
- Cuantizaciones de muy baja precision (IQ1, IQ2): el propio autor advierte que IQ1_S es "for the desperate" y IQ1_M "mostly desperate"; estas versiones degradan notablemente la calidad y no son recomendables para produccion.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el aviso de licencia y atribucion; conviene revisar las condiciones del modelo base original.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente a alternativas, lo que complica la seleccion basada en metricas.
- Fecha de creacion del repositorio (junio de 2024) y actualizacion posterior (diciembre de 2026): verificar la vigencia del modelo frente a alternativas mas recientes.

## Enlaces
- Repositorio Hugging Face de esta cuantizacion: https://huggingface.co/mradermacher/Tenebra_30B_Alpha01_FP16-i1-GGUF
- Modelo base: https://huggingface.co/SicariusSicariiStuff/Tenebra_30B_Alpha01
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Tenebra_30B_Alpha01_FP16-GGUF
- Pagina de resumen del autor para este modelo: https://hf.tst.eu/model#Tenebra_30B_Alpha01_FP16-i1-GGUF
- FAQ y solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del cuantizador: https://www.nethype.de/
