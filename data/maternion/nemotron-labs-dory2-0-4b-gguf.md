# maternion/Nemotron-Labs-Dory2.0-4B-GGUF

## Resumen

NVIDIA-Nemotron-Labs-Dory2.0-4B es un modelo de lenguaje de 4.116.202.816 parametros desarrollado por NVIDIA, publicado el 22 de diciembre de 2026. Su particularidad es que se trata de un modelo "looped": una arquitectura hibrida de Gated Delta Product (GDP) y atencion en la que un bloque compartido de 24 capas se aplica repetidamente (de 1 a 4 veces, denominadas "vueltas" o loops), de modo que el coste computacional por token puede ajustarse en inferencia sin cambiar los pesos ni el numero de parametros.

La ficha que nos ocupa, maternion/Nemotron-Labs-Dory2.0-4B-GGUF, es la cuantizacion en formato GGUF para llama.cpp del checkpoint BF16 original (nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16), publicada por un tercero (maternion) el 22 de diciembre de 2026 y con 48.724 descargas y 25 "likes" en el momento de la consulta. Incluye cuantizaciones dinamicas desde Q4_K_M (2,76 GB) hasta BF16 (8,24 GB), con metricas de divergencia KL frente al modelo base medidas en wikitext-2.

Es relevante porque demuestra que un modelo de solo 4B puede escalar en calidad (AIME25 pasa de 74,8 a 94,6 al subir de 1 a 4 vueltas) y competir con modelos mucho mayores en razonamiento y agentes, con un contexto de hasta 256K tokens y licencia OpenMDW 1.1 que permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje hibrido con Gated Delta Product (GDP) y atencion, con recurrencia "looped" (bloque compartido de 24 capas ejecutado k veces, k de 1 a 4) |
| Parametros totales | 4.116.202.816 (~4B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | Hasta 256K tokens |
| Tipos de cuantizacion | BF16, Q8_K_XL, Q6_K_XL, Q5_K_M, Q5_K_S, Q4_K_XL, Q4_K_M (cuantizaciones dinamicas); NVFP4 disponible en el modelo original |
| Idiomas soportados | Ingles |
| Licencia | OpenMDW License Agreement, version 1.1 |
| Formato de pesos | GGUF (para llama.cpp); BF16 y NVFP4 en el modelo original |

## Arquitectura y entrenamiento

Dory2.0 esta construido sobre una arquitectura hibrida que combina capas de Gated Delta Product (GDP) —un mecanismo de estado lineal— con capas de atencion. La red se organiza en un bloque de entrada de 14 capas, un bloque compartido recurrente de 24 capas que se ejecuta k veces (con k de 1 a 4, elegido por peticion) y un bloque de salida de 14 capas, mas la cabeza de lenguaje. En cada vuelta se reinyecta la salida del bloque de entrada, h^in, y se recibe una condicion de bucle c_i que codifica la posicion y el presupuesto de vueltas.

El entrenamiento se realizo con la tecnica que NVIDIA denomina Elastic Latent Recurrence, que permite que un unico checkpoint sea valido para distintos presupuestos computacionales: el modelo aprende a "pensar" en espacio latente con mas vueltas en lugar de generar mas tokens. Los datasets citados en la model card son nvidia/nemotron-pre-training-datasets y nvidia/nemotron-post-training-v3; no se especifica el numero de tokens ni la composicion exacta del dataset, ni si se emplearon fases de RLHF o DPO especificas. La model card original contiene marcadores TODO para las fechas de corte de los datos, por lo que no estan disponibles.

Como optimizaciones destacadas, el modelo soporta caching de KV solo de la ultima vuelta (last-loop KV caching), que mantiene el consumo de memoria de atencion en el equivalente a una vuelta sea cual sea el numero de vueltas, y decodificacion especulativa propia (self-speculative decoding): el mismo checkpoint genera borradores con una vuelta y los verifica con mas vueltas, sin necesidad de un modelo draft adicional.

## Capacidades

- Generacion de texto en ingles y razonamiento general con huella de memoria reducida.
- Razonamiento matematico de competicion: AIME25 y AIME26, IMO-AnswerBench.
- Resolucion de tareas de ingenieria de software (SWE-bench Verified) y uso de herramientas para agentes (tau^3-Banking).
- Comprension de contexto largo (AA-LCR) gracias a una ventana de hasta 256K tokens.
- Ajuste de computo en inferencia por peticion mediante el numero de vueltas (1-4), sin cambiar de checkpoint.
- Razonamiento mas eficiente en tokens: las vueltas adicionales se invierten en computo latente en lugar de generar secuencias largas.
- Decodificacion especulativa integrada con un solo modelo.
- Conversacional y compatible con endpoints (etiqueta endpoints_compatible).
- No se documentan capacidades de vision, audio ni tool calling explicito en la informacion disponible.

## Casos de uso

- Razonamiento matematico en produccion educativa: con cuatro vueltas el modelo alcanza 94,6 en AIME25 y puede resolver problemas paso a paso en dispositivos con poca VRAM, ajustando el numero de vueltas segun el presupuesto de latencia.
- Agentes de banca y atencion al cliente: su buen resultado en tau^3-Banking y el contexto de 256K lo hacen apto para mantener historiales largos de interaccion multi-turno con herramientas.
- Generacion y correccion de codigo en pipelines de CI: con SWE-bench Verified de 65,5 a cuatro vueltas puede revisar parches y proponer arreglos dentro de un runner con una unica GPU consumer.
- Analisis de documentos extensos (contratos, informes techos): la ventana de 256K permite procesar documentos completos sin trocear, aunque el idioma soportado es solo ingles.
- Asistentes locales en portatil o estacion de trabajo: la cuantizacion Q4_K_M (2,76 GB, KLD 0,017186) cabe en GPUs consumer de 8 GB y permite ejecutar el modelo con llama.cpp u Ollama sin conexion.
- Servidores de alto rendimiento con cuantizacion mixta: las versiones Q6_K_XL (3,62 GB, KLD 0,003232) y Q8_K_XL (4,40 GB, KLD 0,001032) ofrecen casi la fidelidad del BF16 con menos de la mitad de memoria, utiles en despliegues vLLM o TGI con muchas replicas.
- Evaluacion comparativa de arquitecturas looped: investigadores pueden reproducir el efecto del numero de vueltas sobre la precision y la longitud de salida usando los GGUF publicados.

## Benchmarks y rendimiento

Datos de la model card del modelo base, con el modelo en 4 vueltas salvo indicacion:

| Benchmark | 1 vuelta | 4 vueltas |
|---|---:|---:|
| AIME25 | 74,8 | 94,6 |
| SWE-bench Verified | 47,1 | 65,5 |

La model card afirma que con cuatro vueltas Dory2.0-4B obtiene la mejor puntuacion entre los modelos comparados en tau^3-Banking, AIME25, AIME26, IMO-AnswerBench y AA-LCR, incluyendo modelos con muchos mas parametros, aunque no se detallan las puntuaciones de esos benchmarks ni los modelos de comparacion en la informacion disponible.

Metricas de cuantizacion (KLD frente al BF16 base, 4 vueltas, wikitext-2, 100 fragmentos de 512 tokens):

| Fichero | Tamano | KLD |
|---|---:|---:|
| Q4_K_M | 2,76 GB | 0,017186 |
| Q4_K_XL | 2,92 GB | 0,011383 |
| Q5_K_S | 3,08 GB | 0,008344 |
| Q5_K_M | 3,24 GB | 0,006409 |
| Q6_K_XL | 3,62 GB | 0,003232 |
| Q8_K_XL | 4,40 GB | 0,001032 |
| BF16 | 8,24 GB | 0 (referencia) |

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos): 2,76 GB en Q4_K_M, 2,92 GB en Q4_K_XL, 3,24 GB en Q5_K_M, 3,62 GB en Q6_K_XL, 4,40 GB en Q8_K_XL y 8,24 GB en BF16. A ello hay que sumar la cache KV: la model card indica que con last-loop KV caching la memoria de atencion se mantiene en la huella de una vuelta, independientemente del numero de vueltas.
- GPU recomendadas: para el BF16 completo, una GPU de 16-24 GB (por ejemplo RTX 4090, A100 de 40/80 GB o H100); para cuantizaciones Q4-Q8, cualquier GPU consumer de 8 GB en adelante.
- Cabe en GPU consumer: si, en GPUs de 8 GB (RTX 3060 Ti, RTX 4060, RTX 4070) con cuantizaciones Q4 o Q5, y comodamente en 12-16 GB (RTX 4070 Ti, RTX 4080) con Q6/Q8.
- Opciones de despliegue: llama.cpp (formato nativo de esta publicacion), Ollama, y el modelo original BF16/NVFP4 en vLLM o TGI si se dispone de las versiones compatibles; no se confirma soporte especifico en la informacion disponible.
- Latencia y throughput: no se han publicado cifras concretas. Cualitativamente, mas vueltas implican mas computo por token pero menos tokens generados; la model card indica que con dos vueltas el coste por tarea resuelta baja en la mayoria de benchmarks respecto a una vuelta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---:|---|---|---|---|
| Nemotron-Labs-Dory2.0-4B | 4B | 256K | OpenMDW 1.1 (comercial) | Hugging Face, GGUF/BF16/NVFP4 | Arquitectura looped GDP + atencion, ingles |
| Modelos de 4B conventionales (p. ej. clase Qwen/Llama 4B) | ~4B | no disponible en la informacion | no disponible | no disponible | Dory2.0 afirma superarlos en tau^3-Banking, AIME25/26, IMO-AnswerBench y AA-LCR a 4 vueltas, sin cifras publicadas |
| Modelos MoE con activacion pequena (~4B activos) | activos ~4B | no disponible | no disponible | no disponible | No se especifica comparacion directa en la informacion disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada; la comparativa se limita a la afirmacion cualitativa de la model card.

