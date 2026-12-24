# Me-Daniel/Qwen4-35B-A3B-GGUF

## Resumen
Qwen4-35B-A3B-GGUF es una coleccion de cuantizaciones GGUF del modelo Qwen4-35B-A3B de Qwen, un modelo de mezcla de expertos (MoE) de 35.000 millones de parametros totales con 3.000 millones de parametros activos por token, disenada por Me-Daniel para ejecutarse en Macs con Apple Silicon y en GPUs con llama.cpp. Su particularidad arquitectonica es que el modelo original incluye una tabla de n-gramas de 20.000 millones de parametros que llama.cpp lee desde el SSD, de modo que la parte que se carga en GPU puede quedar en archivos de entre 9,7 y 20,5 GB.

La coleccion ofrece cuatro tamanos de cuantizacion propietaria (denominada DMix) optimizados para minimizar la deriva respecto al modelo original a igualdad de memoria de GPU, comparandose directamente con las cuantizaciones de Unsloth: el archivo de 9,7 GB se mantiene un 3,2 % mas cerca del original que UD-IQ1_S, el de 12,9 GB un 3,2 % frente a UD-IQ2_XS, el de 15 GB un 3,6 % frente a UD-IQ2_M y el de 20 GB un 2,7 % frente a UD-IQ4_XS.

El modelo es relevante ahora porque permite ejecutar localmente un MoE de 35B con soporte de modo thinking, decodificacion especulativa mediante la capa MTP y ventanas de hasta 64K tokens en GPUs de consumo de 16 GB o en Macs de 24 GB, algo poco frecuente en este rango de tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer hibrido: 40 capas, 1 de cada 4 con atencion dispersa y las 30 restantes con atencion lineal, mas tabla de n-gramas de 20B leida desde SSD |
| Parametros totales | 56.376.690.560 (metadatos del Hub); 35B segun la model card |
| Parametros activos | 3B |
| Longitud de contexto | Hasta 64K tokens segun configuracion (32K por defecto en los comandos de ejemplo) |
| Tipos de cuantizacion | DMix-IQ1_S (9,7 GB), DMix-IQ2_XS (12,9 GB), DMix-IQ2_M (15 GB), DMix-IQ4_XS (20 GB); KV cache opcional q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), dividido en dos archivos: pesos de GPU y tabla de n-gramas de 11,5 GB |

## Arquitectura y entrenamiento
La arquitectura es un transformer de mezcla de expertos dividido en 40 capas: una de cada cuatro utiliza atencion dispersa y las otras 30 emplean atencion lineal, lo que reduce el coste computacional frente a atencion densa y facilita el despliegue con contextos largos. El modelo combina 35B de parametros con 3B activos por token, e incluye ademas una tabla de n-gramas de 20B parametros que llama.cpp mantiene en disco duro y consulta desde el SSD, lo que permite que la huella en GPU sea mucho menor que la de los pesos totales. La capa de embedding de tokens (0,5 GB) permanece en memoria de CPU.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Si se documenta que las cuantizaciones se construyeron a partir de los tensores ajustados de Unsloth, redistribuyendo los bits donde mayor impacto tienen, y que los archivos incluyen la capa MTP actualizada publicada por Qwen el 7 de diciembre para habilitar decodificacion especulativa con llama-server.

## Capacidades
- Generacion de texto conversacional y modo thinking activado por defecto mediante etiquetas think, con parametros de muestreo recomendados por Qwen (temp 1.0, top-p 0.95, top-k 20).
- Razonamiento de varios pasos y resolucion de problemas de codigo: en LiveCodeBench, con problemas de dificultad media, el archivo de 15 GB resuelve el 67 % frente al 64 % del modelo original y el 51 % del archivo de 9,7 GB.
- Decodificacion especulativa mediante la capa MTP (draft-mtp), que en las pruebas del autor elevo la tasa de aceptacion de borradores de 0,43 a 0,59 y acelero la generacion aproximadamente un 20 %.
- Soporte de contextos extendidos hasta 64K tokens en configuraciones con suficiente memoria de GPU.
- Ejecucion en Apple Silicon y en GPUs NVIDIA mediante llama.cpp.
- Capacidades de tool calling, agentes, vision, audio y multilingues: no disponibles en la informacion proporcionada.

