# fraQtl/Ornith-1.5-9B-Hi-Fi-GGUF

## Resumen

Ornith-1.5-9B-Hi-Fi-GGUF es una cuantizacion GGUF del modelo base ornith-ai/Ornith-1.5-9B, publicada por el usuario fraQtl. No se trata de un modelo nuevo, sino de una recompilacion de pesos orientada a preservar la fidelidad respecto al modelo original en bf16, con dos variantes: una Q4_K_M para llama.cpp, Ollama y LM Studio, y una Q4_0 especifica para el backend Hexagon NPU de llama.cpp en Snapdragon. El modelo base tiene 8.953.803.264 parametros (aproximadamente 9B) y licencia MIT.

La relevancia de esta publicacion reside en su metodologia de cuantizacion y en la evaluacion comparativa que aporta. El autor aplica redondeo GPTQ ponderado por Hessiano en lugar de round-to-nearest, con una matriz de importancia derivada de conversaciones de chat y uso de herramientas renderizadas con la plantilla de chat propia de Ornith. Ademas, elimina el bloque MTP (next-n) del fichero original, que llama.cpp no utiliza para la prediccion del siguiente token.

El autor reporta que su Q4_K_M alcanza 1.639 puntos en BFCL v4 live frente a 1.564 del Q4_K_M oficial de ornith-ai y 1.637 del modelo original en bf16, con una reduccion del 38 % en respuestas correctas del original que el fichero rompe. La variante NPU Q4_0 obtiene 1.628 frente a 1.531 de bartowski Q4_0. No se dispone de informacion sobre la arquitectura interna del modelo base ni sobre sus datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Ornith-1.5-9B; la model card no detalla la arquitectura) |
| Parametros totales | 8.953.803.264 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (uso general) y Q4_0 (Snapdragon Hexagon NPU) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La model card de esta cuantizacion no describe la arquitectura del modelo base Ornith-1.5-9B: no se especifica si es un transformer denso, un MoE o una arquitectura hibrida, ni se detallan el numero de capas, dimensiones ocultas o mecanismo de atencion. Tampoco se aportan datos sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset ni si hubo fases de RLHF, DPO o ajuste por preferencias. Lo unico verificable es el recuento de parametros en safetensors (8.953.803.264) y la existencia de un bloque MTP (next-n) en el fichero GGUF oficial del modelo base, que esta recompilacion elimina por no usarse en la prediccion del siguiente token en llama.cpp.

La innovacion tecnica documentada se situa en el proceso de cuantizacion, no en el modelo. El autor sustituye el redondeo round-to-nearest por redondeo GPTQ ponderado por Hessiano (Frantar et al., 2022), calibrando con una mezcla de conversaciones de chat y de uso de herramientas renderizadas con la plantilla de chat de Ornith. Para la variante NPU Q4_0 se restringe el mapa de tipos a los soportados por Hexagon, elevando un numero reducido de tensores a Q8_0 dentro del presupuesto de bytes de bartowski. Se probo una correccion de escalas hacia el original que fue descartada por su guarda preestablecida al mover demasiado el texto general. El Q4_K_M conserva el mapa de tipos por tensor de ornith-ai (0 desajustes sobre 250 tensores fijados).

## Capacidades

- Generacion de texto conversacional: el modelo base se distribuye con etiqueta conversational y la cuantizacion se ha calibrado con conversaciones multi-turno.
- Tool calling y function calling: capacidad central verificada en BFCL v4 live, con subconjuntos de llamadas simples, multiples, paralelas y paralelas multiples, ademas de irrelevancia (saber cuando no llamar) y relevancia.
- Razonamiento y conocimiento general: evaluado mediante MMLU-Pro (12.032 preguntas) con resultados superiores al Q4_K_M oficial y a bartowski Q4_0.
- Matematicas: evaluado con GSM8K (1.319 problemas), sin perdida significativa respecto al original.
- Seguimiento de instrucciones: evaluado con IFEval en modo estricto (541 prompts).
- Generacion de codigo: evaluado con EvalPlus (563 problemas), sin perdida significativa.
- Modo thinking: la model card indica que las evaluaciones se realizaron con thinking off, lo que implica que el modelo base dispone de un modo de razonamiento activable mediante etiquetas think.
- Despliegue en dispositivo: variante Q4_0 compatible con el backend Hexagon de llama.cpp en Snapdragon 8 Elite Gen 6 (SM8975).
- Capacidades multilingues: no disponible.

## Casos de uso

