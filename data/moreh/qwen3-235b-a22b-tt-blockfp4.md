# moreh/Qwen3-235B-A22B-TT-BLOCKFP4

## Resumen

Qwen3-235B-A22B-TT-BLOCKFP4 es una cuantizacion del modelo Qwen3-235B-A22B de Alibaba Qwen, publicada por el usuario moreh en Hugging Face. Se trata de una version con pesos en formato block FP4 (punto flotante de 4 bits por bloques), orientada a reducir el espacio en memoria y el ancho de banda necesario para servir un modelo de gran tamano en hardware especializado. El modelo base es un transformer de tipo Mixture of Experts (MoE) con 235.000 millones de parametros totales y unos 22.000 millones activos por token, lo que lo situa en la categoria de modelos frontier open weight.

La relevancia de esta ficha radica en que el modelo base Qwen3-235B-A22B es una de las referencias abiertas mas capaces de su generacion, y las cuantizaciones agresivas como FP4 permiten evaluar su despliegue en infraestructura con memoria limitada. Sin embargo, la informacion publicada en el repositorio es muy escasa: no se detallan los datos de entrenamiento de la cuantizacion, no hay benchmarks propios y el acceso esta restringido, por lo que muchos campos de esta ficha se marcan como "no disponible".

El repositorio ocupa 136,9 GB, coherente con un modelo de 235B en 4 bits mas metadatos, y fue creado el 2 de noviembre de 2026. La licencia figura como "other", lo que obliga a revisar los terminos del modelo base antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_moe) |
| Parametros totales | 235.000 millones |
| Parametros activos | 22.000 millones |
| Longitud de contexto | no disponible en esta ficha (heredada del modelo base) |
| Tipos de cuantizacion | Block FP4 (TT-BLOCKFP4) |
| Idiomas soportados | no disponible |
| Licencia | other (revisar terminos del modelo base) |
| Formato de pesos | safetensors (cuantizado en FP4 por bloques) |

## Arquitectura y entrenamiento

El modelo base Qwen3-235B-A22B es un transformer con arquitectura Mixture of Experts: de los 235.000 millones de parametros totales, aproximadamente 22.000 millones se activan por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamano. Esta ficha concreta es una cuantizacion post-entrenamiento realizada por moreh, que convierte los pesos a block FP4 (4 bits por bloque con escala compartida), una tecnica que permite comprimir el modelo a aproximadamente 136,9 GB en disco.

No se dispone de informacion publicada sobre el proceso de cuantizacion: no se detalla el tamano de bloque, el esquema de escalas, la perdida de calidad medida ni si se aplicaron tecnicas de calibracion. Tampoco se documentan los datos de entrenamiento del modelo base en esta ficha; se remite al repositorio original de Qwen para esos detalles. La innovacion principal de esta version es el formato TT-BLOCKFP4, orientado a hardware con soporte nativo de FP4 o a kernels de descuantizacion por bloques.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo base Qwen3.
- Capacidad de codigo y matematicas, propia de la familia Qwen3.
- Soporte de tool calling y function calling (heredado del modelo base).
- Razonamiento multi-paso y uso en flujos de agentes (heredado del modelo base).
- Capacidades multilingues del modelo base (idiomas concretos no disponibles en esta ficha).
- Modo de razonamiento extendido con etiquetas think (segun el modelo base).
- No se documentan capacidades de vision ni audio en esta cuantizacion.

## Casos de uso

- Despliegue en hardware con memoria limitada: la cuantizacion FP4 reduce el modelo a unos 136,9 GB, lo que permite servirlo en nodos con menos VRAM que la version en BF16, a costa de una posible perdida de precision que debe validarse.
- Investigacion en cuantizacion: util para estudiar el impacto de block FP4 en la calidad de un MoE de 235B, comparando salidas contra el modelo base.
- Servicio de inferencia de gran escala: el bajo numero de parametros activos (22B) y la compresion FP4 reducen el coste por token en despliegues con vLLM o motores compatibles con FP4.
- Generacion de codigo asistida: el modelo base destaca en tareas de programacion y esta cuantizacion puede integrarse en pipelines de revision o autocompletado si la calidad se mantiene.
- Razonamiento y analisis documental: con contexto largo heredado del modelo base, adecuado para resumir y consultar documentos extensos.
- Prototipado de agentes: el soporte de tool calling del modelo base permite construir flujos de agentes multi-paso en entornos de prueba con recursos acotados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No hay datos de MMLU, HumanEval, GSM8K ni de perdida de calidad respecto al modelo base en esta ficha.

## Requisitos de hardware

- VRAM estimada: aproximadamente 136,9 GB solo para pesos, mas overhead de activaciones y cache KV; el total depende de la longitud de contexto y del motor.
- GPU recomendadas: no disponible de forma especifica; el formato FP4 requiere hardware con soporte o kernels adecuados (por ejemplo, GPUs con instrucciones FP4 o motores con descuantizacion por bloques).
- Cabe en GPU consumer: no de forma holgada; requiere multiples GPU o configuraciones de memoria unificada muy grandes.
- Opciones de despliegue: no documentadas en el repositorio; depende del soporte de FP4 por bloques en el motor elegido (vLLM, SGLang, etc.).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-235B-A22B-TT-BLOCKFP4 (esta ficha) | 235B | 22B | no disponible | other | gated |
| Qwen/Qwen3-235B-A22B (base) | 235B | 22B | no disponible en esta ficha | segun repositorio original | publico |
| Otras cuantizaciones del mismo base | 235B | 22B | segun variante | segun variante | no disponible |

No se dispone de datos de rendimiento para comparar esta cuantizacion con alternativas.

## Limitaciones y advertencias

- La cuantizacion FP4 puede degradar la calidad respecto al modelo base; no hay evaluacion publicada que lo cuantifique.
- Acceso restringido: requiere aceptar condiciones en Hugging Face, lo que limita su uso inmediato.
- Licencia "other": es imprescindible revisar los terminos del modelo base Qwen3-235B-A22B para uso comercial.
- No se documentan sesgos, idiomas ni riesgos de alucinacion especificos de esta version; deben asumirse los del modelo base.
- El soporte de FP4 por bloques depende del motor y del hardware; un despliegue inadecuado puede ser lento o incorrecto.
- Repositorio con cero descargas y cero likes: no hay evidencia de uso en produccion ni validacion comunitaria.
- No se especifica el tamano de bloque ni el esquema de escalas, lo que dificulta reproducir la cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/moreh/Qwen3-235B-A22B-TT-BLOCKFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-235B-A22B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
