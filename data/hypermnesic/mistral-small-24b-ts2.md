# hypermnesic/Mistral-Small-24B-TS2

## Resumen

Mistral-Small-24B-TS2 es un checkpoint derivado de Mistral-Small-24B-Instruct-2501 mediante Toposynthesis (TS²), un metodo de poda estructurada guiada por uso que compacta fisicamente los tensores MLP. En lugar de aplicar una mascara dispersa en inferencia, el autor elimina de forma permanente el 20 % de las unidades MLP (26.214 de 32.768 por capa en las 40 capas), generando un checkpoint safetensors independiente de 37.296,7 MB en BF16.

El modelo conserva la arquitectura y el comportamiento base de Mistral-Small-24B-Instruct, pero reduce la huella de memoria sin requerir kernels dispersos y manteniendo la compatibilidad con cuantizacion posterior (INT8, INT4, GGUF). Segun los metadatos del Hub, los pesos completos suman 19.545.625.600 parametros y el repositorio ocupa 39,1 GB.

Su relevancia actual reside en el enfoque "local-first": ofrece una alternativa de reduccion de peso aplicable antes de cuantizar, orientada a despliegues en hardware de consumo o entornos con VRAM limitada. El autor lo posiciona junto a RAG y QLoRA como herramienta de adaptacion local. Cuenta con 174 descargas y 0 likes; la informacion publica disponible sobre entrenamiento, benchmarks o requisitos de hardware es escasa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Mistral-Small-24B-Instruct-2501, con MLP compactados fisicamente) |
| Parametros totales | 19.545.625.600 (metadatos del Hub; checkpoint base de 24B con 20 % de unidades MLP eliminadas) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BF16 nativo; compatible con cuantizacion posterior INT8, INT4 y GGUF |
| Idiomas soportados | Frances (fr) e ingles (en) |
| Licencia | Apache 2.0 (pesos modificados derivados de Mistral-Small-24B-Instruct-2501) |
| Formato de pesos | safetensors (37.296,7 MB en BF16) |

## Arquitectura y entrenamiento

El checkpoint parte de Mistral-Small-24B-Instruct-2501, un transformer denso de 24.000 millones de parametros y 40 capas. La modificacion aplicada es Toposynthesis (TS²), una poda estructurada de anchura guiada por uso con compactacion fisica de los tensores MLP: se conservan 26.214 de las 32.768 unidades por capa en las 40 capas, es decir, una reduccion del 20 %. Al eliminar las unidades en lugar de enmascararlas, la inferencia no necesita kernels dispersos y el checkpoint resultante es autonomo.

No se dispone de informacion sobre el proceso de entrenamiento adicional tras la poda (numero de tokens de recuperacion, si hubo fine-tuning, RLHF o DPO), ni sobre la composicion del conjunto de validacion usado en la evaluacion. La evaluacion se realizo sobre un conjunto de validacion retenido comparando la NLL y la divergencia KL frente al modelo completo. El autor indica que la extension del metodo a arquitecturas distintas es objeto de trabajo interno.

## Capacidades

- Generacion de texto en frances e ingles, heredada del modelo instruct base.
- Razonamiento conversacional multi-turno y seguimiento de instrucciones en el checkpoint base.
- Compatibilidad con tool calling y function calling en la medida en que lo permite Mistral-Small-24B-Instruct-2501 (no verificado en el checkpoint podado).
- Capacidades de codigo y matematicas heredadas del base, sin evaluacion especifica publicada para esta version.
- Reduccion de huella de memoria sin kernels dispersos, combinable con cuantizacion posterior (INT8, INT4, GGUF).
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Despliegue local en GPU de consumo: tras aplicar cuantizacion INT4 o GGUF, el checkpoint puede ejecutarse en equipos con 16 GB de VRAM o menos donde la version BF16 completa (37.296,7 MB) no cabe en una RTX 5080, reduciendo el coste de memoria sin perder la compatibilidad con transformers.
- Asistente conversacional en frances e ingles: el modelo mantiene la capacidad instruct del base para dialogos multi-turno, y su menor tamano facilita la ejecucion en portatiles con GPU integrada o CPU via llama.cpp una vez cuantizado.
- Generacion de codigo en pipelines locales: si se conserva el soporte de tool calling del base, puede integrarse en flujos de desarrollo con modelos servidos localmente para autocompletar o revisar codigo en entornos sin conexion.
- Investigacion en reduccion de modelos: el checkpoint sirve como referencia reproducida de poda estructurada para comparar NLL y KL frente a alternativas como la poda por magnitud (4.4409 NLL frente a 3.5874 de TS² en el dato publicado).
- Prototipado de RAG en entornos con VRAM limitada: combinado con cuantizacion INT4, permite ejecutar recuperacion aumentada en un unico equipo antes de escalar a infraestructura mayor.
- Evaluacion de trade-offs de compresion: como herramienta de estudio para medir el impacto de la eliminacion del 20 % de unidades MLP en tareas downstream, antes de decidir si aplicar poda similar a otros modelos.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (conjunto de validacion retenido, 20 % de unidades MLP eliminadas):