- Agentes con tool calling en produccion: el modelo puede integrarse en pipelines de agentes que invocan APIs externas, ya que su rendimiento en BFCL v4 live (1.639 puntos en Q4_K_M) iguala al del modelo original en bf16 y supera al Q4_K_M oficial, con especial mejora en la deteccion de cuando no debe llamarse a una herramienta (609 aciertos de irrelevancia frente a 545 del oficial).
- Asistentes conversacionales multi-turno: la calibracion con conversaciones de chat renderizadas con la plantilla propia de Ornith favorece la coherencia en dialogos encadenados; el formato GGUF permite desplegarlo en Ollama o LM Studio sin infraestructura adicional.
- Inferencia en movil con NPU: la variante Q4_0 esta pensada para el backend Hexagon de llama.cpp en Snapdragon 8 Elite Gen 6, con 14,33 tok/s de decodificacion y 993 tok/s de prefill, lo que habilita asistentes locales sin conexion en telefonos de gama alta.
- Clasificacion y extraccion de conocimiento: con 5.714 puntos en MMLU-Pro, el Q4_K_M es adecuado para tareas de respuesta a preguntas sobre dominios academicos y profesionales donde se requiere precision factual sobre conocimiento general.
- Resolucion de problemas matematicos: los 1.221 puntos en GSM8K sobre 1.319 problemas lo hacen util para tutoria automatica o verificacion de calculos en flujos educativos.
- Generacion de codigo asistida: los 392 puntos en EvalPlus sobre 563 problemas permiten su uso en autocompletado y generacion de funciones dentro de editores o pipelines de CI/CD, con la ventaja de un fichero de 5,6 GB desplegable en hardware modesto.
- Ejecucion de instrucciones estructuradas: los 373 puntos en IFEval estricto sobre 541 prompts lo habilitan para tareas de transformacion de texto con formato fijo, como extraccion de campos o reescritura con restricciones.

## Benchmarks y rendimiento

Resultados reportados por el autor. BFCL v4 live con 2.251 prompts, greedy, thinking off, todos los ficheros verificados por sha256 y evaluados en la misma ejecucion.

| Benchmark | fraQtl Q4_K_M | ornith-ai Q4_K_M | fraQtl NPU Q4_0 | bartowski Q4_0 | Original bf16 |
|---|---|---|---|---|---|
| BFCL v4 live (total) | 1.639 | 1.564 | 1.628 | 1.531 | 1.637 |
| BFCL llamadas a herramienta | 1.016 | 1.005 | 1.001 | 1.000 | 1.016 |
| BFCL sabe cuando no llamar | 609 | 545 | 613 | 517 | 607 |
| Respuestas del original rotas | 101 | 162 | 125 | 209 | — |
| MMLU-Pro (12.032) | 5.714 | 5.594 | 5.611 | 5.446 | no disponible |
| GSM8K (1.319) | 1.221 | 1.205 | 1.218 | 1.192 | no disponible |
| IFEval estricto (541) | 373 | 353 | 369 | 368 | no disponible |
| EvalPlus (563) | 392 | 387 | 370 | 366 | no disponible |

Diferencias pareadas con cota inferior unilateral del 95 %: fraQtl Q4_K_M frente a ornith-ai Q4_K_M, total +75 [+47,6], llamadas +11 [−7,7], rechazos +64 [+44,2]. fraQtl NPU Q4_0 frente a bartowski Q4_0, total +97 [+67,9], llamadas +1 [−19,5], rechazos +96 [+75,7]. En MMLU-Pro, la mejora del Q4_K_M es de +1,0 punto (Holm p = 0,012) y la del NPU de +1,37 puntos (Holm p = 0,0006). GSM8K, IFEval y EvalPlus no muestran diferencias significativas.

Divergencia KL respecto al original bf16 sobre 144 ventanas de texto congeladas (task = instrucciones y tool calling; general = conocimiento y razonamiento), bootstrap pareado con intervalos del 95 %:

| Fichero | KL task | KL general | Ventanas con menor KL (task / general) |
|---|---|---|---|
| NPU Q4_0 frente a bartowski Q4_0 | 0,13540 vs 0,20197 (−33,0 %) | 0,03895 vs 0,05146 (−24,3 %) | 78/80 · 59/64 |
| Q4_K_M frente a ornith-ai Q4_K_M | 0,08175 vs 0,09580 (−14,7 %) | 0,02223 vs 0,02187 (+1,7 %, no significativo) | 56/80 · 32/64 |

Rendimiento en dispositivo (Snapdragon 8 Elite Gen 6, SM8975, backend Hexagon de llama.cpp, mismo telefono y ajustes, orden propio-rival-rival-propio, rival cargado primero, sha256 verificado en el dispositivo):

| Fichero | Decodificacion (tok/s) | Prefill (tok/s) | Operaciones rechazadas por la NPU |
|---|---|---|---|
| bartowski Q4_0 | 14,29 | 1.000 | 0 |
| fraQtl NPU Q4_0 | 14,33 | 993 | 0 |