## Limitaciones y advertencias

- Sesgos: no se documentan, pero al ser un modelo entrenado principalmente con datos en ingles, el comportamiento y los sesgos pueden no estar alineados con lenguas distintas del ingles.
- Solo soporta ingles. No se garantiza calidad en castellano ni en otros idiomas.
- Riesgo de alucinacion presente como en cualquier modelo de lenguaje; no se ha publicado una evaluacion especifica.
- Numero de vueltas como hiperparametro: el rendimiento depende fuertemente de k (1-4); usar k=1 reduce mucho la precision en tareas de razonamiento (AIME25 74,8 frente a 94,6).
- Los datos de corte de los datasets de entrenamiento figuran como TODO en la model card; no se conoce la frescura de los datos.
- La cuantizacion GGUF es una publicacion de un tercero (maternion) sobre el checkpoint oficial; la licencia aplicable es OpenMDW 1.1, que permite uso comercial, pero conviene revisar los terminos exactos en openmdw.ai/license/1-1/.
- No se detalla la política de seguridad ni si el modelo ha sido alineado para uso en produccion.
- Los resultados de benchmarks provienen de la model card del modelo base y no se han reproducido sobre los GGUF cuantizados; las cifras KLD indican degradacion creciente a menor precision.

## Enlaces

- Hugging Face (esta publicacion GGUF): https://huggingface.co/maternion/Nemotron-Labs-Dory2.0-4B-GGUF
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Paper: https://arxiv.org/abs/2610.12582 (One Model to Loop Them All: Elastic Latent Recurrence for Language Models)
- Blog de NVIDIA Research: https://research.nvidia.com/labs/nemotron/dory2.0/
- Pagina de desarrolladores Nemotron: https://developer.nvidia.com/nemotron
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/ y https://raw.githubusercontent.com/OpenMDW/OpenMDW/refs/heads/main/1.1/LICENSE.OpenMDW-1.1
- Discord de NVIDIA AI Developer: https://discord.gg/9xpKQtVvrk
- Dataset de pre-entrenamiento: nvidia/nemotron-pre-training-datasets (Hugging Face)
- Dataset de post-entrenamiento: nvidia/nemotron-post-training-v3 (Hugging Face)
