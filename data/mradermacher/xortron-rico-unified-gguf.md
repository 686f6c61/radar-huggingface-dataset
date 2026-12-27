# mradermacher/XORTRON-RICO-UNIFIED-GGUF

## Resumen

XORTRON-RICO-UNIFIED-GGUF es el conjunto de cuantizaciones en formato GGUF publicadas por mradermacher a partir del modelo base darkc0de/XORTRON-RICO-UNIFIED. Se trata de un merge de modelos (el repositorio se etiqueta con mergekit y merge) orientado a conversacion y generado con tecnicas de fusion de pesos, no es un entrenamiento desde cero ni un ajuste supervisado publicado. Los metadatos del Hub indican 27.320.697.856 parametros de pesos completos, lo que situa al modelo en la categoria de los aproximadamente 27.000 millones de parametros densos.

Su relevancia practica es acotada pero concreta: mradermacher ofrece variantes GGUF listas para usar en llama.cpp, Ollama y otros motores locales, con un rango de cuantizaciones que va desde Q2_K (11,4 GB) hasta Q8_0 (29,2 GB), ademas de dos ficheros mmproj (f16 y Q8_0) que indican soporte multimodal. El modelo se distribuye bajo etiquetas de contenido no apto para todos los publicos (not-for-all-audiences) y sin censura declarada (uncensored, heretic), lo que condiciona su uso en produccion. La licencia no esta declarada en la informacion disponible, y el unico idioma listado es ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (inferida de la libreria transformers y del formato GGUF; arquitectura interna detallada no disponible) |
| Parametros totales | 27.320.697.856 (27,32B) |
| Parametros activos | No aplica; no se indica que sea un modelo MoE |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS, x-f16; mmproj en f16 y Q8_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas) y safetensors en el modelo base referenciado |

## Arquitectura y entrenamiento

El modelo base darkc0de/XORTRON-RICO-UNIFIED es, segun las etiquetas del repositorio, el resultado de un merge de modelos realizado con mergekit. No se han publicado detalles sobre la arquitectura interna (numero de capas, atencion, dimensiones de cabeza, vocabulario) ni sobre el proceso de fusion (si fue un merge lineal, SLERP, DARE, TIES u otro). Tampoco hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo fases de RLHF, DPO o similares. Las etiquetas "xortron", "heretic" y "uncensored" sugieren un proceso de alineacion reducido o eliminado, pero no hay documentacion tecnica que lo acredite.

mradermacher indica que las cuantizaciones son estaticas y que no estaban disponibles cuantizaciones ponderadas o con imatrix en el momento de la publicacion. El repo incluye ficheros mmproj, lo que sugiere que el modelo base incorpora componentes multimodales (vision-lenguaje), aunque no se detalla que codificador visual ni que modalidades cubre. El proceso de cuantizacion fue un conversion a formato HF y posterior generacion de GGUF con version de quantize_version 2 y output_tensor_quantised 1, segun los comentarios del README generado.

## Capacidades

- Generacion de texto conversacional y multi-turno (etiqueta "conversational").
- Soporte multimodal potencial: existen ficheros mmproj-f16 y mmproj-Q8_0, lo que indica posible entrada de imagenes junto a texto, sin detalle de prestaciones.
- Razonamiento y codigo: no hay documentacion ni benchmarks que confirmen capacidades especificas.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles como unico idioma declarado.
- Comportamiento sin censura declarada ("uncensored", "heretic"), orientado a investigacion.

## Casos de uso

