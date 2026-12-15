# diffbot/Inkling-2-Mini-DFlash2-DGX-Spark

## Resumen

Inkling-2-Mini-DFlash2-DGX-Spark es una receta de despliegue y un modelo borrador (*draft model*) publicado por diffbot para servir el modelo base thinkingmachines/Inkling-2-Mini en una única NVIDIA DGX Spark (GB10, 128 GB de memoria unificada). El repositorio no contiene el modelo principal: incluye el borrador DFlash2 denominado t5a, afinado especificamente para codigo agentico y prompts largos de codigo, junto con parches de kernel y una configuracion de SGLang fijada por digest.

El objetivo es acelerar la decodificacion especulativa sobre el modelo base sin modificar sus pesos, manteniendo la fidelidad numerica respecto a la implementacion de referencia en transformers. En una reproduccion de 96 peticiones de codigo agentico multiturno, la receta reporta 1,83x menos tiempo total que SGLang estandar y 2,23x que vLLM estandar con un usuario, y 1,79x / 2,15x con cuatro usuarios concurrentes.

Es relevante porque demuestra una via practica de servir un modelo de expertos cuantizado en NVFP4/MXFP8 sobre hardware de escritorio de gama alta, con ganancias de throughput en contexto largo (5827 tokens/s de prefill a 35K tokens) y una divergencia KL de 0,00639 nats frente a la referencia, practicamente identica a la de los motores estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo borrador DFlash2 para decodificacion especulativa sobre Inkling-2-Mini) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; las pruebas cubren prompts de hasta 35K tokens |
| Tipos de cuantizacion | no disponible para el borrador; el modelo base se sirve con expertos en NVFP4 / MXFP8 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El repositorio contiene un modelo borrador de decodificacion especulativa basado en DFlash2, denominado t5a, afinado sobre thinkingmachines/Inkling-2-Mini para el dominio de codigo agentico y prompts largos de codigo. El modelo base no se modifica: la receta monta parches de kernel en el arranque de una imagen de SGLang fijada por digest y utiliza el borrador para proponer tokens que el modelo objetivo verifica. No se detalla en la informacion disponible el numero de parametros del borrador, la composicion del dataset de afinado ni si hubo etapas de RLHF o DPO.

La innovacion tecnica principal es la combinacion de decodificacion especulativa con kernels optimizados para GB10 y lotes de verificacion ajustados. El modelo base se sirve con activaciones cuantizadas en los expertos (NVFP4/MXFP8) y no existe una version en BF16 del checkpoint, por lo que la comparativa de calidad se realiza contra la implementacion de referencia en transformers, que desquantiza los expertos y calcula en BF16. La verificacion garantiza que cada token propuesto por el borrador sea validado, aunque la salida no es bit a bit identica a la de SGLang estandar por diferencias de punto flotante en los kernels.

## Capacidades

- Generacion de texto y codigo con el modelo base Inkling-2-Mini, orientada a tareas de codigo agentico.
- Decodificacion especulativa mediante el borrador t5a, con verificacion por parte del modelo objetivo.
- Soporte de prompts largos: la receta se ha medido con prompts de hasta 35K tokens y decodificacion a 32K de contexto.
- Reutilizacion de cache de prefijo en sesiones multiturno con definiciones de herramientas, tal como ocurre en un bucle de agente.
- Compatibilidad con el formato de respuesta de SGLang, incluyendo contenido, razonamiento y llamadas a herramientas (*tool calls*).
- Ejecucion en un unico nodo DGX Spark con memoria unificada de 128 GB.
- No se documentan capacidades de vision, audio ni multilingues especificas en la informacion disponible.

## Casos de uso

