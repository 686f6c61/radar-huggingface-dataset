# FardoX/Qwen3.8-27B-Sasori-2bit-CPU-GGUF

## Resumen

Qwen3.8-27B-Sasori-2bit-CPU-GGUF es una cuantización extrema de 2 bits del modelo Qwen/Qwen3.8-27B, publicada por el usuario independiente FardoX. Su objetivo es empaquetar un modelo de 27.320 millones de parámetros en un fichero de aproximadamente 7 GB, de modo que pueda ejecutarse de forma útil en CPU de cuatro núcleos sin GPU. No es un modelo nuevo: es un derivado no oficial del modelo base de Qwen, distribuido bajo licencia Apache-2.0, y no está afiliado ni respaldado por Qwen ni por Alibaba.

La innovación técnica es el esquema de cuantización aditivo CAN (additive nibble code): cada grupo de ocho pesos se representa como la suma de cuatro palabras de código extraídas de cuatro codebooks de 16 entradas, tras aplicar una rotación de Hadamard por bloques de 512 columnas con una escala fp16 por fila y bloque. La decodificación se resuelve con búsquedas de tabla (`pshufb`), lo que permite un kernel de CPU rápido. El repositorio ofrece varias variantes: cuantización post-entrenamiento (PTQ), PTQ más destilación de conocimiento (`-kd`), una variante A6 por debajo de 2.00 bits por peso en el cómputo de fichero completo, y una variante con la capa MTP en Q4_K pensada para decodificación especulativa.

La relevancia actual está en demostrar que un modelo denso de 27B puede degradarse a unos 2 bits por peso conservando cerca del 98 % del rendimiento en GSM8K respecto al original en bf16, con velocidades de generación de 5,75 tokens por segundo en CPU. Esto abre la puerta a desplegar modelos de gran tamaño en hardware sin GPU, aunque con limitaciones claras de velocidad y de capacidades matemáticas más complejas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso del modelo base Qwen3.8-27B, con capa MTP (multi-token prediction); cuantización aditiva CAN con rotación Hadamard por bloques de 512 |
| Parametros totales | 27.320.697.856 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | CAN a 2,05 bits/peso (PTQ y `-kd`), CAN A6 a 1,9965 bits/peso (fichero completo), variante `-kd-mtpQ4_K` a 2,0879 bits/peso con capa MTP en Q4_K, embeddings y MTP en CAN-96, `ssm_alpha`/`ssm_beta` en Q8_0; se menciona Q4_0 como referencia comparativa |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (requiere parche `can3.patch` o `can4.patch` para llama.cpp, solo CPU) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 27.320 millones de parámetros. Sobre él, el autor aplica un esquema de cuantización propio denominado CAN, en el que cada grupo de ocho pesos se expresa como suma de cuatro palabras de código, una de cada uno de cuatro codebooks de 16 entradas. Los pesos se rotan previamente mediante una transformada de Hadamard por bloques de 512 columnas, con una única escala fp16 por cada par (fila, bloque de 512 columnas). La decodificación se implementa con búsquedas de tabla tipo `pshufb`, lo que reduce el coste computacional en CPU.

El proceso de construcción tiene dos etapas para los ficheros `-kd`: primero una cuantización post-entrenamiento (PTQ) y después una destilación de conocimiento breve contra el modelo en bf16 que ajusta únicamente las escalas y las normas, sin modificar los códigos, los codebooks ni el tamaño del fichero. La variante A6 parte del fichero `-kd` y solo cambia el almacenamiento: las escalas por (fila, 512 columnas) pasan a guardarse en 8 bits como índice de una paleta de 256 valores fp16 por tensor (nuevos tipos `CAN128D8` y `CAN96D8`), el embedding se recuantiza a CAN-96 desde bf16 sin Hessiano ni destilación, la capa MTP se recuantiza a CAN-96 desde el CAN-128 decodificado (doble cuantización) y `ssm_alpha`/`ssm_beta` pasan a Q8_0. El autor documenta que el plan original preveía escalas de 6 bits, pero se usaron 8 porque 6 bits producía un tamaño de fila no entero en ggml; la desviación se declaró antes de medir. La variante `-kd-mtpQ4_K` mantiene todo igual salvo la capa MTP en Q4_K, para usarse con decodificación especulativa (`--spec-type draft-mtp`).

