# mradermacher/Qwen2.5-72B-Instruct-abliterated-h-novel-GGUF

## Resumen

`mradermacher/Qwen2.5-72B-Instruct-abliterated-h-novel-GGUF` es un repositorio de cuantizaciones estáticas en formato GGUF del modelo `cs2764/Qwen2.5-72B-Instruct-abliterated-h-novel`, derivado a su vez de Qwen2.5-72B-Instruct de Alibaba. Publicado por mradermacher (nethype GmbH) el 4 de abril de 2025, recoge 72.706.203.648 parámetros en pesos completos y un tamaño total de repositorio de 520,4 GB repartidos entre once variantes de cuantización.

El valor del repositorio no reside en el algoritmo sino en la distribucion: permite ejecutar un transformer denso de 72 B en GPUs de consumo o servidores modestos mediante llama.cpp y ecosistemas compatibles, reduciendo el peso de ~145 GB en bf16 a entre 29,9 GB (Q2_K) y 77,4 GB (Q8_0). La variante "abliterated" del modelo base trata de suprimir los mecanismos de rechazo del modelo original, y el sufijo "h-novel" indica un ajuste derivado del trabajo del autor cs2764.

Es relevante ahora porque es una de las pocas rutas practicas para inferencia local de un modelo de 72 B en ingles con cuantizaciones K-quant calibradas mediante imatrix (disponibles en el repositorio hermano `i1-GGUF`), ampliamente soportadas por Ollama, llama.cpp y LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen2.5-72B-Instruct, segun el nombre del modelo base) |
| Parametros totales | 72.706.203.648 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; imatrix/i-quants en el repo `i1-GGUF` |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible en la informacion proporcionada |
| Formato de pesos | GGUF (multiparte en Q5_K_S, Q5_K_M, Q6_K y Q8_0); el modelo base original se distribuye en safetensors |

Tamano por cuantizacion segun la model card: Q2_K 29,9 GB; Q3_K_S 34,6 GB; Q3_K_M 37,8 GB (marcado como "lower quality"); Q3_K_L 39,6 GB; IQ4_XS 40,3 GB; Q4_K_S 44,0 GB ("fast, recommended"); Q4_K_M 47,5 GB ("fast, recommended"); Q5_K_S 51,5 GB; Q5_K_M 54,5 GB; Q6_K 64,4 GB; Q8_0 77,4 GB.

## Arquitectura y entrenamiento

El modelo subyacente pertenece a la familia Qwen2.5, una arquitectura transformer densa de 72 B de parametros con tokenizer multilingue base, distribuida por Alibaba bajo los nombres Qwen2.5-72B y Qwen2.5-72B-Instruct. Esta ficha no contiene informacion sobre la longitud de contexto, el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion (RLHF, DPO) usados en el modelo original: no disponible.

El repositorio documentado aplica dos transformaciones consecutivas sobre el modelo original: primero una modificacion "abliterated" realizada por el autor cs2764 junto con un ajuste adicional del tipo "h-novel", y despues la cuantizacion estatica a GGUF por mradermacher. La cuantizacion se realizo con `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`, es decir, conversiones desde el checkpoint de Hugging Face con cuantizacion de tensores de salida y vocabulario incluida. Las versiones con calibracion imatrix (denominadas i1) se publican en un repositorio separado y suelen ofrecer menos perdida de perplejidad a igual numero de bits, segun recomienda el propio autor.

## Capacidades

- Generacion de texto en ingles en formato conversacional (tag `conversational`), con soporte de conversaciones multi-turno.
- Razonamiento y resolucion de problemas de dominio general, heredados de Qwen2.5-72B-Instruct.
- Generacion de codigo y matematicas: no se documenta de forma especifica en la model card, pero es capacidad esperable del modelo base; no disponible como dato confirmado.
- Function calling y tool calling: no documentado en la informacion disponible.
- Soporte para agentes y razonamiento multi-paso: no documentado en la informacion disponible.
- Capacidades multilingues: limitadas al marcado `en` (ingles) en las etiquetas del repositorio.
- Capacidades especiales: el prefijo "abliterated" implica la supresion de mecanismos de rechazo del modelo original; no hay documentacion tecnica sobre el alcance de dicha modificacion en el material proporcionado.
- Compatibilidad de endpoints: la etiqueta `endpoints_compatible` indica que puede servirse mediante la infraestructura de endpoints de Hugging Face.

## Casos de uso

- Inferencia local de un modelo de 72 B en un solo servidor: con la variante Q4_K_M (47,5 GB) o IQ4_XS (40,3 GB) puede ejecutarse en una GPU de 48 GB o repartirse entre dos GPUs de 24 GB con llama.cpp, sin depender de APIs externas ni enviar datos a terceros.
- Prototipado de aplicaciones conversacionales en ingles: el modelo esta marcado como `conversational` y mantiene el formato chat de Qwen2.5-Instruct, por lo que puede integrarse en LM Studio u Ollama para evaluar calidad de respuesta antes de comprometerse con una plataforma de produccion.
- Investigacion sobre alineacion y seguridad: las variantes "abliterated" permiten estudiar el comportamiento de un modelo con baja tasa de rechazo en dominios sensibles, y comparar con Qwen2.5-72B-Instruct sin modificar para medir el efecto de la operacion en utilidad, veracidad y sesgo.
- Fine-tuning experimental de bajo coste con LoRA sobre un modelo local: al disponer del repo en GGUF y del modelo base en safetensors, equipos pequeños pueden combinar evaluacion cuantizada con efectos de ajuste adicional sin mantener dos infraestructuras distintas.
- Generacion de texto largo en ingles en pipelines por lotes: cargando Q8_0 (77,4 GB) en un nodo con 2x H100 o A100 se obtiene la mejor calidad del repositorio para tareas de redaccion, resumen y clasificacion masiva sin latencia de red.
- Servicio de pruebas de concepto en un entorno aislado: al ser un modelo de pesos abiertos y descarga directa, encaja en demostraciones en laboratorios con requisitos de confidencialidad, siempre que se respete la licencia.
- Validacion de pipelines de cuantizacion: este repositorio sirve como caso de estudio para medir el impacto de Q2_K frente a Q8_0 en un transformer denso de 72 B antes de cuantizar modelos propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni evaluaciones de perplejidad para las cuantizaciones. Solo se aportan avisos cualitativos del autor (Q3_K_M marcado como "lower quality", Q6_K como "very good quality", Q4_K_S y Q4_K_M como "fast, recommended", Q8_0 como "fast, best quality") y una referencia externa a un grafico comparativo de tipos de cuantizacion de ikawrakow y a las notas de Artefact2.