- Asistentes de codigo agentico en produccion: el borrador t5a esta afinado para bucles de agente con llamadas a herramientas; la receta reduce el tiempo total de una reproduccion de 96 peticiones de 952,5 s a 521,5 s con un usuario frente a SGLang estandar.
- Analisis de repositorios grandes: con prefill de 5827 tokens/s a 35K tokens, es adecuado para tareas de "explica este codigo paso a paso" sobre ficheros o contextos extensos sin esperas prolongadas.
- Despliegue en hardware de un solo nodo: permite servir un modelo de expertos cuantizado en NVFP4/MXFP8 en una DGX Spark de 128 GB de memoria unificada, sin cluster multi-GPU.
- Sesiones concurrentes de agentes: con cuatro usuarios simultaneos la receta mantiene 31,1 tokens/s por flujo (frente a 21,3 de SGLang estandar) y 449,0 s de tiempo total, adecuado para equipos pequenos que comparten un servidor.
- Evaluacion y benchmarking de motores de inferencia: la metodologia de la model card (KL frente a la referencia, acuerdo top-1, tiempo hasta el primer token) sirve como plantilla para comparar SGLang, vLLM y recetas personalizadas.
- Integracion en pipelines de CI/CD con SGLang: la imagen fijada por digest y los parches montados en el arranque facilitan despliegues reproducibles para revisiones de codigo automatizadas.
- Prototipado de decodificacion especulativa: el repositorio sirve como ejemplo de como entrenar y servir un borrador DFlash2 para un modelo objetivo concreto.

## Benchmarks y rendimiento

Calidad frente a la implementacion de referencia (checkpoint thinkingmachines/Inkling-2-Mini @1fb4134b en transformers, BF16):

| Metrica | vLLM estandar | SGLang estandar | Esta receta |
|---|---:|---:|---:|
| Divergencia KL a la referencia, nats (menor es mejor) | 0,00600 | 0,00626 | 0,00639 |
| Acuerdo top-1 con la referencia | 97,37% | 97,54% | 97,43% |

Codigo agentico (eval1, 96 peticiones multiturno):

| Metrica | vLLM estandar | SGLang estandar | Esta receta | vs vLLM | vs SGLang |
|---|---:|---:|---:|---:|---:|
| Tiempo total, 1 usuario (s) | 1161,8 | 952,5 | 521,5 | 2,23x | 1,83x |
| Tiempo total, 4 usuarios (s) | 963,3 | 804,7 | 449,0 | 2,15x | 1,79x |
| Decodificacion por flujo, mediana, 1 usuario (tokens/s) | 54,7 | 59,1 | 82,3 | 1,50x | 1,39x |
| Decodificacion por flujo, mediana, 4 usuarios (tokens/s) | 14,3 | 21,3 | 31,1 | 2,17x | 1,46x |
| Tiempo hasta el primer token, mediana, 1 usuario (s) | 2,36 | 1,95 | 1,31 | 1,80x | 1,49x |
| Tiempo hasta el primer token, mediana, 4 usuarios (s) | 4,13 | 2,91 | 2,55 | 1,62x | 1,14x |
| Tokens de salida de la reproduccion, 1 / 4 usuarios | 17.536 / 17.144 | 16.537 / 16.656 | 16.873 / 18.125 | | |

Contexto largo (tokens/s):

| Metrica | vLLM estandar | SGLang estandar | Esta receta | vs vLLM | vs SGLang |
|---|---:|---:|---:|---:|---:|
| Prefill nuevo, prompt de 2K tokens | 862 | 2128 | 3391 | 3,93x | 1,59x |
| Prefill nuevo, prompt de 35K tokens | 2381 | 3205 | 5827 | 2,45x | 1,82x |
| Decodificacion, 1 flujo, contexto de 2K | 57,3 | 54,4 | 101,0 | 1,76x | 1,86x |
| Decodificacion, 1 flujo, contexto de 32K (mediana) | 53,8 | 53,4 | 70,9 | 1,32x | 1,33x |
| Decodificacion, 4 flujos de 16K, agregado | 113,7 | 109,4 | 164,3 | 1,45x | 1,50x |

