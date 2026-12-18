# GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Q4_K_M

## Resumen

Qwen3.8-27B-Abliterated-MTP-GGUF-Q4_K_M es una derivacion comunitaria no oficial del modelo Qwen3.8-27B de Qwen, publicada por GCSA-AiLab en formato GGUF cuantizado a Q4_K_M. El modelo base es un transformer denso de 27.000 millones de parametros con 64 capas, disenado para comprension nativa de texto, imagenes y video, con capacidad de generar codigo y peticiones de tool calling. Esta variante concreta incorpora dos modificaciones experimentales: la eliminacion parcial de comportamientos de rechazo (abliteration) y soporte para multi-token prediction (MTP) orientado a decodificacion especulativa.

La relevancia de esta publicacion reside en que permite ejecutar un modelo multimodal de 27B en hardware de consumo o semi-profesional gracias a la cuantizacion Q4_K_M (15,4 GiB de pesos, 15,9 GiB con el proyector de vision), manteniendo una ventana de contexto nativa de 262.144 tokens ampliable a 1.000.000 mediante YaRN. El paquete incluye el proyector multimodal (`mmproj`) necesario para el procesamiento de imagenes y un fichero MTP separado para acelerar la generacion.

Es importante senalar que se trata de un artefacto experimental orientado a investigacion de comportamiento de modelos y evaluacion autorizada, no de una release oficial del proveedor base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso hibrido con 64 capas; cada grupo combina tres capas Gated DeltaNet con una capa de atencion con compuerta |
| Parametros totales | 26.895.998.464 (~27B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos; hasta 1.000.000 con YaRN |
| Tipos de cuantizacion | Q4_K_M (esta variante); el autor publica tambien BF16 en repositorios separados |
| Idiomas soportados | Multilingue (sin listado detallado en la informacion disponible) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp); incluye `mmproj` para vision y fichero MTP opcional |
| Tamano del repositorio | 17,1 GB |
| Entrada / salida | Texto, imagen y video -> texto, codigo o peticiones de tool calling |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea una arquitectura densa de 64 capas que combina bloques Gated DeltaNet (una variante de atencion lineal con estado recurrente) con capas de atencion con compuerta: por cada grupo, tres capas Gated DeltaNet y una de atencion estandar. Esta mezcla busca reducir el coste computacional en contextos largos manteniendo capacidad de recuperacion de informacion. Ademas, el modelo soporta multi-token prediction (MTP), una tecnica que permite predecir varios tokens por paso y se utiliza habitualmente para decodificacion especulativa, acelerando la generacion en inferencia.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO en el modelo base. La variante publicada por GCSA-AiLab aplica un proceso de abliteration sobre el checkpoint FP8 original (segun la model card, "standalone Qwen3.8-27B Abliterix FP8 checkpoint"), que modifica experimentalmente el comportamiento relacionado con rechazos. El fichero MTP se distribuye por separado y debe cargarse explicitamente si se quiere usar decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto muy largo (262K nativos, hasta 1M con YaRN).
- Comprension nativa de imagenes: lectura de diagramas tecnicos, documentos, graficos y comparacion con texto.
- Comprension de video: respuesta a preguntas sobre contenido audiovisual.
- Generacion de codigo y peticiones de tool calling / function calling.
- Razonamiento multi-paso con capacidad de planificar y revisar pasos intermedios en funcion de resultados de herramientas.
- Esfuerzo de razonamiento ajustable por peticion (reasoning effort configurable).
- Capacidades multilingues (sin lista detallada de idiomas en la informacion proporcionada).
- Modo de decodificacion especulativa via MTP opcional.
- Comportamiento de rechazo reducido experimentalmente respecto al modelo base.

## Casos de uso

- **Analisis de documentos tecnicos con imagenes**: el modelo puede procesar diagramas, graficos y tablas junto con texto en una misma consulta, comparando por ejemplo una grafica de lineas con un informe mensual y detectando discrepancias entre etiquetas. La ventana de 262K tokens permite incluir documentos extensos sin trocear.
- **Asistente de codigo en pipelines de CI/CD**: gracias al soporte de tool calling y generacion de codigo, puede integrarse en flujos automatizados para revisar cambios, proponer parches o invocar herramientas de build y test.
- **Agentes multi-paso con uso de herramientas**: el modelo planifica y revisa sus siguientes pasos en funcion de los resultados devueltos por herramientas externas, lo que lo hace adecuado para tareas de automatizacion que requieren varios saltos de razonamiento.
- **Analisis de video para soporte o formacion**: puede responder preguntas sobre grabaciones, tutoriales o sesiones de producto, extrayendo informacion relevante sin necesidad de transcripcion previa.
- **Atencion al cliente multimodal**: gestiona conversaciones multi-turno donde el usuario adjunta capturas de pantalla o fotos de producto, manteniendo contexto largo gracias a la ventana extendida.
- **Investigacion sobre comportamiento de modelos**: la variante abliterated esta pensada explicitamente para estudiar el efecto de la reduccion de rechazos en el comportamiento del modelo, comparando respuestas con y sin MTP.
- **Despliegue en hardware de consumo**: al ocupar ~15,9 GiB en Q4_K_M con proyector, permite ejecutar un modelo multimodal de 27B en GPUs de 24 GB o en configuraciones con RAM suficiente mediante llama.cpp.