Las diferencias en dispositivo quedan dentro del ruido entre ejecuciones.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q4_K_M ocupa 5.629.109.184 bytes (aproximadamente 5,24 GiB); el Q4_0 NPU ocupa 5.482.832.640 bytes (aproximadamente 5,11 GiB). A estos valores hay que sumar la memoria para el contexto KV, no cuantificada en la model card.
- GPU de escritorio recomendadas: no especificadas por el autor. Por tamano de pesos, cualquier GPU con 8 GB o mas de VRAM puede alojar el Q4_K_M en llama.cpp; no hay datos de rendimiento en A100, H100 o RTX 4090.
- Cabe en GPU de consumo: si, con 8 GB de VRAM o superior. No se aportan mediciones de velocidad en estas GPU.
- Despliegue: llama.cpp, Ollama y LM Studio para el Q4_K_M; llama.cpp con backend Hexagon para el Q4_0 NPU en Snapdragon 8 Elite Gen 6 (SM8975). No se mencionan vLLM ni TGI.
- Latencia y throughput: en Snapdragon 8 Elite Gen 6, 14,33 tok/s de decodificacion y 993 tok/s de prefill para el Q4_0 NPU. No hay datos para el Q4_K_M en otras plataformas.
- Memoria en dispositivo: el autor indica que la diferencia de velocidad y memoria frente a bartowski Q4_0 queda dentro del ruido entre ejecuciones.

## Comparativa con modelos similares

Comparativa entre las distintas cuantizaciones del mismo modelo base, que es la informacion disponible:

| Modelo | Parametros | Contexto | BFCL v4 live | MMLU-Pro | Licencia | Formato |
|---|---|---|---|---|---|---|
| fraQtl Q4_K_M (este repo) | 8,95B | no disponible | 1.639 | 5.714 | MIT | GGUF Q4_K_M |
| ornith-ai Q4_K_M | 8,95B | no disponible | 1.564 | 5.594 | MIT | GGUF Q4_K_M |
| fraQtl NPU Q4_0 (este repo) | 8,95B | no disponible | 1.628 | 5.611 | MIT | GGUF Q4_0 |
| bartowski Q4_0 | 8,95B | no disponible | 1.531 | 5.446 | MIT | GGUF Q4_0 |
| Ornith-1.5-9B bf16 (original) | 8,95B | no disponible | 1.637 | no disponible | MIT | safetensors |

No se dispone de informacion sobre modelos de otros fabricantes con los que comparar parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card. Al ser una cuantizacion, hereda los sesgos del modelo base, que no se describen.
- Riesgo de alucinacion: no cuantificado. La model card advierte que la KL mide cercania al modelo original, no correccion de las respuestas.
- Perdida por cuantizacion: el Q4_K_M rompe 101 respuestas que el original bf16 acierta, y el NPU Q4_0 rompe 125. Aunque son menos que en las alternativas (162 y 209), la perdida existe.
- El Q4_K_M no mejora de forma significativa la KL general respecto al Q4_K_M oficial (+1,7 %, intervalo −5,6 a +8,7); su ventaja se concentra en la KL de tareas de instrucciones y tool calling.
- En BFCL, la mejora en llamadas a herramienta no es significativa (cota inferior negativa: −7,7 en Q4_K_M y −19,5 en NPU); la ganancia procede de saber cuando no llamar. En la mitad de prompts con id par (1.126), la cota de llamadas del Q4_K_M no alcanza el margen del −2 % por 0,3.
- La correccion de escalas hacia el original se descarto por su guarda preestablecida, por lo que no se aplica.
- Longitud de contexto e idiomas soportados no disponibles: no se puede garantizar el comportamiento en contextos largos ni en castellano.
- Licencia MIT: permite uso comercial, pero el autor de la cuantizacion no ofrece garantias sobre el comportamiento del modelo base.
- El fichero Q4_0 NPU solo es utilizable con el backend Hexagon de llama.cpp en hardware Snapdragon compatible; fuera de ese entorno debe usarse el Q4_K_M.
- El modelo base incorpora un bloque MTP que esta recompilacion elimina; herramientas que dependan de ese bloque no funcionaran con estos ficheros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fraQtl/Ornith-1.5-9B-Hi-Fi-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- GGUF oficial del modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B-GGUF
- Imagen de portada: https://huggingface.co/fraQtl/Ornith-1.5-9B-Hi-Fi-GGUF/resolve/main/Ornith-1.5-9B-Hi-Fi-GGUF.png
- Paper de GPTQ (Frantar et al., 2022): no disponible como enlace en la informacion proporcionada
- Repositorio de llama.cpp y backend Hexagon: no disponible como enlace en la informacion proporcionada
- BFCL v4 live: no disponible como enlace en la informacion proporcionada
