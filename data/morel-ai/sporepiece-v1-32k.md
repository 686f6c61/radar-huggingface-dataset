# morel-ai/sporepiece-v1-32k

## Resumen

SporePiece v1 32K es un tokenizador byte-level BPE de 32.768 tokens desarrollado por MoreL AI para modelos de lenguaje chino-ingles compactos. No es un modelo de lenguaje en si, sino el componente de tokenizacion del programa de investigacion MoreL Flash, orientado a arquitecturas de tiempo lineal. Su diseno responde a una restriccion concreta: en modelos de menos de mil millones de parametros, una tabla de embeddings de 128K tokens consume una fraccion excesiva del presupuesto de parametros, por lo que se opta por un vocabulario reducido a la mitad.

El tokenizador se entreno desde cero sin copiar vocabulario ni merges de tokenizadores existentes, sobre una mezcla de 200.000 documentos con proporcion 80% ingles (FineWeb-Edu) y 20% chino (Ultra-FineWeb zh). Al ser byte-level, el alfabeto inicial de 256 bytes garantiza que cualquier cadena Unicode se codifique y decodifique sin perdidas, sin tokens desconocidos.

Su relevancia es acotada pero clara: sirve como referencia para quien entrene modelos bilingues pequenos y necesite controlar el coste de la capa de embeddings, y como base documentada de un pipeline de tokenizacion reproducible. Para modelos mas grandes o multilingues, el propio autor remite a SporePiece v2 128K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador byte-level BPE (no es un modelo de lenguaje) |
| Parametros totales | No aplica (tokenizador) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (el tokenizador no define ventana de contexto; el "32K" del nombre se refiere al tamano de vocabulario) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Ingles y chino como idiomas de primera clase; cualquier otro idioma se codifica por fallback a bytes con baja compresion |
| Licencia | MoreL Open License (MOL) v1, basada en MIT con clausulas adicionales de atribucion |
| Formato de pesos | Un unico `tokenizer.json` de Hugging Face, cargable con `tokenizers` o `transformers` |
| Vocabulario | 32.768 tokens |
| Token especial | `<|endoftext|>` en el id 0 (unico token especial definido) |
| Datos de entrenamiento | 200.000 documentos: 80% FineWeb-Edu (ingles), 20% Ultra-FineWeb zh (chino) |

## Arquitectura y entrenamiento

El tokenizador emplea BPE a nivel de byte con un alfabeto inicial de 256 bytes, lo que elimina estructuralmente la posibilidad de generar tokens `<unk>`: los caracteres raros, emojis y sistemas de escritura no vistos caen a representacion por bytes en lugar de perderse. El entrenamiento se realizo desde cero, sin reutilizar vocabularios ni tablas de merges de tokenizadores previos, sobre una muestra de 200.000 documentos con proporcion 80/20 entre ingles y chino que replica la mezcla de preentrenamiento de los modelos MoreL Flash.

La decision de diseno central es el tamano de vocabulario. Para un modelo con dimension oculta de 1024, una tabla de embeddings de 32.768 tokens supone aproximadamente 34 millones de parametros, una proporcion manejable en modelos por debajo de mil millones de parametros, especialmente si los embeddings de entrada y salida estan atados. El autor indica explicitamente que para dimensiones ocultas de 2048 en adelante el sucesor adecuado es SporePiece v2 128K, con 131.072 tokens, 29 idiomas y 160 tokens especiales reservados para chat, razonamiento, herramientas y agentes.

## Capacidades

- Codificacion y decodificacion sin perdidas de cualquier cadena Unicode: `decode(encode(x)) == x` para toda entrada.
- Cobertura bilingue de primera clase para ingles y chino, con merges equilibrados entre ambos idiomas.
- Fallback a bytes para idiomas distintos del ingles y el chino, con compresion pobre pero sin perdida de informacion.
- Carga directa mediante la libreria `tokenizers` (`Tokenizer.from_pretrained`) o `transformers` (`AutoTokenizer.from_pretrained`).
- No incluye plantillas de chat, marcadores de razonamiento ni tokens de llamada a herramientas: el unico token especial es `<|endoftext|>` en el id 0, por lo que esos formatos debe gestionarlos la aplicacion.
- No es un modelo generativo: no produce texto, no razona, no ejecuta codigo ni soporta tool calling por si mismo.

## Casos de uso

