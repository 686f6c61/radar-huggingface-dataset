# Ll344/CF-OPSD

## Resumen

CF-OPSD es un repositorio de modelos publicado por el usuario Ll344 en Hugging Face que agrupa varias variantes de modelos derivados de Qwen ("Built with Qwen", segun la propia model card). El repositorio contiene siete carpetas independientes, cada una con un modelo completo: dos de clase 1,7B (1.7B-A y 1.7B-B), cuatro de clase 3B (3B-A, 3B-B, 3B-C y 3B-D) y una de clase 7B (7B-A). La letra que acompana al tamano distingue ficheros de la misma clase y, segun el autor, no indica una clasificacion ni un ranking entre variantes.

El repositorio ocupa 70,9 GB en total y esta almacenado en formato safetensors. No se proporciona informacion sobre pipeline, licencia, idiomas soportados, longitud de contexto, arquitectura concreta ni proceso de entrenamiento. La model card se limita a listar las carpetas, indicar el comando de descarga mediante `hf download` y remitir a los ficheros LICENSE y Notice incluidos en cada carpeta para consultar los terminos y la atribucion.

Su relevancia es limitada pero concreta: ofrece variantes pequenas (1,7B a 7B) derivadas de Qwen en un unico repositorio, lo que facilita descargar y comparar distintas configuraciones de una misma familia sin cambiar de fuente. Dado que no hay datos publicados de evaluacion ni especificaciones detalladas, cualquier uso en produccion requiere inspeccionar los ficheros de cada carpeta (configuracion, tokenizer, licencia) antes de adoptarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la model card indica "Built with Qwen", sin detallar la arquitectura) |
| Parametros totales | 1,7B, 3B y 7B segun la variante (clases 1.7B, 3B y 7B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se listan variantes GGUF, AWQ, GPTQ ni FP8) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (la model card remite a los ficheros LICENSE y Notice de cada carpeta) |
| Formato de pesos | safetensors |

Variantes incluidas en el repositorio:

| Carpeta | Clase de tamano |
|---|---|
| 1.7B-A | 1,7B |
| 1.7B-B | 1,7B |
| 3B-A | 3B |
| 3B-B | 3B |
| 3B-C | 3B |
| 3B-D | 3B |
| 7B-A | 7B |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna de las variantes. La unica referencia tecnica de la model card es "Built with Qwen", lo que sugiere que los modelos derivan de la familia Qwen, pero no se especifica version base, tipo de transformer, atencion, capas, dimensiones ni si alguna variante emplea mezcla de expertos.

Tampoco hay datos sobre el entrenamiento: numero de tokens, composicion del corpus, tecnicas de ajuste (SFT, RLHF, DPO u otras), ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. La model card solo indica que cada carpeta contiene un modelo completo, que los ficheros de una misma carpeta deben mantenerse juntos y que la letra distingue ficheros de la misma clase de tamano sin implicar un ranking.

## Capacidades

- Generacion de texto: presumiblemente disponible como capacidad base de un modelo de lenguaje derivado de Qwen, aunque no se documenta de forma explicita.
- Razonamiento, codigo y matematicas: no disponible (sin datos publicados).
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se listan idiomas).
- Modalidades adicionales (vision, audio): no disponible.
- Modo de razonamiento extendido: no disponible.

No se ha publicado ninguna lista de capacidades verificables en la informacion disponible. Cualquier afirmacion sobre ellas requeriria inspeccionar la configuracion y el tokenizer de cada carpeta, o ejecutar pruebas propias.

## Casos de uso

- Despliegue en entornos con recursos limitados: las variantes de 1,7B y 3B permiten ejecutar inferencia en GPU de consumo o incluso en CPU con cuantizacion, lo que es util para prototipos, entornos de desarrollo y aplicaciones de baja latencia en local.
- Experimentacion comparativa de variantes: al reunir varias configuraciones (A, B, C, D) de la misma clase de tamano, el repositorio sirve para evaluar diferencias entre ajustes de forma controlada, manteniendo constante el tamano del modelo.
- Clasificacion y etiquetado de texto por lotes: un modelo de 1,7B puede procesar grandes volumenes de documentos en tareas de etiquetado o extraccion simple donde no se requiere un modelo grande.
- Generacion asistida en herramientas de linea de comandos: la variante de 7B puede integrarse en scripts y pipelines locales de generacion o resumen de texto, siempre que se verifique previamente la licencia de la carpeta correspondiente.
- Base para ajuste fino (fine-tuning): las variantes de 1,7B y 3B son candidatas razonables para SFT o LoRA sobre dominios especificos, con requisitos de VRAM moderados.
- Evaluacion y auditoria de modelos derivados: util para investigadores que quieran analizar como se comportan distintas configuraciones derivadas de Qwen antes de adoptarlas en produccion.

