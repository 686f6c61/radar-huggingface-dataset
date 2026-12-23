# Me-Daniel/Nemotron-Labs-Dory2.0-4B-2.7GB-GGUF

## Resumen

Dory2.0 4B es un modelo de lenguaje de NVIDIA (linea Nemotron-Labs) con una arquitectura inusual: de sus 52 capas, 24 son capas "looped" que se ejecutan hasta cuatro veces por token reutilizando los mismos pesos. Esto permite al usuario elegir cuanta computo dedicar a cada respuesta sin cambiar el modelo. El modelo base tiene 4.116.202.816 parametros en precision BF16 y esta orientado a generacion de texto en ingles.

Esta ficha cubre una cuantizacion GGUF comunitaria de 2,7 GB creada por el usuario Me-Daniel para llama.cpp, no una publicacion oficial de NVIDIA. La cuantizacion usa una mezcla de 4, 5 y 6 bits por peso asignada por capas (DMix-Q4_K_M) y una matriz de importancia calculada a 2 loops sobre unos 615.000 tokens. Segun el autor, el archivo queda un 50% mas cerca del BF16 original que un Q4_K_M estandar del mismo tamano en las respuestas de chat del propio modelo.

Su relevancia practica es que comprime un modelo de 4B con capas recurrentes en un archivo de 2,69 GB que cabe en GPUs consumer de 4 GB (con contexto corto) y en Macs de 8 GB, manteniendo calidad cercana al original en tareas de tool calling, JSON con esquema y matematicas de primaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas looped: 52 capas (14 de entrada, 24 looped que se ejecutan de 1 a 4 veces, 14 de salida) |
| Parametros totales | 4.116.202.816 (BF16) |
| Parametros activos | No es MoE; los parametros activos dependen del numero de loops (no disponible el conteo exacto) |
| Longitud de contexto | No disponible en la informacion proporcionada (se han medido 8K y 32K en pruebas de memoria) |
| Tipos de cuantizacion | GGUF DMix-Q4_K_M (mezcla de 4, 5 y 6 bits por capa; 6 bits en las seis capas de atencion, 5 en casi todas las capas feed-forward looped) |
| Idiomas soportados | Ingles (en) |
| Licencia | OpenMDW 1.1 (etiqueta "other" en el Hub) |
| Formato de pesos | GGUF (safetensors en el modelo base BF16) |

## Arquitectura y entrenamiento

El modelo base es un transformer de 52 capas con una estructura poco comun: 14 capas de entrada, 24 capas looped que pueden ejecutarse entre 1 y 4 veces sobre los mismos pesos, y 14 capas de salida. El numero de loops es un hiperparametro de inferencia que el usuario controla, de modo que cada respuesta recibe mas o menos computo segun la necesidad. El modelo base fue entrenado por NVIDIA (Nemotron-Labs) en BF16; no se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La cuantizacion comunitaria se construyo en tres fases: primero se midio el coste en KL (divergencia Kullback-Leibler respecto al BF16) de subir cada tipo de capa de 4 a 5 bits, despues se asignaron los bits donde mas rendian por gigabyte (6 bits en salidas y valores de atencion, 5 en proyecciones up, queries, keys y cabezal de salida, 4 en valores GDP y embeddings) y finalmente se mantuvieron en 6 u 8 bits las matrices pequenas que codifican el numero de loop. La matriz de importancia se calculo a 2 loops sobre aproximadamente 615.000 tokens. El embedding de tokens ocupa 0,23 GB y permanece en memoria normal.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento con modo "thinking" (etiquetas think) activable.
- Tool calling y function calling: la model card reporta 183 aciertos de 200 en BFCL simple para esta cuantizacion, frente a 182 del BF16 original.
- Generacion de JSON que se ajusta a un esquema: 52 de 60 frente a 55 del original.
- Matematicas de nivel escolar (GSM8K): 55 de 60 con thinking activado, identico al BF16.
- Control del computo por token mediante el numero de loops (1, 2 o 4), lo que permite intercambiar latencia por calidad.
- No se documentan capacidades de vision, audio ni multilingues fuera del ingles.

