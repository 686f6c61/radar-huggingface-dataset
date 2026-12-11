# bmswheart/SleepyCoconut-Qwen3-4B-v3-adapter

## Resumen

SleepyCoconut-Qwen3-4B-v3-adapter es un conjunto de adaptadores (no un modelo completo) publicado por Brian Wasielewski y Jeff Bander sobre el modelo base Qwen/Qwen3-4B de Alibaba Cloud. El paquete combina tres componentes: un adaptador de razonamiento latente continuo inspirado en el metodo Coconut, un adaptador de refinamiento tipo wake-sleep sobre la cache KV y un pequeno router de 5.288 bytes que decide en tiempo de inferencia que combinacion de adaptadores activar por consulta. Los pesos del modelo base permanecen intactos: con la configuracion (N=1, C=0) el modelo se ejecuta bit a bit igual que Qwen3-4B original.

El objetivo del proyecto es mejorar el razonamiento multi-salto y la resolucion de tareas tipo DAG (grado de dependencia entre pasos) en un modelo denso de 4.000 millones de parametros sin reentrenar el modelo base, mediante adaptadores de bajo rango que suman en conjunto unos 152 millones de parametros (aproximadamente el 1,66% del modelo base solo para el adaptador Coconut). El router aprende a seleccionar entre modo wake (una pasada), sleep (dos pasadas con refinamiento KV), Coconut (seis pasos de pensamiento latente) o la combinacion de ambos, optimizando el equilibrio entre precision y latencia.

La relevancia actual del proyecto es doble. Por un lado, demuestra que es posible recuperar mejoras sustanciales en tareas de razonamiento multi-salto (hasta +50 puntos porcentuales en GSM8K y +27 puntos en 2WikiMultiHopQA segun la model card) con adaptadores pequenos y un router de apenas 5 KB. Por otro lado, expone de forma transparente un fallo de modo estatico en CRUXEval-O (caida del 42% al 14% con Coconut fijo) que el router dinamico corrige parcialmente hasta el 40%, lo que resulta util como caso de estudio sobre los riesgos de aplicar modos de razonamiento latente de forma indiscriminada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores sobre transformer denso Qwen3-4B (adaptador Coconut + adaptador Sleep + router) |
| Parametros totales | Base Qwen3-4B (4B) + 66,76M (Coconut) + 85,66M (Sleep) + 2.572 (router) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen3-4B) |
| Tipos de cuantizacion | No disponible; los adaptadores se distribuyen en FP16 (safetensors) y se combinan con el base cuantizado que el usuario elija |
| Idiomas soportados | No disponible en la informacion proporcionada (heredados de Qwen3-4B) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (FP16): `coconut_adapter.safetensors` (127,39 MiB), `sleep_adapter_cotrained.safetensors` (163,46 MiB), `auto_router/sleep_coconut_router.safetensors` (5.288 bytes) |

## Arquitectura y entrenamiento

El paquete se apoya en Qwen3-4B, un transformer denso de Alibaba Cloud, y anade tres artefactos entrenados por separado. El adaptador Coconut implementa pensamiento latente continuo segun el metodo de Hao et al. (arXiv:2412.06769): en lugar de generar tokens intermedios explicitos, el modelo itera sobre estados ocultos un numero configurable de pasos (C=6 en la configuracion evaluada). El adaptador Sleep aplica refinamiento wake-sleep sobre la cache KV (Lee et al., arXiv:2611.32802), ejecutando dos pasadas (N=2) para consolidar la representacion antes de responder. El router es una cabeza minima de 2.572 parametros que, dada la consulta, elige entre los modos wake, sleep, coconut o sleep+coconut, y fue entrenado con validacion cruzada de 5 folds y leave-one-benchmark-out (LOBO).

El entrenamiento de la version v3 corrige dos regresiones de la v2: los objetivos de respuesta desnuda que hundian GSM8K en 51 puntos y la ceguera a ventanas causales en prompts con la pregunta al final. Para ello se introdujeron puentes de evidencia multi-salto con verdad de referencia (50% query-first y 50% question-last), un modo `latent_prethink` que preserva el scratchpad en GSM8K, anclaje Wake-KL con SmolTalk y co-entrenamiento del adaptador Sleep con tasas de aprendizaje bajas (`sleep_lora_lr=5e-5`, `sleep_gate_lr=1e-4`). El conjunto de entrenamiento de la v3 consta de 4.238 registros. La model card no detalla el numero total de tokens de entrenamiento ni la composicion completa del dataset.