## Casos de uso
- Asistente de programacion local en un portatil con GPU de 16 GB: usando el archivo de 12,9 GB (DMix-IQ2_XS) cabe con margen para la pantalla y deja el modelo accesible sin depender de la nube, con capacidad de razonamiento en modo thinking sobre problemas de codigo.
- Generacion de codigo asistida en Macs de 24 GB con contextos largos: el archivo de 12,9 GB permite ampliar la ventana hasta 64K tokens y sirve para procesar repositorios completos pequenos o archivos grandes en una sola pasada.
- Despliegue con llama-server en una estacion de trabajo con GPU de 24 GB: el archivo de 20 GB (DMix-IQ4_XS) es la opcion con menor deriva respecto al original y funciona a 32K de contexto con 20,0 GiB de 24,0 GiB ocupados.
- Inferencia en estaciones con GPU de 10 GB o portatiles de 16 GB de memoria unificada: el archivo de 9,7 GB cabe con 9,9 GiB en una RTX 3080 aunque resulta muy justo con pantalla activa; el autor sugiere entonces mover las cuatro ultimas capas de expertos a la CPU con la opcion -ot, reduciendo ademas el contexto a 16K.
- Pruebas de evaluacion de modelos cuantizados: el conjunto DMix sirve como referencia practica para comparar deriva frente a cuantizaciones de Unsloth a igualdad de memoria de GPU, con metricas cuantificadas por el autor.
- Despliegue acelerado con drafting MTP: en produccion de baja latencia, activar `--spec-type draft-mtp` en llama-server reduce el tiempo de generacion gracias a la tasa de aceptacion de borradores documentada.
- Escenarios de investigacion sobre atencion hibrida: las 40 capas con combinacion de atencion dispersa y lineal permiten estudiar el equilibrio entre coste y calidad en contextos largos dentro de entorno local.

## Benchmarks y rendimiento

| Cuantizacion | Deriva frente al original | LiveCodeBench (problemas medios) |
|---|---|---|
| DMix-IQ1_S (9,7 GB) | ~2,6 veces la deriva del archivo de 15 GB; 3,2 % mejor que UD-IQ1_S | 51 % |
| DMix-IQ2_XS (12,9 GB) | 3,2 % mejor que UD-IQ2_XS | no disponible |
| DMix-IQ2_M (15 GB) | 3,6 % mejor que UD-IQ2_M | 67 % |
| DMix-IQ4_XS (20 GB) | 2,7 % mejor que UD-IQ4_XS | no disponible |
| Modelo original (Qwen4-35B-A3B) | referencia | 64 % |

Los datos de derivacion se miden sobre texto reservado (held-out) y comparan cada archivo con su equivalente de Unsloth a la misma memoria de GPU. En las pruebas de decoding especulativo del autor (8 prompts, decodificacion greedy, en un Mac con modo de bajo consumo), la aceptacion de borradores subio de 0,43 a 0,59 y la generacion con drafting resulto aproximadamente un 20 % mas rapida que sin el. No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K ni otras evaluaciones estandar.

