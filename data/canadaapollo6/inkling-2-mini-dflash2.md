# CanadaApollo6/Inkling-2-Mini-DFlash2

## Resumen

Inkling-2-Mini-DFlash2 es un modelo borrador (draft model) para decodificacion especulativa, no un modelo de lenguaje autonomo. Lo publica Inco AI como parte de su familia DFlash 2 y esta disenado especificamente para acelerar la inferencia de `thinkingmachines/Inkling-2-Mini`, prediciendo bloques completos de tokens que el modelo objetivo verifica despues. El repositorio de Hugging Face bajo el identificador `CanadaApollo6` es un espejo sin modificaciones del original `incoai/Inkling-2-Mini-DFlash2`, mantenido para que el catalogo M3TiS descargue solo desde esa cuenta.

Tecnicamente, DFlash 2 es un drafter de difusion por bloques: en una sola pasada predice un bloque de tokens y conserva los mejores candidatos en cada posicion, tras lo cual un selector ligero traza una ruta coherente entre ellos. Incorpora convoluciones dinamicas de dos tomas en el backbone para evitar la degradacion del borrador hacia el final del bloque. Con 494.983.424 parametros (unos 495 M) y pesos en safetensors, se ejecuta dentro de un servidor SGLang con el parche de compatibilidad incluido.

Su relevancia es practica: acelera la generacion del modelo objetivo entre 1,37x y 2,77x segun concurrencia y tarea, manteniendo la distribucion de muestreo del modelo verificado. No debe confundirse con un modelo de chat o generacion directa: sin el modelo objetivo y el servidor especulativo, no produce salidas utiles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con difusion por bloques (block diffusion) para borrador especulativo; convoluciones dinamicas de dos tomas en el backbone |
| Parametros totales | 494.983.424 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | thinkingmachines/Inkling-2-Mini |
| Funcion | Draft model para decodificacion especulativa (DFLASH) |
| Servidor compatible | SGLang (imagen `lmsysorg/sglang:inkling-2-mini` + parche) |
| Tamano del repo | 1.0 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

DFlash 2 implementa un esquema de borrador por difusion de bloques: en lugar de generar tokens de uno en uno, predice un bloque completo en una unica pasada y mantiene los mejores candidatos en cada posicion del bloque. Un selector ligero recorre esos candidatos para trazar una unica secuencia coherente. Las convoluciones dinamicas de dos tomas del backbone mitigan el deterioro de la calidad del borrador conforme se avanza hacia el final del bloque, un problema habitual en drafters paralelos. La verificacion contra el modelo objetivo preserva la distribucion de muestreo original, de modo que la aceleracion no altera la salida estadistica del modelo verificado.

El modelo se entrena como borrador especifico de `thinkingmachines/Inkling-2-Mini`; la model card no detalla volumen de tokens de entrenamiento, composicion del dataset ni si hubo etapas de RLHF o DPO. La evaluacion publicada se realizo con SGLang sobre una NVIDIA H200, FlashAttention 4 para atencion de objetivo y borrador, tamano de bloque 8 (7 tokens borrador por paso de verificacion), temperatura 1.0, top-p 1.0, top-k desactivado y maximo de 4096 tokens nuevos. Se compara con decodificacion autoregresiva y con el MTP integrado de Inkling (DSpark).

## Capacidades