Nota de la model card: los tiempos de pared de la columna de la receta corresponden a la version 1.0 escalados mediante una comparacion en la misma sesion contra 1.1; la tabla de contexto largo se midio en la version 1.0 y no se repitio para 1.1. Las ratios no estan normalizadas por longitud de salida, ya que los motores emiten distinto numero de tokens.

## Requisitos de hardware

- VRAM/memoria unificada: la receta esta disenada para una unica NVIDIA DGX Spark con GB10 y 128 GB de memoria unificada. El tamano del repo es de 1,5 GB (solo el borrador y la receta; los pesos del modelo base se descargan aparte).
- GPU recomendadas: NVIDIA DGX Spark (GB10). No se documentan pruebas en A100, H100 ni RTX 4090.
- GPU de consumo: no disponible; la receta depende de kernels especificos para GB10 y de la imagen de SGLang fijada por digest.
- Despliegue: SGLang con la imagen fijada por digest y los parches de kernel montados en el arranque. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: 82,3 tokens/s por flujo con un usuario y 31,1 tokens/s por flujo con cuatro usuarios en eval1; tiempo hasta el primer token de 1,31 s (1 usuario) y 2,55 s (4 usuarios); prefill de 5827 tokens/s a 35K tokens; decodificacion de 70,9 tokens/s a 32K de contexto.

## Comparativa con modelos similares

No se dispone de modelos borradores DFlash2 comparables en la informacion proporcionada. La comparativa disponible es entre motores de inferencia sirviendo el mismo modelo base:

| Aspecto | vLLM estandar | SGLang estandar | Esta receta |
|---|---|---|---|
| Modelo servido | Inkling-2-Mini | Inkling-2-Mini | Inkling-2-Mini con borrador t5a |
| Tiempo total eval1, 1 usuario (s) | 1161,8 | 952,5 | 521,5 |
| Prefill a 35K (tokens/s) | 2381 | 3205 | 5827 |
| Divergencia KL (nats) | 0,00600 | 0,00626 | 0,00639 |
| Licencia de la receta | no aplica | no aplica | apache-2.0 |
| Disponibilidad | motor generico | motor generico | repositorio diffbot en Hugging Face |

## Limitaciones y advertencias

- El repositorio contiene un borrador y una receta de despliegue, no el modelo completo: sin thinkingmachines/Inkling-2-Mini no es funcional.
- Las salidas no son bit a bit identicas a las de SGLang estandar; con decodificacion greedy el texto puede divergir entre motores por diferencias de punto flotante en kernels y lotes de verificacion.
- La divergencia KL de la receta (0,00639 nats) es ligeramente superior a la de SGLang estandar (0,00626) y vLLM (0,00600), aunque el acuerdo top-1 se mantiene por encima del 97,4%.
- Las ratios de velocidad no estan normalizadas por longitud de salida: los motores emiten distinto numero de tokens en la reproduccion.
- Las metricas de tiempo hasta el primer token mezclan generacion y primer token cuando una llamada a herramienta llega de una sola pieza; deben leerse como indicativas.
- La comparacion de la version 1.1 frente a 1.0 no resuelve diferencias (1,5% a 1 usuario y 0,5% a 4 usuarios, con errores estandar de aproximadamente 2% y 1%); ademas, uno de los cuatro arranques de 4 usuarios se excluyo de las filas correspondientes.
- La tabla de contexto largo se midio en la version 1.0 y no se repitio para 1.1.
- No hay release en BF16 del modelo base, por lo que la fidelidad numerica solo puede evaluarse frente a la implementacion de referencia que desquantiza los expertos.
- La receta esta ligada a GB10 y a una imagen concreta de SGLang; su portabilidad a otras GPU o versiones del motor no esta documentada.
- La licencia apache-2.0 cubre este repositorio; las condiciones del modelo base deben consultarse en su propia model card.
- El numero de descargas (11) y de likes (2) indica un uso muy incipiente, sin validacion comunitaria extensa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/diffbot/Inkling-2-Mini-DFlash2-DGX-Spark
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
