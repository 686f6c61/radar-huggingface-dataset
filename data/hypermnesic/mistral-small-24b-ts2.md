# hypermnesic/Mistral-Small-24B-TS2

## Resumen
Mistral-Small-24B-TS2 es un checkpoint derivado de mistralai/Mistral-Small-24B-Instruct-2501 al que se ha aplicado Toposynthesis (TS2), un metodo de poda estructurada de anchura guiada por uso con compactacion fisica directa de los tensores MLP. El autor, hypermnesic, elimina fisicamente el 20 % de las unidades MLP (se conservan 26.214 de 32.768 por capa en las 40 capas), generando un safetensors autonomo de 37.296,7 MB en BF16 que no necesita mascara dispersa en inferencia.

El modelo mantiene la arquitectura y el entrenamiento del Mistral-Small-24B-Instruct-2501 original (transformer denso de 24B, etiquetado como 19.545.625.600 parametros en los metadatos del Hub), pero con menos parametros activos en las capas MLP, lo que reduce huella de memoria y coste de despliegue. Su relevancia para el publico hispanohablante es limitada pero concreta: es un ejemplo reproducible de reduccion de modelo local-first combinable con cuantizacion posterior (INT8/INT4/GGUF), orientado a evaluacion tecnica mas que a uso general en castellano, ya que solo declara frances e ingles.

Es un modelo de generacion de texto, no multimodal, con 162 descargas y 0 likes en el Hub en el momento de la consulta, creado el 25 de diciembre de 2026 y actualizado el 27 de diciembre de 2026. La ficha tecnica completa depende en gran medida de los datos heredados del modelo base, ya que el autor no publica card extendida ni benchmarks estandar.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso derivado de Mistral-Small-24B-Instruct-2501, con poda estructurada de anchura en capas MLP (40 capas, 26.214 de 32.768 unidades MLP conservadas por capa) |
| Parametros totales | 19.545.625.600 segun metadatos del Hub (etiquetado como 24B en el nombre del checkpoint) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No se distribuye cuantizado; el autor indica que el checkpoint es combinable con cuantizacion posterior INT8/INT4/GGUF |
| Idiomas soportados | Frances, ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, 37.296,7 MB) |
| Tamano del repositorio | 39,1 GB |
| Biblioteca | transformers |
| Pipeline | text-generation |
| Modelo base | mistralai/Mistral-Small-24B-Instruct-2501 |
| Fecha de creacion | 2026-12-25 |
| Ultima actualizacion | 2026-12-27 |

## Arquitectura y entrenamiento
El checkpoint parte de Mistral-Small-24B-Instruct-2501 y aplica Toposynthesis (TS2), descrito por el autor como un metodo de poda estructurada de anchura guiada por uso con compactacion fisica directa de los tensores MLP. En concreto, se eliminan fisicamente el 20 % de las unidades MLP: se conservan 26.214 de 32.768 por capa en las 40 capas. Al ser una compactacion fisica, el resultado es un safetensors autonomo en BF16 sin mascara dispersa en inferencia, directamente combinable con cuantizacion posterior como INT8, INT4 o GGUF.

El autor no detalla en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO; esos datos corresponderian al modelo base. La evaluacion presentada por el autor es de igual presupuesto (20 % de unidades MLP eliminadas) sobre un conjunto de validacion no visto, comparando la version TS2 con una referencia completa y con poda por magnitud.

## Capacidades
- Generacion de texto en frances e ingles, heredada del checkpoint Instruct del modelo base.
- Razonamiento y respuesta a instrucciones propias de un modelo Instruct.
- Generacion de codigo y matematicas en la medida en que lo soporta el modelo base; el autor no publica evaluaciones especificas.
- Soporte de tool calling y function calling: no disponible de forma explicita en la informacion proporcionada; el modelo base es Instruct, pero el autor no lo documenta para este checkpoint.
- Capacidades de agente y razonamiento multi-paso: no documentadas por el autor.
- Capacidades multilingues limitadas a frances e ingles declarados.
- Capacidades especiales (modo de razonamiento, vision, audio): no disponibles segun la informacion proporcionada.
- Compatibilidad con text-generation-inference y endpoints compatibles (etiquetas del Hub).

## Casos de uso
- Evaluacion de tecnicas de compresion estructural: el checkpoint sirve como referencia reproducible para medir NLL y KL frente al modelo completo en un presupuesto fijo del 20 % de unidades MLP eliminadas.
- Despliegue local en estaciones de trabajo con VRAM limitada: al reducir la anchura MLP y permitir cuantizacion posterior INT8/INT4/GGUF, se puede montar un asistente de texto en frances o ingles en equipos que no admiten el modelo completo en BF16.
- Linea base para pipelines de adaptacion local: el autor lo situa junto a RAG y ajuste eficiente como QLoRA, aplicandolo antes de cuantizacion posterior en flujos de adaptacion de modelos.
- Investigacion sobre combinacion poda-cuantizacion: permite estudiar la interaccion entre poda estructurada de MLP y cuantizacion INT8/INT4/GGUF sin gestionar mascaras dispersas.
- Prototipado de aplicaciones de generacion de texto en ingles y frances con requisitos de privacidad y ejecucion local.
- Comparacion de distribuciones de salida: el valor de KL frente al modelo completo (0,7267) permite usar el checkpoint para analizar deriva de comportamiento respecto al original.