- Prediccion de bloques de tokens para decodificacion especulativa sobre Inkling-2-Mini.
- Seleccion de ruta coherente entre candidatos por posicion mediante un selector ligero.
- Preservacion de la distribucion de muestreo del modelo objetivo tras la verificacion.
- Integracion con SGLang mediante el algoritmo `DFLASH` y el parche `sglang_inkling_dflash2.py`.
- Aceleracion medida en tareas de matematicas, codigo y conversacion (GSM8K, MATH-500, HumanEval, MBPP, MT-Bench).
- No soporta tool calling, agentes, vision ni audio por si mismo; hereda las capacidades del modelo objetivo cuando se usa en el pipeline especulativo.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Servicio de inferencia de Inkling-2-Mini con baja latencia: desplegar SGLang con `--speculative-algorithm DFLASH` y este borrador para reducir el tiempo por token en produccion, con una aceleracion de hasta 2,77x en concurrencia 1.
- Generacion de codigo en pipelines de CI/CD: usar el par especulativo en tareas tipo HumanEval o MBPP, donde el borrador alcanza 475,9 y 503,4 tok/s respectivamente a concurrencia 1, para revisiones automatizadas o generacion de tests.
- Razonamiento matematico por lotes: procesar grandes volumenes de problemas tipo GSM8K o MATH-500 con throughput de 2.582,1 y 2.855,4 tok/s a concurrencia 32, adecuado para evaluaciones masivas o generacion de datasets sinteticos.
- Chatbots de atencion al cliente: servir conversaciones multi-turno con MT-Bench como referencia, donde DFlash 2 ofrece 387,3 tok/s a concurrencia 1 y 2.206,8 tok/s a concurrencia 32, reduciendo el coste por respuesta.
- Despliegue en entornos con GPU de gama alta: aprovechar una H200 (o hardware equivalente) para maximizar la aceptacion del borrador y el rendimiento agregado en cargas concurrentes.
- Investigacion en decodificacion especulativa: usar el modelo como referencia reproducible para comparar estrategias de borrador (autoregresivo, MTP, difusion por bloques) con el mismo modelo objetivo y configuracion de muestreo.
- Optimizacion de costes en API interna: al reducir pasos de verificacion por peticion (longitud de aceptacion de hasta 4,97 en MATH-500), disminuye el tiempo de GPU facturado por token generado.

## Benchmarks y rendimiento

Longitud de aceptacion (media de tokens de completado dividida por pasos de verificacion; mayor es mejor):

| Tarea | MTP (DSpark) | DFlash 2 |
|---|---:|---:|
| GSM8K | 3,52 | 4,96 |
| MATH-500 | 3,47 | 4,97 |
| HumanEval | 3,66 | 4,80 |
| MBPP | 3,49 | 4,88 |
| MT-Bench | 2,95 | 3,90 |

Throughput a concurrencia 1 (tok/s de salida; entre parentesis, aceleracion frente a autoregresivo):

| Tarea | Autoregresivo | MTP (DSpark) | DFlash 2 |
|---|---:|---:|---:|
| GSM8K | 180,1 | 375,0 (2,08x) | 482,1 (2,68x) |
| MATH-500 | 190,5 | 375,7 (1,97x) | 525,8 (2,76x) |
| HumanEval | 190,2 | 374,7 (1,97x) | 475,9 (2,50x) |
| MBPP | 181,7 | 393,8 (2,17x) | 503,4 (2,77x) |
| MT-Bench | 190,7 | 297,6 (1,56x) | 387,3 (2,03x) |

Throughput a concurrencia 8:

| Tarea | Autoregresivo | MTP (DSpark) | DFlash 2 |
|---|---:|---:|---:|
| GSM8K | 851,1 | 1.100,8 (1,29x) | 1.452,2 (1,71x) |
| MATH-500 | 919,4 | 1.157,5 (1,26x) | 1.522,3 (1,66x) |
| HumanEval | 879,3 | 1.136,8 (1,29x) | 1.425,4 (1,62x) |
| MBPP | 845,1 | 1.160,3 (1,37x) | 1.524,6 (1,80x) |
| MT-Bench | 847,3 | 893,7 (1,05x) | 1.158,3 (1,37x) |

Throughput a concurrencia 32:

| Tarea | Autoregresivo | MTP (DSpark) | DFlash 2 |
|---|---:|---:|---:|
| GSM8K | 1.462,1 | 2.049,9 (1,40x) | 2.582,1 (1,77x) |
| MATH-500 | 1.577,1 | 2.173,1 (1,38x) | 2.855,4 (1,81x) |
| HumanEval | 1.522,0 | 2.120,9 (1,39x) | 2.686,1 (1,76x) |
| MBPP | 1.516,0 | 2.230,1 (1,47x) | 2.908,4 (1,92x) |
| MT-Bench | 1.494,8 | 1.713,7 (1,15x) | 2.206,8 (1,48x) |

