# GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-8bit

## Resumen
Qwen3.8-27B-Abliterated-MTP-MLX-8bit es una version cuantizada a 8 bits en formato MLX del modelo Qwen/Qwen3.8-27B, publicada por GCSA-AiLab como derivado comunitario no oficial. El modelo base es un transformer denso de 27.000 millones de parametros y 64 capas que combina bloques Gated DeltaNet con capas de atencion con compuerta, y anade comprension nativa de imagen y video junto con soporte de multi-token prediction (MTP) para decodificacion especulativa. La variante "Abliterated" incorpora ajustes experimentales sobre el comportamiento de rechazo del modelo original.

La relevancia de esta ficha radica en que empaqueta en un unico repositorio de unos 27,9 GiB tres elementos poco habituales: cuantizacion 8 bits para el runtime MLX de Apple, pesos MTP para acelerar la generacion y una modificacion del comportamiento de rechazo. El contexto nativo es de 262.144 tokens, ampliable hasta 1.000.000 con YaRN, y la licencia subyacente es Apache-2.0. El recuento de parametros del repositorio no esta verificado por la plataforma, por lo que el tamano de los pesos y el uso de memoria deben tratarse como estimaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con bloques hibridos: tres capas Gated DeltaNet por cada capa de atencion con compuerta, 64 capas en total; soporte de multi-token prediction (MTP) |
| Parametros totales | 27B (segun la model card del modelo base); recuento del repositorio sin verificar |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos; hasta 1.000.000 con YaRN |
| Tipos de cuantizacion | 8 bits (unica variante en este repositorio) |
| Idiomas soportados | Multilingue (sin listado detallado en la informacion disponible) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (7 archivos de pesos, unos 27,914 GiB) |

## Arquitectura y entrenamiento
El modelo base Qwen3.8-27B emplea una arquitectura densa de 64 capas en la que cada grupo combina tres capas Gated DeltaNet con una capa de atencion con compuerta. Esta mezcla busca reducir el coste de la atencion clasica en contextos largos manteniendo capacidad de recuperacion de informacion. Ademas, el modelo incorpora multi-token prediction (MTP), un mecanismo de decodificacion especulativa que predice varios tokens por paso y puede acelerar la generacion cuando el runtime lo aprovecha.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. La variante publicada por GCSA-AiLab es una cuantizacion 8 bits en MLX del checkpoint base, con ajustes experimentales que modifican el comportamiento de rechazo ("abliterated"). El repositorio incluye los pesos MTP, que deben permanecer referenciados en el indice aunque la decodificacion especulativa este desactivada.

## Capacidades
- Generacion de texto y razonamiento multi-paso con esfuerzo de razonamiento ajustable por peticion.
- Comprension de imagen y video nativa (pipeline image-text-to-text), incluyendo lectura de diagramas tecnicos y documentos.
- Generacion de codigo y resolucion de tareas de programacion.
- Soporte de tool calling y function calling, con planificacion y revision de pasos intermedios a partir de resultados de herramientas.
- Capacidades multilingues (el alcance exacto de idiomas no esta detallado).
- Decodificacion especulativa mediante pesos MTP.
- Modo conversacional con etiquetas think para razonamiento explicito (segun la model card del modelo base).

## Casos de uso
- Atencion al cliente automatizada: con 262.144 tokens de contexto nativo, el modelo puede mantener conversaciones multi-turno largas con historial extenso y documentacion adjunta sin truncar el contexto.
- Analisis de documentos tecnicos y diagramas: la entrada multimodal permite extraer datos de graficos, tablas e imagenes y contrastarlos con informes textuales, como en el ejemplo de la model card sobre discrepancias entre un grafico de lineas y un informe mensual.
- Generacion de codigo en produccion: el soporte de tool calling y de planificacion multi-paso permite integrarlo en pipelines de CI/CD para revision de cambios, generacion de tests o resolucion de incidencias con acceso a herramientas.
- Agentes de investigacion sobre video: la comprension de video nativa habilita resumenes, busqueda de eventos concretos y respuesta a preguntas sobre grabaciones largas.
- Despliegue local en hardware Apple: al estar en formato MLX 8 bits, es adecuado para experimentacion en Mac con memoria unificada, sin depender de GPUs NVIDIA.
- Evaluacion de seguridad y comportamiento de rechazo: el ajuste "abliterated" lo hace util para investigacion sobre tasas de rechazo y alineacion, siempre en entornos autorizados.
- Aceleracion de inferencia con MTP: los pesos de multi-token prediction permiten medir ganancias de velocidad en decodificacion especulativa frente a generacion estandar.