- Investigacion sobre fusion de modelos y cuantizacion: el repositorio sirve para comparar el comportamiento de las distintas cuantizaciones (Q2_K a Q8_0) de un mismo merge y estudiar la degradacion de calidad con la agresividad de la cuantizacion.
- Entornos locales con GPU de consumo: la variante Q4_K_S (16,0 GB) permite ejecutar un modelo de aproximadamente 27B en GPUs de 24 GB con cuantizacion agresiva, y Q2_K (11,4 GB) en GPUs de 12-16 GB, para prototipos de chat en local.
- Generacion creativa y conversacional sin filtros: dado el etiquetado not-for-all-audiences y uncensored, puede usarse en entornos controlados de escritura creativa o simulacion de personajes, sin exposicion a usuarios finales.
- Experimentacion multimodal: los ficheros mmproj permiten probar entrada de imagenes en llama.cpp con modelos vision-lenguaje derivados, siempre que el codificador visual este integrado correctamente.
- Bancos de pruebas de seguridad y filtros: el comportamiento declaradamente sin censura lo convierte en un caso de estudio util para evaluar sistemas de moderacion y red teaming de filtros de contenido.
- Base para estudios de cuantizacion comparada: el rango amplio de variantes (de Q2_K a x-f16) facilita medir perplejidad y rendimiento frente a tamano en memoria en un mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamano de cada cuantizacion segun el README: mmproj-Q8_0 (0,7 GB), mmproj-f16 (1,0 GB), Q2_K (11,4 GB), Q3_K_M (13,8 GB), Q4_K_S (16,0 GB), Q6_K (22,6 GB), Q8_0 (29,2 GB).
- VRAM estimada para inferencia: aproximadamente el tamano del fichero mas el espacio para contexto KV y activaciones; para Q8_0 contando con 29,2 GB de pesos se requeriria al menos una GPU de 40 GB o 48 GB para contexto amplio, mientras que Q4_K_S (16,0 GB) encaja en GPUs de 24 GB con margen limitado.
- GPU recomendadas: A100 40/80 GB o H100 para las variantes Q8_0 y Q6_K con contexto largo; RTX 3090, RTX 4090 o RTX A6000 (24-48 GB) para Q4_K_S y Q3_K_M; GPUs de 12-16 GB para Q2_K con contexto reducido.
- Cabe en GPU de consumo: si, en Q2_K y Q3_K_M con 16 GB o mas; Q4_K_S entra en 24 GB.
- Opciones de despliegue: llama.cpp, Ollama, y motores basados en GGUF; la libreria declarada en el Hub es transformers, lo que confirma compatibilidad con el stack estandar de HF para el modelo base.
- Latencia y throughput estimados: no disponibles; el repo no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| XORTRON-RICO-UNIFIED-GGUF (este) | 27,32B | No disponible | No disponible | GGUF en Hub | Merge etiquetado como sin censura y multimodal (mmproj) |
| darkc0de/XORTRON-RICO-UNIFIED | No disponible | No disponible | No disponible | Modelo base en HF | Origen de las cuantizaciones |
| Otras cuantizaciones GGUF de modelos de ~27B | ~27B | Variable | Depende del autor | Amplia en HF | No hay datos comparativos de calidad publicados para este modelo |

No hay datos de rendimiento comparado disponibles que permitan contrastar este modelo frente a alternativas concretas del mismo tamano.

## Limitaciones y advertencias

- Licencia no declarada: no se puede confirmar que permita uso comercial ni las condiciones de redistribucion; no debe usarse en produccion hasta aclararlo con el autor.
- Etiqueta not-for-all-audiences y comportamiento sin censura: riesgo de generar contenido inapropiado; requiere moderacion si se expone a usuarios.
- Solo ingles declarado: no hay soporte verificado para castellano ni otros idiomas.
- Longitud de contexto desconocida: no es posible dimensionar el KV cache ni planificar aplicaciones con ventanas largas.
- Modelo derivado de un merge sin documentacion de entrenamiento: no hay garantias sobre calidad, datos de origen ni sesgos.
- Riesgo de alucinacion: sin benchmarks ni evaluaciones publicadas, no hay evidencia de fiabilidad en tareas factuales o razonamiento.
- Cuantizaciones agresivas (Q2_K, Q3) degradan calidad; incluso el autor califica Q3_K_M como "lower quality" y recomienda Q4_K_S para velocidad.
- Sin cuantizaciones ponderadas o imatrix disponibles por parte de mradermacher en el momento de publicacion.
- Repositorio con 0 descargas y 0 likes: sin validacion por parte de la comunidad.

## Enlaces

- Hugging Face (modelo GGUF): https://huggingface.co/mradermacher/XORTRON-RICO-UNIFIED-GGUF
- Modelo base: https://huggingface.co/darkc0de/XORTRON-RICO-UNIFIED
- Pagina de conveniencia de mradermacher: https://hf.tst.eu/model#XORTRON-RICO-UNIFIED-GGUF
- Guia de uso de GGUF (TheBloke, referencia): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
