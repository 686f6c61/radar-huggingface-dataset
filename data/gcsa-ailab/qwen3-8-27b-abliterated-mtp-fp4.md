# GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-FP4

## Resumen

Qwen3.8-27B-Abliterated-MTP-FP4 es una version cuantizada en FP4 del modelo multimodal Qwen3.8-27B-Abliterated-MTP, publicada por GCSA-AiLab. Se trata de un derivado del modelo oficial Qwen/Qwen3.8-27B (27B parametros densos, arquitectura hibrida de 64 capas con Gated DeltaNet y atencion con compuertas) al que se ha aplicado una "abliteration" para reducir los rechazos en las respuestas, se le ha conservado el modulo de prediccion multi-token (MTP) para decodificacion especulativa y se le ha aplicado una cuantizacion FP4 con compressed-tensors.

El modelo procesa entradas de texto, imagen y video y genera texto, codigo o peticiones de tool calling, con una ventana de contexto nativa de 262.144 tokens ampliable hasta 1.000.000 mediante YaRN. Su relevancia radica en que empaqueta en un unico checkpoint (19,166 GiB) dos optimizaciones de despliegue poco habituales combinadas: cuantizacion de 4 bits (FP4) para reducir huella de memoria y MTP para acelerar la decodificacion en motores compatibles como vLLM.

