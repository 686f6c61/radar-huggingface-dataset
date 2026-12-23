# mradermacher/Weird-Small-1.6-3.2-24B-Abliterated-v1-bf16-GGUF

## Resumen

Weird-Small-1.6-3.2-24B-Abliterated-v1-bf16-GGUF es un conjunto de cuantizaciones GGUF publicadas por mradermacher sobre el modelo Yrkelia/Weird-Small-1.6-3.2-24B-Abliterated-v1-bf16. El modelo original es un merge de aproximadamente 23,57 mil millones de parametros (bf16) generado con mergekit, orientado a uso conversacional. El repositorio contiene únicamente ficheros GGUF en varias precisiones estáticas (de Q2_K a Q8_0), destinados a su ejecución con herramientas de inferencia local compatibles con GGUF.

La relevancia de esta publicación radica en que permite ejecutar un modelo de ~24B en hardware de consumo o semiprofesional mediante cuantización, sin depender del checkpoint bf16 original. Las cuantizaciones Q4_K_S y Q4_K_M (13,6 GB y 14,4 GB) son las opciones que el autor recomienda por equilibrio entre tamaño y velocidad. El modelo no declara licencia, benchmarks ni una longitud de contexto definida en la información disponible, por lo que su evaluación productiva requiere pruebas adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (merge de modelos generado con mergekit; detalles de arquitectura no disponibles) |
| Parametros totales | 23.572.403.200 |
| Parametros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | GGUF (repositorio comprimido en cuantizaciones estáticas); el modelo base se distribuye en bf16 |

## Arquitectura y entrenamiento

El modelo base es un merge producido con mergekit a partir de otros modelos; el repositorio de Yrkelia/Weird-Small-1.6-3.2-24B-Abliterated-v1-bf16 indica esta procedencia mediante la etiqueta `merge`. El nombre sugiere una combinación de modelos de 1.6B y 3.2B con "abliteration" (eliminación de mecanismos de rechazo), pero no hay documentación disponible que confirme metodología, pesos o datos de entrenamiento. No se dispone de información sobre número de tokens de entrenamiento, composición del dataset, ni si hubo RLHF, DPO u otras fases de ajuste.

La contribución de mradermacher consiste en la cuantización estática a GGUF de dicho checkpoint. El proceso se aplica a tensores de un único modelo (output_tensor_quantised: 1) y se generan once variantes en diferentes precisiones, incluyendo quants IQ (IQ4_XS). El autor también publica una versión aparte con cuantizaciones ponderadas/imatrix (`-i1-GGUF`), que suele ofrecer mejor calidad por bit para un mismo tamaño.

## Capacidades

- Generacion de texto conversacional en ingles, dado que la model card original declara el modelo como conversacional y la libreria de uso es transformers.
- No hay evidencia documentada de razonamiento matemático avanzado, generación de código, visión, audio o tool calling.
- Multilingüe: no; el idioma declarado es únicamente inglés.
- No se documenta soporte específico de agentes, function calling ni cadenas de razonamiento multi-paso.
- Capacidades "abliterated": por el nombre del checkpoint original podría experimentarse con menor rechazo en ciertos temas, pero no hay documentación que lo confirme ni mida.
- Ejecutable en pipelines estándar de GGUF (llama.cpp, Ollama, etc.) gracias al formato.

## Casos de uso

