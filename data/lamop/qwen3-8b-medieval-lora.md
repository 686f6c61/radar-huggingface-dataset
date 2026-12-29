# LaMOP/qwen3-8b-medieval-lora

## Resumen

LaMOP/qwen3-8b-medieval-lora es un adaptador LoRA/QLoRA desarrollado por LaMOP para reconocimiento de entidades nombradas (NER) en textos en latin y frances medieval. No es un modelo autonomo: requiere cargarse sobre el modelo base Qwen/Qwen3-8B, un transformer denso de 8.000 millones de parametros. El adaptador anade 43,6 millones de parametros entrenables (0,53 % del total) y transforma la salida del modelo base en un objeto JSON con spans etiquetados (PER, LOC, MISC, NORP).

El interes practico reside en que el modelo base obtiene un F1 micro de 0,5755 en la tarea, mientras que el adaptador lo eleva a 0,9150 sobre el conjunto de desarrollo proporcionado (348 textos, 322 spans de referencia). El adaptador se entrena con QLoRA (cuantizacion NF4 de 4 bits) en una unica GPU NVIDIA L40S durante aproximadamente 1 hora y 23 minutos, lo que lo hace reproducible en hardware de gama profesional media.

La relevancia actual es doble: por un lado, demuestra que un ajuste LoRA de bajo coste puede especializar un LLM generalista en una tarea estructurada de humanidades digitales; por otro, publica una evaluacion detallada con metricas exactas de multiconjunto que permiten auditar el rendimiento real del adaptador frente al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (modelo base Qwen/Qwen3-8B) + adaptador LoRA/QLoRA |
| Parametros totales | 8.000 millones (modelo base) + 43.646.976 parametros entrenables del adaptador (0,5301 %) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (longitud maxima usada en entrenamiento); contexto nativo del modelo base no disponible en la informacion proporcionada |
| Tipos de cuantizacion | NF4 de 4 bits con doble cuantizacion, calculo en bf16 (QLoRA); el adaptador se distribuye en safetensors |
| Idiomas soportados | Latin (la) y frances medieval (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); el modelo base se carga por separado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3-8B (revision b968826d9c46dd6066d109eabc6255188de91218) mediante QLoRA: el modelo base se cuantiza en NF4 de 4 bits con doble cuantizacion y calculo en bf16, y se entrenan adaptadores LoRA de rango 16, alpha 32 y dropout 0,05 sobre los modulos q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj. El objetivo es modelizacion causal sobre el corpus, con la perdida NER enmascarada sobre el prompt para que el modelo aprenda unicamente a generar la respuesta JSON.

El entrenamiento se realizo durante 1 epoch y 847 steps, con batch por dispositivo de 4 y acumulacion de 4 (16 ejemplos efectivos), longitud maxima de 2.048 tokens, optimizador paged_adamw_8bit, learning rate 2e-4 con scheduler coseno y warmup del 3 %, gradient clipping de 0,3 y semilla 42. La duracion total fue de 5.006 segundos (aproximadamente 1 hora y 23 minutos) en una NVIDIA L40S de 46 GB, con un pico de memoria de 23,99 GB. El stack de software fue Python 3.13, PyTorch 2.9.1+cu128, Transformers 4.57.6, PEFT 0.18.1, Accelerate 1.12.0, bitsandbytes 0.48.2 y CUDA 12.8. No se garantiza reproducibilidad bit a bit.

La innovacion tecnica destacable es el formato de salida estructurado: el modelo genera un objeto JSON con la forma `{"spans":[{"surface":"Hugo","label":"PER"}]}`, recopilando cada superficie exactamente como aparece en el texto original y en orden de aparicion, sin offsets ni markdown. El prompt de sistema restringe las etiquetas posibles a PER, LOC, MISC y NORP, y la evaluacion usa generacion greedy con max_new_tokens=256 y desactiva el modo thinking del modelo base.

## Capacidades

- Reconocimiento de entidades nombradas en latin y frances medieval con las etiquetas PER (persona), LOC (lugar), MISC (miscelanea) y NORP (grupo nacional, religioso o politico).
- Generacion de salida JSON estructurada con spans de superficie y etiqueta, sin offsets de caracteres.
- Extraccion de entidades en orden de aparicion en el texto original.
- Procesamiento de textos de hasta 2.048 tokens por segmento.
- Conversacion multi-turno mediante el chat template de Qwen3 (con `enable_thinking=False` en el ejemplo de inferencia).
- Capacidad de generacion de texto general heredada del modelo base Qwen3-8B, aunque el adaptador esta especializado en NER.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada para este adaptador.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Digitalizacion de corpus diplomaticos medievales: el adaptador extrae personas, lugares y grupos religiosos o politicos de transcripciones en latin y frances medieval, generando JSON listo para alimentar bases de datos prosopograficas o indices onomasticos. Es adecuado porque el F1 micro de 0,9150 sobre el conjunto de desarrollo supera ampliamente al modelo base (0,5755).
- Enriquecimiento de ediciones criticas digitales: sobre textos ya transcritos, el modelo anota entidades para enlazarlas con autoridades externas (por ejemplo, ficheros de autoridad de bibliotecas) mediante un pipeline que valida cada superficie contra el texto fuente.
- Construccion de indices de nombres propios en repositorios documentales: el modelo procesa segmentos de hasta 2.048 tokens y devuelve spans en orden de aparicion, lo que facilita la generacion de indices ordenados sin postprocesado complejo.
- Analisis de redes sociales historicas: la extraccion consistente de etiquetas PER, LOC y NORP permite construir grafos de co-ocurrencia entre personajes, lugares e instituciones a partir de grandes colecciones de cartas y actas.
- Investigacion en humanidades digitales con presupuesto limitado: el adaptador cabe en una GPU consumer o profesional media gracias a la cuantizacion NF4 (pico de 23,99 GB en entrenamiento con L40S; en inferencia, el modelo base en 4 bits ocupa aproximadamente 5-6 GB), lo que permite ejecutar el pipeline en estaciones de trabajo locales.
- Clasificacion previa en pipelines de recuperacion documental: el modelo puede etiquetar entidades en fragmentos candidatos antes de un paso de busqueda o validacion humana, reduciendo el volumen de revision manual.
- Prototipado de asistentes de investigacion para archivos historicos: integrado en un chat multi-turno, el modelo responde a peticiones del tipo "extrae las personas y lugares de este pasaje" y devuelve JSON validable por la aplicacion.