## Requisitos de hardware

- VRAM estimada para inferencia, sumando el peso GGUF y el cache KV: Q2_K ~30 GB; Q3_K_S ~35 GB; IQ4_XS ~40 GB; Q4_K_S ~44 GB; Q4_K_M ~48 GB; Q5_K_M ~55 GB; Q6_K ~65 GB; Q8_0 ~78 GB. El cache KV depende de la longitud de contexto, dato no disponible.
- GPU recomendadas: A100 80 GB o H100 80 GB para Q6_K y Q8_0; A100 40 GB para Q4_K_M; dos RTX 4090 (48 GB en total) para Q3_K_L, IQ4_XS o Q4_K_S en configuracion multi-GPU con llama.cpp; una RTX 4090 de 24 GB solo admite las cuantizaciones mas bajas si se combina con offload a CPU, lo que penaliza el throughput.
- Cabe en GPU de consumo: si, repartiendo capas entre dos RTX 4090 o 3090 y eligiendo Q4_K_S o Q4_K_M; en una unica GPU de consumo, solo Q2_K con tecnicas de offload parcial.
- Opciones de despliegue: llama.cpp (referencia directa de la model card), Ollama y LM Studio para GGUF, y servidores compatibles con archivos GGUF multiparte (Atencion: Q5_K_S, Q5_K_M, Q6_K y Q8_0 requieren concatenar las dos partes). vLLM y TGI no importan GGUF de forma nativa: harian falta los safetensors del modelo base.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| mradermacher/Qwen2.5-72B-Instruct-abliterated-h-novel-GGUF | 72,7 B | no disponible | GGUF (Q2_K–Q8_0) | no disponible | Este repositorio |
| cs2764/Qwen2.5-72B-Instruct-abliterated-h-novel | 72,7 B | no disponible | safetensors (HF) | no disponible | Modelo base en HF del que proceden las cuantizaciones |
| mradermacher/Qwen2.5-72B-Instruct-abliterated-h-novel-i1-GGUF | 72,7 B | no disponible | GGUF imatrix | no disponible | Variantes calibradas con imatrix, recomendadas por el autor |
| Qwen2.5-72B-Instruct (Alibaba) | 72,7 B | no disponible en esta ficha | safetensors, GGUF de terceros | Qwen License (segun familia Qwen2.5) | Modelo original sin ablitar; comportamiento de rechazo estandar |
| Qwen2.5-32B-Instruct | 32 B | no disponible en esta ficha | safetensors, GGUF de terceros | Qwen License | Alternativa de menor tamano para GPUs de 24 GB en Q4_K_M |

No se han encontrado datos de rendimiento comparativo en la informacion disponible que permitan situar la variante abliterated frente al modelo original.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en el repositorio. La modificacion "abliterated" puede alterar el comportamiento del modelo en dominios sensibles y no hay evaluaciones publicadas de sesgo o toxicidad.
- Riesgo de alucinacion: no se han publicado metricas de fidelidad; la cuantizacion a baja precision (Q2_K, Q3_K) incrementa tipicamente las alucinaciones frente a Q8_0.
- Contexto e idioma: el repositorio solo declara ingles (`en`); el tratamiento del castellano no esta garantizado. La longitud de contexto no se especifica en la informacion disponible.
- Licencia: no disponible; la licencia del modelo base Qwen2.5-72B-Instruct es Qwen License con restricciones para ciertos usos comerciales, por lo que el uso en produccion exige verificar los terminos del modelo original y del derivado.
- Cuantizaciones de baja calidad: el propio autor marca Q3_K_M como "lower quality"; para tareas donde la precision importe, usar Q4_K_M, Q6_K o Q8_0.
- Archivos multiparte: Q5_K_S, Q5_K_M, Q6_K y Q8_0 se entregan en dos partes que hay que concatenar antes de usarlos.
- Trazabilidad limitada: el repositorio no documenta los datos, el metodo ni la evaluacion del ajuste "h-novel" ni de la abliteracion de cs2764, lo que dificulta auditar riesgos antes de un despliegue.
- Uso en produccion: el estado de rechazo reducido del modelo puede hacerlo inadecuado para aplicaciones con requisitos regulatorios o de moderacion de contenido; conviene anadir filtros externos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen2.5-72B-Instruct-abliterated-h-novel-GGUF
- Modelo base: https://huggingface.co/cs2764/Qwen2.5-72B-Instruct-abliterated-h-novel
- Variantes imatrix: https://huggingface.co/mradermacher/Qwen2.5-72B-Instruct-abliterated-h-novel-i1-GGUF
- Vista general de descargas del autor: https://hf.tst.eu/model#Qwen2.5-72B-Instruct-abliterated-h-novel-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafico comparativo de cuantizacion: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Agradecimiento corporativo: https://www.nethype.de/
