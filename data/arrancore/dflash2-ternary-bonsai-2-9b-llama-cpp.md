# ARRANCORE/DFlash2-Ternary-Bonsai-2-9B-llama.cpp

## Resumen

DFlash2-Ternary-Bonsai-2-9B-llama.cpp es una tarjeta de modelo borrador (draft model) para decodificación especulativa, publicada por ARRANCORE, que adapta el borrador DFlash2 de Prism ML al modelo objetivo Ternary Bonsai 2 9B (Q2_0) en llama.cpp sin parchear. El problema que resuelve es concreto: Ternary Bonsai 2 9B es un modelo Hadamard-latent, de modo que llama.cpp carga su tabla de embeddings rotada y su cabeza de salida plegada; un borrador DFlash2 que "toma prestadas" ambas tablas del objetivo recibe filas rotadas y una cabeza plegada, por lo que todos los tokens propuestos se rechazan (0 de 4.772 medidos en el modelo hermano Bonsai 2 27B).

La solución vive en la tarjeta y no en el motor: se incluyen dos tensores opcionales de la arquitectura DFlash, `token_embd.weight` y `output.weight`, ya en base primal, de modo que llama.cpp los usa en lugar de pedirlos prestados. El borrador tiene 6 capas y unos 0,8B de parámetros, y el repositorio ocupa 3,0 GB. La licencia es Apache 2.0.

Es relevante porque permite decodificación especulativa sobre un objetivo ternario en builds estándar de llama.cpp (b12345, b13304) y derivados (Unsloth `b12966-mix-034de92`), sin necesidad del fork de Prism ML ni de parches por build.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2 (borrador de decodificación especulativa, 6 capas) sobre objetivo Hadamard-latent |
| Parametros totales | ~0,8B (borrador); el objetivo es un modelo de 9B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Cuerpo del borrador re-cuantizado a 4 bits o menos (Q4_K_M); tablas de embedding Q2_K (318 MiB) y cabeza Q4_K (98.304 filas, 216 MiB) en la variante recomendada |
| Idiomas soportados | no disponible (etiqueta `multilingual` en los tags) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un borrador DFlash2 de 6 capas y aproximadamente 0,8B de parámetros, propiedad de Prism ML, re-cuantizado y empaquetado por ARRANCORE. No tiene tabla de embeddings ni cabeza de salida propias: en la arquitectura DFlash ambas son tensores opcionales y, por defecto, se toman prestadas del modelo objetivo. El objetivo, Ternary Bonsai 2 9B, es un modelo Hadamard-latent con `prism.hadamard.version = 1`, `inverse_weight_names` incluyendo `token_embd.weight` y `output.weight` en `weight_names`: es decir, embeddings rotados y cabeza plegada, con bloque de tamaño 4096.

La innovación técnica de esta tarjeta consiste en suministrar ambas tablas en base primal dentro del propio GGUF. Como son tensores opcionales de la arquitectura DFlash, la tarjeta carga en llama.cpp estándar sin modificar el motor. El autor documenta dos huecos independientes: corregir solo el embedding sigue dando aceptación cero, porque la cabeza prestada continúa plegada. No se dispone de datos sobre el dataset de entrenamiento, el número de tokens ni si hubo RLHF o DPO; el borrador procede del que distribuye el proveedor.

## Capacidades

- Generación de texto como borrador de decodificación especulativa para el objetivo Ternary Bonsai 2 9B.
- Propuesta de tokens que el modelo objetivo verifica, preservando las salidas del objetivo.
- Compatibilidad con llama.cpp estándar (b12345, b13304) y con builds derivados (Unsloth `b12966-mix-034de92`), sin parches específicos por build.
- Funcionamiento con el archivo `PTQ1_0` del objetivo en main13304.
- Etiqueta `multilingual` en los tags del repositorio, aunque sin listado de idiomas.
- No es un modelo de propósito general: no se le deben atribuir capacidades de razonamiento, código o tool calling por sí mismo; hereda el comportamiento del objetivo que acompaña.

## Casos de uso