| Variante | NLL referencia completa | NLL poda por magnitud | NLL TS² | KL frente a completo | Tamano de exportacion |
| --- | ---: | ---: | ---: | ---: | ---: |
| Mistral-Small-24B-TS2 | 3,1847 | 4,4409 | 3,5874 | 0,7267 | 37.296,7 MB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia en BF16: el checkpoint ocupa 37.296,7 MB en disco; el autor indica explicitamente que supera los 16 GB de una NVIDIA GeForce RTX 5080, por lo que no se publica cifra de throughput en una sola GPU sin cuantizar.
- GPU recomendadas: no disponibles en la informacion publicada; el modelo base de 24B suele requerir multiples GPU o cuantizacion para hardware de consumo.
- Compatibilidad con GPU de consumo: solo mediante cuantizacion posterior (INT4/GGUF) o descarga parcial a CPU; no cabe en una RTX 5080 en BF16.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference y endpoints compatibles segun las etiquetas del Hub; llama.cpp/Ollama no se mencionan explicitamente pero el autor indica compatibilidad con GGUF tras cuantizacion.
- Latencia y throughput: no disponibles; el autor declara no publicar cifras de inferencia en una sola GPU sin cuantizar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
| --- | --- | --- | --- | --- | --- |
| Mistral-Small-24B-TS2 | 19.545.625.600 (20 % MLP podado) | no disponible | Apache 2.0 | Hugging Face (174 descargas) | Poda estructurada TS², NLL 3,5874 |
| Mistral-Small-24B-Instruct-2501 | 24B | no disponible en la informacion proporcionada | Apache 2.0 | Hugging Face (modelo base) | Referencia completa, NLL 3,1847 en la misma evaluacion |
| Poda por magnitud del mismo checkpoint | 24B con 20 % MLP podado | no disponible | Apache 2.0 | interna (referencia del autor) | NLL 4,4409; peor que TS² a igual presupuesto |

No se han identificado otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La eliminacion del 20 % de unidades MLP degrada la calidad respecto al modelo completo: NLL sube de 3,1847 a 3,5874 y la KL frente al modelo completo es 0,7267, lo que indica una divergencia de distribucion no trivial.
- No se han publicado evaluaciones en tareas downstream (razonamiento, codigo, matematicas) ni verificacion del soporte real de tool calling tras la poda.
- Sesgos conocidos: no documentados; hereda los del modelo base Mistral-Small-24B-Instruct-2501.
- Riesgo de alucinacion: no evaluado especificamente para este checkpoint; al provenir de un modelo instruct, se mantiene el riesgo habitual.
- Idiomas: la model card declara solo frances e ingles; el comportamiento en castellano no esta verificado.
- Longitud de contexto: no declarada en la informacion proporcionada; no asumir la del base sin verificacion.
- Licencia: Apache 2.0 con la indicacion del autor de que se trata de pesos modificados; conviene revisar los terminos del modelo base antes de uso comercial.
- El checkpoint BF16 no cabe en 16 GB de VRAM; en produccion sera necesario cuantizar o repartir en varias unidades.
- El proyecto tiene muy poca traccion publica (174 descargas, 0 likes) y la documentacion de entrenamiento es minima; usar con cautela en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/hypermnesic/Mistral-Small-24B-TS2
- Sitio del autor: https://hypermnesic.ai
- Modelo base: https://huggingface.co/mistralai/Mistral-Small-24B-Instruct-2501
