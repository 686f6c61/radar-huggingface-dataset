# Goghor/DeepSeek-V4.1-Flash-1214-A4NX-2.34bpw

## Resumen

DeepSeek-V4.1-Flash-1214-A4NX-2.34bpw es una cuantizacion EXL3 de 2,34 bits por peso del modelo DeepSeek-V4.1-Flash-1214 (revision `1589ebaa`), publicada por el usuario Goghor. Se trata de un modelo de arquitectura Mixture of Experts (MoE) multimodal de tipo image-text-to-text, con 84.760.448.210 parametros totales segun los metadatos del Hub, empaquetado en safetensors para su uso con vLLM y un build especifico para tarjetas NVIDIA CMP 170HX.

La particularidad tecnica principal es el uso del codebook A4NX en lugar del `mul1` estandar de EXL3 para los expertos enrutados. A4NX decodifica cuatro pesos por multiplicacion en operandos enteros de INT8 (-15 a 15), lo que permite ejecutar los expertos sobre los tensor cores INT8 de las CMP 170HX y elimina la aritmetica en punto flotante durante la decodificacion. El checkpoint conserva el modelo completo: entrada de texto e imagen, las tres capas MTP que usa el drafter DSpark y el contexto completo.

El repo ocupa 177,5 GB y esta pensado para servirse en tres CMP 170HX de 64 GB con `LAYER_PARTITION=13,14,13`. No es un checkpoint portable: solo el build de vLLM para CMP 170HX incluye kernels A4NX, por lo que exllamav3 estandar, TabbyAPI y vLLM upstream no pueden cargarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), con capas MTP y tablas Engram; base `deepseek_v41` |
| Parametros totales | 84.760.448.210 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card indica que se conserva "the full context", sin cifra) |
| Tipos de cuantizacion | EXL3 2,34 bpw global (expertos 2,5 bpw en capas 0-23; 2,0 bpw en capas 24-39 y MTP; matrices densas 6 bits EXL3 o INT8) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3 con codebook A4NX en expertos enrutados) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal con atencion que incluye compresor e indexador, expertos compartidos, proyecciones Engram y tres capas MTP (multi-token prediction) empleadas por el drafter DSpark. La cuantizacion reparte la precision de forma heterogenea: los expertos enrutados de las capas 0-23 usan A4NX a 2,5 bpw; los de las capas 24-39 y de las tres capas MTP usan A4NX a 2,0 bpw; atencion, expertos compartidos, proyecciones Engram, el resto de matrices MTP y la LM head se guardan a 6 bits con codebook `mul1`; la torre de vision y los embeddings de tokens permanecen en BF16. El sidecar `int8/dense.safetensors` (7,8 GB) contiene 662 matrices en INT8 (318 matrices densas de texto, 344 slices de fila `wo_a` en 8 slices x 43 capas incluyendo MTP, y la cabeza), derivadas de los pesos FP8 originales (E4M3 con escalas de bloque E8M0 32x32) con una escala por fila de salida.

El codebook A4NX mantiene las teselas 16x16, las rotaciones Hadamard, el trellis y el encoder Viterbi de EXL3, pero cambia la decodificacion: una multiplicacion por constante produce una palabra de 32 bits cuyos ocho nibbles, sumados por pares, dan cuatro pesos enteros entre -15 y 15; la escala se aplica una sola vez al resultado acumulado. El estado del trellis es de 32 bits menos el tamano de paso (24 bits a 2,0 bpw y 22 bits a 2,5 bpw), y los valores se almacenan en el orden del fragmento de operando `m16n8k16`. La calibracion empleo 512 filas de 2.048 tokens (media de 1.232 tokens usados), auto-muestreadas de las respuestas del propio modelo base servido con vLLM, con thinking desactivado, sembradas desde las fuentes de prompts incluidas en exllamav3 (codigo, Wikipedia, C4, tecnicas, multilingues): 1,15 M tokens facturados en 868 peticiones. La convergencia se midio con KLD sobre WikiText-2 frente al original 1214: 0,1376 (mediana 0,0248, ratio de perplejidad 1,096). No se han ejecutado evaluaciones de tareas.

## Capacidades

- Generacion de texto conversacional y multimodal: el pipeline es `image-text-to-text`, con torre de vision en BF16.
- Razonamiento de multiples pasos y modo thinking (la calibracion se hizo con thinking desactivado; el modelo base soporta etiquetas think).
- Generacion de codigo y contenido tecnico, segun las fuentes de calibracion empleadas.
- Decodificacion especulativa mediante las tres capas MTP que consume el drafter DSpark.
- Uso de tablas Engram externas para memoria n-grama, leidas en tiempo de ejecucion desde los shards originales.
- Soporte multilingue: no disponible como lista explicita, aunque la calibracion incluyo fuentes multilingues.
- Tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Servicio de chat multimodal en infraestructura CMP 170HX: el checkpoint esta dimensionado para tres tarjetas de 64 GB con `LAYER_PARTITION=13,14,13`, de modo que permite desplegar un modelo de 84,7 mil millones de parametros con entrada de imagen y texto en hardware de mineria reutilizado, donde el coste por GB de memoria es mucho menor que en A100 o H100.
- Razonamiento y generacion de codigo en produccion: las fuentes de calibracion incluyen codigo y documentacion tecnica, y el modelo conserva el contexto completo, por lo que es adecuado para asistencia de programacion con ventanas largas siempre que se sirva con el build de vLLM indicado.
- Procesamiento de documentos con imagenes: al mantener la torre de vision en BF16 y el pipeline image-text-to-text, puede usarse para extraccion y resumen de informacion en capturas, diagramas o paginas escaneadas.
- Investigacion sobre cuantizacion extrema: el repo documenta el codebook A4NX con decoder de referencia y receta de conversion, lo que lo convierte en una referencia practica para estudiar el compromiso entre bits por peso (2,0 frente a 2,5) y divergencia KL.
- Evaluacion de decodificacion especulativa: las tres capas MTP se conservan cuantizadas a 2,0 bpw, permitiendo medir el impacto de la cuantizacion en el drafter DSpark frente al modelo original.
- Despliegue con vLLM y sidecar INT8: activando `VLLM_EXL3_DENSE_W8` las matrices densas se ejecutan en tensor cores INT8, lo que reduce el coste de las capas no expertas en un servidor dedicado.
- Benchmarking de fidelidad de cuantizacion: el KLD de 0,1376 sobre WikiText-2 permite comparar recetas de conversion (por ejemplo, la release 1017 a 2,2 bpw con 0,207) en un mismo harness.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas en la informacion disponible. La model card indica explicitamente que las evaluaciones de tareas no se han ejecutado. El unico dato de fidelidad es la divergencia KL sobre WikiText-2:

