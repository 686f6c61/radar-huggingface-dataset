# Me-Daniel/Inkling-2-Mini-Metal-GGUF

## Resumen

Inkling 2 Mini es un modelo de lenguaje de arquitectura mixta de expertos (MoE) desarrollado por Thinking Machines, cuyo rasgo distintivo es un bucle de capas: las capas 6 a 17 se ejecutan tres veces sobre los mismos pesos de experto, lo que aumenta la profundidad efectiva del cómputo sin incrementar el número de parametros. El modelo base cuenta con 26.070.387.712 parametros totales. Esta ficha corresponde a una cuantizacion GGUF del modelo base, publicada por el usuario Me-Daniel bajo el identificador `Me-Daniel/Inkling-2-Mini-Metal-GGUF`, optimizada para su ejecucion en Apple Silicon mediante llama.cpp.

La relevancia de esta publicacion no reside en el modelo original sino en el trabajo de cuantizacion: el autor aplica una asignacion de bits guiada por el coste medido por capa, un refinador de redondeo para las proyecciones gate/up de los expertos y conserva las proyecciones down de los expertos de las capas 0 a 19 en formato NVFP4 extraidas bit a bit de los pesos originales. El resultado es un archivo de 11,66 GB que, segun las mediciones del autor, presenta entre un 6,9 % y un 7,9 % menos de deriva (divergencia KL) respecto al modelo original que la cuantizacion UD-IQ3_XXS de Unsloth, sin ocupar mas espacio.

