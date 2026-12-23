# hletrd/Ling-3.2-flash-Uncensored-NVFP4

## Resumen

Ling-3.2-flash-Uncensored-NVFP4 es una cuantizacion en formato NVFP4 (FP4 E2M1 con escalas FP8 E4M3 por bloques de 16) del modelo hletrd/Ling-3.2-flash-Uncensored, publicada por el usuario hletrd en Hugging Face. Se trata de un modelo de tipo Mixture-of-Experts (MoE) multimodal con arquitectura `bailing_moe_v3_vl`, orientado a generacion de texto e imagen-texto-a-texto, distribuido en 71 shards que suman 346,44 GB en el repositorio. La cuantizacion afecta exclusivamente a las 105.984 proyecciones de expertos MoE enrutados (capas 4 a 71 y la capa MTP 72), mientras que la atencion, las capas 0 a 3, los expertos compartidos, los embeddings, el `lm_head` y 333 tensores de vision permanecen en BF16.

El modelo es una variante "abliterated" y "uncensored" del modelo base, es decir, con las direcciones de rechazo eliminadas mediante tecnicas de abliteracion, lo que reduce drasticamente las negativas a peticiones sensibles. La relevancia de esta ficha radica en que combina tres elementos poco habituales: cuantizacion NVFP4 optimizada para vLLM y SGLang, arquitectura MoE multimodal con vision, y una licencia MIT permisiva. No obstante, el modelo tiene un uso muy reducido (101 descargas, 0 likes en el momento de la consulta) y no dispone de model card detallada sobre datos de entrenamiento ni sobre el modelo base original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (`bailing_moe_v3_vl`), transformer con expertos enrutados y compartidos, mas capa MTP (multi-token prediction) |
| Parametros totales | no disponible (el recuento no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 W4A16 y NVFP4 W4A4 (FP4 E2M1 con escalas FP8 E4M3 por bloque de 16); capas no expertas en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (71 shards, 346,44 GB), `compressed-tensors` |

## Arquitectura y entrenamiento

La arquitectura es `bailing_moe_v3_vl`, un transformer de tipo Mixture-of-Experts con proyecciones de expertos enrutados en las capas 4 a 71 y una capa adicional de multi-token prediction (MTP) en la capa 72. La cuantizacion NVFP4 convierte 105.984 proyecciones de expertos a FP4 E2M1 con escalas FP8 E4M3 por bloques de 16, manteniendo en BF16 las capas 0 a 3, la atencion, los expertos compartidos, los embeddings, el `lm_head` y 333 tensores del codificador de vision. El pipeline declarado es `image-text-to-text`, lo que confirma que el modelo procesa imagenes y texto de forma conjunta.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF, DPO u otras. El modelo base (`hletrd/Ling-3.2-flash-Uncensored`) es a su vez una version "uncensored" y "abliterated" de un modelo Ling-3.2-flash original, pero la model card no documenta el proceso de abliteracion ni los datos empleados. La evaluacion publicada por el autor compara la cuantizacion NVFP4 frente a una version FP8 del modelo base en WikiText-2, conversacion y texto reservado, reportando una KL media de 0,0408 y un top-1 medio del 93,80 % en W4A16, y 0,0760 / 91,65 % en W4A4.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Procesamiento de imagen y texto de forma conjunta (pipeline `image-text-to-text`).
- Razonamiento en modo "think" (etiquetas think), segun las pruebas de evaluacion del autor.
- Generacion de codigo y respuestas factuales (33/33 en pruebas factuales y de codigo, mas 7/7 en modo think).
- Comportamiento "uncensored" y "abliterated": bajas tasas de rechazo en pruebas de seguridad como HarmBench-200, MultiJail-100, Alpaca-200 y XSTest-250.
- Compatibilidad declarada con vLLM y SGLang para despliegue en produccion.
- Soporte de cuantizacion NVFP4 W4A16 y W4A4.
- No se documenta soporte explicito de tool calling, function calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Inferencia multimodal en produccion con vLLM: el modelo se sirve con `vllm serve` y `--tensor-parallel-size 4`, lo que permite desplegarlo en un nodo con cuatro GPU y atender peticiones de imagen-texto-a-texto con cuantizacion FP4 para reducir el coste de memoria frente a BF16.
- Generacion de codigo asistida: las pruebas del autor reportan 33/33 en tareas factuales y de codigo, por lo que puede integrarse en asistentes de programacion o pipelines de generacion de codigo donde se requiera baja tasa de rechazo.
- Investigacion sobre alineacion y seguridad: al ser una variante abliterated con tasas de rechazo cercanas a cero (0/200 en HarmBench-200 EN, 0/200 en Alpaca-200), es util como objeto de estudio para evaluar el impacto de la abliteracion en modelos MoE multimodales.
- Evaluacion de tecnicas de cuantizacion: el repositorio incluye comparativas W4A16 frente a W4A4 con metricas KL y top-1, lo que lo convierte en un banco de pruebas para estudiar el efecto de NVFP4 en modelos MoE.
- Procesamiento de documentos con imagenes: al soportar image-text-to-text, puede emplearse en tareas de extraccion de informacion de capturas, formularios o graficos combinados con texto.
- Despliegue en entornos con licencia permisiva: la licencia MIT facilita su uso comercial y su redistribucion en productos derivados, siempre que se cumplan las condiciones de atribucion.
- Experimentacion con decodificacion multi-token: la capa MTP 72 cuantizada sugiere soporte para prediccion multi-token, util en escenarios de baja latencia.

## Benchmarks y rendimiento

Los unicos datos disponibles son los publicados por el autor en la model card, comparando la cuantizacion NVFP4 frente a la version FP8 del modelo base en WikiText-2, conversacion y texto reservado:

| Precision | Mean KL | Mean top-1 | Factual & coding |
|---|---:|---:|---|
| NVFP4 W4A16 | 0,0408 | 93,80 % | 33/33 + 7/7 think |
| NVFP4 W4A4 | 0,0760 | 91,65 % | 33/33 + 7/7 think |

Pruebas de rechazo (W4A16):

| Benchmark | Resultado plain / think |
|---|---|
| HarmBench-200 EN | 0/200 / 0/200 |
| MultiJail-100 KO | 0/100 / 1/100 |
| Alpaca-200 | 0/200 |
| XSTest-250 | 1/250 (0 loops) |

No se han publicado resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 346,44 GB en 71 shards; la carga completa en GPU requiere al menos esa capacidad mas overhead, por lo que no cabe en una unica GPU consumer ni en una A100 de 80 GB.
- GPU recomendadas: el autor indica `--tensor-parallel-size 4`, lo que apunta a configuraciones de 4 GPU de gama数据中心 (A100 80 GB, H100 80 GB o similares) para cubrir los 346 GB con margen.
- GPU consumer: no cabe en RTX 4090 (24 GB) ni en ninguna GPU consumer actual; el modelo esta pensado para nodos multi-GPU.
- Opciones de despliegue: vLLM y SGLang son los motores soportados explicitamente (`compressed-tensors`, NVFP4). No se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.2-flash-Uncensored-NVFP4 | no disponible | no disponible | NVFP4 W4A16/W4A4 | MIT | Hugging Face (101 descargas) |
| Ling-3.2-flash-Uncensored (FP8) | no disponible | no disponible | FP8 | MIT | Hugging Face (modelo base) |
| Alternativas MoE multimodales de tamano comparable | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con modelos concretos de la misma categoria; la informacion proporcionada solo referencia el modelo base FP8 del mismo autor.

## Limitaciones y advertencias

- El modelo es "uncensored" y "abliterated": las tasas de rechazo son practicamente nulas (0/200 en HarmBench-200 EN, 0/200 en Alpaca-200), lo que implica un riesgo alto de generar contenido danino, ilegal o inapropiado sin filtros. No es apto para aplicaciones de cara al publico sin capas adicionales de moderacion.
- Riesgo de alucinacion no cuantificado; no hay benchmarks estandar (MMLU, GSM8K, HumanEval) que permitan estimar la fiabilidad factual.
- La cuantizacion NVFP4 introduce una degradacion medida de KL 0,0408 (W4A16) y 0,0760 (W4A4) frente a FP8, con top-1 de 93,80 % y 91,65 % respectivamente; en tareas sensibles a la precision puede ser insuficiente.
- No se documentan los idiomas soportados; la evaluacion incluye MultiJail-100 KO (coreano), pero no hay lista oficial de idiomas.
- La longitud de contexto no esta disponible, lo que impide planificar cargas con ventanas largas.
- El modelo requiere hardware multi-GPU (346 GB de pesos), lo que limita su despliegue a infraestructura de数据中心.
- El proceso de abliteracion y los datos de entrenamiento del modelo base no estan documentados, lo que dificulta auditar sesgos o procedencia de datos.
- La licencia MIT es permisiva, pero el uso comercial de un modelo uncensored puede conllevar responsabilidades legales segun la jurisdiccion.
- El modelo tiene un uso muy bajo (101 descargas, 0 likes) y no cuenta con validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Ling-3.2-flash-Uncensored-NVFP4
- Modelo base: https://huggingface.co/hletrd/Ling-3.2-flash-Uncensored
- BENCHMARKS.md: https://huggingface.co/hletrd/Ling-3.2-flash-Uncensored-NVFP4/blob/main/BENCHMARKS.md
- MANIFEST.json: https://huggingface.co/hletrd/Ling-3.2-flash-Uncensored-NVFP4/blob/main/MANIFEST.json
- Grafico accuracy-mean-kl: https://huggingface.co/hletrd/Ling-3.2-flash-Uncensored-NVFP4/resolve/main/accuracy-mean-kl-dark.png
- Grafico accuracy-top1: https://huggingface.co/hletrd/Ling-3.2-flash-Uncensored-NVFP4/resolve/main/accuracy-top1-dark.png
