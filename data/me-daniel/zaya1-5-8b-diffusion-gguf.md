# Me-Daniel/ZAYA1.5-8B-Diffusion-GGUF

## Resumen

ZAYA1.5-8B-Diffusion-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo Zyphra/ZAYA1.5-8B-Diffusion, publicada por el usuario Me-Daniel. El modelo base es un mixture-of-experts de 8.840.069.624 parametros totales con 1.3B activos por token, disenado por Zyphra para programacion, tareas de agente y razonamiento. Cada una de sus 40 capas combina un bloque de atencion convolucional comprimida con 16 expertos, de los que se activa uno por token (mas una opcion rara de omitir expertos).

La aportacion principal de esta publicacion no es el modelo en si, sino el proceso de cuantizacion: el autor mantiene las matrices de atencion en 8 bits (q y k a 6 bits en los ficheros de 4.2 y 3.7 GB) y compensa el coste reduciendo la precision en las proyecciones down de los expertos. Con ello logra ficheros de 3.7 a 6.5 GB que, segun sus mediciones de divergencia KL frente a BF16, son entre 1.6x y 3.3x mas fieles que las cuantizaciones estandar del mismo tamano.

Ademas, el autor detecto y corrigio un fallo del conversor de llama.cpp que partia las etiquetas de tool-call y tool-result del modelo, degradando gravemente el uso de herramientas en conversaciones multi-turno (de 145/149 llamadas correctas a 36/150). El arreglo se propuso upstream en llama.cpp (issues #34689 y PR #34690). La licencia es Apache 2.0 y el unico idioma declarado es ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts: 40 capas, cada una con bloque de atencion convolucional comprimida seguido de 16 expertos (routing top-1 con opcion de omitir expertos) |
| Parametros totales | 8.840.069.624 (8.8B) |
| Parametros activos | 1.3B por token |
| Longitud de contexto | No disponible en la informacion proporcionada (las tablas de memoria asumen 32K y 64K) |
| Tipos de cuantizacion | GGUF: Q5_K_M (6.5 GB), Q4_K_M (5.6 GB, por defecto), IQ3_M (4.2 GB), IQ3_XXS (3.7 GB); atencion en Q8_0 (q y k a 6 bits en los dos menores); imatrix |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base ZAYA1.5-8B-Diffusion emplea una arquitectura mixture-of-experts peculiar: 40 capas donde cada una contiene un bloque de atencion convolucional comprimida seguido de 16 expertos. A diferencia de la mayoria de MoE, ZAYA enruta cada token a un unico experto por capa (top-1), con una decimosepima opcion poco frecuente para saltar los expertos en ese token. El modelo esta entrenado para codigo, trabajo de agente y razonamiento, y en su plantilla de chat contempla un modo de razonamiento (thinking) activable.

Los detalles de entrenamiento del modelo base (numero de tokens, composicion del dataset, si hubo RLHF o DPO) no estan disponibles en la informacion proporcionada. Lo que si documenta esta publicacion es el proceso de cuantizacion: el autor observo que en este modelo los pesos de atencion concentran la mayor parte del error de cuantizacion, de modo que subir solo la atencion a 8 bits elimina aproximadamente dos tercios de la brecha respecto al original. Los ficheros aplican ese criterio y trasladan el ahorro a las proyecciones down de los expertos, que toleran menos bits. El autor indica que la cuantizacion se valido con un conjunto separado de 64 chats para elegir los layouts y otro de 128 chats retenidos (matematicas, codigo, peticiones generales y tool calls generados por el modelo BF16 con thinking activado) para medir la divergencia KL.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla de chat.
- Razonamiento con modo thinking (etiquetas think en la plantilla del modelo base).
- Generacion de codigo y resolucion de problemas matematicos (verificado en GSM8K).
- Tool calling y function calling, con correccion especifica de las etiquetas de tool-call y tool-result para que el modelo lea su propio historial igual que durante el entrenamiento.
- Uso de herramientas en conversaciones multi-turno (hasta 2.048 tokens por turno en las pruebas del autor).
- Trabajo de agente y razonamiento multi-paso, segun la descripcion del modelo base.
- Capacidad multilingue limitada al ingles (unico idioma declarado).
- Compatible con endpoints de Hugging Face (tag `endpoints_compatible`) y con llama.cpp / llama-server.

## Casos de uso

- Agentes de codigo en local: el modelo puede ejecutar bucles de tool calling multi-turno en una maquina de 16 GB de RAM unificada o una GPU de 8 GB, usando el fichero de 5.6 GB, con las etiquetas de herramienta corregidas para que las llamadas se parseen correctamente.
- Asistentes de programacion en portatiles Apple Silicon: los ficheros de 4.2 y 3.7 GB caben en Macs de 8 y 12 GB con contexto de hasta 32K o 64K, permitiendo autocompletado y explicacion de codigo sin conexion.
- Razonamiento matematico de apoyo: el modelo mantiene el rendimiento en GSM8K (86-88 aciertos sobre 100 en todas las cuantizaciones probadas), por lo que sirve para tutoria o resolucion de problemas paso a paso con modo thinking.
- Automatizacion de tareas con herramientas en entornos con poca VRAM: con 8 GB de GPU y el fichero Q4_K_M, se pueden encadenar llamadas a APIs o funciones internas en sesiones de hasta 60 turnos, que es el regimen donde el autor midio la tasa de exito.
- Despliegue en servidor ligero con llama-server: el comando `llama-server -hf Me-Daniel/ZAYA1.5-8B-Diffusion-GGUF` levanta un endpoint compatible con la API de OpenAI-style de llama.cpp, util para prototipos de agentes en CPU o GPU modesta.
- Evaluacion comparativa de cuantizaciones: los datos de KL frente a BF16 y la tabla de memoria por contexto permiten elegir el fichero segun el presupuesto de memoria (de 5.6 GB a 9.8 GB segun contexto y tamano) en pipelines de investigacion sobre cuantizacion de MoE.
- Chat conversacional en ingles de uso personal en Mac de 16 GB: el fichero de 6.5 GB ocupa 8.4 GB con 32K de contexto y 9.8 GB con 64K, dejando margen para el sistema.

## Benchmarks y rendimiento

El autor publica divergencia KL frente al modelo BF16 sobre 128 chats retenidos generados por el propio modelo (respuestas, decodificacion autorregresiva, thinking activado). Menor es mejor.

| Fichero | Tamano | KL a BF16 | Fichero de comparacion | Su KL | Diferencia |
|---|---|---|---|---|---|
| 6.5G Q5_K_M | 6.5 GB | 0.042 | Q5_K_M (Zyphra), 6.5 GB | 0.097 | 63% menor KL [59, 67], mismo tamano |
| 5.6G Q4_K_M | 5.6 GB | 0.071 | Q4_K_M (Zyphra), 5.6 GB | 0.237 | 72% menor KL [69, 74], mismo tamano |
| 5.6G Q4_K_M | 5.6 GB | 0.071 | Q4_K_M (mradermacher i1), 5.6 GB | 0.340 | 71% menor KL [67, 75], mismo tamano |
| 4.2G IQ3_M | 4.2 GB | 0.362 | IQ3_M (mradermacher i1), 4.2 GB | 0.584 | 43% menor KL [37, 48], mismo tamano |
| 3.7G IQ3_XXS | 3.7 GB | 0.498 | IQ3_XXS (mradermacher i1), 4.2 GB | 1.049 | 60% menor KL [55, 64], mismo tamano |

Referencia de escala: un Q8_0 de los mismos pesos (9.5 GB) queda en 0.017 de KL. Los intervalos son del 95% con bootstrap emparejado sobre los 98 fragmentos puntuados.

Comprobacion de tarea con GSM8K (100 preguntas retenidas, hasta 6.144 tokens, thinking activado):

| Modelo | Aciertos / 100 |
|---|---|
| BF16 | 86 |
| 6.5G Q5_K_M | 87 |
| 5.6G Q4_K_M | 86 |
| 4.2G IQ3_M | 87 |
| 3.7G IQ3_XXS | 88 |
| Q4_K_M (Zyphra) | 84 |
| IQ3_M (mradermacher i1) | 83 |

El autor advierte que 100 preguntas no permiten separar estas diferencias.

Prueba de tool calling (60 sesiones multi-turno, 149-150 llamadas correctas en el fichero de 5.6 GB con etiquetas corregidas frente a 36/150 con etiquetas partidas; fallos sobre 360 turnos del 24% al 59%).

## Requisitos de hardware

- Memoria GPU/RAM unificada al cargar, segun el autor: 6.5G Q5_K_M, 8.4 GB con 32K de contexto y 9.8 GB con 64K; 5.6G Q4_K_M, 7.5 GB y 8.9 GB; 4.2G IQ3_M, 6.1 GB y 7.5 GB; 3.7G IQ3_XXS, 5.6 GB y 7.0 GB (4.6 GB hasta 8K de contexto).
- Macs: los cuatro ficheros estan pensados para Apple Silicon; el de 6.5 GB para Macs de 16 GB, el de 5.6 GB para Macs de 16 GB, el de 4.2 GB para Macs de 12 GB y el de 3.7 GB para Macs de 8 GB.
- GPUs: el fichero de 6.5 GB esta indicado para tarjetas graficas de 12 GB; los de 5.6 y 4.2 GB para tarjetas de 8 GB. No se mencionan A100, H100 ni RTX 4090 en la informacion disponible.
- Opciones de despliegue: llama.cpp / llama-server, con soporte Metal para Apple Silicon; el repo incluye tags de llama.cpp, metal y apple-silicon, y es compatible con endpoints de Hugging Face.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento / nota | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZAYA1.5-8B-Diffusion-GGUF (esta publicacion) | 8.8B totales, 1.3B activos | No disponible (pruebas a 32K/64K) | KL 0.042-0.498 segun fichero; GSM8K 86-88/100 | Apache 2.0 | GGUF en Hugging Face |
| Zyphra/ZAYA1.5-8B-Diffusion (base) | 8.8B totales, 1.3B activos | No disponible | Referencia BF16; GSM8K 86/100 | Apache 2.0 | Hugging Face |
| Q4_K_M de Zyphra (cuantizacion estandar) | 8.8B totales, 1.3B activos | No disponible | KL 0.237; GSM8K 84/100 | Apache 2.0 | GGUF en Hugging Face |
| Q4_K_M de mradermacher (i1) | 8.8B totales, 1.3B activos | No disponible | KL 0.340; IQ3_M 0.584; IQ3_XXS 1.049 | Apache 2.0 | GGUF en Hugging Face |

No se dispone de datos de modelos de otra familia para comparar en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles; no hay datos de rendimiento en castellano.
- El autor indica que sobre texto web plano el modelo base esta cerca de adivinar (perplejidad en los miles), por lo que su utilidad se concentra en conversacion y tareas estructuradas, no en modelado de documentos genericos.
- Riesgo de alucinacion propio de modelos de 8.8B con 1.3B activos; no se han publicado evaluaciones de factualidad en la informacion disponible.
- Las cuantizaciones de 3.7 y 4.2 GB tienen una divergencia KL notablemente mayor (0.498 y 0.362) que las de 5.6 y 6.5 GB (0.071 y 0.042); para tool calling en produccion conviene usar los ficheros mayores.
- Las etiquetas de tool-call y tool-result solo estan correctas en esta publicacion; otras cuantizaciones generadas con el conversor de llama.cpp sin el parche pueden fallar al parsear llamadas en multi-turno.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base es de Zyphra y conviene revisar sus terminos adicionales si los hubiera (no disponibles en la informacion proporcionada).
- El benchmark GSM8K se hizo con 100 preguntas y thinking activado hasta 6.144 tokens; no es representativo de otros regimenes de decodificacion.
- No hay datos publicados de latencia, throughput ni consumo energetico.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Me-Daniel/ZAYA1.5-8B-Diffusion-GGUF
- Modelo base: https://huggingface.co/Zyphra/ZAYA1.5-8B-Diffusion
- Issue de llama.cpp sobre las etiquetas partidas: https://github.com/ggml-org/llama.cpp/issues/34689
- Pull request con el arreglo: https://github.com/ggml-org/llama.cpp/pull/34690