- Entrenamiento de modelos bilingues pequenos chino-ingles: con 32.768 tokens y dimension oculta de 1024, la tabla de embeddings ronda los 34 millones de parametros, lo que deja presupuesto para el resto de la red en modelos de menos de mil millones de parametros.
- Investigacion en arquitecturas de tiempo lineal: el tokenizador acompana al programa MoreL Flash y permite reproducir exactamente la tokenizacion usada en sus experimentos de preentrenamiento.
- Tokenizacion de corpus web bilingues: la mezcla 80/20 de FineWeb-Edu y Ultra-FineWeb zh lo hace adecuado para procesar datasets con esa misma distribucion de idiomas sin desequilibrar los merges.
- Pipelines que requieren garantia de no perdida: al no existir `<unk>`, cualquier texto de entrada, incluidos emojis y alfabetos no latinos, se reconstruye exactamente tras decodificar, lo que simplifica la validacion de integridad en preprocesado.
- Prototipado de modelos de chat o agentes con plantilla propia: al no imponer tokens especiales de chat, la aplicacion define su propio formato de turnos y marcadores sin conflictos con el vocabulario.
- Comparativas de eficiencia de tokenizacion: sirve como linea base para medir tokens por caracter en chino e ingles frente a tokenizadores de 128K o tokenizadores orientados a codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de compresion (tokens por caracter o por palabra) ni comparativas cuantitativas con otros tokenizadores.

## Requisitos de hardware

- VRAM para inferencia: no aplica como modelo; el tokenizador es un fichero `tokenizer.json` de tamano reducido que se carga en memoria de CPU.
- GPU recomendadas: no aplica. No requiere GPU; la tokenizacion se ejecuta en CPU con la libreria `tokenizers`, que soporta paralelismo por hilos.
- GPU de consumo: no aplica.
- Opciones de despliegue: carga directa con `tokenizers` o `transformers`; puede integrarse en cualquier pipeline de entrenamiento o inferencia que use estas librerias, incluidos frameworks como vLLM o TGI cuando se combina con un modelo que lo use como tokenizador.
- Latencia y throughput: no disponible. No se han publicado mediciones.

## Comparativa con modelos similares

No se han proporcionado datos de rendimiento ni de compresion de los modelos comparables, por lo que la comparacion se limita a caracteristicas estructurales.

| Tokenizador | Vocabulario | Idiomas | Tokens especiales | Licencia |
|---|---|---|---|---|
| SporePiece v1 32K | 32.768 | Ingles y chino (primera clase) | 1 (`<|endoftext|>`) | MoreL Open License v1 |
| SporePiece v2 128K | 131.072 | 29 idiomas | 160 reservados | MoreL Open License v1 (segun la model card de v1) |
| Tokenizadores BPE de 128K orientados a codigo | 128.000 aprox. | Multilingue | Variable | Variable segun autor |

La diferencia principal frente a su sucesor v2 es el tamano de vocabulario (32K frente a 128K), la cobertura de idiomas (2 frente a 29) y la disponibilidad de tokens especiales para chat, razonamiento, herramientas y agentes (1 frente a 160). Frente a tokenizadores de 128K de proposito general, v1 reduce el coste de la tabla de embeddings a cambio de peor compresion fuera del ingles y el chino.

## Limitaciones y advertencias

- Codigo debil: se entreno sobre texto web en lenguaje natural, no sobre codigo, por lo que el codigo fuente se tokeniza de forma notablemente menos eficiente que con tokenizadores orientados a codigo.
- Solo chino e ingles son idiomas de primera clase; el resto se codifica por fallback a bytes con compresion pobre. Para trabajo multilingue el autor recomienda SporePiece v2.
- Un unico token especial (`<|endoftext|>`, id 0): las plantillas de chat, las llamadas a herramientas y los marcadores de razonamiento deben gestionarse en la aplicacion.
- No es un modelo de lenguaje: no genera texto ni tiene capacidades de razonamiento, vision o tool calling. Cualquier evaluacion de "rendimiento" del modelo subyacente depende del modelo que use este tokenizador, no del tokenizador en si.
- Restricciones de licencia: la MoreL Open License v1 permite uso, copia, modificacion, distribucion, sublicencia y venta, pero exige incluir los avisos de copyright y permiso, que los modelos, productos o servicios derivados indiquen "Built with MoreL" con enlace a https://morel.run en su documentacion o pagina "acerca de", y que no se usen los nombres "MoreL", "MoreL AI" ni "MoreL Flash" para respaldar o promocionar obras derivadas sin permiso escrito previo.
- Sin garantia: el software se distribuye "AS IS", sin garantia de ningun tipo.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y no consta pipeline asociado, lo que indica un proyecto muy reciente y con validacion externa limitada.

## Enlaces

- Hugging Face: https://huggingface.co/morel-ai/sporepiece-v1-32k
- Sucesor SporePiece v2 128K: https://huggingface.co/morel-ai/sporepiece-v2
- Dataset SporeChat v1: https://huggingface.co/datasets/morel-ai/SporeChat
- Sitio de MoreL AI: https://morel.run
- Fichero de licencia: `LICENSE` en el repositorio de Hugging Face
