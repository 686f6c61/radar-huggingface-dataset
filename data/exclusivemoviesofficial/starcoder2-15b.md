# ExclusiveMoviesOfficial/starcoder2-15b

## Resumen

StarCoder2-15B es un modelo de generacion de codigo de 15.957.889.024 parametros (~15,9 B) desarrollado por el proyecto BigCode, entrenado sobre mas de 600 lenguajes de programacion procedentes de The Stack v2 (con solicitudes de opt-out excluidas). Emplea una arquitectura transformer con Grouped Query Attention, una ventana de contexto de 16.384 tokens y atencion de ventana deslizante de 4.096 tokens, y fue entrenado con el objetivo Fill-in-the-Middle sobre mas de 4 billones de tokens.

El modelo esta pensado como base code-completion: completa codigo, rellena huecos entre prefijo y sufijo y sirve como punto de partida para fine-tuning especializado. No es un modelo de instrucciones, por lo que las peticiones en lenguaje natural del tipo "escribe una funcion que..." no funcionan bien sin ajuste previo. Se distribuye bajo licencia `bigcode-openrail-m`, que permite uso comercial con condiciones de atribucion y restricciones de uso aceptable.

La ficha corresponde al repositorio `ExclusiveMoviesOfficial/starcoder2-15b`, una republicacion por EXCLUSIVE MOVIES LTD de los pesos de `bigcode/starcoder2-15b` en la revision `46d44742909c03ac8cee08eb03fdebce02e193ec`. Los 22 archivos compartidos con el origen son identicos byte a byte (verificado por sha256 el 2026-12-09); no se ha entrenado, ajustado, evaluado ni modificado nada en esta copia, y las cifras de evaluacion son las declaradas por los autores originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con Grouped Query Attention (GQA) y atencion de ventana deslizante de 4.096 tokens |
| Parametros totales | 15.957.889.024 (~15,9 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 16.384 tokens (ventana deslizante de 4.096 tokens) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; la model card documenta carga en `bfloat16`/`float16`, 8 bits y 4 bits mediante bitsandbytes |
| Idiomas soportados | 600+ lenguajes de programacion; idiomas naturales no disponibles |
| Licencia | bigcode-openrail-m |
| Formato de pesos | safetensors (libreria transformers; tamano del repo 63,8 GB) |

Otros metadatos del Hub: pipeline `text-generation`, 587 descargas, 0 likes, creado el 2026-12-06 y actualizado el 2026-12-24. La model card recomienda temperatura 0,2 y top_p 0,95 para generacion.

## Arquitectura y entrenamiento

Arquitectura transformer decoder-only de tipo causal LM con Grouped Query Attention (Reduce KV cache y coste de atencion), contexto de 16.384 tokens y sliding window attention de 4.096 tokens. El objetivo de entrenamiento es Fill-in-the-Middle (FIM), lo que habilita tareas de infill de codigo ademas de la completacion clasica. Segun la model card, el entrenamiento se realizo con el framework NVIDIA NeMo sobre el supercomputador NVIDIA Eos (DGX H100).

Datos de entrenamiento: The Stack v2 con mas de 600 lenguajes de programacion, con exclusion de solicitudes de opt-out; se mencionan ademas fuentes seleccionadas como Arxiv y Wikipedia. El volumen declarado es de mas de 4 billones de tokens. No se indica en la informacion disponible si hubo fases de RLHF, DPO o SFT, ni el desglose exacto del dataset; la model card lo describe explicitamente como modelo base no instruction-tuned.

## Capacidades

- Generacion y completacion de codigo en mas de 600 lenguajes de programacion.
- Relleno de codigo (Fill-in-the-Middle) a partir de contexto y sufijo.
- Contexto largo de 16.384 tokens, util para archivos completos y contexto de repositorio moderado; la ventana efectiva de atencion es de 4.096 tokens.
- Razonamiento sobre expresiones y salidas de codigo (CruxEval-I, 48,1 pass@1).
- Ciencia de datos y uso de APIs de Python (DS-1000, 33,8 pass@1).
- Razonamiento matematico mediado por programa (GSM8K con PAL, 65,1 de exactitud).
- Generacion de ediciones a nivel de repositorio (RepoBench-v1.1, 74,08 de similitud de edicion).
- Base para fine-tuning instructivo o de tareas especificas (scripts de fine-tuning en el repositorio de GitHub del proyecto).
- Tool calling / function calling: no disponible (no es un modelo de instrucciones).
- Modo "thinking" ni etiquetas think: no disponible.
- Vision, audio o multimodalidad: no disponible.

## Casos de uso

- Autocompletado en IDE: integrado como backend de un plugin de editor para completar lineas y bloques; la ventana de 16.384 tokens permite incluir el archivo actual y fragmentos de archivos relacionados.
- Rellenado de codigo (infill): con el objetivo FIM, el modelo inserta el cuerpo que falta entre un prefijo y un sufijo, util en herramientas de refactorizado interactivo.
- Revision y edicion de codigo a nivel de repositorio: el resultado de 74,08 en Similitud de edicion de RepoBench-v1.1 lo hace apto para sugerir parches y ediciones coherentes con el contexto de un repositorio.
- Generacion de notebooks y scripts de datos: con 33,8 pass@1 en DS-1000, puede asistir en la generacion de codigo de bibliotecas de Python de analisis de datos, siempre con validacion posterior.
- Resolucion asistida de problemas matematicos con PAL: 65,1 de exactitud en GSM8K (PAL) indica que el modelo puede generar programas cortos que resuelven problemas aritmeticos; util en pipelines de razonamiento programatico.
- Base para fine-tuning vertical: punto de partida para modelos especializados en un lenguaje o framework concreto, gracias a su licencia OpenRAIL-M y a los scripts de entrenamiento publicados.
- Traduccion entre lenguajes de programacion y explicacion de codigo: al estar entrenado en mas de 600 lenguajes, sirve para tareas de transposicion asistida y documentacion de codigo, con revision humana obligatoria.

## Benchmarks y rendimiento

Resultados declarados por los autores en la model-index de la model card (`verified: false` en todas las metricas):

| Benchmark | Metrica | Valor |
|---|---|---|
| CruxEval-I | pass@1 | 48,1 |
| DS-1000 | pass@1 | 33,8 |
| GSM8K (PAL) | accuracy | 65,1 |
| HumanEval+ | pass@1 | 37,8 |
| HumanEval | pass@1 | 46,3 |
| RepoBench-v1.1 | edit-similarity | 74,08 |

No se han publicado en la informacion disponible resultados comparativos frente a otros modelos concretos; los autores tampoco aportan en esta ficha la tabla de comparacion de la publicacion.

## Requisitos de hardware

- VRAM de referencia en `bfloat16`/`float16`: 32.251,33 MB (~32,3 GB) segun el calculo de `get_memory_footprint()` documentado en la model card.
- Cuantizacion: la model card documenta carga en 8 bits y 4 bits con bitsandbytes en transformers; los pesos en safetensors permiten conversiones posteriores a GGUF o GPTQ/AWQ mediante herramientas externas. El repositorio pesa 63,8 GB porque incluye varias copias de los shards en precisión completa.
- GPU no consumer: la inferencia en `bfloat16` encaja en A100 40 GB, H100 80 GB o A6000 48 GB; en 8 bits el requisito baja a ~16-18 GB, apto para RTX 4090 (24 GB) y RTX 3090 (24 GB); en 4 bits, ~9-10 GB, viable en GPUs de 12-16 GB con margen reducido.
- Multi-GPU: `device_map="auto"` con accelerate para repartir pesos entre varias tarjetas.
- Opciones de despliegue: transformers con PyTorch y accelerate, bitsandbytes para cuantizacion de carga, y text-generation-inference (TGI) segun las etiquetas del Hub; la model card solo documenta transformers y bitsandbytes.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Repositorio con 63,8 GB: es necesario espacio en disco equivalente si se descargan todos los formatos; para solo inferencia en bfloat16 basta con los shards de un único formato.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| starcoder2-15b (este repositorio) | ~15,9 B | 16.384 tokens (SWA 4.096) | HumanEval 46,3 pass@1; CruxEval-I 48,1; DS-1000 33,8; GSM8K-PAL 65,1; RepoBench-v1.1 74,08 | bigcode-openrail-m | Hub, copia de bigcode/starcoder2-15b |
| bigcode/starcoder2-15b (origen) | ~15,9 B | 16.384 tokens | Identico (mismos pesos, revision 46d4474) | bigcode-openrail-m | Hub oficial |
| StarCoder2-7B | no disponible en esta informacion | no disponible | no disponible | bigcode-openrail-m | Hub oficial |
| StarCoder2-3B | no disponible en esta informacion | no disponible | no disponible | bigcode-openrail-m | Hub oficial |
| Otros modelos de codigo de clase 15 B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a los datos citados; no se dispone en la informacion proporcionada de resultados de otros modelos para contrastar cifras.

## Limitaciones y advertencias

- No es un modelo de instrucciones: las peticiones en lenguaje natural no se siguen de forma fiable; requiere plantillas de prompt de completacion o fine-tuning instructivo.
- Sesgos y calidad heredados del corpus de GitHub: puede reproducir codigo con errores, practicas obsoletas o patrones inseguros; los ejemplos del benchmark se han generado sin ||| verificacion independiente por parte del republicador.
- Riesgo de alucinacion: al ser un modelo base de autocompletado, puede generar APIs y funciones inexistentes; validacion y ejecucion de tests son obligatorias en produccion.
- Idiomas naturales: no se documentan capacidades multilingues fuera de su uso con codigo y fuentes como Arxiv o Wikipedia; los idiomas soportados figuran como no disponibles a nivel de idioma natural.
- Ventana de atencion deslizante de 4.096 tokens: aunque el contexto de entrenamiento es de 16.384, la atencion efectiva se limita localmente, lo que condiciona la calidad en tareas que requieren dependencias muy lejanas.
- Licencia bigcode-openrail-m: permite uso comercial pero impone condiciones de uso aceptable y atribucion; debe revisarse el texto completo de la licencia antes de distribuir derivados o integrarlo en productos.
- Origen de los pesos: este repositorio es una copia republicada por EXCLUSIVE MOVIES LTD en la revision 46d44742909c03ac8cee08eb03fdebce02e193ec; no aporta entrenamiento ni evaluacion propios, por lo que las garantias y el soporte dependen del repositorio original de BigCode.
- Aspectos de seguridad: al generar codigo ejecutable, se recomienda sandboxing en pipelines automaticos y revision humana en entornos de produccion.
- Tamano del repositorio (63,8 GB): pueden existir duplicados de shards; conviene descargar solo los archivos necesarios para el formato de inferencia elegido.

## Enlaces

- Repositorio de esta ficha: https://huggingface.co/ExclusiveMoviesOfficial/starcoder2-15b
- Repositorio original: https://huggingface.co/bigcode/starcoder2-15b
- Revisions de origen citada: https://huggingface.co/bigcode/starcoder2-15b/tree/46d44742909c03ac8cee08eb03fdebce02e193ec
- Paper StarCoder2: https://huggingface.co/papers/2402.19173
- Paper Grouped Query Attention: https://arxiv.org/abs/2305.13245
- Paper contexto largo / posiciones: https://arxiv.org/abs/2205.14135
- Paper sliding window attention: https://arxiv.org/abs/2004.05150v2
- Paper Fill-in-the-Middle: https://arxiv.org/abs/2207.14255
- Dataset The Stack v2: https://huggingface.co/datasets/bigcode/the-stack-v2-train
- Repositorio de entrenamiento y fine-tuning: https://github.com/bigcode-project/starcoder2
- Proyecto BigCode: https://www.bigcode-project.org
- Framework de entrenamiento NVIDIA NeMo: https://www.nvidia.com/en-us/ai-data-science/generative-ai/nemo-framework/
- Contacto del proyecto: mailto:contact@bigcode-project.org