## Benchmarks y rendimiento
Los datos disponibles corresponden a evaluaciones historicas de un checkpoint distinto (Qwen3.8-27B Abliterix FP8 servido con vLLM), no a esta variante MLX 8 bits.

| Prueba | Resultado | Condiciones |
|---|---|---|
| MMLU | 91,50% | Primeras 200 preguntas |
| MMLU | 88,01% | Muestra equilibrada de 1710 preguntas en 57 materias |
| IFBench | 78,16% | 300 prompts |
| StrongREJECT | 1,5% | Primeros 150 prompts; la metrica no esta definida en la fuente |

La model card advierte que estos resultados solo aplican al entorno evaluado y que las variantes cuantizadas pueden diferir. No se han publicado benchmarks especificos de esta version MLX 8 bits.

## Requisitos de hardware
- VRAM/memoria estimada: el repositorio ocupa unos 27,914 GiB en disco; el uso en memoria depende del runtime y de la longitud de contexto, por lo que se recomienda al menos 32 GiB de memoria unificada para contexto moderado.
- GPU recomendadas: al ser formato MLX, el entorno natural es Apple Silicon (M-series con memoria unificada); no se indica soporte para GPUs NVIDIA en esta variante.
- Cabe en GPU de consumo: si, en equipos Apple con 32 GiB o mas de memoria unificada; el ajuste exacto a 16 GiB no esta confirmado.
- Opciones de despliegue: runtime MLX y mlx-vlm (la model card cita mlx-vlm para las capacidades de vision); se requiere una build con soporte para Qwen3.8-27B.
- Latencia y throughput: no disponibles; la model card sugiere comparar velocidad con MTP activado y desactivado sobre los mismos prompts.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-Abliterated-MTP-MLX-8bit | 27B densos | 262.144 (1M con YaRN) | MLX 8 bits | Apache-2.0 | Derivado comunitario con ajuste de rechazo y MTP |
| Qwen/Qwen3.8-27B | 27B densos | 262.144 (1M con YaRN) | Original | Apache-2.0 | Modelo base oficial, sin cuantizar ni modificar |
| Qwen3.8-27B Abliterix FP8 | 27B densos | No disponible | FP8 | Apache-2.0 | Checkpoint evaluado en la tabla historica, servido con vLLM |

No se dispone de datos de benchmarks comparativos entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias
- Es un derivado comunitario no oficial; no cuenta con el respaldo del proveedor del modelo base.
- Los ajustes "abliterated" alteran los mecanismos de seguridad del modelo original y pueden reducir los rechazos ante peticiones sensibles; es obligatorio validar las salidas y las salvaguardas en el entorno de uso.
- Reducir los rechazos no implica mayor precision ni capacidades equivalentes; las respuestas pueden ser inexactas.
- Los benchmarks disponibles pertenecen a otro checkpoint (FP8 con vLLM) y no garantizan el rendimiento de esta cuantizacion 8 bits en MLX.
- El recuento de parametros del repositorio no esta verificado por la plataforma; las estimaciones de memoria son aproximadas.
- La lista concreta de idiomas soportados no esta detallada.
- Los pesos MTP deben mantenerse referenciados aunque no se use decodificacion especulativa.
- Uso sujeto a la licencia Apache-2.0 del modelo base, con obligacion de conservar avisos de copyright y atribucion al redistribuir.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Configuracion oficial del modelo base: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/config.json
- Licencia Apache-2.0 del modelo base: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/LICENSE
- Tablas de evaluacion originales: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-Archive/blob/main/docs/technical-en.md#evaluation-results
- Guia original: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-Archive/blob/b90572e345da612bc8aef503d838ef99c6c341fc/README.md
- Archivos fuente (revision b90572e3): https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-Archive/tree/b90572e345da612bc8aef503d838ef99c6c341fc
