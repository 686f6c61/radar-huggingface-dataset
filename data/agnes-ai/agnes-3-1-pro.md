# Agnes-AI/Agnes-3.1-Pro

## Resumen

Agnes 3.1 Pro es un modelo multimodal de mezcla de expertos (MoE) publicado por Agnes AI, distribuido con su implementacion, tokenizador, plantilla de chat y procesadores de imagen y video. El modelo de lenguaje tiene unos 147.000 millones de parametros con unos 8.300 millones activados por token, a los que se suman una tabla de embeddings de n-gramas de 51.000 millones de parametros que reside en memoria de host durante la inferencia y un codificador visual de 0,45B, para un total de aproximadamente 198B de parametros. Soporta una ventana de contexto de 1.000.000 de tokens, entrada de imagen y video, razonamiento con esfuerzo seleccionable y llamada nativa a herramientas.

El modelo destaca por su diseno de profundidad con bucles (looped depth), una atencion hibrida que combina capas de atencion lineal con estado recurrente constante y capas de atencion dispersa con indice de 2.048 tokens por consulta, y un entrenamiento especifico para generacion 3D con trayectorias completas de verificacion de renderizado. En los benchmarks publicados por el autor obtiene la primera posicion en DeepSWE 1.1 (79,6) y OfficeQA Pro v2 (64,44) frente a Kimi K3.1 Pro, MiniMax M4, DeepSeek V4.1 Flash, GPT-6.3 Astra y Claude Opus 5.5, aunque queda ultimo en Terminal-Bench 4.1 (50,8).