## Capacidades

- Generación de texto conversacional, según la etiqueta `conversational` del repositorio y la pipeline `text-generation`.
- Razonamiento matemático de tipo aritmético y problemas de primaria: GSM8K con 0,876 en la variante `-kd` y 0,873 en A6, frente a 0,889 del bf16 original.
- Razonamiento matemático más complejo: MATH-500 con 395/500 en `-kd`, frente a 432/500 en bf16 (91,4 % del rendimiento original).
- Decodificación especulativa mediante la capa MTP, disponible en la variante `-kd-mtpQ4_K` con `--spec-type draft-mtp`.
- Ejecución en CPU sin GPU, con kernels específicos incluidos en los parches `can3.patch` y `can4.patch`.
- Compatibilidad con endpoints (`endpoints_compatible` en las etiquetas).
- Soporte de tool calling, agentes, visión o audio: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Despliegue de un modelo de 27B en servidores sin GPU: el fichero de 7 GB cabe en RAM convencional y se ejecuta con llama.cpp parcheado, lo que permite ofrecer generación de texto en máquinas de cuatro núcleos donde no hay acelerador disponible.
- Prototipado y evaluación en portátiles: permite probar el comportamiento de un modelo de 27B en local antes de invertir en infraestructura GPU, usando la variante `-kd` como opción por defecto.
- Razonamiento aritmético y resolución de problemas de GSM8K en producción de bajo coste: con el 98,6 % del rendimiento del bf16 en GSM8K, es adecuado para tareas de cálculo y problemas estructurados donde no se requiere precisión máxima.
- Generación de texto conversacional en entornos con restricciones de memoria: el tamaño de 7 GB permite mantener el modelo residente en RAM junto con el resto del stack.
- Decodificación especulativa en CPU: la variante `-kd-mtpQ4_K` con `--spec-type draft-mtp` está pensada para acelerar la generación aprovechando la capa MTP, útil en servicios interactivos con latencia moderada.
- Investigación sobre cuantización extrema: los ficheros `ptq/`, `ptq_mtp/` y `kd/delta.npz` permiten reconstruir el GGUF `-kd`, lo que sirve para reproducir y auditar el proceso de PTQ y destilación.
- Escenarios de computación en el borde (edge) con presupuesto de memoria muy ajustado: la variante A6, por debajo de 2,00 bits por peso en el cómputo de fichero completo, reduce aún más el espacio ocupado manteniendo 0,873 en GSM8K.

## Benchmarks y rendimiento

| Modelo | bits/peso (fichero completo) | GSM8K (N=1319) | Porcentaje del bf16 | Generación CPU tg128 (t/s) | Prompt CPU pp512 (t/s) |
|---|---|---|---|---|---|
| bf16 original | 16 | 0,889 | 100 % | — | — |
| CAN + KD (`-kd`) | 2,05 | 0,876 | 98,6 % | 5,75 | 9,84 |
| CAN + KD, variante A6 | 1,9965 | 0,873 | 98,1 % | ver nota A6 | ver nota A6 |
| CAN, solo PTQ | 2,05 | 0,825 | 92,8 % | 5,75 | 9,84 |
| ECTV/IQ2 con KD (repo GPU del mismo autor) | 1,99 | 0,870 | 97,9 % | 2,57 | 8,28 |
| Q4_0 (`--pure`) | 4,51 | — | — | 3,25 | 5,87 |

Notas adicionales aportadas por el autor:

- Los valores de GSM8K proceden de emulación en GPU. Sobre los GGUF reales con kernel de CPU y las primeras 200 preguntas: `-kd` obtuvo 167/200 frente a 168/200 emulado (mismo resultado en el 98,5 % de las preguntas, McNemar p = 1,0); A6 obtuvo 170/200 frente a 167/200 (97,5 %, p = 0,375).
- Frente a una repetición en bf16 en la misma clase de GPU, ambos ficheros quedan por debajo de forma detectable: `-kd` 98,38 % (p = 0,020), A6 97,96 % (p = 0,0079).
- MATH-500 (solo `-kd`, límite de 4096 tokens): 395/500 frente a 432/500 en bf16 (91,4 %). Subir el límite de 1536 a 4096 tokens no cambió la diferencia.
- La información sobre velocidad de A6 en CPU se remite a una sección posterior de la model card que no está incluida en los datos disponibles.