## Capacidades

- Razonamiento multi-salto sobre grafos de dependencia (tipo ProsQA DAG) y preguntas multi-documento (2WikiMultiHopQA, MuSiQue).
- Razonamiento latente continuo con hasta seis pasos internos sin emitir tokens intermedios.
- Refinamiento de representaciones mediante doble pasada wake-sleep sobre la cache KV.
- Enrutamiento dinamico por consulta: el router de 5 KB selecciona el modo de inferencia mas adecuado.
- Generacion de texto general y respuesta a preguntas de conocimiento (MMLU 57 asignaturas).
- Razonamiento matematico con scratchpad (GSM8K en modo 3-shot).
- Razonamiento deductivo (BBH Deduction 5).
- Evaluacion de expresiones y ejecucion de codigo en modo directo (CRUXEval-O), con limitaciones importantes en modo Coconut.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion proporcionada.

## Casos de uso

- Razonamiento multi-salto en dominios documentales: el adaptador Coconut con seis pasos latentes mejora la resolucion de preguntas que requieren encadenar evidencias de varios documentos (2WikiMultiHopQA pasa del 44% al 55% en modo Coconut), lo que lo hace adecuado para asistentes de investigacion sobre corpus estructurados.
- Sistemas de pregunta-respuesta con enrutamiento adaptativo: el router de 5 KB permite servir un unico despliegue que selecciona entre modo rapido (wake, 1.970 ms) y modo profundo (sleep+coconut, 3.700 ms) segun la dificultad estimada de cada consulta, reduciendo coste medio sin sacrificar precision en las consultas dificiles.
- Razonamiento deductivo en validacion de reglas: en BBH Deduction 5 el modo Coconut alcanza el 59% frente al 54% del modo wake, lo que resulta util en motores de inferencia logica sobre normativa o configuraciones.
- Clasificacion y respuesta sobre examenes de conocimiento general: con MMLU en torno al 76%, el modelo sirve para tareas de filtrado y respuesta en dominios academicos donde no se requiere un modelo mayor.
- Investigacion sobre tecnicas de razonamiento latente: el paquete es un banco de pruebas reproducible (checkpoint congelado, evaluaciones pareadas de 771 ejemplos) para estudiar el equilibrio entre modos de inferencia y latencia.
- Evaluacion de riesgos de modos estaticos: el fallo documentado en CRUXEval-O (42% a 14% con Coconut fijo) y su recuperacion parcial con router (40%) sirve como caso de estudio para disenar salvaguardas en despliegues que activen razonamiento latente de forma indiscriminada.
- Ajuste fino ligero sobre Qwen3-4B: al ser adaptadores de bajo rango, pueden combinarse con otras variantes del base o servir de punto de partida para experimentos propios con licencia Apache-2.0.

## Benchmarks y rendimiento

Resultados de la model card sobre un checkpoint congelado (Step 180 v3), NVIDIA GB10 CUDA BF16, greedy, `enable_thinking = False`, 771 ejemplos pareados:

| Suite (n) | Wake (N=1,C=0) | Sleep (N=2,C=0) | Coconut v3 (N=1,C=6) | Sleep+Coco v3 (N=2,C=6) | Router (5-fold CV) | Router (LOBO) |
|---|---|---|---|---|---|---|
| ProsQA DAG (100) | 24,0% | 43,0% | 68,0% | 72,0% | 67,0% | 65,0% |
| 2WikiMultiHopQA QF OOD (100) | 44,0% | 46,0% | 55,0% | 52,0% | 47,0% | 41,0% |
| MuSiQue QF OOD (100) | 44,0% | 38,0% | 43,0% | 44,0% | 48,0% | 45,0% |
| CRUXEval-O Direct OOD (100) | 42,0% | 42,0% | 14,0% | 14,0% | 40,0% | 14,0% |
| BBH Deduction 5 OOD (100) | 54,0% | 54,0% | 59,0% | 59,0% | 56,0% | 55,0% |
| GSM8K 3-Shot (100) | 88,0% | 86,0% | 85,0% | 84,0% | 88,0% | 88,0% |
| MMLU 57-Subj OOD (171) | 76,02% | 76,02% | 76,02% | 76,02% | 76,61% | 75,44% |
| Media macro (7 suites) | 53,15% | 55,00% | 57,15% | 57,29% | 60,37% | 54,78% |
| Media micro (771 ej.) | 55,25% | 56,94% | 58,88% | 59,01% | 61,87% | 56,68% |
| Latencia media | 1.970 ms | 1.815 ms | 3.412 ms | 3.700 ms | 2.455 ms | 2.607 ms |