## Casos de uso

- Asistentes conversacionales en ingles en hardware modesto: con 2,98 GB de memoria GPU a 8K de contexto y 1 loop, el modelo cabe en un Mac de 8 GB o en una GPU de 4 GB, lo que permite desplegar un chatbot local con calidad cercana al BF16.
- Agentes con tool calling: la cuantizacion mantiene 183/200 en BFCL simple (mejor que el BF16 en esa prueba), por lo que es adecuada para pipelines de agentes que invocan funciones y APIs en produccion con presupuesto de VRAM reducido.
- Generacion de JSON estructurado para integracion con backends: con 52/60 en ajuste a esquema, sirve para extraccion de campos y respuestas de API en aplicaciones donde el formato estricto importa mas que la prosa libre.
- Razonamiento matematico de nivel escolar en entornos educativos o de prototipado: GSM8K 55/60 con thinking activado, ejecutable en un portatil sin GPU dedicada.
- Decodificacion especulativa: el archivo IQ4_XS de superbolt-labs se publica tambien como modelo draft a 1 loop; esta cuantizacion puede usarse como modelo objetivo en configuraciones de speculative decoding para acelerar la generacion.
- Servidor local con llama-server: el autor midio 81 tokens/s escribiendo a 1 loop y 1.286 tokens/s leyendo un prompt de 1.176 tokens en un Apple M5 Pro; util para demos y entornos de desarrollo sin conexion.
- Evaluacion comparativa de cuantizaciones: al incluir metricas KL frente a Q4_K_M estandar, maternion e IQ4_XS, sirve como referencia para investigar tecnicas de cuantizacion mixta en modelos con capas recurrentes.

## Benchmarks y rendimiento

KL medio respecto al BF16 en texto reservado, a 2 loops (menor es mejor):

| Metrica | Este archivo | Q4_K_M estandar | Q4_K_M maternion | IQ4_XS superbolt-labs |
|---|---|---|---|---|
| Tamano del archivo | 2,69 GB | 2,69 GB | 2,69 GB | 2,70 GB |
| En GPU | 2,46 GB | 2,47 GB | 2,47 GB | 2,37 GB |
| Chat escrito por el modelo (thinking on) | 0,0062 | 0,0122 | 0,0125 | 0,0122 |
| Tool calls escritos por el modelo | 0,0016 | 0,0045 | 0,0054 | 0,0061 |
| Wikipedia en ingles | 0,0128 | 0,0232 | 0,0255 | 0,0233 |
| Codigo | 0,0074 | 0,0135 | 0,0145 | 0,0136 |
| Prosa de libros | 0,0119 | 0,0195 | 0,0210 | 0,0208 |
| Mismo token top que BF16 (ultimos tres conjuntos) | 93-97% | 92-97% | 91-96% | 92-97% |

Tareas de verificacion a 2 loops con muestreo greedy:

| Tarea | BF16 original | Este archivo | Q4_K_M estandar |
|---|---|---|---|
| Tool calls (BFCL simple, 200) | 182 | 183 | 181 |
| JSON conforme a esquema (60) | 55 | 52 | 53 |
| Matematicas de primaria (GSM8K, 60, thinking on) | 55 | 55 | 57 |

El autor advierte que las diferencias en estas tareas estan dentro del margen de azar y que la prueba detecta archivos rotos, no establece rankings. Respecto al Q4_K_M estandar, la reduccion de KL es del 39% al 63% en los cinco conjuntos, con un 50% en las respuestas de chat del propio modelo (intervalo de confianza del 95%: 47% a 52%).

## Requisitos de hardware