## Requisitos de hardware
- Archivo de 9,7 GB (DMix-IQ1_S): 9,9 GiB de GPU en RTX 3080 (10 GB) a 32K de contexto, muy justo con pantalla activa; cabe a 16K si se mueven las cuatro ultimas capas de expertos a CPU. En un Mac de 16 GB ocupa unos 9,4 GiB de 10,7 GiB disponibles.
- Archivo de 12,9 GB (DMix-IQ2_XS): 13,1 GiB de 16 GiB en GPU de 16 GB con pantalla, y 13,9 GiB a 64K de contexto; apto tambien para Macs de 24 GB con contexto largo (unos 12,4 GiB de 16 GiB).
- Archivo de 15 GB (DMix-IQ2_M): 15,1 GiB de 16 GiB en GPU sin pantalla, o 13,9 GiB si las cuatro ultimas capas de expertos se mueven a CPU; en Mac de 24 GB ocupa 14,4 GiB de 16 GiB.
- Archivo de 20 GB (DMix-IQ4_XS): 20,0 GiB de 24 GiB en GPU de 24 GB; en Mac de 32 GB ocupa unos 19,3 GiB de 21,3 GiB.
- Ahorros adicionales: reducir el contexto de 32K a 16K libera unos 0,4 GiB; una KV cache q8_0 con `-fa on -ctk q8_0 -ctv q8_0` libera unos 340 MiB a 32K sin deriva medible en el archivo de 15 GB.
- GPU recomendadas segun la model card: RTX 3080 (10 GB) para el archivo de 9,7 GB con las capas finales en CPU; GPU de 16 GB para los archivos de 12,9 y 15 GB; GPU de 24 GB para el de 20 GB. No se mencionan A100 ni H100 en la documentacion disponible.
- Despliegue: exclusivamente mediante llama.cpp, en concreto llama-server, con soporte de Qwen4 a partir de la build b12973.
- Latencia y throughput: no disponibles mas alla del 20 % de mejora relativa con drafting MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Relacion con esta ficha |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (original) | 35B totales, 3B activos | no disponible | Apache 2.0 | Hugging Face | Modelo base sin cuantizar; referencia de calidad |
| Unsloth Qwen4-35B-A3B-GGUF | 35B totales, 3B activos | no disponible | Apache 2.0 | Hugging Face | Cuantizaciones de referencia a igualdad de memoria; DMix queda entre un 2,7 % y un 3,6 % mas cerca del original |
| MiniCPM5-15B-A2.5B-8GB-GGUF (Me-Daniel) | 15B totales, 2,5B activos | no disponible | no disponible | Hugging Face | Alternativa propuesta para GPU de 10 GB: el archivo de 8,1 GB requeriria unos 8,6 GiB a 32K; sin comparacion directa en las mismas tareas |
| Inkling-2-Mini-Metal-GGUF (Me-Daniel) | no disponible | no disponible | no disponible | Hugging Face | Alternativa propuesta para Mac de 16 GB con archivo de 8,9 GB; sin comparacion directa en las mismas tareas |

No se dispone de datos de contexto y rendimiento de los modelos comparados distintos de Qwen4-35B-A3B, por lo que la comparativa se limita a tamano, licencia y disponibilidad.

## Limitaciones y advertencias
- El archivo de 9,7 GB (DMix-IQ1_S) tiene la mayoria de pesos de expertos entre 1 y 2 bits: se aleja unas 2,6 veces mas del original que el archivo de 15 GB y baja del 64 % al 51 % en LiveCodeBench (problemas medios). Es una opcion de compromiso, no equivalente al modelo original.
- La tabla de n-gramas de 11,5 GB se lee desde el SSD: el rendimiento depende de la velocidad del almacenamiento y no se aportan cifras de latencia asociadas a esa lectura.
- El archivo de la tabla de n-gramas es identico entre los cuatro tamanos y los de Unsloth; el repo completo ocupa 144,6 GB, por lo que hay que descargar solo los archivos necesarios.
- Usar -ot para mover capas de expertos a CPU reduce la memoria requerida (0,8 GiB en el archivo de 9,7 GB; 1,2 GiB en el de 15 GB) pero ralentiza el modelo en una cantidad no medida.
- Las cifras marcadas como "about" y la correspondiente a 16K estan calculadas a partir de mediciones, no medidas directamente.
- El modo thinking esta activado por defecto y exige los parametros de muestreo recomendados (temp 1.0, top-p 0.95, top-k 20); usar otros puede degradar la calidad.
- Requiere una build reciente de llama.cpp (b12973 o posterior) con soporte de Qwen4.
- Riesgo de alucinacion, sesgos conocidos y limitaciones por idioma: no disponibles en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero la model card no detalla restricciones adicionales del modelo base.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Me-Daniel/Qwen4-35B-A3B-GGUF
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Alternativa MiniCPM5-15B-A2.5B-8GB-GGUF: https://huggingface.co/Me-Daniel/MiniCPM5-15B-A2.5B-8GB-GGUF
- Alternativa Inkling-2-Mini-Metal-GGUF: https://huggingface.co/Me-Daniel/Inkling-2-Mini-Metal-GGUF