No se han publicado resultados de benchmarks de calidad del modelo objetivo (MMLU, etc.) en la informacion disponible; las cifras anteriores miden exclusivamente velocidad y aceptacion del borrador.

## Requisitos de hardware

- VRAM estimada para el borrador: no disponible en la model card; el repo pesa 1,0 GB en safetensors, por lo que en precision original requiere del orden de 1 GB adicional sobre el modelo objetivo.
- GPU de referencia en la evaluacion: una NVIDIA H200, con FlashAttention 4 en atencion de objetivo y borrador.
- GPU recomendadas: H200 y, por extension, H100 o A100 para el par completo con SGLang; el borrador no se ha validado en GPU de consumo en la informacion disponible.
- Cabe en GPU de consumo: no confirmado; el borrador es pequeno (495 M de parametros), pero el modelo objetivo Inkling-2-Mini y el requisito de FlashAttention 4 condicionan el conjunto.
- Opciones de despliegue: SGLang con la imagen `lmsysorg/sglang:inkling-2-mini` y el parche `sglang_inkling_dflash2.py`; no hay soporte documentado para llama.cpp, Ollama ni TGI.
- Configuracion de lanzamiento: `--speculative-algorithm DFLASH`, `--speculative-draft-model-path`, `--speculative-num-draft-tokens 8`, `--attention-backend fa4` y `--speculative-draft-attention-backend fa4`.
- Latencia y throughput: 482,1 tok/s (GSM8K, concurrencia 1) hasta 2.908,4 tok/s (MBPP, concurrencia 32) en H200.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Funcion | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Inkling-2-Mini-DFlash2 | Borrador por difusion de bloques | 495 M | Acelerar Inkling-2-Mini | Apache-2.0 | Hugging Face (espejo y original) |
| Inkling MTP (DSpark) | Borrador MTP integrado | no disponible | Acelerar Inkling-2-Mini | no disponible | Integrado en Inkling-2-Mini |
| DFlash (v1) | Borrador por difusion de bloques | no disponible | Acelerar modelos compatibles | no disponible | GitHub z-lab/dflash |

Frente al MTP integrado, DFlash 2 mejora la longitud de aceptacion en todas las tareas evaluadas (por ejemplo, 4,97 frente a 3,47 en MATH-500) y el throughput en todos los niveles de concurrencia. No se dispone de comparacion con otros drafters de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: sin Inkling-2-Mini y un servidor especulativo SGLang, no genera respuestas utiles.
- Solo funciona con el modelo objetivo para el que fue entrenado; no es portable a otros modelos sin reentrenamiento.
- Requiere la imagen de SGLang especifica y el parche de compatibilidad; no hay soporte documentado en otros motores de inferencia.
- La aceleracion depende de la tarea y la concurrencia: el incremento cae de 2,77x a concurrencia 1 hasta 1,37x-1,92x a concurrencia 32 segun el caso.
- El repositorio es un espejo de un tercero; la autoria y el mantenimiento corresponden a Inco AI, no al titular de la cuenta.
- No hay informacion sobre sesgos, riesgo de alucinacion ni comportamiento multilingue del borrador; estos dependen del modelo objetivo.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo objetivo Inkling-2-Mini por separado.
- Sin descargas ni likes en el momento de la consulta; no hay evidencia de uso en produccion por terceros.

## Enlaces

- Modelo en Hugging Face (espejo): https://huggingface.co/CanadaApollo6/Inkling-2-Mini-DFlash2
- Modelo original: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Modelo objetivo: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Blog de DFlash 2: https://inco.ai/blog/dflash2/
- Repositorio GitHub: https://github.com/z-lab/dflash
- Paper DFlash (ICML 2026): referencia en la model card, sin URL directa disponible
