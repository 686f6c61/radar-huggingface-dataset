# FastFlowLM/LFM3-1.7B-NPU2

## Resumen

LFM3-1.7B-NPU2 es un paquete de despliegue del modelo LiquidAI/LFM3-1.7B, desarrollado por LiquidAI y empaquetado por el proyecto FastFlowLM para ejecutarse en la NPU AMD Ryzen AI (arquitectura XDNA2). El modelo original es un transformer hibrido de 1.700 millones de parametros con una mezcla de capas de convolucion corta con compuerta, atencion de ventana deslizante y atencion completa, disenado para generacion de texto conversacional con capacidad de razonamiento y uso de herramientas.

La relevancia de esta ficha radica en que es una de las primeras distribuciones practicas de un modelo de 1,7B ejecutandose integramente en una NPU de consumo de AMD, sin GPU dedicada, a traves del runtime FastFlowLM. El paquete incluye los pesos ya convertidos al formato propietario `model.q4nx` desde la cuantizacion QAD-Q4_0 del modelo GGUF original de LiquidAI, junto con tokenizador y plantilla de chat.

El modelo soporta hasta 32.000 tokens de contexto en FastFlowLM (aunque la arquitectura original admite 256.000), activa el modo de razonamiento por defecto mediante etiquetas think y utiliza el formato XML estilo Qwen para llamadas a herramientas. La distribucion esta regida por la LFM Open License v1.0, con uso comercial libre para organizaciones por debajo del umbral de ingresos que fija la licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 24 capas (13 de convolucion corta con compuerta de ancho 7, 5 de atencion con ventana deslizante de 256 y 6 de atencion completa) |
| Parametros totales | 1.700 millones (1,7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.000 tokens en FastFlowLM; 256.000 tokens en la arquitectura original |
| Tipos de cuantizacion | QAD-Q4_0 en pesos principales; Q4_1 en embeddings y cabeza LM (tied) |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (tag: other) |
| Formato de pesos | `model.q4nx` (formato propietario de FastFlowLM, convertido desde GGUF QAD-Q4_0) |
| Dimension oculta | 2048 |
| Dimension FFN | 7680 |
| Cabezas de atencion | 16 query / 4 KV, dimension de cabeza 128, compuerta sigmoide por cabeza |
| Normalizacion | Sandwich RMSNorms |
| Vocabulario | 128.000 tokens |
| Formato de prompt | ChatML |
| Runtime requerido | FastFlowLM 1.0.11 o superior |
| Muestreo recomendado | temperature 0.1, top_k 50, repetition penalty 1.1 |

## Arquitectura y entrenamiento

La arquitectura es un transformer hibrido con 24 capas que alternan tres tipos de bloque: 13 capas de convolucion corta con compuerta (ancho de kernel 7), 5 capas de atencion con ventana deslizante de 256 tokens y 6 capas de atencion completa. El modelo emplea 16 cabezas de consulta y 4 de clave/valor, con dimension de cabeza 128, una compuerta de atencion sigmoide por cabeza y normalizacion RMSNorm aplicada en configuracion sandwich. La dimension oculta es 2048 y la FFN es de 7680, con un vocabulario de 128.000 tokens. Esta combinacion de convoluciones locales y atencion de ventana reducida con pocas capas de atencion completa permite ventanas de contexto efectivas muy largas con coste cuadratico contenido.

Los pesos de esta distribucion son la version QAD-Q4_0 (cuantizacion con destilacion consciente de la cuantizacion, quantization-aware distillation) publicada por LiquidAI en formato GGUF, convertidos por FastFlowLM al formato `model.q4nx`. El embedding y la cabeza LM (con pesos ligados) se almacenan en Q4_1. No se dispone de informacion detallada en la model card sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

Una caracteristica destacada del despliegue es que la NPU calcula en bf16, por lo que los logits difieren ligeramente de una ejecucion de referencia en PyTorch sobre los mismos pesos cuantizados. Existe un modo alternativo (`LFM3_DECODE=conv`) que ejecuta las capas de atencion en CPU y mejora ligeramente la precision a costa de menor velocidad de decodificacion.

## Capacidades

- Generacion de texto conversacional en formato ChatML, con plantilla de chat incluida en el paquete.
- Razonamiento con modo de pensamiento activado por defecto mediante etiquetas think, desactivable en tiempo de ejecucion.
- Llamadas a herramientas (tool calling / function calling) siguiendo el formato XML estilo Qwen.
- Razonamiento matematico, evidenciado por el rendimiento en GSM8K.
- Procesamiento de contexto largo: hasta 32.000 tokens operativos en FastFlowLM y hasta 256.000 en la arquitectura base.
- Despliegue como servidor compatible con la API de OpenAI mediante `flm serve`.
- Ejecucion integra en NPU AMD Ryzen AI (XDNA2) sin requerir GPU dedicada.
- Capacidades multilingues: no disponible (la model card no detalla idiomas soportados).

## Casos de uso

- Asistencia conversacional local en portatiles Ryzen AI: el modelo se ejecuta integramente en la NPU del PC, lo que permite un asistente de texto con modo de razonamiento activado por defecto sin consumir GPU ni conexion a la nube, con 32.000 tokens de contexto para mantener el hilo de conversacion.
- Servidor local compatible con OpenAI para prototipos de agentes: con `flm serve lfm3:1.7b` se obtiene un endpoint OpenAI-compatible contra el que se pueden apuntar frameworks de agentes; el soporte de tool calling en XML estilo Qwen permite encadenar llamadas a herramientas con el esquema esperado por dichos frameworks.
- Razonamiento matematico asistido en entornos sin GPU: el 81,3 % en las primeras 150 preguntas de GSM8K con decodificacion greedy y sin modo de pensamiento (y 84,0 % ejecutando la atencion en CPU) lo hace adecuado para tutores o calculadoras de paso a paso en dispositivos ligeros.
- Procesamiento de documentos de hasta 32.000 tokens: tareas de resumen, extraccion de entidades o preguntas sobre articulos largos se benefician de la ventana de contexto operativa en FastFlowLM, aunque con la caida de velocidad de decodificacion esperada (24 tokens/s a 32k frente a 41 tokens/s a 1k).
- Generacion de codigo asistida en IDE con ejecucion local: el modelo puede integrarse mediante el servidor OpenAI-compatible para autocompletar y explicar codigo en estaciones de trabajo AMD Ryzen, manteniendo los datos en el equipo.
- Evaluacion y benchmarking de NPU para equipos de IA embebida: el paquete incluye datos de referencia (perplejidad WikiText-2 y GSM8K) que permiten reproducir y comparar el rendimiento de la NPU XDNA2 frente a ejecuciones de PyTorch.
- Filtrado y clasificacion de texto en pipelines de datos: las altas tasas de prefill (5.011 a 7.911 tokens/s segun contexto) permiten procesar lotes de entradas con un modelo cuantizado de 1,7B antes de analisis posteriores.
- Offline computing sensible a la privacidad: por su despliegue completamente local en NPU, sirve para aplicaciones donde los datos no pueden salir del dispositivo, con hasta 32.000 tokens de contexto.

## Benchmarks y rendimiento

Rendimiento en FastFlowLM v1.0.18 sobre AMD Ryzen AI MAX+ PRO 395, solo NPU:

| Contexto | 1k | 2k | 4k | 8k | 16k | 32k |
|---|---:|---:|---:|---:|---:|---:|
| Decode (tokens/s) | 41 | 40 | 39 | 36 | 31 | 24 |
| Prefill (tokens/s) | 7054 | 7911 | 7748 | 7052 | 6153 | 5011 |

Precision comparada con la referencia en PyTorch sobre los mismos pesos cuantizados:

| Prueba | Referencia PyTorch | FastFlowLM en NPU |
|---|---:|---:|
| Perplejidad WikiText-2 (6,1k tokens) | 19,23 | 20,16 |
| GSM8K, primeras 150 preguntas del test (greedy, sin thinking) | n/a | 81,3 % |

Notas adicionales publicadas: la salida greedy en los prompts dorados del proyecto es identica a la referencia; ejecutar las capas de atencion en CPU (`LFM3_DECODE=conv`) sube GSM8K al 84,0 % con menor velocidad de decodificacion. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- GPU/NPU: se ejecuta en NPU AMD Ryzen AI (XDNA2). La medicion publicada corresponde a un AMD Ryzen AI MAX+ PRO 395 usando solo NPU.
- VRAM: el repo ocupa 1,6 GB con pesos Q4_0/Q4_1; la memoria de la NPU o del sistema necesaria no se detalla en la model card y debe comprobarse con FastFlowLM.
- Consumer GPU: no aplica como requisito principal; esta distribucion es especifica para NPU AMD Ryzen AI y no funcionara con el runtime estandar de CUDA.
- Opciones de despliegue: unicamente FastFlowLM (version 1.0.11 o superior), mediante los comandos `flm run lfm3:1.7b` y `flm serve lfm3:1.7b`. No se ejecuta con vLLM, llama.cpp ni Ollama en este formato `model.q4nx`.
- Latencia y throughput: publicados en la tabla de benchmarks: 41 tokens/s de decodificacion a 1k de contexto bajando a 24 tokens/s a 32k; prefill entre 5.011 y 7.911 tokens/s.
- Modo alternativo: `LFM3_DECODE=conv` desplaza las capas de atencion a CPU, con mayor precision y menor velocidad de decodificacion.

## Comparativa con modelos similares

Comparacion con el modelo base y con otros empaquetados de la misma familia orientados a despliegue local:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-NPU2 (FastFlowLM) | 1,7B | 32k en FastFlowLM (256k arquitectura) | GSM8K 81,3 % sin thinking en NPU; perplejidad WikiText-2 20,16 | LFM Open License v1.0 | Solo NPU AMD Ryzen AI via FastFlowLM |
| LiquidAI/LFM3-1.7B (modelo base) | 1,7B | 256k | No disponible en la informacion | LFM Open License v1.0 | Hugging Face, pesos completos |
| LFM3-1.7B-GGUF (referencia QAD-Q4_0) | 1,7B | 256k | No disponible en la informacion | LFM Open License v1.0 | GGUF para runtimes compatibles |

No se dispone en la informacion proporcionada de comparaciones con modelos de otra familia.

## Limitaciones y advertencias

- Este paquete solo funciona con FastFlowLM 1.0.11 o superior y en NPU AMD Ryzen AI (XDNA2); no es un GGUF generico interoperable con otros runtimes.
- La cuantizacion QAD-Q4_0 introduce una degradacion medible en precision: la perplejidad de WikiText-2 sube de 19,23 (referencia PyTorch con los mismos pesos) a 20,16 en la NPU, y los logits en bf16 difieren ligeramente de la referencia.
- A 32.000 tokens de contexto la velocidad de decodificacion cae a 24 tokens/s, un 41 % menos que a 1k; hay que planificar la latencia en produccion segun la longitud de contexto.
- El modelo tiene 1,7B parametros; se espera mayor riesgo de alucinacion y menor fiabilidad en tareas complejas de razonamiento que modelos sustancialmente mayores. No se publican datos de HumanEval, MMLU ni otros benchmarks generales que permitan acotar este riesgo.
- La model card no detalla los idiomas soportados, por lo que no se garantiza un rendimiento multilingue mas alla del ingles.
- El modo de razonamiento (etiquetas think) esta activado por defecto; en aplicaciones de baja latencia debe desactivarse y validar el impacto en calidad.
- La licencia LFM Open License v1.0 permite uso comercial solo a organizaciones por debajo del umbral de ingresos que fija el texto de la licencia; debe leerse antes de cualquier despliegue comercial.
- El runtime de FastFlowLM se licencia por separado del modelo; el paquete no incluye permisos implicitos sobre el runtime.
- La precision del 81,3 % en GSM8K corresponde a las primeras 150 preguntas del conjunto de test con decodificacion greedy y sin thinking; no debe extrapolarse a modo thinking ni a otras metricas.
- La model card no describe sesgos conocidos ni la composicion de los datos de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FastFlowLM/LFM3-1.7B-NPU2
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia LFM Open License v1.0: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/LICENSE
- Repositorio de FastFlowLM: https://github.com/FastFlowLM/FastFlowLM