## Requisitos de hardware

- VRAM estimada: no aplica en la variante CPU; el fichero `-kd` ocupa 6.999.474.688 bytes y el A6 6.818.272.640 bytes, por lo que se necesita al menos esa cantidad de RAM más el espacio de trabajo del contexto.
- GPU recomendadas: ninguna para esta variante; el autor remite a la versión GPU (`FardoX/Qwen3.8-27B-Sasori-2bit-GPU-GGUF`) si se dispone de acelerador.
- ¿Cabe en GPU de consumo? No es el objetivo de este repositorio; los kernels son solo CPU.
- Opciones de despliegue: llama.cpp compilado con el parche `can3.patch` (actualizado para A6) o `can4.patch` (kernel por defecto, misma salida bit a bit y más rápido en algunos recuentos de hilos). El fichero A6 no carga con la versión antigua de `can3.patch`; es necesario recompilar con el parche actualizado.
- Latencia y throughput: en CPU, 5,75 t/s de generación (tg128) y 9,84 t/s de procesamiento de prompt (pp512) para `-kd` y PTQ; la variante ECTV/IQ2 del repositorio GPU rinde 2,57 t/s y 8,28 t/s en las mismas pruebas; Q4_0 rinde 3,25 t/s y 5,87 t/s.
- El rendimiento se midió en una CPU de cuatro núcleos según el título de la model card; no se especifica el modelo exacto de procesador.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-Sasori-2bit-CPU-GGUF (`-kd`) | 27,32B | no disponible | 0,876 | Apache-2.0 | GGUF con parche propio, solo CPU |
| Qwen3.8-27B-Sasori-2bit-GPU-GGUF (mismo autor) | 27,32B | no disponible | 0,870 | Apache-2.0 | GGUF 1,99 bits/peso, orientado a GPU |
| Qwen/Qwen3.8-27B (bf16 original) | 27,32B | no disponible | 0,889 | Apache-2.0 | safetensors en bf16 |
| Cuantización Q4_0 del mismo modelo base | 27,32B | no disponible | no disponible | Apache-2.0 | GGUF a 4,51 bits/peso |

La comparación con otras familias de modelos del mismo tamaño no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 2 bits degrada el rendimiento de forma medible: en GSM8K, `-kd` alcanza el 98,38 % del bf16 (p = 0,020) y A6 el 97,96 % (p = 0,0079); en MATH-500 la caída es mayor, hasta el 91,4 % del bf16.
- El autor advierte de que el fichero A6 no carga con la versión antigua de `can3.patch`; es imprescindible recompilar llama.cpp con el parche actualizado. El fichero PTQ comparte tipos de tensor pero no fue probado.
- Los kernels son exclusivamente de CPU; no hay soporte GPU en este repositorio.
- El modelo es un derivado no oficial, no afiliado ni respaldado por Qwen o Alibaba; la licencia Apache-2.0 del modelo base se mantiene, pero el usuario debe verificar el cumplimiento de las condiciones de atribución.
- Los datos de GSM8K proceden en parte de emulación en GPU y se validaron sobre las primeras 200 preguntas en CPU; las cifras completas sobre hardware real pueden diferir.
- No hay información sobre sesgos, idiomas soportados, longitud de contexto ni riesgo de alucinación específicos de esta cuantización; deben evaluarse sobre el modelo base.
- La documentación de resultados, preregistros e informes completos está en portugués, lo que puede dificultar la auditoría a lectores no lusohablantes.
- El rendimiento en CPU es bajo (5,75 t/s en generación), adecuado para uso interactivo moderado pero no para servicios de alta concurrencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FardoX/Qwen3.8-27B-Sasori-2bit-CPU-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Variante GPU del mismo autor: https://huggingface.co/FardoX/Qwen3.8-27B-Sasori-2bit-GPU-GGUF
- Parche `can3.patch` y `can4.patch`: incluidos en el repositorio de Hugging Face
- Logs, preregistros e informes completos: carpeta `resultados/` del repositorio (en portugués)