## Benchmarks y rendimiento
El autor publica una evaluacion de igual presupuesto (20 % de unidades MLP eliminadas) sobre un conjunto de validacion no visto, con formato de NLL y divergencia KL frente al modelo completo.

| Variante | NLL de referencia completa | NLL con poda por magnitud | NLL de TS2 | KL frente a completa | Tamano de exportacion |
|---|---:|---:|---:|---:|---:|
| Mistral-Small-24B-TS2 | 3,1847 | 4,4409 | 3,5874 | 0,7267 | 37.296,7 MB |

Valores mas bajos de NLL y KL indican mejor calidad. Los datos muestran que TS2 queda por encima del NLL de la referencia completa (3,5874 frente a 3,1847) pero por debajo del de la poda por magnitud (4,4409) al mismo presupuesto de eliminacion.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en BF16: no disponible de forma oficial; como referencia orientativa, un checkpoint de 19,5 mil millones de parametros en BF16 ocupa alrededor de 39 GB en pesos, por lo que requiere hardware profesional para ejecucion sin cuantizar.
- Con cuantizacion posterior INT8 se estima aproximadamente la mitad del peso en memoria, y con INT4/GGUF de 4 bits aproximadamente una cuarta parte; el autor no publica mediciones especificas de VRAM.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, un modelo de este perfil encaja en A100 80 GB o H100 en BF16 y en GPU profesionales con al menos 40-48 GB; para consumer GPU (RTX 4090 de 24 GB, por ejemplo) haria falta cuantizacion INT4/GGUF.
- Encaje en GPU de consumo: no confirmado por el autor; plausible solo con cuantizacion de 4 bits y contexto reducido.
- Opciones de despliegue: transformers y text-generation-inference; el autor indica que el checkpoint es combinable con cuantizacion GGUF, lo que abre la puerta a llama.cpp, Ollama o LM Studio, aunque no se documenta un flujo concreto.
- Latencia y throughput: no publicados.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-Small-24B-TS2 | 19.545.625.600 en metadatos del Hub; 20 % de unidades MLP eliminadas | No disponible | NLL 3,5874 en validacion propia, KL 0,7267 frente al completo | Apache 2.0 | Hugging Face, 162 descargas, 0 likes |
| Mistral-Small-24B-Instruct-2501 | 24B (modelo base) | No disponible en la informacion proporcionada | NLL 3,1847 segun la evaluacion del autor | Apache 2.0 | Hugging Face, modelo base popular del ecosistema Mistral |
| Modelo mistralai/Mistral-Small-24B-Instruct-2501 con poda por magnitud (20 % MLP) | 26.214 de 32.768 unidades MLP por capa | No disponible | NLL 4,4409 segun la evaluacion del autor | Apache 2.0 (derivado) | No se publica un checkpoint; es la referencia de comparacion del autor |
| Otras alternativas de 20-24B densos (por ejemplo, familias Llama o Qwen de tamano equivalente) | No disponible en la informacion proporcionada | No disponible | No disponible | No disponible | No disponible |

En la informacion proporcionada no constan otras alternativas comparadas por el autor. La comparativa se limita al modelo base y a la variante de poda por magnitud que el propio autor usa como referencia.

## Limitaciones y advertencias
- La poda estructural introduce una degradacion medible: NLL de 3,5874 frente a 3,1847 del modelo completo y divergencia KL de 0,7267, lo que implica deriva de comportamiento respecto al modelo original.
- Solo se declaran frances e ingles; el castellano no figura como idioma soportado y no hay evaluaciones en espanol.
- No se han publicado benchmarks estandar (MMLU, HumanEval, GSM8K), por lo que no es posible comparar su rendimiento con modelos contemporaneos usando cifras conocidas.
- La model card es muy breve y no documenta datos de entrenamiento, contexto, cuantizaciones validadas, tool calling ni comportamiento en produccion.
- Adopcion muy baja (162 descargas, 0 likes) y fecha de creacion reciente (25 de diciembre de 2026), sin evidencia comunitaria de calidad ni de estabilidad en despliegues.
- Riesgo de alucinacion no evaluado por el autor; se hereda el riesgo habitual de los modelos generativos de 24B con poda adicional.
- La licencia Apache 2.0 permite uso comercial y modificacion, pero conviene conservar la atribucion al modelo base y revisar los terminos del proyecto hypermnesic.
- El checkpoint no distribuye cuantizaciones oficiales; la combinacion con INT8/INT4/GGUF la cita el autor como posible, no como validada ni medida.
- Existen etiquetas de razonamiento en el ecosistema Instruct de Mistral, pero la informacion proporcionada no indica si este checkpoint las conserva ni como se comporta con ellas.
- Los metadatos del Hub indican 19.545.625.600 parametros frente a la denominacion "24B" del nombre del checkpoint; hay que verificar la cifra real antes de dimensionar despliegues.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/hypermnesic/Mistral-Small-24B-TS2
- Modelo base: mistralai/Mistral-Small-24B-Instruct-2501
- Sitio del autor: https://hypermnesic.ai
- Paper, repositorio de codigo o demo: no disponibles en la informacion proporcionada
