# mradermacher/FlashModel-Qwen-3.6-35B-A3B-Maxed-i1-GGUF

## Resumen
FlashModel-Qwen-3.6-35B-A3B-Maxed-i1-GGUF es una cuantizacion en formato GGUF, generada con imatrix, del modelo FlashModel-Qwen-3.6-35B-A3B-Maxed, un fine-tuning publicado por flashback2k sobre la base Qwen3.6-35B-A3B. El trabajo de cuantizacion lo firma mradermacher, autor habitual de versiones GGUF de modelos abiertos, y ofrece un abanico de 23 cuantizaciones que van desde i1-Q2_K (13,3 GB) hasta i1-Q6_K (29,3 GB), ademas del fichero imatrix empleado para generarlas.

El modelo subyacente es un transformer de tipo Mixture-of-Experts (MoE) con 35.505.251.456 parametros totales y 3B de parametros activos, segun la nomenclatura A3B de su nombre. Esta orientado a razonamiento, tool calling, uso agentico y generacion de codigo, con soporte bilingue declarado en ingles y ruso, y se distribuye bajo licencia Apache 2.0. La model card lo describe como modelo de vision, si bien los ficheros mmproj no se incluyen en este repositorio sino en el repositorio de cuantizaciones estaticas del mismo autor.

La relevancia practica de esta publicacion es que permite ejecutar un MoE de 35B en hardware de consumo: al activar solo 3B de parametros por token, las cuantizaciones de 4 bits (en torno a 20,5-21,8 GB) caben en GPU con 24 GB de VRAM y las de 2-3 bits permiten incluso despliegues con menos memoria a costa de calidad. El fine-tuning incorpora datos de matematicas (OpenR1-Math-220k), razonamiento (s1K-1.1), function calling (Hermes y Glaive) y conversacion (OASST2).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), familia Qwen3.6 / qwen3_5_moe |
| Parametros totales | 35.505.251.456 |
| Parametros activos | 3B (aproximado, segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-Q2_K, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (mas fichero imatrix); versiones estaticas en repositorio aparte |
| Idiomas soportados | en, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); el modelo base en safetensors |
| Tamano del repositorio | 279,2 GB (incluye todas las cuantizaciones) |
| Cuantizacion mas pequena / mas grande | 13,3 GB (i1-Q2_K) / 29,3 GB (i1-Q6_K) |

## Arquitectura y entrenamiento
El modelo base es un transformer con capas Mixture-of-Experts de la familia Qwen3.6, con 35.505 millones de parametros totales y aproximadamente 3B activos por token, lo que reduce el coste computacional de inferencia frente a un denso del mismo tamano. La etiqueta mtp en la model card sugiere soporte de multi-token prediction, tecnica que permite decodificar varios tokens por paso y acelera la generacion. La model card tambien lo describe como modelo de vision, aunque los pesos multimodales (mmproj) no se distribuyen en este repositorio.

El fine-tuning de flashback2k se apoya en cinco conjuntos de datos: OpenR1-Math-220k para matematicas y razonamiento paso a paso, s1K-1.1 para razonamiento conciso, hermes-function-calling-v1 y glaive-function-calling-v2 para tool calling, y OASST2 para conversacion general. No se especifican en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO. Las cuantizaciones de este repositorio se han generado con imatrix (matriz de importancia) para mejorar la fidelidad de los pesos a bajos bits.

## Capacidades
- Generacion de texto conversacional multi-turno en ingles y ruso.
- Razonamiento explicito, con soporte de modo thinking mediante etiquetas think.
- Razonamiento matematico, reforzado por el entrenamiento con OpenR1-Math-220k y s1K-1.1.
- Generacion y asistencia de codigo, segun la etiqueta coding de la model card.
- Tool calling y function calling, con entrenamiento especifico en Hermes y Glaive.
- Uso agentico y razonamiento multi-paso (etiqueta agentic).
- Capacidades de vision declaradas por el autor, con ficheros mmproj en el repositorio de cuantizaciones estaticas.
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- Decodificacion multi-token prediction (mtp) para acelerar la inferencia.