| Metrica | Valor |
|---|---|
| WikiText-2 KLD frente al 1214 original | 0,1376 |
| KLD mediana | 0,0248 |
| Ratio de perplejidad | 1,096 |
| KLD de la release 1017 a 2,2 bpw (harness distinto) | 0,207 |
| Ratio de perplejidad de la release 1017 | 1,133 |

La propia model card advierte que los harnesses son distintos y que la comparacion debe leerse como direccional.

## Requisitos de hardware

- VRAM estimada: el checkpoint pesa 159 GB y 167 GB con el sidecar INT8; el repo completo ocupa 177,5 GB. Ademas, las tablas Engram (203 GB en el repo original, shards 47-48) no se copian y deben descargarse aparte, con lo que el almacenamiento y la memoria necesarios crecen considerablemente.
- GPU recomendadas: tres NVIDIA CMP 170HX de 64 GB (64 + 64 + 64 GB), con `LAYER_PARTITION=13,14,13`. No hay datos de despliegue en A100, H100 ni RTX 4090.
- GPU de consumo: no cabe en ninguna GPU de consumo; el modelo requiere el build especifico de vLLM para CMP 170HX con kernels A4NX.
- Opciones de despliegue: unicamente el build de vLLM para CMP 170HX descrito en la receta `AlexBrandes/cmp170hx-deepseek-v41-flash`. exllamav3 estandar, TabbyAPI y vLLM upstream no pueden cargar el checkpoint. La variable `VLLM_EXL3_DENSE_W8` activa el sidecar INT8 para las matrices densas.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Bitrate / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-A4NX-2.34bpw (este) | 84,76 B totales | no disponible | 2,34 bpw EXL3/A4NX, safetensors | MIT | Hugging Face, requiere build vLLM CMP 170HX |
| Release 1017-based 2.2 bpw del mismo autor | no disponible | no disponible | 2,2 bpw EXL3 | no disponible | no disponible |
| DeepSeek-V4.1-Flash-1214 (base) | 84,76 B totales | no disponible | pesos originales (FP8/BF16) | no disponible | `deepseek-ai/DeepSeek-V4.1-Flash-1214`, revision `1589ebaa` |

Frente a la release 1017 a 2,2 bpw, esta version sube el bitrate a 2,34 bpw para dar 2,5 bpw a los expertos de las capas 0-23 en lugar de las capas 0-6 y 36-39, y reporta un KLD menor (0,1376 frente a 0,207) aunque con harnesses distintos. Frente al modelo base, sacrifica precision numerica a cambio de una reduccion de tamano de aproximadamente un orden de magnitud, a costa de depender de kernels A4NX no disponibles en herramientas estandar.

## Limitaciones y advertencias

- Portabilidad nula: solo el build de vLLM para CMP 170HX incluye kernels A4NX; exllamav3 estandar, TabbyAPI y vLLM upstream no cargan el checkpoint.
- Las tablas Engram no estan incluidas: hay que descargarlas del repo original (shards 47-48, 203 GB) y apuntar `ENGRAM_DIR` a ellas en tiempo de ejecucion.
- No se han ejecutado evaluaciones de tareas; la unica evidencia de calidad es el KLD sobre WikiText-2, que no predice el rendimiento en razonamiento, codigo o tareas multimodales.
- La comparacion con la release 1017 usa harnesses distintos, segun admite la propia model card, por lo que las cifras no son estrictamente comparables.
- La cuantizacion a 2,0 bpw en capas 24-39 y MTP puede degradar de forma desigual la calidad frente a las capas 0-23 a 2,5 bpw; no hay datos por capa.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada; al derivar de un modelo base, hereda los sesgos de este.
- Idiomas soportados no documentados de forma explicita.
- Licencia MIT declarada, lo que permite uso comercial, pero el modelo base y las tablas Engram externas pueden estar sujetos a sus propias condiciones, no detalladas aqui.
- El repo tiene 46 descargas y 1 like, con lo que hay poca validacion comunitaria del funcionamiento de la receta.

## Enlaces

- Hugging Face: https://huggingface.co/Goghor/DeepSeek-V4.1-Flash-1214-A4NX-2.34bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Receta de despliegue: https://github.com/AlexBrandes/cmp170hx-deepseek-v41-flash
- Fork de exllamav3 con rama `a4nx`: https://github.com/AlexBrandes/exllamav3/tree/6cfd44b2fca93bf5420f416a0c05e3563af2f4a0
- Especificacion del codebook A4NX: https://github.com/AlexBrandes/exllamav3/blob/6cfd44b2fca93bf5420f416a0c05e3563af2f4a0/doc/a4nx.md