En todos los casos debe verificarse primero la licencia y los terminos de cada carpeta, ya que no se publican en la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision de 16 bits (aproximada por tamano de parametros, sin datos oficiales):
  - Variantes 1,7B: en torno a 3,4 GB solo para pesos, mas overhead de contexto y activaciones; alrededor de 4-6 GB en la practica.
  - Variantes 3B: en torno a 6 GB para pesos; alrededor de 7-9 GB con contexto y activaciones.
  - Variante 7B: en torno a 14 GB para pesos; alrededor de 16-18 GB con contexto y activaciones.
- Con cuantizacion de 8 bits las necesidades se reducen aproximadamente a la mitad y con 4 bits a una cuarta parte, pero no se ofrecen pesos cuantizados en el repositorio y habria que generarlos.
- GPU recomendadas: no disponible (no hay recomendaciones del autor). Por tamano, las variantes 1,7B y 3B caben en GPU de consumo como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090; la variante 7B cabe en RTX 4090 (24 GB) y, con cuantizacion, en GPU de 12-16 GB. Para despliegue en servidor, A100 o H100 son adecuadas pero sobredimensionadas para estos tamanos.
- Opciones de despliegue: al estar en safetensors, son compatibles en principio con vLLM, TGI, Transformers y, tras conversion a GGUF, con llama.cpp y Ollama. No se documenta compatibilidad oficial con ninguna de ellas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparativa se limita a caracteristicas estructurales conocidas. Las alternativas se citan por su clase de tamano y su origen en la familia Qwen, sin afirmar equivalencia tecnica.

| Modelo | Parametros | Contexto | Licencia | Formato | Datos publicados |
|---|---|---|---|---|---|
| CF-OPSD (1.7B/3B/7B) | 1,7B, 3B, 7B | no disponible | no disponible (ver LICENSE por carpeta) | safetensors | no disponible |
| Qwen2.5-1.5B / 3B / 7B | 1,5B, 3B, 7B | no disponible en esta ficha | no disponible en esta ficha | safetensors | no disponible en esta ficha |
| Llama 3.2 1B / 3B | 1B, 3B | no disponible en esta ficha | no disponible en esta ficha | safetensors | no disponible en esta ficha |
| Gemma 2 2B / 9B | 2B, 9B | no disponible en esta ficha | no disponible en esta ficha | safetensors | no disponible en esta ficha |

La comparativa detallada con cifras de rendimiento no esta disponible porque no se han publicado resultados de benchmarks para CF-OPSD.

## Limitaciones y advertencias

- Ausencia total de documentacion tecnica: no se especifican arquitectura, contexto, idiomas, datos de entrenamiento ni proceso de ajuste, lo que impide evaluar su calidad de forma previa.
- Licencia no disponible en la model card: los terminos se encuentran en los ficheros LICENSE y Notice de cada carpeta, que deben revisarse antes de cualquier uso comercial. No se puede asumir permiso de uso comercial.
- Riesgo de alucinacion desconocido: sin benchmarks ni evaluaciones publicadas, no hay evidencia sobre la fiabilidad de las respuestas.
- Sesgos desconocidos: no hay informacion sobre composicion del dataset ni evaluaciones de sesgo.
- Ambiguedad en la nomenclatura: la letra de cada carpeta no indica ranking ni calidad, segun el propio autor, por lo que no debe interpretarse como una jerarquia entre variantes.
- Repositorio muy reciente (creado el 30 de diciembre de 2026) y con cero descargas en el momento de la consulta: no hay comunidad ni validacion externa.
- Tamano del repositorio (70,9 GB): la descarga completa consume mucho espacio; conviene descargar solo la carpeta necesaria con el filtro `--include`.
- Riesgo de compatibilidad: al no documentarse el pipeline ni la configuracion, puede requerir ajustes manuales para cargarse en frameworks estandar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Ll344/CF-OPSD
- Carpeta 1.7B-A: https://huggingface.co/Ll344/CF-OPSD/tree/main/1.7B-A
- Carpeta 1.7B-B: https://huggingface.co/Ll344/CF-OPSD/tree/main/1.7B-B
- Carpeta 3B-A: https://huggingface.co/Ll344/CF-OPSD/tree/main/3B-A
- Carpeta 3B-B: https://huggingface.co/Ll344/CF-OPSD/tree/main/3B-B
- Carpeta 3B-C: https://huggingface.co/Ll344/CF-OPSD/tree/main/3B-C
- Carpeta 3B-D: https://huggingface.co/Ll344/CF-OPSD/tree/main/3B-D
- Carpeta 7B-A: https://huggingface.co/Ll344/CF-OPSD/tree/main/7B-A
- Perfil del autor: https://huggingface.co/Ll344
