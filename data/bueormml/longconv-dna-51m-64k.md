# BueormML/longconv-dna-51m-64k

## Resumen

LongConv-DNA 51.2M es un modelo de lenguaje causal especializado en ADN, desarrollado por BueormML y publicado bajo licencia MIT. Su particularidad es que prescinde por completo del mecanismo de atencion: en su lugar utiliza convoluciones largas implícitas en el dominio de la frecuencia (FFT), siguiendo el enfoque Hyena, lo que le permite procesar secuencias de hasta 65.536 nucleotidos con un coste computacional subcuadratico. Con aproximadamente 51,2 millones de parametros, es un modelo compacto orientado a modelado de lenguaje genomico y prediccion de la siguiente base.

El modelo se ha entrenado sobre el genoma de referencia humano hg38, concretamente en los cromosomas 16, 17, 18, 19, 20 y 22, reservando el cromosoma 21 como conjunto de validacion held-out. El entrenamiento cubre 180 millones de tokens en 2472 pasos de optimizacion (unos 132,6 minutos sobre 2 GPU T4) con un curriculum de contexto que escala de 4096 a 65.536 nucleotidos. En validacion alcanza una perdida de 1,0523 y 1,5182 bits por base, frente a 2,0 de una distribucion uniforme y aproximadamente 1,976 del unigrama de hg38.

Su relevancia radica en que demuestra que arquitecturas sin atencion basadas en convoluciones FFT pueden modelar dependencias de muy largo alcance en genomica con un presupuesto de computo muy reducido, lo que lo hace interesante para experimentacion en consumer GPU y para tareas de anotacion genomica a gran escala donde el contexto largo es critico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | longconv_dna (convoluciones largas implicitas FFT, estilo Hyena, sin atencion) |
| Parametros totales | 51.204.096 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | hasta 65.536 nucleotidos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de secuencias de ADN; alfabeto A, C, G, T) |
| Licencia | MIT |
| Formato de pesos | safetensors (requiere trust_remote_code y codigo custom) |

## Arquitectura y entrenamiento

La arquitectura, etiquetada como `longconv_dna`, sustituye la atencion por convoluciones largas implicitas calculadas mediante FFT, en la linea de los modelos Hyena. Esto permite que el coste de mezclar informacion a lo largo de la secuencia crezca de forma mas favorable que la atencion cuadratica, habilitando contextos de 65.536 nucleotidos con solo 51,2M de parametros. El modelo es causal, por lo que se entrena con el objetivo clasico de prediccion de la siguiente base y expone logits sobre un vocabulario reducido (tokens especiales mas A, C, G, T).

El entrenamiento utiliza el genoma humano hg38 restringido a los cromosomas 16, 17, 18, 19, 20 y 22, con el cromosoma 21 reservado para validacion. Se procesaron 180 millones de tokens en 2472 pasos de optimizacion, con un curriculum de longitud de contexto que progresa de 4096 a 16.384 y finalmente a 65.536 nucleotidos. No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineacion, algo esperable en un modelo de modelado genomico. El autor no detalla la composicion exacta del dataset mas alla de los cromosomas empleados ni el numero de capas o dimensiones del modelo.

## Capacidades

- Modelado de lenguaje causal sobre secuencias de ADN: predice la probabilidad de la siguiente base dado un contexto.
- Puntuacion de secuencias genomicas mediante log-probabilidades y bits por base.
- Manejo de contexto muy largo (hasta 65.536 nucleotidos) sin atencion, adecuado para regiones genomicas extensas.
- Asignacion de verosimilitud a variantes o regiones concretas para detectar secuencias atipicas.
- Generacion autoregresiva de secuencias de ADN (muestreo de bases a partir de los logits).
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo de dominio especifico, no un asistente conversacional.
- No dispone de capacidades multilingues, de vision ni de audio.
- No se documenta un modo de razonamiento explicito (thinking) en la informacion disponible.

## Casos de uso

- Puntuacion de variantes genomicas: calcular la log-probabilidad de una region con y sin una variante para priorizar variantes potencialmente deletereas, aprovechando el contexto largo para incluir regiones reguladoras distales.
- Anotacion de elementos funcionales: usar los bits por base por posicion para identificar regiones con baja perplejidad (posiblemente conservadas o funcionales) en ventanas de hasta 65.536 nucleotidos.
- Deteccion de secuencias anomalas: comparar la verosimilitud de fragmentos de ADN foraneo o sintetico frente a la distribucion aprendida de hg38 para filtrar contaminacion o artefactos.
- Preentrenamiento como base para fine-tuning: servir de modelo inicial (51M de parametros, licencia MIT) para tareas downstream como prediccion de sitios de union, splicing o expresion, con bajo coste de computo.
- Experimentacion en consumer GPU: entrenar y evaluar rapidamente variantes de la arquitectura longconv_dna gracias a su tamano reducido y a su coste de mezcla FFT.
- Generacion de secuencias sinteticas de ADN con fines de aumento de datos o diseno, muestreando de la distribucion aprendida condicionada a un prefijo.
- Investigacion en arquitecturas sin atencion: usar el modelo como banco de pruebas para comparar convoluciones FFT frente a transformers en modelado genomico de contexto largo.