El checkpoint esta etiquetado como apache-2.0 y se distribuye en formato safetensors para la libreria transformers, con soporte declarado de vLLM y compressed-tensors. No hay descargas ni likes registrados en el momento de la consulta, por lo que se trata de una publicacion muy reciente y sin validacion comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido denso: 64 capas, grupos de 3 capas Gated DeltaNet + 1 capa de atencion con compuertas; incluye modulo MTP (multi-token prediction) |
| Parametros totales | 27B (heredados del modelo base Qwen/Qwen3.8-27B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens nativos; hasta 1.000.000 con YaRN |
| Tipos de cuantizacion | FP4 (compressed-tensors); el repo incluye ademas shard `model-mtp-bf16.safetensors` en BF16 para el modulo MTP |
| Idiomas soportados | Multilingue (etiqueta `multilingual`; no se detalla la lista de idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors para FP4) |
| Tamano del repo | 20,6 GB (19,166 GiB segun la model card) |
| Modalidad | image-text-to-text (entrada de texto, imagen y video; salida de texto, codigo o tool calls) |
| Libreria / runtime | transformers; compatible con vLLM y endpoints |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea una arquitectura densa de 64 capas que alterna capas Gated DeltaNet (un mecanismo de atencion lineal recurrente) con capas de atencion con compuertas, en proporcion de tres a una. Esta combinacion busca reducir el coste computacional de la atencion a contextos largos manteniendo la capacidad de recuperacion de informacion del transformer clasico. Ademas, incorpora un modulo de prediccion multi-token (MTP) que permite decodificacion especulativa: el modelo predice varios tokens por paso y un verificador los valida, lo que acelera la generacion en runtimes que soportan esta tecnica.

La variante publicada por GCSA-AiLab aplica tres transformaciones sobre el modelo oficial: (1) abliteration, una modificacion de pesos orientada a reducir la tasa de rechazos; (2) preservacion del modulo MTP en BF16 junto al resto de pesos cuantizados; y (3) cuantizacion FP4 mediante compressed-tensors. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base utilizo RLHF o DPO, ya que la model card solo reproduce especificaciones del modelo upstream. Tampoco se detalla el procedimiento exacto de abliteration ni los datos empleados para ello.

## Capacidades

- Generacion de texto y razonamiento con esfuerzo de razonamiento ajustable por peticion.
- Comprension de imagenes y video: lectura de diagramas tecnicos, documentos y graficos, respuesta a preguntas sobre videos.
- Generacion de codigo y resolucion de problemas tecnicos.
- Tool calling y function calling: el modelo puede emitir peticiones de llamada a herramientas como salida.
- Planificacion multi-paso y revision de pasos intermedios a partir de resultados de herramientas (uso en agentes).
- Capacidades multilingues (etiqueta `multilingual`; sin lista detallada de idiomas).
- Decodificacion especulativa mediante el modulo MTP incluido en el repo.
- Cuantizacion FP4 para despliegue con menor huella de memoria.
- Modo de razonamiento ajustable (reasoning effort) heredado del modelo base.

## Casos de uso

- Analisis de documentos tecnicos con imagenes: el modelo puede recibir paginas escaneadas, diagramas de arquitectura o graficos y responder preguntas sobre ellos combinando vision y contexto largo (262.144 tokens), adecuado para revision de informes extensos con figuras intercaladas.
- Atencion al cliente multimodal: gestion de conversaciones multi-turno donde el usuario envia capturas de pantalla o fotos de productos; la ventana de contexto larga permite mantener historial extenso y el tool calling posibilita consultar sistemas internos.
- Generacion de codigo en pipelines de desarrollo: el soporte de tool calling y la salida de codigo permiten integrar el modelo en flujos de CI/CD para revision de cambios, generacion de tests o correccion de errores a partir de logs y capturas.
- Agentes autonomos multi-paso: la capacidad de planificar y revisar pasos segun resultados de herramientas, junto con el modo de razonamiento ajustable, lo hace util para tareas que requieren descomposicion y verificacion intermedia.
- Analisis de video para extraccion de informacion: resumen de contenido de videos, deteccion de eventos o respuesta a preguntas sobre secuencias, aprovechando la entrada de video nativa.
- Despliegue en entornos con VRAM limitada: la cuantizacion FP4 reduce el peso en memoria respecto a BF16, permitiendo servir un modelo de 27B en GPUs de gama alta de consumo o en una unica GPU profesional de menor capacidad, con vLLM como runtime recomendado.
- Aceleracion de inferencia con decodificacion especulativa: en escenarios de generacion larga (resumenes, codigo extenso), activar el modulo MTP puede aumentar el throughput en runtimes compatibles, comparando primero la calidad con MTP desactivado.
- Evaluacion de robustez y filtrado de rechazos: la variante abliterated resulta relevante para investigacion sobre tasas de rechazo y comportamiento en prompts sensibles, siempre con las cautelas de seguridad correspondientes.

## Benchmarks y rendimiento

Los datos disponibles corresponden a una version previa del modelo (checkpoint Abliterix FP8 servido con vLLM), no al checkpoint FP4 publicado aqui. La model card advierte que las variantes cuantizadas pueden diferir.

| Benchmark | Resultado | Notas |
|---|---|---|
| MMLU | 91,50% (primeras 200 preguntas) / 88,01% (muestra equilibrada de 1710 preguntas, 57 materias) | Version Abliterix FP8 con vLLM |
| IFBench | 78,16% | 300 prompts |
| StrongREJECT (primeros 150 prompts) | 1,5% | La model card indica que la metrica no esta definida y no puede interpretarse como tasa de rechazo |

No se han publicado resultados de benchmarks especificos para el checkpoint FP4 en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 19,166 GiB en disco; la memoria en ejecucion depende del runtime y de la longitud de contexto. Como referencia orientativa, un modelo de 27B en FP4 requiere aproximadamente 14-16 GB solo para pesos, mas cache KV y overhead del runtime; no se proporciona una cifra oficial.
- GPU recomendadas: no se especifican en la model card. Por el formato FP4 y el soporte de compressed-tensors, se orienta a GPUs con soporte de tipos de 4 bits en vLLM (series Hopper/Blackwell como H100 o B200, y GPUs Ada como RTX 4090 con kernels compatibles). No hay confirmacion oficial de compatibilidad con GPUs consumer.
- Cabe en GPU consumer: no confirmado. El tamano de pesos (~19 GiB en disco) sugiere que podria caber en GPUs de 24 GB con contexto corto, pero no hay datos oficiales.
- Opciones de despliegue: vLLM (soporte declarado de `qwen3_5` y FP4 con compressed-tensors); transformers. No se menciona soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card recomienda verificar las respuestas con MTP desactivado y despues comparar la velocidad de generacion con MTP activado sobre los mismos prompts.
- Nota de despliegue: es obligatorio mantener `model-mtp-bf16.safetensors` junto al resto de shards, ya que el indice de pesos lo referencia aunque la decodificacion especulativa este desactivada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-Abliterated-MTP-FP4 (este) | 27B densos, FP4 | 262.144 (1M con YaRN) | Texto, imagen, video | apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.8-27B (base oficial) | 27B densos | 262.144 (1M con YaRN) | Texto, imagen, video | apache-2.0 | Hugging Face (modelo oficial) |
| GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP | 27B densos, BF16 | 262.144 (1M con YaRN) | Texto, imagen, video | apache-2.0 | Hugging Face (version previa del mismo autor) |
| GCSA-AiLab Qwen3.8-27B-Abliterix FP8 | 27B densos, FP8 | 262.144 (1M con YaRN) | Texto, imagen, video | apache-2.0 | Referenciado en la model card |

No se dispone de datos comparativos de rendimiento frente a otros modelos de la misma categoria (por ejemplo, Llama o Mistral de tamano similar) en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration modifica el comportamiento de rechazo del modelo; esto puede reducir salvaguardas de seguridad y aumentar la probabilidad de respuestas inapropiadas o daninas. Debe evaluarse antes de cualquier uso en produccion.
- La metrica de rechazos reportada (1,5% en StrongREJECT) no esta definida en la model card y no puede interpretarse como tasa de rechazo fiable.
- Los benchmarks disponibles corresponden a una version FP8 previa, no al checkpoint FP4; el rendimiento de esta cuantizacion puede diferir.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no cuantificado en la informacion disponible.
- La cuantizacion FP4 puede degradar la precision respecto a BF16/FP8, especialmente en tareas de razonamiento o vision; no hay evaluacion especifica.
- El modulo MTP esta en BF16 mientras el resto esta en FP4; es necesario conservar el shard BF16 aunque no se use decodificacion especulativa.
- La compatibilidad de runtime esta limitada a los que soportan `qwen3_5` y FP4 con compressed-tensors (vLLM); otros runtimes como llama.cpp u Ollama no estan confirmados.
- No se detalla la lista de idiomas soportados ni el comportamiento en castellano.
- La licencia apache-2.0 permite uso comercial, pero el modelo base y la modificacion de abliteration no incluyen garantias ni evaluaciones de seguridad.
- Modelo sin validacion comunitaria (0 descargas, 0 likes) en el momento de la consulta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-FP4
- Modelo base oficial: https://huggingface.co/Qwen/Qwen3.8-27B
- Configuracion oficial del modelo base: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/config.json
- Version previa Abliterated-MTP: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP
- Tablas de evaluacion originales: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP/blob/main/docs/technical-en.md#evaluation-results
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-FP4/blob/main/docs/en.md
- Documentacion en chino simplificado: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-FP4/blob/main/docs/zh-CN.md
- Documentacion en chino tradicional: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-FP4/blob/main/docs/zh-TW.md
- Documentacion en japones: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-FP4/blob/main/docs/ja.md
- Documentacion en coreano: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-FP4/blob/main/docs/ko.md
- Documentacion en frances: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-FP4/blob/main/docs/fr.md
- Documentacion en portugues: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-FP4/blob/main/docs/pt.md
- Licencia apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Arbol de archivos de la version fuente: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP/tree/345bd51107dd315930df1c350d3aae71830fe323/FP4