## Requisitos de hardware

- VRAM estimada: el modelo base Qwen3-4B en FP16 requiere aproximadamente 8 GB; con cuantizacion a 8 bits baja a unos 4-5 GB y a 4 bits a unos 2,5-3 GB. Los adaptadores anaden unos 0,3 GB en FP16.
- GPU recomendadas: NVIDIA GB10 (usada en las evaluaciones), A100, H100 para despliegues de produccion; RTX 4090 y RTX 3090 son suficientes para inferencia en FP16 o cuantizada.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090, RTX 4080 y tarjetas con 8 GB o mas en cuantizacion de 8 bits; en 4 bits cabe en GPUs de 4-6 GB.
- Opciones de despliegue: al ser adaptadores sobre Qwen3-4B, pueden cargarse con vLLM, TGI, llama.cpp u Ollama una vez fusionados o mediante carga de adaptadores PEFT; no se documenta compatibilidad explicita con cada motor en la model card.
- Latencia y throughput: la model card reporta latencias medias por modo (1.815 ms para sleep, 1.970 ms para wake, 2.455 ms con router, 3.412-3.700 ms para modos Coconut) en NVIDIA GB10; el throughput no se detalla.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Razonamiento multi-salto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SleepyCoconut-Qwen3-4B-v3-adapter | 4B + 152M adaptadores | No disponible | Mejora documentada en ProsQA, 2Wiki, MuSiQue | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-4B (base) | 4B | No disponible | Baseline (modo wake) | Apache-2.0 | Hugging Face |
| SleepyCoconut-Qwen3.6-35B-A3B-adapter (mismo autor) | 35B-A3B MoE | No disponible | Version flagship con CRUXEval resuelto al 60% | Apache-2.0 | Hugging Face |
| SleepyInkling-Qwen3-4B-adapter (mismo autor) | 4B + adaptador Sleep congelado | No disponible | Solo refinamiento wake-sleep | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- El modo Coconut estatico degrada gravemente CRUXEval-O (del 42% al 14%) en este checkpoint; solo el router recupera parcialmente el rendimiento (40%), por lo que no debe activarse sin enrutamiento.
- El router evaluado con LOBO cae al 14% en CRUXEval-O, lo que indica que su capacidad de generalizacion a tareas no vistas es limitada.
- El conjunto de entrenamiento v3 es pequeno (4.238 registros) y especifico; el rendimiento fuera de las suites evaluadas no esta documentado.
- No se dispone de informacion sobre sesgos, idiomas soportados ni contexto maximo en la model card; deben heredarse las limitaciones de Qwen3-4B.
- Riesgo de alucinacion inherente a un modelo de 4B; los puentes de evidencia pueden no eliminar errores en dominios abiertos.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; el proyecto tiene 0 descargas y 0 likes en el momento de la consulta.
- Las latencias reportadas corresponden a NVIDIA GB10 en BF16; en GPUs de consumo pueden ser considerablemente mayores.
- El paquete depende de dos articulos con identificadores arXiv que no pueden verificarse en la informacion proporcionada (arXiv:2611.32802 y arXiv:2610.02185); conviene contrastarlos antes de citarlos en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/bmswheart/SleepyCoconut-Qwen3-4B-v3-adapter
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Version flagship 35B-A3B: https://huggingface.co/bmswheart/SleepyCoconut-Qwen3.6-35B-A3B-adapter
- Version v2 de referencia: https://huggingface.co/bmswheart/SleepyCoconut-Qwen3-4B-adapter
- Adaptador Sleep congelado: https://huggingface.co/bmswheart/SleepyInkling-Qwen3-4B-adapter
- Paper Coconut: https://arxiv.org/abs/2412.06769
- Paper wake-sleep KV refinement: https://arxiv.org/abs/2611.32802
- Paper LoopCD: https://arxiv.org/abs/2610.02185
- Paper Qwen3: https://arxiv.org/abs/2505.09388
- Repositorio de referencia Inkling: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- GitHub de Brian Wasielewski: https://github.com/brianmswheart
- GitHub de Jeff Bander: https://github.com/jeffbander
