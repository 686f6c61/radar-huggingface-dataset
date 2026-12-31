# abooka8/ATOM-5B-Instruct-v1.1

## Resumen

ATOM-5B-Instruct-v1.1 es un ajuste fino (finetune) instructivo del modelo ATOM-5B-Instruct-v1.0, publicado por el usuario abooka8 en Hugging Face. La familia ATOM deriva a su vez de Qwen3.5-4B, y esta version anade una ronda adicional de entrenamiento corto orientada a reducir la verbosidad en matematicas complejas. El modelo tiene 4,54 mil millones de parametros y esta disenado para generacion de texto conversacional en ingles y ruso, con enfasis en razonamiento matematico.

La relevancia de esta version radica en una mejora medida y acotada: sobre un conjunto de confirmacion de 1.780 tareas no vistas en entrenamiento, v1.1 resolvio 1.392 frente a 1.362 de v1.0, usando aproximadamente un 10% menos de tokens. Todo el incremento proviene de matematicas de competicion (858 frente a 823 de 1.100 tareas), mientras que codigo, ruso y matematicas escolares no mostraron mejora demostrada. El modelo se distribuye con licencia Apache 2.0 en safetensors (FP16) y GGUF (Q8_0 y Q4_K_M), lo que facilita su despliegue tanto en Transformers como en llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (transformers, clase `Qwen3_5ForConditionalGeneration`, modalidad image-text-to-text) |
| Parametros totales | 4,54B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (los ejemplos usan `-c 4096`) |
| Tipos de cuantizacion | FP16, Q8_0, Q4_K_M (con importance matrix y busqueda de tamano por capa) |
| Idiomas soportados | ru, en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP16, 9,08 GB), GGUF (Q8_0 4,48 GB; Q4_K_M 2,74 GB) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3.5, cargada mediante la clase `Qwen3_5ForConditionalGeneration`, que en la model card aparece etiquetada con la modalidad image-text-to-text. Se trata de un finetune de ATOM-5B-Instruct-v1.0, que a su vez parte de Qwen3.5-4B. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion principal de v1.1 es una ronda adicional de entrenamiento corto que reduce la repeticion de calculos ya finalizados, de modo que mas respuestas de matematicas dificiles se completan antes de agotar el limite de tokens. La model card reporta que, con un limite de 3.072 tokens, ambas versiones igualan en precision pero v1.1 consume un 12% menos de tokens. Las cuantizaciones GGUF se generaron con `llama-quantize --imatrix --target-size`, y un Q4_K_M plano sin esos pasos solo resolvio 955 de 1.240 tareas frente a las 973 del archivo publicado.

## Capacidades

- Generacion de texto conversacional en ingles y ruso.
- Razonamiento matematico, con mejora especifica en matematicas de competicion (MATH).
- Modo de razonamiento (thinking) configurable: el chat template arranca en modo thinking por defecto, por lo que debe desactivarse explicitamente con `enable_thinking=False` en Transformers o `--reasoning off --reasoning-budget 0` en llama.cpp.
- Soporte de plantilla de chat con mensajes de sistema (maximo uno, colocado al principio).
- Capacidad multimodal declarada por la arquitectura base (image-text-to-text), aunque la model card no documenta casos de uso de vision.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Resolucion de problemas de matematicas de competicion: el modelo esta optimizado para MATH con un limite de unos 1.536 tokens nuevos (3.072 para los problemas mas dificiles), donde supera a v1.0 con menos tokens consumidos.
- Tutoria matematica en ruso e ingles: su soporte bilingue permite explicar soluciones paso a paso a estudiantes, con la ventaja de que reduce la repeticion de calculos ya terminados.
- Evaluacion comparativa de cuantizaciones en produccion: los archivos Q8_0 y Q4_K_M publicados permiten desplegar en entornos con poca memoria manteniendo una precision estadisticamente equivalente a FP16 (Q4_K_M: 2.374 de 3.020 tareas frente a 2.387 de FP16, p = 0,47).
- Despliegue local en llama.cpp: con 2,74 GB el Q4_K_M cabe en equipos de consumo, util para prototipos de generacion de texto offline en ingles y ruso.
- Generacion de codigo basica: la model card indica que v1.1 no empeora en codigo respecto a v1.0, por lo que es apto para tareas de programacion sencillas, aunque sin mejora demostrada.
- Chat conversacional bilingue: para dialogos multi-turno en ruso e ingles con respuestas breves, donde la reduccion de tokens de v1.1 aporta eficiencia.

## Benchmarks y rendimiento

Resultados en F16 con llama.cpp, decodificacion greedy, thinking desactivado, limite de 1.536 tokens nuevos para matematicas dificiles y 768 para el resto. La columna p corresponde al test exacto de McNemar bilateral.