## Benchmarks y rendimiento

Los unicos resultados publicados son metricas de validacion sobre el cromosoma 21 held-out con contexto de 65.536 nucleotidos.

| Metrica | Valor |
|---|---|
| Validation loss | 1,0523 |
| Bits per base | 1,5182 |
| Perplexity | 2,864 |
| Referencia uniforme (bits/base) | 2,000 |
| Referencia unigrama hg38 (bits/base) | ~1,976 |
| Referencia uniforme (perplexity) | 4,000 |

| Rango de posicion | Bits por base |
|---|---|
| 0-1024 | 1,6233 |
| 1024-4096 | 1,5562 |
| 4096-16384 | 1,5026 |
| 16384-65536 | 1,5176 |

No se han publicado resultados de benchmarks estandar (por ejemplo, tareas de genomica supervisadas tipo GUE) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 51,2M de parametros, lo que en precision fp32 supone unos 0,2 GB de pesos; en fp16/bf16 aproximadamente 0,1 GB. A esto se suma la memoria de activaciones y buffers FFT, que crece con la longitud de contexto.
- GPU recomendadas: cualquier GPU con suficiente memoria para la longitud de secuencia objetivo; el autor entreno sobre 2 GPU T4, por lo que T4, RTX 3060/4090, A100 o H100 son viables.
- Cabe holgadamente en GPU de consumo: una RTX 3060 de 12 GB o superior puede ejecutar el modelo, aunque contextos de 65.536 nucleotidos incrementan el uso de memoria por activaciones y FFT.
- Opciones de despliegue: al requerir `trust_remote_code` y codigo custom (`longconv_dna`), la via natural es PyTorch con `transformers` y `AutoModelForCausalLM`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. El entrenamiento completo (180M tokens, 2472 pasos) tardo 132,6 minutos en 2 GPU T4, lo que da una idea del orden de magnitud del coste de computo, pero no se publican cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LongConv-DNA 51.2M | 51,2M | 65.536 nt | Convoluciones FFT (Hyena-style), sin atencion | MIT | Hugging Face |
| Nucleotide Transformer (variantes pequenas) | cientos de millones | ~1.000-12.000 nt tipicamente | Transformer | licencias variables | Hugging Face |
| DNABERT-2 | ~117M | ~512-10.000 nt segun configuracion | Transformer (BPE) | MIT/Apache segun version | Hugging Face |
| HyenaDNA | ~1M-50M | hasta cientos de miles de nt | Convoluciones implicitas largas | Apache 2.0 | Hugging Face |

Los datos de comparacion de rendimiento entre estos modelos no estan disponibles en la informacion proporcionada; la tabla recoge solo caracteristicas estructurales conocidas de forma general.

## Limitaciones y advertencias

- Entrenado exclusivamente sobre el genoma humano hg38 (subconjunto de cromosomas), por lo que su distribucion aprendida no cubre otros organismos ni contextos fuera de ese genoma.
- El cromosoma 21 se uso como validacion held-out; el resto de cromosomas no incluidos en entrenamiento no se evaluaron, y el rendimiento fuera de la distribucion de hg38 es incierto.
- Riesgo de sobreajuste a motivos y sesgos composicionales propios del genoma humano; las secuencias con composicion atipica pueden puntuarse de forma poco fiable.
- No es un asistente: no interpreta instrucciones en lenguaje natural ni genera texto; solo modela secuencias de ADN.
- Requiere `trust_remote_code=True` y codigo custom, lo que implica ejecutar codigo del autor; conviene auditar el repositorio antes de usarlo en produccion.
- Solo se entrenaron 180M tokens en 2472 pasos, un presupuesto muy limitado; el modelo es fundamentalmente experimental y no se han publicado evaluaciones en tareas genomicas supervisadas.
- Licencia MIT, que permite uso comercial, pero sin garantias del autor; la calidad en produccion no esta validada.
- No se documentan cuantizaciones oficiales ni soporte en runtimes de inferencia optimizados, lo que limita el despliegue a gran escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BueormML/longconv-dna-51m-64k
- Sitio del autor: https://bueorm.netlify.app