## Casos de uso
- Asistente de codigo en local: con una cuantizacion i1-Q4_K_M (21,8 GB) el modelo cabe en una RTX 4090 y puede autocompletar, explicar y refactorizar codigo sin enviar el codigo a la nube, lo que resulta adecuado para entornos con requisitos de confidencialidad.
- Agente con tool calling: el entrenamiento en Hermes y Glaive permite integrarlo en pipelines donde el modelo decide que funcion invocar (busqueda, calculo, APIs internas) y encadena varios pasos; su naturaleza MoE mantiene baja la latencia por token pese a los 35B totales.
- Razonamiento matematico y analisis: util para resolver problemas paso a paso en entornos educativos o de investigacion, con la posibilidad de activar el modo thinking para tareas que requieren cadenas de razonamiento largas.
- Atencion al cliente bilingue ingles-ruso: el modelo puede gestionar conversaciones multi-turno en ambos idiomas; conviene verificar la longitud de contexto real antes de desplegarlo con historiales largos, ya que no esta publicada.
- Despliegue en estaciones de trabajo sin GPU de datacenter: las cuantizaciones i1-Q2_K (13,3 GB) e i1-IQ3_S (15,7 GB) permiten ejecutar el modelo en GPU de 16 GB o en configuraciones CPU+GPU con llama.cpp u Ollama.
- Prototipado de agentes de investigacion: la combinacion de razonamiento, codigo y function calling lo hace apto para construir agentes que consulten herramientas y sinteticen resultados en un entorno controlado.
- Procesamiento de documentos con vision (si se anade el mmproj): al ser un modelo multimodal declarado, puede emplearse para extraer informacion de imagenes o capturas, siempre que se descargue el fichero mmproj del repositorio estatico.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada segun cuantizacion: i1-Q2_K ~13,3 GB; i1-IQ3_S ~15,7 GB; i1-IQ4_XS ~19,3 GB; i1-Q4_K_S ~20,5 GB; i1-Q4_K_M ~21,8 GB; i1-Q5_K_M ~25,4 GB; i1-Q6_K ~29,3 GB. Hay que sumar el espacio para el contexto KV cache.
- GPU recomendadas: RTX 4090 (24 GB) para cuantizaciones de 4 bits; RTX 3090 (24 GB) equivalente; A100 40/80 GB y H100 para las cuantizaciones de 5-6 bits y contextos largos; GPU de 16 GB (RTX 4060 Ti, RTX 4080) para IQ3_S o Q3_K.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con Q4_K_M y en GPUs de 16 GB con cuantizaciones de 3 bits; las de 2 bits permiten incluso configuraciones con 12-16 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; el modelo base en safetensors puede servirse con vLLM o TGI, aunque este repositorio solo contiene GGUF.
- Latencia y throughput: no disponibles; al tratarse de un MoE con 3B activos, el throughput por token deberia ser notablemente superior al de un denso de 35B, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| FlashModel-Qwen-3.6-35B-A3B-Maxed (este) | 35,5B | ~3B | no disponible | Apache 2.0 | GGUF (i1) |
| Qwen3.6-35B-A3B (base) | 35,5B | ~3B | no disponible | Apache 2.0 | safetensors |
| Cuantizaciones estaticas del mismo modelo | 35,5B | ~3B | no disponible | Apache 2.0 | GGUF |

No se dispone de datos de rendimiento comparativo con otras alternativas en la informacion proporcionada.

## Limitaciones y advertencias
- Solo se declaran idiomas ingles y ruso; el rendimiento en castellano no esta verificado y podria degradarse.
- No se publica la longitud de contexto, dato critico para planificar despliegues con historiales largos o RAG.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente en matematicas y en llamadas a funciones con argumentos inventados.
- Las cuantizaciones de 2 y 3 bits (Q2_K, IQ3_XXS, Q3_K_S) degradan la calidad; para produccion se recomienda Q4_K_M o superior.
- El modelo es un fine-tuning de terceros sobre Qwen3.6; no hay benchmarks publicados que validen las mejoras frente al base.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base Qwen3.6-35B-A3B enlazada en la model card.
- Los ficheros mmproj para vision no estan en este repositorio; hay que descargarlos del repositorio de cuantizaciones estaticas.
- El repositorio ocupa 279,2 GB, por lo que conviene descargar solo la cuantizacion necesaria mediante descarga selectiva de ficheros.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/mradermacher/FlashModel-Qwen-3.6-35B-A3B-Maxed-i1-GGUF
- Modelo base: https://huggingface.co/flashback2k/FlashModel-Qwen-3.6-35B-A3B-Maxed
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/FlashModel-Qwen-3.6-35B-A3B-Maxed-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#FlashModel-Qwen-3.6-35B-A3B-Maxed-i1-GGUF
- Licencia del modelo base Qwen3.6: https://huggingface.co/Qwen/Qwen3.6-35B-A3B/blob/main/LICENSE
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