| Tema | Tareas | v1.0 | v1.1 | Corregidas / perdidas | p |
|---|---:|---:|---:|---:|---:|
| Matematicas dificiles (MATH) | 1.100 | 823 | 858 | 72 / 37 | 0,001 |
| Matematicas escolares (GSM8K) | 200 | 186 | no disponible (dato truncado en la model card) | no disponible | no disponible |

Otros datos reportados:

| Comparacion | Resultado |
|---|---|
| Conjunto de confirmacion completo | v1.1: 1.392 de 1.780; v1.0: 1.362 |
| Q8_0 frente a FP16 | 989 de 1.240 frente a 995 (p = 0,57) |
| Q4_K_M frente a FP16 (dos conjuntos) | 2.374 de 3.020 frente a 2.387 (p = 0,47) |
| Q4_K_M frente a v1.0 en FP16 | 2.374 frente a 2.334 |
| Q4_K_M plano sin imatrix | 955 de 1.240 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 18 GB de memoria en CPU para el ejemplo en FP16; en GPU, el safetensors FP16 ocupa 9,08 GB de pesos, el Q8_0 4,48 GB y el Q4_K_M 2,74 GB, a los que hay que sumar la memoria de contexto y activaciones.
- GPU recomendadas: no disponible de forma explicita; por tamano de pesos, el FP16 encaja en GPUs de 16-24 GB (A100 40 GB, RTX 4090 24 GB) y las cuantizaciones GGUF permiten GPUs de consumo de 8-12 GB.
- Cabe en GPU de consumo: si, con Q8_0 o Q4_K_M.
- Opciones de despliegue: Transformers (probado con Transformers 5.27.1 y PyTorch 2.14.1) y llama.cpp (`llama-cli`), con soporte de archivos GGUF.
- Latencia y throughput: no disponible. La model card indica que v1.1 consume aproximadamente un 10% menos de tokens que v1.0 en el conjunto de confirmacion y un 12% menos con limite de 3.072 tokens.
- Nota de precision: se recomienda FP16 o FP32; redondear los pesos a BF16 altero aproximadamente el 0,5% de los tokens predichos en la comprobacion del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (MATH, 1.100 tareas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ATOM-5B-Instruct-v1.1 | 4,54B | no disponible | 858 | Apache 2.0 | Hugging Face (safetensors + GGUF) |
| ATOM-5B-Instruct-v1.0 | 4,54B (misma familia) | no disponible | 823 | Apache 2.0 | Hugging Face |
| Qwen3.5-4B (modelo base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks de Qwen3.5-4B ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La mejora de v1.1 se limita a matematicas de competicion; en codigo, ruso y matematicas escolares no hay diferencia demostrada frente a v1.0.
- El modo thinking se activa por defecto en el chat template; si no se desactiva explicitamente, el modelo puede consumir tokens en razonamiento no deseado.
- Requiere al menos 1.536 tokens nuevos para matematicas y codigo, y 3.072 para los problemas mas dificiles; con limites menores la precision cae.
- Solo se admite un mensaje de sistema y debe ir al principio.
- El soporte de idiomas se limita a ruso e ingles; no hay datos sobre otros idiomas.
- El redondeo a BF16 degrada aproximadamente el 0,5% de los tokens predichos; usar FP16 o FP32.
- En Q4_K_M, los resultados son inconsistentes entre conjuntos: fue inferior a FP16 en el conjunto pequeno (973 frente a 995, p = 0,049) y ligeramente superior en el grande (1.401 frente a 1.392). Se recomienda usar el archivo publicado con imatrix en lugar de una conversion propia.
- Riesgo de alucinacion y sesgos: no documentado en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abooka8/ATOM-5B-Instruct-v1.1
- Modelo base (v1.0): https://huggingface.co/abooka8/ATOM-5B-Instruct-v1.0
- Modelo origen de la familia: https://huggingface.co/Qwen/Qwen3.5-4B
- Archivo safetensors: https://huggingface.co/abooka8/ATOM-5B-Instruct-v1.1/blob/main/model.safetensors
- GGUF Q8_0: https://huggingface.co/abooka8/ATOM-5B-Instruct-v1.1/blob/main/gguf/ATOM-5B-Instruct-v1.1-Q8_0.gguf
- GGUF Q4_K_M: https://huggingface.co/abooka8/ATOM-5B-Instruct-v1.1/blob/main/gguf/ATOM-5B-Instruct-v1.1-Q4_K_M.gguf
- Hashes SHA256: https://huggingface.co/abooka8/ATOM-5B-Instruct-v1.1/blob/main/SHA256SUMS