- Memoria GPU estimada (Apple M5 Pro, 48 GB, llama.cpp con soporte Dory): 2,98 GB a 8K y 1 loop; 3,09 GB a 8K y 2 loops; 3,31 GB a 8K y 4 loops; 3,61 GB a 32K y 1 loop; 4,02 GB a 32K y 2 loops; 4,85 GB a 32K y 4 loops. Incluye modelo, cache de contexto y buffers de computo; cada loop adicional mantiene su propia cache.
- El embedding de tokens (0,23 GB) permanece en memoria normal. Con llama-server (cuatro slots por defecto) se usan 3,15 GB en lugar de 3,09 GB a 2 loops y 8K.
- Mac de 8 GB: calculado (no probado) que cabe con unos 5,7 GB disponibles para GPU, usando 3,1 GB a 8K y 4,0 GB a 32K.
- GPU de 4 GB: calculado 4,3 GB disponibles menos lo que consuman driver y pantalla; a 2 loops y 8K cabe justo (3,1 GB) y a 32K resulta demasiado ajustado. CUDA puede requerir mas memoria que las cifras medidas en Mac.
- GPU recomendadas: no se especifican modelos concretos; el autor indica que la compilacion CUDA no se probo con este archivo.
- Despliegue: llama.cpp con la rama nemotron-academia de shan18 (commit c7a2009584dce855eb7dece379010e89f1ceb521) hasta que se fusione el PR #32766 de ggml-org, que sigue en borrador a 23 de diciembre de 2026. No hay soporte en releases oficiales de llama.cpp por ahora.
- Rendimiento medido en Apple M5 Pro: lectura de prompt de 1.176 tokens a 1.286 tokens/s (1 loop), 868 tokens/s (2 loops) y 470 tokens/s (4 loops); escritura a 81, 47 y 29 tokens/s respectivamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dory2.0 4B 2.7GB GGUF (este archivo) | 4,12B (BF16) | No disponible | KL 0,0062 en chat propio; BFCL 183/200 | OpenMDW 1.1 | GGUF comunitario en Hugging Face |
| Dory2.0 4B Q4_K_M estandar | 4,12B (BF16) | No disponible | KL 0,0122 en chat propio; BFCL 181/200 | OpenMDW 1.1 | GGUF comunitario, mismo tamano |
| Dory2.0 4B IQ4_XS (superbolt-labs) | 4,12B (BF16) | No disponible | KL 0,0122 en chat propio; BFCL no reportado | OpenMDW 1.1 | GGUF comunitario, 2,70 GB, 0,09 GB menos en GPU |
| Nemotron-Labs-Dory2.0-4B BF16 (NVIDIA) | 4,12B | No disponible | Referencia (KL 0) | OpenMDW 1.1 | Pesos BF16 oficiales en Hugging Face |

No se dispone de datos de benchmarks frente a modelos de otros desarrolladores de tamano similar (por ejemplo, familias de 3B-4B de otros laboratorios) en la informacion proporcionada.

## Limitaciones y advertencias

- Es una cuantizacion comunitaria, no una publicacion oficial de NVIDIA; el autor lo indica explicitamente.
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- Requiere una compilacion especifica de llama.cpp (rama nemotron-academia) porque el soporte de Dory aun no esta en ninguna release oficial; el PR #32766 sigue en borrador.
- Las cifras de rendimiento y memoria se midieron en un Apple M5 Pro; el rendimiento en CUDA no se ha probado con este archivo y puede requerir mas memoria.
- Las pruebas de tareas (BFCL, JSON, GSM8K) se hicieron con muestras pequenas (60-200 ejemplos) y el propio autor senala que las diferencias estan dentro del azar.
- El modelo puede alucinar como cualquier LLM; no se documentan sesgos especificos en la informacion disponible.
- La licencia OpenMDW 1.1 debe revisarse antes de uso comercial; el Hub la etiqueta como "other" y el enlace apunta a openmdw.ai/license/1-1/.
- El archivo tiene 0 descargas y 0 likes en el momento de la consulta, sin historial de uso en produccion.
- El contexto maximo soportado no se documenta; las pruebas de memoria solo cubren hasta 32K.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/Me-Daniel/Nemotron-Labs-Dory2.0-4B-2.7GB-GGUF
- Modelo base BF16 de NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- PR de llama.cpp para soporte Dory: https://github.com/ggml-org/llama.cpp/pull/32766
- Rama de llama.cpp con soporte Dory (shan18): https://github.com/shan18/llama.cpp/tree/nemotron-academia