La relevancia de esta publicacion radica en que combina en un unico checkpoint contexto de un millon de tokens, vision, video, tool calling y generacion 3D, con pesos BF16 abiertos bajo licencia "other" (no estandar). El repositorio ocupa 396,3 GB y registra 0 descargas y 1 "like" en el momento de la consulta, lo que indica una publicacion muy reciente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal con atencion hibrida lineal/dispersa y profundidad con bucles |
| Parametros totales | ~198B (147B de lenguaje + 51B de embeddings de n-gramas + 0,45B de codificador visual) |
| Parametros activos | ~8,3B por token |
| Longitud de contexto | 1.000.000 tokens (YaRN, factor 4 sobre ventana base de 262.144) |
| Tipos de cuantizacion | BF16 (unica distribucion oficial; no se listan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles y chino (destacados en la model card) |
| Licencia | other (archivo LICENSE propio del repositorio) |
| Formato de pesos | safetensors, con custom_code en transformers |
| Capas del decodificador de texto | 56 (diseno de profundidad con bucles) |
| Expertos | 512 expertos enrutados por bloque MoE, top-10, un experto compartido |
| Atencion | Grupos de 4 capas: 3 de atencion lineal con estado recurrente constante y 1 de atencion dispersa con indexador de presupuesto 2.048 tokens por consulta |
| Embeddings de n-gramas | Tabla de 20.000.000 entradas de bigramas/trigramas (51B parametros), en memoria de host |
| Codificador visual | 27 capas, hidden 1152, patch 16, fusion espacial 2 (0,45B parametros) |
| Vocabulario | 248.320 (248.044 BPE + tokens especiales) |
| Entradas | Texto, imagenes y fotogramas de video |
| Salidas | Texto |

## Arquitectura y entrenamiento

La arquitectura es un MoE multimodal con 56 capas de decodificador de texto y un diseno de profundidad con bucles: un grupo de capas intermedias se aplica mas de una vez por token con una actualizacion residual amortiguada, lo que incrementa la profundidad de computo sin anadir parametros. El bucle esta plegado dentro del propio checkpoint, de modo que cualquier runtime que cargue el modelo de 56 capas lo ejecuta sin cambios y cada pasada mantiene su propio estado de cache. El flujo residual usa hyper-connections de 4 vias con mezcla aprendida.

Cada bloque MoE tiene 512 expertos enrutados con top-10 y un experto compartido. La atencion se organiza en grupos de cuatro capas: tres capas de atencion lineal con estado recurrente de tamano constante y una capa de atencion dispersa con un indexador que selecciona un presupuesto de 2.048 tokens por consulta. La tabla de embeddings de n-gramas (20 millones de entradas bigrama/trigrama, 51B parametros) alimenta una capa temprana y la pila de servicio la mantiene en memoria de host. El codificador visual aporta 0,45B parametros con 27 capas. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon RLHF o DPO; si menciona entrenamiento dedicado en 3D con trayectorias completas que cubren comprension visual, generacion de codigo, ejecucion de herramientas, verificacion de renderizado y autocorreccion.

## Capacidades

- Generacion de texto y razonamiento, con modo de pensamiento y esfuerzo seleccionable (`xhigh`, `medium`, `low`).
- Codigo y trabajo de agente sobre repositorios y terminal, con llamada nativa a herramientas (tool calling).
- Trabajo agentico de varios pasos y razonamiento multiturno con contexto de hasta 1.000.000 de tokens.
- Comprension visual: entrada de imagenes y fotogramas de video mediante los procesadores suministrados.
- Generacion 3D: a partir de una descripcion en lenguaje natural produce piezas 3D que se ejecutan en tiempo real en el navegador; con un harness puede manejar herramientas de modelado profesionales y comparar renders con fotos de referencia.
- Trabajo de oficina y documentos (evaluado en OfficeQA Pro v2).
- Razonamiento cientifico (evaluado en GPQA-Diamond y HLE-Diamond).
- Multilingue, con ingles y chino destacados.
- Salida exclusivamente de texto.

## Casos de uso

- Ingenieria de software asistida por agente: el modelo puede operar sobre repositorios con tool calling nativo y contexto de 1M tokens, lo que permite cargar arboles de proyecto completos y ejecutar ciclos de edicion, prueba y correccion en pipelines de CI/CD.
- Automatizacion de tareas de terminal y DevOps: con soporte de llamada a herramientas y razonamiento de varios pasos puede encadenar comandos, interpretar salidas y corregir errores, aunque sus resultados en Terminal-Bench 4.1 (50,8) son inferiores a los de la competencia, por lo que conviene supervisar las acciones destructivas.
- Tramitacion de documentos de oficina: OfficeQA Pro v2 (64,44) indica capacidad para responder preguntas sobre documentos complejos; se usaria como motor de extraccion y sintesis sobre facturas, informes y contratos con contexto largo.
- Generacion y refinado de activos 3D: a partir de descripciones en lenguaje natural genera piezas que se renderizan en el navegador; con un harness puede iterar sobre el render comparandolo con fotos de referencia para ajustar proporciones y detalles superficiales.
- Analisis de video e imagen en entornos de supervision: el codificador visual permite procesar fotogramas y describir o auditar contenido visual dentro de una misma conversacion con texto largo.
- Razonamiento cientifico asistido: GPQA-Diamond (94,42) lo situa como herramienta viable para preguntas de nivel experto en ciencias, por ejemplo en revision de literatura o resolucion de problemas tecnicos con documentacion extensa adjunta.
- Atencion al cliente multiturno sobre base de conocimiento: la ventana de 1M tokens permite mantener historicos y manuales completos en contexto, con tool calling para consultar sistemas internos.

## Benchmarks y rendimiento

Resultados en porcentaje (mayor es mejor). Los datos de Agnes 3.1 Pro son de evaluacion interna del autor; los del resto, de sus publicaciones oficiales.

| Benchmark | Agnes 3.1 Pro | Kimi K3.1 Pro | MiniMax M4 | DeepSeek V4.1 Flash | GPT-6.3 Astra | Claude Opus 5.5 | Rank |
|---|---:|---:|---:|---:|---:|---:|---:|
| DeepSWE 1.1 | **79,6** | 75,5 | — | — | — | 74,2 | 1 / 3 |
| OfficeQA Pro v2 | **64,44** | 64,4 | 50 | 48 | — | 62,2 | 1 / 5 |
| GPQA-Diamond | 94,42 | 94,2 | 91 | 92,2 | **96,6** | 94,1 | 2 / 6 |
| τ³-Banking | 54,2 | **59,8** | — | 47,1 | 52,6 | 55,0 | 3 / 5 |
| AA-Omniscience v1.1 (tasa de no alucinacion) | 50,4 | **58,2** | 57,4 | 37,7 | 33,3 | 48,5 | 3 / 6 |
| AA-Omniscience v1.1 (precision) | 52,3 | 47,3 | 41,3 | 41,7 | 66,0 | **66,3** | 3 / 6 |
| HLE-Diamond | 40,7 | 39,4 | 43,7 | 33,1 | **73,9** | 67,9 | 4 / 6 |
| Terminal-Bench 4.1 | 50,8 | **68,2** | 56,6 | 61,1 | 66,2 | 66,4 | 6 / 6 |

Notas de evaluacion: τ³-Banking usa Pass@1 oficial de Mercor; AA-Omniscience v1.1 se calcula sobre el split Public 300. El autor advierte de que las herramientas y los ajustes de correccion difieren entre proveedores, por lo que los puestos son solo una comparacion de puntuaciones. El guion indica que el modelo no reporta resultado.

## Requisitos de hardware

- Pesos BF16 de ~198B parametros: el repositorio ocupa 396,3 GB, por lo que la carga completa en BF16 exige del orden de 400 GB de VRAM si se coloca todo en GPU; no se han publicado requisitos oficiales de memoria.
- La tabla de embeddings de n-gramas (51B parametros) esta pensada para residir en memoria de host, lo que reduce la presion sobre VRAM pero exige una maquina con RAM abundante.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, el despliegue en BF16 encaja en nodos multi-GPU de clase H100 o B200, no en GPU de consumo.
- GPU de consumo: no cabe en RTX 4090 ni similares en BF16; no hay cuantizaciones oficiales publicadas (GGUF, AWQ o GPTQ) que permitan reducir la huella.
- Opciones de despliegue: transformers con custom_code (unica via documentada en la model card); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento destacado |
|---|---|---|---|---|---|
| Agnes 3.1 Pro | ~198B totales, ~8,3B activos | 1.000.000 tokens | other | Pesos BF16 en Hugging Face | DeepSWE 1.1: 79,6; OfficeQA Pro v2: 64,44; Terminal-Bench 4.1: 50,8 |
| Kimi K3.1 Pro | no disponible | no disponible | no disponible | Referenciado en la tabla del autor | Terminal-Bench 4.1: 68,2; τ³-Banking: 59,8; DeepSWE 1.1: 75,5 |
| MiniMax M4 | no disponible | no disponible | no disponible | Referenciado en la tabla del autor | GPQA-Diamond: 91; HLE-Diamond: 43,7; Terminal-Bench 4.1: 56,6 |
| DeepSeek V4.1 Flash | no disponible | no disponible | no disponible | Referenciado en la tabla del autor | Terminal-Bench 4.1: 61,1; GPQA-Diamond: 92,2 |
| Claude Opus 5.5 | no disponible | no disponible | Propietaria | API del proveedor | HLE-Diamond: 67,9; AA-Omniscience (precision): 66,3; Terminal-Bench 4.1: 66,4 |

Los datos de parametros, contexto y licencia de los modelos comparados no se detallan en la informacion disponible; solo se dispone de sus puntuaciones en los benchmarks de la tabla anterior.

## Limitaciones y advertencias

- Licencia "other": las condiciones exactas estan en el archivo LICENSE del repositorio y no se han detallado en la informacion disponible; es imprescindible revisarlas antes de cualquier uso comercial.
- Riesgo de alucinacion: en AA-Omniscience v1.1 la tasa de no alucinacion es del 50,4%, por debajo de Kimi K3.1 Pro (58,2) y MiniMax M4 (57,4), lo que indica que aproximadamente la mitad de las respuestas fuera de su conocimiento pueden ser incorrectas.
- Rendimiento en tareas de terminal: Terminal-Bench 4.1 (50,8) es el peor resultado del grupo y queda 17,4 puntos por debajo de Kimi K3.1 Pro, por lo que no es la opcion mas fiable para automatizacion de shell sin supervision.
- Idiomas: solo se destacan ingles y chino; no hay datos de calidad en castellano ni en otros idiomas.
- Salida solo de texto: el modelo acepta imagenes y video pero no genera imagenes; la generacion 3D se materializa como codigo o activos textuales verificables por render.
- Profundidad con bucles: el checkpoint pliega el bucle en las 56 capas, de modo que los runtimes deben soportar el codigo personalizado del modelo y el estado de cache por pasada; no se garantiza compatibilidad con servidores de inferencia genericos.
- Tamano y despliegue: 396,3 GB en BF16 y una tabla de n-gramas de 51B en memoria de host implican costes de infraestructura elevados y ninguna via oficial de cuantizacion.
- Datos de evaluacion: las puntuaciones propias son de evaluacion interna del autor y las condiciones de herramientas difieren entre proveedores, por lo que la comparacion debe tomarse con cautela.
- Madurez del release: 0 descargas y 1 "like" en el Hub, con creacion y actualizacion el mismo dia, indican un lanzamiento sin validacion independiente conocida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Agnes-AI/Agnes-3.1-Pro
- Sitio del fabricante: https://www.agnes-ai.com/
- README en chino (referenciado en la model card): README_zh.md dentro del repositorio de Hugging Face
- Datos de benchmarks (JSON): assets/benchmarks.json dentro del repositorio de Hugging Face
- Datos de benchmarks (CSV): assets/benchmarks.csv dentro del repositorio de Hugging Face
- No se han encontrado papers, blogs tecnicos ni repositorios adicionales en la busqueda web; los resultados de la busqueda corresponden a la marca de ropa agnes b., al nombre propio Agnes y al huracan Agnes, sin relacion con el modelo.