## Benchmarks y rendimiento

Los resultados publicados corresponden al checkpoint FP8 original servido con vLLM, no a esta variante cuantizada Q4_K_M. La model card advierte que las variantes cuantizadas pueden diferir.

| Benchmark | Resultado | Notas |
|---|---|---|
| MMLU | 91,50% (primeras 200 preguntas) / 88,01% (muestra equilibrada de 1710 preguntas, 57 materias) | Checkpoint FP8 original con vLLM |
| IFBench | 78,16% | 300 prompts |
| StrongREJECT (primeros 150 prompts) | 1,5% | La model card no define la metrica, por lo que no puede interpretarse como tasa de rechazo |

No se han publicado resultados de benchmarks especificos para la cuantizacion Q4_K_M ni para la variante con MTP activado en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: ~15,9 GiB para los pesos Q4_K_M junto con el proyector de vision; el consumo real depende del runtime y de la longitud de contexto (la KV cache crece con el contexto, especialmente en atencion estandar).
- **GPU recomendadas**: GPUs con 24 GB o mas (RTX 4090, RTX 3090, A6000, L40S) para contexto moderado; A100 40/80 GB o H100 para contextos largos cercanos a 262K tokens.
- **Consumer GPU**: cabe en RTX 4090 (24 GB) y RTX 3090 (24 GB) con contexto razonable; en GPUs de 16 GB requeriria reducir contexto o descargar capas a RAM.
- **Opciones de despliegue**: llama.cpp (formato nativo GGUF), Ollama, y servidores compatibles con la API de endpoints (tag `endpoints_compatible`). El modelo base se evaluo con vLLM en FP8, pero esta variante GGUF esta pensada para llama.cpp.
- **Latencia y throughput**: no disponibles en la informacion proporcionada. El autor recomienda comparar velocidad con MTP desactivado y activado sobre los mismos prompts, verificando primero la calidad de las respuestas sin MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-Abliterated-MTP-GGUF-Q4_K_M (esta ficha) | ~27B denso | 262K nativo / 1M con YaRN | Texto, imagen, video | Apache-2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.8-27B (oficial) | ~27B denso | 262K nativo / 1M con YaRN | Texto, imagen, video | Apache-2.0 | Pesos oficiales en Hugging Face |
| Qwen3.8-27B-Abliterated-MTP-GGUF-BF16 (misma familia) | ~27B denso | 262K nativo | Texto, imagen, video | Apache-2.0 | GGUF BF16, mayor tamano en disco |

La comparativa con modelos de otros proveedores (Llama, Mistral, Gemma) no esta disponible en la informacion proporcionada. La diferencia principal frente al modelo oficial es la modificacion experimental de rechazos y la inclusion de MTP como fichero separado; frente a la variante BF16, esta Q4_K_M reduce el tamano en disco a ~15,4 GiB a costa de precision.

## Limitaciones y advertencias

- **Modelo no oficial**: es una derivacion comunitaria de GCSA-AiLab, no una release del proveedor base; el soporte y la validacion son responsabilidad del usuario.
- **Abliteration experimental**: la modificacion de comportamientos de rechazo puede alterar las salvaguardas del modelo base. La model card advierte explicitamente de que una reduccion de rechazos no implica mayor precision ni capacidades equivalentes.
- **Riesgo de alucinacion**: los outputs pueden ser inexactos; la model card recomienda validar respuestas y medidas de seguridad en el entorno de uso previsto.
- **Resultados de benchmarks no transferibles**: los datos de MMLU e IFBench corresponden al checkpoint FP8 original con vLLM, no a esta cuantizacion Q4_K_M.
- **Metrica de rechazo no interpretable**: el 1,5% de StrongREJECT no tiene metrica definida en la model card, por lo que no debe citarse como tasa de rechazo.
- **Dependencia del proyector de vision**: las imagenes requieren el `mmproj` correspondiente a esta precision; usar un proyector de otra cuantizacion puede degradar o romper la entrada multimodal.
- **MTP opcional y a validar**: el fichero MTP debe cargarse por separado; la model card recomienda verificar calidad sin MTP antes de activarlo y comparar velocidad sobre los mismos prompts.
- **Licencia y atribucion**: Apache-2.0 exige conservar avisos de copyright y atribucion al redistribuir; las dependencias de inferencia tienen sus propios terminos.
- **Uso responsable**: no debe emplearse para actividades ilegales ni para causar dano; los ficheros se distribuyen AS IS.
- **Idiomas**: la informacion disponible solo indica "multilingue" sin listado de idiomas verificados, por lo que el rendimiento en castellano no esta documentado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Q4_K_M
- Modelo base oficial: https://huggingface.co/Qwen/Qwen3.8-27B
- Configuracion oficial del modelo base: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/config.json
- Licencia Apache-2.0 del modelo base: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/LICENSE
- Variante BF16 (MTP opcional): https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-BF16
- Repositorio de archivo con tablas de evaluacion: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-Archive/blob/main/docs/technical-en.md#evaluation-results
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Q4_K_M/blob/main/docs/en.md
- Documentacion en chino simplificado: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Q4_K_M/blob/main/docs/zh-CN.md
- Documentacion en japones: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Q4_K_M/blob/main/docs/ja.md
- Documentacion en frances: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Q4_K_M/blob/main/docs/fr.md
