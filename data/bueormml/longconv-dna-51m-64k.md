# BueormML/longconv-dna-51m-64k

## Resumen

LongConv-DNA (51.2M) es un modelo de lenguaje causal especializado en secuencias de ADN, desarrollado por BueormML. Su particularidad es que prescinde por completo del mecanismo de atencion y construye la arquitectura sobre convoluciones largas en el dominio de la frecuencia (estilo Hyena con FFT), lo que le permite procesar contextos de hasta 65.536 nucleotidos sin el coste cuadratico tipico de los transformers.

El modelo se entrena sobre el genoma humano de referencia hg38, concretamente sobre los cromosomas 16, 17, 18, 19, 20 y 22, dejando el cromosoma 21 como conjunto de validacion independiente. Con 51,2 millones de parametros y un entrenamiento de 180 millones de tokens en apenas 132 minutos sobre dos GPU T4, es un modelo pequeno y eficiente pensado para tareas de modelado de lenguaje genomico, prediccion de la siguiente base y analisis de regiones largas del genoma.

Su relevancia actual radica en la tendencia hacia modelos genomicos de contexto largo que puedan capturar dependencias a escala de decenas de kilobases (estructura de cromatina, elementos reguladores distales, motivos repetidos) sin recurrir a attention. La licencia Apache 2.0 facilita su uso comercial y su integracion en pipelines de bioinformatica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Convoluciones largas implicitas en frecuencia (estilo Hyena, FFT-conv), sin atencion |
| Parametros totales | 51.204.096 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 65.536 nucleotidos (curriculum 4.096 -> 16.384 -> 65.536) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de secuencias genomicas; alfabeto A, C, G, T) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con codigo custom, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo es un transformer causal alternativo que sustituye la atencion por convoluciones largas implicitas calculadas mediante FFT, siguiendo el paradigma Hyena. Esta eleccion reduce la complejidad computacional frente al contexto cuadratico de la atencion y permite manejar ventanas de 65.536 nucleotidos. El tokenizador es a nivel de base individual (A, C, G, T), con tokens especiales como `<bos>`, y un vocabulario minimo.

El entrenamiento se realizo sobre el genoma humano de referencia hg38, restringido a los cromosomas 16, 17, 18, 19, 20 y 22, con el cromosoma 21 reservado como validacion out-of-distribution. Se procesaron 180 millones de tokens en 2.472 pasos de optimizador, con un curriculum de contexto que crece de 4.096 a 65.536 nucleotidos. El coste total fue de 132,6 minutos en 2 GPU T4. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineacion adicionales; es un modelo de modelado de lenguaje puro (next-token prediction sobre bases).

## Capacidades

- Modelado de lenguaje causal sobre secuencias de ADN: predice la siguiente base dado un contexto de hasta 65.536 nucleotidos.
- Calculo de verosimilitud y bits por base (bits per base) para regiones genomicas, util para scoring de variantes y regiones.
- Captura de dependencias de largo alcance gracias al contexto de 64k y a las convoluciones FFT.
- Inferencia con logits por base (A, C, G, T) accesibles directamente, lo que facilita tareas de clasificacion y ranking.
- No soporta tool calling ni function calling.
- No es un modelo de agentes ni de razonamiento multi-paso en el sentido de los LLM de texto.
- No tiene capacidades multilingues (su alfabeto es genomico).
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Scoring de variantes genomicas: calcular la probabilidad de una base en una posicion concreta y comparar la verosimilitud de la variante frente a la referencia para priorizar variantes potencialmente funcionales.
- Anotacion de regiones no codificantes: usar los bits por base como medida de "sorpresa" para localizar elementos conservados o funcionales en tramos largos del genoma.
- Analisis de contexto largo en regiones regulatorias: aprovechar la ventana de 65.536 nt para modelar interacciones entre elementos distales (enhancers, promotores) sin truncar la secuencia.
- Preentrenamiento base para fine-tuning: al ser un modelo pequeno (51M) y con licencia Apache 2.0, sirve como inicializacion para tareas especificas como prediccion de splicing o de accesibilidad de cromatina.
- Deteccion de motivos y repeticiones: la sensibilidad posicional mostrada en validacion (mejor rendimiento en tramos medios y largos) permite explorar patrones repetidos y estructura de secuencia.
- Filtrado de secuencias en pipelines de bioinformatica: integrar el modelo como scorer para descartar o priorizar lecturas o contigs en funcion de su verosimilitud bajo el modelo.
- Investigacion en arquitecturas sin atencion: util como referencia reproducible para comparar convoluciones FFT frente a transformers en modelado genomico.

## Benchmarks y rendimiento

Los unicos datos publicados son de validacion sobre el cromosoma 21 (held-out) con contexto de 65.536:

| Metrica | Valor | Referencia |
|---|---|---|
| Validation loss | 1,0523 | No disponible |
| Bits per base (global) | 1,5182 | Aleatorio uniforme: 2,000; unigram hg38: ~1,976 |
| Perplexity | 2,864 | Aleatorio uniforme: 4,000 |

| Rango de posicion | Bits / base |
|---|---|
| 0-1024 | 1,6233 |
| 1024-4096 | 1,5562 |
| 4096-16384 | 1,5026 |
| 16384-65536 | 1,5176 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que no aplican a un modelo genomico.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 51,2M parametros; en fp32 ocupa aproximadamente 0,2 GB y en fp16 unos 0,1 GB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; el autor entreno en 2x T4. Una RTX 3060, RTX 4090 o incluso CPU son suficientes para inferencia.
- Cabe en GPU consumer: si, sin problemas, incluidas GPUs de gama baja.
- Opciones de despliegue: al requerir codigo custom (`trust_remote_code=True`), el uso principal es via `transformers` con PyTorch. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. El entrenamiento completo (180M tokens) tardo 132,6 minutos en 2x T4, lo que da una idea de la eficiencia del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LongConv-DNA 51M | 51,2M | 65.536 nt | FFT-conv (Hyena) sin atencion | Apache 2.0 | Hugging Face |
| DNABERT-2 | ~117M | ~512-10k nt | Transformer (attention) | MIT | Hugging Face |
| Nucleotide Transformer | 50M-2.5B | ~1k-12k nt | Transformer | Apache 2.0 / CC-BY | Hugging Face |
| HyenaDNA | 1M-6.6M | hasta 1M nt | Hyena (FFT-conv) | Apache 2.0 | Hugging Face |

No se dispone de comparativas de rendimiento directas entre estos modelos en la informacion proporcionada; los datos de la tabla reflejan caracteristicas arquitectonicas y de licencia conocidas, no resultados de benchmarks comparados.

## Limitaciones y advertencias

- Entrenado solo sobre seis cromosomas de hg38 (16, 17, 18, 19, 20, 22); puede generalizar peor a otras regiones o especies.
- Validacion unicamente en el cromosoma 21; no hay evaluacion en tareas downstream (splicing, variantes, etc.).
- Modelo pequeno (51M) y con solo 180M tokens de entrenamiento: capacidad limitada frente a modelos genomicos de mayor escala.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor; conviene auditar el repositorio antes de usarlo en produccion.
- No se documentan sesgos especificos, pero al entrenarse en genoma humano de referencia puede infrarrepresentar variacion poblacional.
- Riesgo de sobreajuste a las secuencias de entrenamiento; interpretar los bits per base con cautela fuera de hg38.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no esta disenado para diagnostico clinico ni decisiones medicas.
- No hay informacion sobre cuantizacion ni sobre despliegue en frameworks de inferencia de alto rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/BueormML/longconv-dna-51m-64k
- Sitio del autor: https://bueorm.netlify.app