- Aceleración de inferencia local de Ternary Bonsai 2 9B: usar esta tarjeta como borrador en llama.cpp con el objetivo Q2_0 para reducir la latencia por token mediante decodificación especulativa, manteniendo las salidas idénticas del objetivo.
- Despliegue en builds sin parchear: equipos que no quieren mantener el fork de Prism ML pueden usar llama.cpp mainline (b12345, b13304) con esta tarjeta y obtener aceptación de tokens donde un borrador estándar daría cero.
- Servidores con GPU de 16 GB: la variante recomendada ocupa 1006 MiB de VRAM para el borrador y 318 MiB en RAM de host, lo que deja margen para el objetivo cuantizado en GPUs consumer de gama alta.
- Integración en pipelines derivados de llama.cpp: al no requerir parches por build, encaja en imágenes de contenedor y CI que compilan versiones concretas de llama.cpp o de Unsloth.
- Evaluación de decodificación especulativa sobre modelos ternarios: sirve como referencia reproducible para medir tasas de aceptación en objetivos `prism.hadamard` de tipo 1 y tipo 2.
- Uso con el archivo `PTQ1_0` del objetivo en main13304: escenario documentado por el autor para combinar el borrador adaptado con esa cuantización concreta del objetivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor sí reporta una medición de aceptación: 0 de 4.772 tokens aceptados con un borrador que toma prestadas las tablas en el modelo hermano Bonsai 2 27B, cifra que motiva la adaptación. La columna "Window on a 16 GB GPU" de la tabla de variantes figura como "not measured".

## Requisitos de hardware

- VRAM del borrador: 1006 MiB en la variante recomendada (`Q4_K_M-TQ2_K_Q4_K-DV98304`).
- RAM de host del borrador: 318 MiB en la variante recomendada.
- Tamaño en disco del repositorio: 3,0 GB (dos tarjetas GGUF).
- GPU recomendadas: no disponibles de forma explícita; el autor referencia una ventana de 16 GB de VRAM para el borrador, lo que apunta a GPUs consumer de gama alta (por ejemplo, RTX 4080/4090) o profesionales con ese mínimo.
- Cabe en GPU consumer: sí, el borrador ocupa aproximadamente 1 GB de VRAM; el objetivo de 9B cuantizado debe añadirse aparte.
- Opciones de despliegue: llama.cpp (b12345, b13304), builds derivados como Unsloth `b12966-mix-034de92`; no se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles; la ganancia depende de la tasa de aceptación del borrador sobre el objetivo, que no se ha medido en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DFlash2-Ternary-Bonsai-2-9B-llama.cpp (esta tarjeta) | ~0,8B (borrador) | no disponible | Aceptación no medida en esta tarjeta; 0/4.772 en el caso sin adaptar del hermano 27B | Apache 2.0 | Hugging Face, GGUF para llama.cpp |
| Borrador DFlash2 del proveedor (Prism ML) | ~0,8B | no disponible | Requiere el fork de Prism ML en objetivos Hadamard-latent | no disponible | Hugging Face (prism-ml) |
| Borrador DFlash2 estándar de vocabulario completo | no disponible | no disponible | Aceptación cero en objetivos `prism.hadamard` de tipo 1 | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo autónomo: solo funciona como borrador junto al objetivo Ternary Bonsai 2 9B (Q2_0) y no genera respuestas por sí mismo.
- La adaptación es específica de objetivos `prism.hadamard` de tipo 1 (embeddings rotados y cabeza plegada, bloque 4096); en objetivos con solo pesos de bloque plegados no es necesaria.
- Corregir solo la tabla de embeddings no basta: si se sustituye una de las dos tablas, la aceptación sigue siendo cero.
- La tasa de aceptación y la ganancia real de velocidad no están medidas en la información disponible; no deben asumirse.
- El repositorio tiene 323 descargas y 0 likes en el momento de la consulta, lo que indica un uso muy limitado y poca validación comunitaria.
- El autor declara que el proyecto no tiene patrocinio ni financiación.
- No se detallan sesgos, riesgos de alucinación ni idiomas concretos; esos aspectos dependen del modelo objetivo.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia y las condiciones del objetivo Ternary Bonsai 2 9B por separado.

## Enlaces

- Tarjeta en Hugging Face: https://huggingface.co/ARRANCORE/DFlash2-Ternary-Bonsai-2-9B-llama.cpp
- Modelo objetivo: https://huggingface.co/prism-ml/Ternary-Bonsai-2-9B-gguf
- Organización Prism ML: https://huggingface.co/prism-ml
- Código de build y mediciones: https://github.com/vmfu/DFlash2-Ternary-Bonsai-2-9B-llama.cpp
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Documentación de GGUF: https://huggingface.co/docs/hub/gguf