El modelo esta pensado para generacion de texto conversacional y razonamiento, con soporte de tool calling y modo de razonamiento extenso. Se distribuye bajo licencia Apache 2.0 y esta orientado a equipos con macOS y GPU integrada, aunque tambien puede ejecutarse en otras plataformas compatibles con llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) con bucle de capas (capas 6 a 17 ejecutadas tres veces sobre los mismos pesos) |
| Parametros totales | 26.070.387.712 |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (configurado en el ejemplo de uso; el modelo base podria soportar mas, no confirmado) |
| Tipos de cuantizacion | IQ3_XXS (11,66 GB), IQ2_XXS (8,9 GB); proyecciones down de expertos de capas 0-19 en NVFP4 |
| Idiomas soportados | no disponible (la model card no detalla el conjunto de idiomas; los tests incluyen aleman e ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con una innovacion estructural: un segmento de capas (de la 6 a la 17) se repite tres veces reutilizando los mismos pesos de experto, lo que incrementa el numero de pasos de computo efectivos sin aumentar el recuento de parametros. Las proyecciones down de los expertos de las capas 0 a 19 se distribuyen en el modelo original en formato NVFP4 (punto flotante de 4 bits), y esta cuantizacion las conserva bit a bit.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La model card de esta cuantizacion no detalla esos aspectos. El trabajo de cuantizacion si describe su metodologia: medicion del coste de compresion por capa (incluido el nucleo con bucle), asignacion de bits donde la perdida es mayor, y un refinador de redondeo para 22 de las 24 matrices gate/up de expertos que selecciona los codigos que minimizan la desviacion de la salida de la capa sobre texto real. Ambos pasos se apoyan en el trabajo del DASLab del IST Austria (teorema de linealidad y redondeo con retroalimentacion de error de GPTQ).

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento extenso con modo de pensamiento (etiquetas think), con presupuesto de razonamiento configurable (el ejemplo de uso lo limita a 16.384 tokens).
- Tool calling / function calling: la model card reporta 5 de 5 llamadas a herramientas validas en las comprobaciones de sanidad.
- Razonamiento matematico basico: 30 de 30 problemas de aritmetica de primaria resueltos correctamente en las pruebas del autor.
- Manejo de contexto largo: se verifico la recuperacion de un dato oculto a 16.000 tokens de profundidad en el contexto.
- Generacion de codigo (Python, JavaScript, Rust) segun las areas de evaluacion empleadas.
- Capacidad multilingue parcial: los tests incluyen texto en aleman e ingles, aunque no se especifica la cobertura completa de idiomas.

## Casos de uso

- Asistente conversacional local en Mac: con 11,66 GB y un contexto de 32K tokens, el modelo cabe en equipos de 24 GB o mas de memoria unificada y permite mantener conversaciones multi-turno con contexto amplio sin conexion a servicios externos.
- Razonamiento con tool calling en agentes: el soporte verificado de llamadas a funciones y el modo de pensamiento permiten construir agentes que planifican y ejecutan pasos intermedios, con el presupuesto de razonamiento acotado para evitar bucles.
- Generacion y revision de codigo en local: el modelo mantiene baja deriva respecto al original en Python (KL 0,01283) y JavaScript (KL 0,01016), lo que lo hace adecuado para autocompletado y explicacion de codigo en entornos de desarrollo sin GPU dedicada.
- Procesamiento de documentacion tecnica: la baja divergencia en articulos de Wikipedia en ingles (KL 0,02068) y en papers de arXiv (KL 0,01774) lo hace util para resumir y extraer informacion de documentacion cientifica y enciclopedica.
- Prototipado de pipelines de IA en Apple Silicon: al ejecutarse con llama.cpp y soportar `llama-server`, se puede desplegar como servidor local compatible con la API de endpoints para pruebas de integracion.
- Educacion y tutoria automatizada: el rendimiento perfecto en problemas aritmeticos de primaria y la capacidad de razonamiento paso a paso lo hacen apropiado para asistentes de aprendizaje con explicaciones detalladas.
- Investigacion sobre cuantizacion: el propio archivo sirve como referencia reproducible para estudiar el impacto de distintas estrategias de asignacion de bits en modelos MoE con bucles de capas.

## Benchmarks y rendimiento

Los datos disponibles miden la divergencia KL respecto al modelo original (menor es mejor), no benchmarks estandar de tareas. Se comparan con la cuantizacion UD-IQ3_XXS de Unsloth:

| Area (texto de test) | Este archivo (KL) | Unsloth UD-IQ3_XXS (KL) | Diferencia |
|---|---|---|---|
| Codigo Python | 0,01283 | 0,01415 | 12,4 % menor |
| Codigo JavaScript | 0,01016 | 0,01076 | 6,0 % menor |
| Wikipedia en aleman | 0,02436 | 0,02599 | 6,2 % menor |
| Wikipedia en ingles | 0,02068 | 0,02328 | 10,5 % menor |
| Papers de matematicas (arXiv) | 0,01774 | 0,01764 | 1,3 % mayor |

Resultado global: 6,9 % menos deriva (IC 95 %: 4,8 % a 9,1 %). Frente a los pesos exactos del original, la mejora es del 7,9 % (IC 95 %: 5,5 % a 10,2 %). El archivo de 8,9 GB presenta un 23 % menos de deriva que Ora 2.6bpw en documentos y un 6 % menos que Unsloth UD-IQ2_XXS en documentos, con resultados equivalentes en chat.

Comprobaciones de sanidad: 30/30 problemas aritmeticos correctos, 5/5 llamadas a herramientas validas, recuperacion de un dato a 16K tokens de contexto y ausencia de bucles de repeticion en 10 respuestas largas.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: el archivo de 11,66 GB requiere un Mac con 24 GB o mas de memoria unificada para funcionar con holgura y contexto de 16K. El proceso completo alcanzo un pico de 13,9 GB con el contexto lleno a 16K tokens.
- Equipos de 16 GB: usar el archivo de 8,9 GB (`Inkling-2-Mini-Metal-8.9G.gguf`), que cabe en los 11,45 GB que macOS asigna a la GPU por defecto con contexto de 16K. Para los archivos mayores hay que elevar el limite con `sudo sysctl iogpu.wired_limit_mb=13000`.
- GPU recomendadas: Apple Silicon (M-series) con 24 GB o mas; en otras plataformas, cualquier GPU compatible con llama.cpp con memoria suficiente para el archivo elegido.
- Despliegue: llama.cpp build b12672 o superior (necesario para soporte completo en GPU de Inkling 2). Comandos: `llama-cli` con `-ngl 99 --jinja -c 32768 --temp 1.0 --reasoning-budget 16384`, o `llama-server -hf Me-Daniel/Inkling-2-Mini-Metal-GGUF`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano del archivo | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Metal-GGUF (este) | 26,07 B | 32K (configurado) | 11,66 GB / 8,9 GB | Apache 2.0 | Menor deriva KL que Unsloth en 4 de 5 areas |
| Unsloth UD-IQ3_XXS (Inkling 2 Mini) | 26,07 B | no disponible | similar (IQ3_XXS) | Apache 2.0 | Referencia de comparacion; deriva KL mayor |
| ISTA-DASLab GSQ-RCO-GGUF (Inkling 2 Mini) | 26,07 B | no disponible | 11,4 GB (el mayor) | Apache 2.0 | Publicado por DASLab; el archivo previo del autor tenia menor KL en las cinco areas |
| Ora 2.6bpw (Inkling 2 Mini) | 26,07 B | no disponible | 8,45 GB | Apache 2.0 | El archivo de 8,9 GB de este repo es un 23 % mas cercano al original en documentos |

Todas las alternativas comparadas son cuantizaciones del mismo modelo base (Inkling 2 Mini), por lo que la comparacion se centra en la fidelidad de la cuantizacion y el tamano, no en capacidades del modelo.

## Limitaciones y advertencias

- La model card del modelo base advierte sobre bucles de razonamiento largos; se recomienda acotar el presupuesto de pensamiento (16K tokens en el ejemplo) y usar temperatura 1.0.
- La deriva en papers de matematicas es ligeramente superior a la de Unsloth (1,3 % mayor, dentro del ruido estadistico); es el area con peor fidelidad relativa.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no cuantificado en la informacion disponible.
- No se detalla la cobertura de idiomas; solo se verifico texto en ingles y aleman.
- El archivo de 11,6 GB fue reemplazado el 3 de diciembre: si se descargo antes, hay que volver a descargarlo. Lo mismo ocurre con el archivo de 8,9 GB (actualizado el 6 de diciembre).
- En Macs de 16 GB, los archivos grandes requieren elevar el limite de memoria de la GPU y dejan poco margen para otras aplicaciones.
- Requiere una build reciente de llama.cpp (b12672 o superior); versiones anteriores pueden no soportar la arquitectura o el formato NVFP4 de las proyecciones down.
- Licencia Apache 2.0 permite uso comercial, pero las limitaciones del modelo base (sesgos, alucinaciones) se heredan en la cuantizacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Me-Daniel/Inkling-2-Mini-Metal-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Cuantizaciones de DASLab: https://huggingface.co/ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF
- Paper del teorema de linealidad (DASLab): https://arxiv.org/abs/2411.17525
- Paper de GPTQ: https://arxiv.org/abs/2210.17323
- Repositorio de llama.cpp: no disponible en la informacion proporcionada (referenciado como build b12672)