- Desarrollo y pruebas de prompt en inglés en máquinas personales: usar los quants Q4_K_M (14,4 GB) o Q4_K_S (13,6 GB) con llama.cpp permite ejecutar un modelo de ~24B en una GPU de 16-24 GB de VRAM o incluso en CPU con 32 GB de RAM, adecuado para experimentar con un merge conversacional.
- Prototipado de chat conversacional en inglés: con el quant Q6_K (19,4 GB) en una RTX 4090 o A6000 se obtiene calidad alta para pruebas de diálogo sin desplegar el checkpoint bf16.
- Evaluación comparativa de merges: las distintas cuantizaciones permiten medir el impacto de la compresión (Q2_K a Q8_0) sobre la calidad conversacional del merge original, lo que resulta útil para quienes investigan técnicas de merge.
- Despliegue en entornos sin conexión: el formato GGUF y la disponibilidad de quants ligeros (Q2_K, 9,0 GB) facilitan el uso en entornos air-gapped con una sola GPU consumer.
- Integración en aplicaciones de rol o escritura creativa en inglés: el modelo base es conversacional y su naturaleza "abliterated" puede encajar en escenarios donde se busca menor censura, si bien hay que validar el comportamiento real porque no hay datos de seguridad.
- Experimentación académica con mergekit: sirve como referencia práctica para estudiar cómo se comportan modelos fusionados de ~24B cuando se cuantizan a distintos niveles, empleando los quants como material reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No hay cifras de MMLU, HumanEval, GSM8K ni de otras evaluaciones en la信息资源 proporcionada. Tampoco se reportan mediciones de perplejidad para las distintas cuantizaciones; el autor enlaza una gráfica externa de ikawrakow sobre calidad relativa de quants, pero no aporta valores para este modelo concreto.

## Requisitos de hardware

- Q2_K (9,0 GB): inferencia viable en GPU de 12 GB (RTX 3060 12 GB, RTX 4070) o en CPU con 16 GB de RAM.
- Q4_K_S / Q4_K_M (13,6 / 14,4 GB): cabe en GPU de 16-24 GB; RTX 4080, RTX 4090, A10G, L4 o similar. También en CPU con 32 GB de RAM.
- Q5_K_S / Q5_K_M (16,4 / 16,9 GB): requiere GPU de ~24 GB o CPU con suficiente RAM; en RTX 4090 puede necesitar offloading parcial por overhead de contexto.
- Q6_K (19,4 GB) y Q8_0 (25,2 GB): recomendables en A100 40 GB, H100 o configuraciones con dos GPUs de 24 GB; Q8_0 no cabe en una RTX 4090 de 24 GB con contexto largo.
- Opciones de despliegue: llama.cpp, Ollama, kobold.cpp y cualquier runtime compatible con GGUF; también podría usarse Transformers para el checkpoint bf16 original, aunque este repositorio solo proporciona GGUF.
- Latencia y throughput: no disponibles; dependen del hardware y del quant. Como referencia general, un modelo de ~24B en Q4_K_M en una RTX 4090 suele producir decenas de tokens por segundo, pero no hay datos específicos del autor.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni datos de rendimiento para comparar.

## Limitaciones y advertencias

- Licencia no declarada: no queda claro bajo qué términos puede usarse el modelo y su cuantización; no es recomendable su uso comercial sin aclaración previa con el autor del modelo base.
- Modelo derivado de un merge y etiquetado como "abliterated": puede presentar menor adherencia a salvaguardas, comportamientos sesgados o respuestas inadecuadas; no hay documentación de seguridad.
- Solo inglés: la información no respalda uso en castellano ni otros idiomas.
- Sin benchmarks: no se puede garantizar calidad frente a alternativas de ~24B ampliamente evaluadas.
- Longitud de contexto desconocida: dificulta planificar aplicaciones de contexto largo.
- Riesgo de alucinación inherente a modelos conversacionales sin evaluación; las cuantizaciones Q2_K y Q3 pueden degradar calidad significativamente.
- El repositorio ocupa 161,4 GB por alojar once variantes; descargar selectivamente el quant deseado.
- El autor recomienda Q4_K_S y Q4_K_M como opciones "fast, recommended", lo que refleja que las variantes de menor precisión son un compromiso.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Weird-Small-1.6-3.2-24B-Abliterated-v1-bf16-GGUF
- Modelo base (bf16): https://huggingface.co/Yrkelia/Weird-Small-1.6-3.2-24B-Abliterated-v1-bf16
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/Weird-Small-1.6-3.2-24B-Abliterated-v1-bf16-i1-GGUF
- Página resumen del autor: https://hf.tst.eu/model#Weird-Small-1.6-3.2-24B-Abliterated-v1-bf16-GGUF
- Guía de uso de GGUF (TheBloke, referencia): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Respuestas a peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
- Gráfica de calidad de quants (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del autor: https://www.nethype.de/