## Benchmarks y rendimiento

Evaluacion sobre el conjunto de desarrollo proporcionado: 348 textos y 322 spans de referencia, generacion greedy con max_new_tokens=256. La metrica compara multiconjuntos exactos de surface + label; los JSON y spans invalidos cuentan como falsos positivos.

| Medida | Modelo base | Adaptador LoRA |
|---|---:|---:|
| F1 PER+LOC | 0,6907 | 0,9275 |
| F1 PER | 0,7869 | 0,9456 |
| F1 LOC | 0,5375 | 0,8806 |
| F1 NORP | 0,3000 | 0,8780 |
| F1 micro, todas las etiquetas | 0,5755 | 0,9150 |
| Respuesta exacta por texto | 0,6006 | 0,9109 |
| JSON invalidos | 7 | 0 |

Detalle del adaptador por etiqueta:

| Etiqueta | Precision | Recall | F1 | Spans de referencia |
|---|---:|---:|---:|---:|
| PER | 0,9375 | 0,9538 | 0,9456 | 173 |
| LOC | 0,8676 | 0,8939 | 0,8806 | 66 |
| NORP | 0,8889 | 0,8675 | 0,8780 | 83 |
| PER+LOC (micro) | 0,9180 | 0,9372 | 0,9275 | 239 |
| Todas las etiquetas (micro) | 0,9108 | 0,9193 | 0,9150 | 322 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con el modelo base en NF4 de 4 bits y el adaptador cargado, el consumo se situa en torno a 5-6 GB de VRAM para el modelo; el pico de memoria durante el entrenamiento fue de 23,99 GB en una L40S de 46 GB.
- GPU recomendadas: NVIDIA L40S (usada en el entrenamiento), A100, H100 para entrenamiento o inferencia de alto throughput; RTX 4090 (24 GB) es suficiente para inferencia en 4 bits e incluso para reproducir el entrenamiento segun el pico de memoria reportado.
- Cabe en GPU consumer: si, en tarjetas con al menos 8 GB de VRAM usando cuantizacion NF4; en RTX 3060 de 12 GB o superiores es viable con holgura.
- Opciones de despliegue: el ejemplo oficial usa Transformers + PEFT + bitsandbytes + Accelerate. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada; la naturaleza de adaptador PEFT hace que el despliegue estandar sea via Transformers con PeftModel.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El ejemplo usa generacion greedy con max_new_tokens=256, lo que sugiere respuestas cortas y latencias moderadas, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 NER (conjunto de desarrollo) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LaMOP/qwen3-8b-medieval-lora (adaptador sobre Qwen3-8B) | 8.000 M base + 43,6 M adaptador | 2.048 tokens en entrenamiento | 0,9150 micro (todas las etiquetas) | Apache 2.0 | Hugging Face (PEFT) |
| Qwen/Qwen3-8B (modelo base sin adaptador) | 8.000 M | no disponible en la informacion | 0,5755 micro | Apache 2.0 (segun el modelo base) | Hugging Face |
| Otros adaptadores NER para latin medieval | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas especializadas en NER historico no esta disponible en la informacion proporcionada. El unico punto de comparacion directo es el modelo base Qwen3-8B, sobre el que el adaptador mejora el F1 micro en 0,3395 puntos absolutos y elimina los 7 JSON invalidos observados en el modelo base.

## Limitaciones y advertencias

- La metrica surface + label no garantiza la identificacion de una ocurrencia precisa cuando el mismo nombre se repite o esta incluido en una palabra mas larga.
- El modelo no produce offsets de caracteres fiables; cualquier aplicacion que necesite posiciones exactas debe calcularlas por separado.
- Las anotaciones de entrenamiento son potencialmente ruidosas y el corpus incluye ejemplos sinteticos.
- Riesgo de alucinacion: el modelo puede inventar una superficie, una etiqueta o un JSON invalido; se recomienda validacion aplicativa del JSON y comprobacion de que cada surface aparece en el texto fuente.
- La longitud de contexto usada en entrenamiento es de 2.048 tokens; para documentos largos hay que segmentar y aumentar max_new_tokens si es necesario.
- El adaptador esta especializado en latin y frances medieval; su rendimiento fuera de esos idiomas o en textos modernos no esta documentado.
- Es un adaptador, no un modelo autonomo: requiere cargar Qwen/Qwen3-8B y la revision concreta indicada para reproducir las metricas.
- La licencia Apache 2.0 cubre el adaptador; el uso comercial del modelo base Qwen3-8B debe verificarse en su propia licencia.
- No se garantiza reproducibilidad bit a bit del entrenamiento.
- El conjunto de evaluacion es pequeno (348 textos, 322 spans), por lo que las metricas tienen incertidumbre estadistica no reportada.

## Enlaces

- Hugging Face: https://huggingface.co/LaMOP/qwen3-8b-medieval-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Repositorio PEFT: https://github.com/huggingface/peft
- Repositorio Transformers: https://github.com/huggingface/transformers
- Repositorio bitsandbytes: https://github.com/bitsandbytes-foundation/bitsandbytes
