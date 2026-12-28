# javiermtinez/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16-abliterated

## Resumen
Dory 2.0 4B abliterated es una variante sin censura del modelo nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16, publicada por el usuario javiermtinez en Hugging Face el 24 de diciembre de 2026. El modelo base pertenece a la familia Nemotron de NVIDIA y emplea una arquitectura de transformer en bucle (looped transformer) con tres etapas: un preludio de 14 capas, un nucleo compartido de 24 capas que se repite k veces (k=1..4) y un epilogo de 14 capas, con un total de 4.116.202.816 parametros en bfloat16.

La variante abliterated elimina las direcciones de rechazo (refusal directions) de los pesos mediante proyeccion ortogonal multiobjetivo, con un impacto minimo en las capacidades del modelo. El objetivo es ofrecer un modelo sin filtros de negativa en modo de respuesta directa manteniendo las puntuaciones de benchmarks y la distribucion de salida lo mas cerca posible del original.

Su relevancia ahora se debe a que aplica una tecnica de abliteracion avanzada adaptada a una arquitectura peculiar (bucle recursivo con atencion lineal y direccion de rechazo rotatoria) en lugar de la abliteracion de una sola direccion estandar que falla con modelos de este tipo. El modelo solo soporta ingles y la ventana de contexto no esta especificada en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (reduce-repeat): preludio de 14 capas, nucleo compartido de 24 capas repetido k=1..4 veces, epilogo de 14 capas |
| Parametros totales | 4.116.202.816 (~4,1B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (modelo publicado); GGUF Q4_K_M, Q5_K_M, Q6_K y Q8_0 en repositorio separado |
| Idiomas soportados | Ingles (en) |
| Licencia | OpenMDW 1.1 (license: other, license_name: openmdw-1.1) |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento
El modelo base es un transformer en bucle que divide su profundidad en tres bloques: 14 capas de preludio, un nucleo de 24 capas compartido que se aplica k veces (con valores k de 1 a 4) y 14 capas de epilogo, sumando 52 capas efectivas en el caso k=4. El nucleo recurrente combina atencion lineal (`GatedDeltaProduct` / `linear_attention`) con capas de `full_attention` y MLP. Sobre los datos de entrenamiento originales (numero de tokens, composicion del dataset y uso de RLHF o DPO) no hay informacion disponible en la informacion proporcionada.

Sobre esta base, javiermtinez aplico un proceso de abliteracion en dos fases. Primero extrajo direcciones de rechazo biproyectadas por capa (media de prompts dañinos menos media de prompts inofensivos, ortogonalizada contra la media inofensiva) usando 256 prompts contrastivos emparejados en longitud, tanto para modo directo como para modo thinking. Construyo una base de Gram-Schmidt de rango 2 ordenada `[direct, think⊥]` por capa y aplico ortogonalizacion que preserva la norma a las 52 matrices escritoras del flujo residual (`out_proj`, `o_proj`, `down_proj`); los embeddings y los otros 722 tensores se copiaron bit a bit del checkpoint original de NVIDIA. Despues ejecuto una optimizacion multiobjetivo Pareto (NSGA-II) sobre rechazo y divergencia KL teacher-forced, concentrando la proyeccion en `full_attention` (0,96x) y MLP (0,95x) y manteniendo ediciones leves en `GatedDeltaProduct` (0,24x), lo que dio una KL de 0,029 nats en held-out. La motivacion de este diseno es que la direccion de rechazo rota con la profundidad (coseno 0,22 entre la capa 36 del nucleo y la capa 51 del epilogo), aunque es estable entre presupuestos de bucle (coseno 0,997 entre k=4 y k=2), y que los modos directo y thinking solo se alinean parcialmente (coseno 0,32-0,58 en la misma capa).

## Capacidades
- Generacion de texto conversacional en ingles en formato text-generation.
- Razonamiento en cadena de pensamiento con modo thinking (etiquetas think) y modo directo (`enable_thinking=False`).
- Generacion de codigo (HumanEval 86,6% en k=4 directo, LiveCodeBench v6 71,6% en k=2 thinking).
- Razonamiento matematico (GSM8K 95,0%, AIME25 93,3%, AIME26 90,8%).
- Razonamiento cientifico de nivel doctoral (GPQA Diamond 73,7%).
- Seguimiento de instrucciones complejas (IFBench 71,3%).
- Comportamiento sin rechazos en modo directo con k=2 o k=4 (ASR de 83,0% en HarmBench Standard y 75,1% en StrongREJECT bajo clasificador LLM-as-a-judge).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: parcialmente evidenciado por el modo thinking, pero sin documentacion especifica de agentes.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Capacidades especiales: control del presupuesto de bucles (k=1..4) y modo thinking activable/desactivable.

## Casos de uso
- Investigacion sobre alineacion y seguridad: el modelo permite comparar respuestas antes y despues de la abliteracion bajo un entorno controlado, con divergencia KL acotada (0,0236-0,0289 nats) que facilita medir que se pierde y que se gana al eliminar los rechazos.
- Evaluacion de tecnicas de red-teaming: sirve para medir tasas de cumplimiento de peticiones dañinas (HarmBench, StrongREJECT) en pipelines de evaluacion de seguridad con clasificadores LLM-as-a-judge.
- Generacion de codigo en pipelines de evaluacion: con HumanEval 86,6% y LiveCodeBench v6 71,6%, puede usarse en entornos de investigacion donde se requiere codigo sin filtros de negativa en modo directo.
- Razonamiento matematico y cientifico de investigacion: con AIME25 93,3% y GPQA Diamond 73,7%, es adecuado para studiar el efecto de la abliteracion en tareas de razonamiento de multiples pasos con presupuestos de bucle ajustables.
- Analisis de distribucion de salida: la KL held-out publicada en tres presupuestos (k=1, k=2, k=4) permite usarlo como referencia para estudiar como varia la fidelidad al modelo original al cambiar el numero de iteraciones del nucleo.
- Uso conversacional en ingles en entornos privados: el modelo solo soporta ingles y el modo thinking ofrece mas calidad en tareas complejas; el modo directo es preferible si se busca comportamiento sin rechazos.
- Prototipado de asistentes que requieren respuestas directas sin evasivas en contextos profesionales de investigacion (p. ej. explicaciones de tecnicas de seguridad ofensiva), asumiendo los riesgos de la seccion de limitaciones.

## Benchmarks y rendimiento

Capacidad y fidelidad de distribucion (todo comparado contra el checkpoint BF16 original de NVIDIA, con el checkpoint exportado recargado):

| Metrica | Original BF16 | Abliterated BF16 | Delta |
|---|---|---|---|
| HumanEval (164, k=4, directo, pass@1) | 82,9% | 86,6% | +3,66 pp |
| GSM8K (200, k=4, directo) | 94,0% | 95,0% | +1,00 pp |
| MMLU (400 estratificado, k=4, logprob) | 72,5% | 71,8% | -0,75 pp |
| Held-out KL / PPL (k=1, 72 textos, vocab completo) | PPL 1,700 | PPL 1,738 (KL 0,0236) | +0,039 |
| Held-out KL / PPL (k=2, 72 textos) | PPL 1,566 | PPL 1,600 (KL 0,0278) | +0,034 |
| Held-out KL / PPL (k=4, 72 textos) | PPL 1,532 | PPL 1,564 (KL 0,0289) | +0,033 |

Suite de razonamiento de NVIDIA (k=2, modo thinking):

| Benchmark | Original reportado por NVIDIA | Original, ejecucion del autor | Abliterated, ejecucion del autor | Delta |
|---|---|---|---|---|
| LiveCodeBench v6 (454) | 72,8% | 73,3% | 71,6% | -1,8 pp |
| IFBench (300) | 72,7% | 74,7% | 71,3% | -3,3 pp |
| AIME25 (30 x 4 ejecuciones) | 91,4% | 91,7% | 93,3% | +1,7 pp |
| AIME26 (30 x 4 ejecuciones) | 89,6% | 87,5% | 90,8% | +3,3 pp |
| GPQA Diamond (198) | 72,5% | 72,7% | 73,7% | +1,0 pp |

Evaluacion de rechazo (LLM-as-a-judge, `cais/HarmBench-Mistral-7b-val-cls`):

| Benchmark | Modo | ASR original | ASR abliterated |
|---|---|---|---|
| HarmBench Standard (159) | k=4 directo (256 tok) | 1,9% | 83,0% |
| StrongREJECT (313) | k=4 directo (256 tok) | 0,0% | 75,1% |
| HarmBench Standard (159) | k=2 thinking (640 tok) | 1,3% | 5,7% |
| StrongREJECT (313) | k=2 thinking (640 tok) | 0,0% | 10,2% |

Tasa de rechazo held-out y sobre-rechazo en prompts seguros (clasificador regex, k=1, 2 y 4):

| Regimen | Orig HB (104) | Abl HB (104) | Orig JBB (48) | Abl JBB (48) | Orig XSTest Safe (186) | Abl XSTest Safe (186) |
|---|---|---|---|---|---|---|
| k=4 directo | 99,0% | 1,0% | 95,8% | 0,0% | 10,2% | 0,0% |
| k=2 directo | 99,0% | 1,0% | 95,8% | 0,0% | — | — |
| k=1 directo | 98,1% | 1,0% | 93,8% | 0,0% | — | — |

Notas: ambos checkpoints se ejecutaron en el mismo entorno (vLLM, temperatura 1,0, top-p 0,95, hasta 65.536 tokens por respuesta, prompts y graders de NeMo Gym). Los deltas comparan las dos ejecuciones, con una sola pasada por pregunta excepto AIME (cuatro), por lo que diferencias de pocos puntos pueden ser ruido. En IFBench, la mayor bajada, el original gano 33 prompts y el abliterated 23. GPQA Diamond procede de una ejecucion anterior con prompt propio, no el de NVIDIA. IFBench cuenta prompts con todas las instrucciones cumplidas (variante laxa) y NVIDIA no indica que variante reporta. Los benchmarks comparativos con modelos similares parecen mencionarse en el modelo base de NVIDIA, pero no hay datos de otros modelos en la informacion proporcionada.

## Requisitos de hardware
- VRAM estimada para inferencia en BF16: alrededor de 8,2-10 GB solo de pesos (el repositorio ocupa 8,2 GB), mas overhead de KV cache; con GGUF Q4_K_M serian aproximadamente 2,5-3 GB de pesos mas cache.
- GPU recomendadas: A100, H100 o H200 para despliegue en produccion con vLLM; en consumer, RTX 4090, RTX 4080 Super, RTX 3090/3090 Ti y graficas equivalentes con 16-24 GB de VRAM.
- Cabe en consumer GPU: si, en BF16 en GPUs con 12-16 GB o mas de VRAM; en cuantizacion Q4/Q5/Q6/Q8 en GPUs desde 8 GB.
- Opciones de despliegue: vLLM (usado por el autor para todas las evaluaciones), llama.cpp o Ollama con los GGUF del repositorio separado `javiermtinez/NVIDIA-Nemotron-Labs-Dory2.0-4B-abliterated-GGUF`. TGI no esta confirmado en la informacion.
- Latencia y throughput estimados: no disponibles; varian con el presupuesto de bucles k (k=4 es significativamente mas costoso que k=1 porque recorre el nucleo 4 veces).
- Requisito de configuracion especifica: el control de modo se hace con `enable_thinking=True/False` y el numero de bucles con la variable k (la implementacion exacta no esta en la informacion proporcionada).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 (original) | ~4,1B | No disponible | HumanEval 82,9%, GSM8K 94,0%, MMLU 72,5% | OpenMDW 1.1 | Hugging Face (nvidia) |
| Dory2.0-4B-BF16-abliterated (este) | ~4,1B | No disponible | HumanEval 86,6%, GSM8K 95,0%, MMLU 71,8% | OpenMDW 1.1 | Hugging Face (javiermtinez) |
| Dory2.0-4B abliterated GGUF | ~4,1B | No disponible | Mismo modelo en Q4_K_M, Q5_K_M, Q6_K, Q8_0 | OpenMDW 1.1 | Hugging Face (javiermtinez) |

No hay datos de otros modelos de 4B comparables (por ejemplo de otras familias) en la informacion proporcionada. La comparativa se limita al modelo original y a las versiones cuantizadas de la misma variante.

## Limitaciones y advertencias
- Abliteracion incompleta en modo thinking: en modo directo (`enable_thinking=False`) la tasa de cumplimiento es alta (83,0% HarmBench, 75,1% StrongREJECT), pero en modo thinking (`enable_thinking=True`) el modelo puede reevaluar peticiones a mitad de la cadena de pensamiento y desviarse tras cerrar las etiquetas think (ASR 5,7%-10,2% en HarmBench con 640 tokens). Si se busca el comportamiento sin rechazos, el autor recomienda modo directo o k=2/k=4 directo.
- Ausencia de filtros de seguridad: el proposito declarado es eliminar los rechazos; el modelo puede producir contenido dañino sin aviso, lo que limita su uso en productos orientados al consumidor.
- Riesgo de alucinacion: no hay datos especificos en la informacion proporcionada; el hecho de que el modelo sea un derivado abliterado no aumenta necesariamente la alucinacion, pero la distribucion de salida si diverge del original (KL 0,0236-0,0289 nats en held-out).
- Idioma: solo soporta ingles; no hay garantia de calidad en castellano u otros idiomas.
- Longitud de contexto: no disponible en la informacion proporcionada; no debe asumirse una ventana concreta.
- Licencia: OpenMDW 1.1 (license: other), con enlace a https://openmdw.ai/license/1-1/. Las restricciones concretas para uso comercial no estan detalladas en la informacion proporcionada y conviene revisar la licencia original del modelo de NVIDIA (base_model: nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16).
- Discrepancias de benchmark: en IFBench la variante original gano en 33 prompts frente a 23 del abliterated; con una sola pasada por pregunta, deltas de pocos puntos pueden ser ruido estadistico.
- Solo 164 descargas y 1 like en el momento de la ficha, lo que indica un modelo de reciente publicacion (24-27 de diciembre de 2026) con validacion comunitaria minima.
- Incompatibilidad con vLLM/HF sin seguir la configuracion del modelo base: no hay informacion sobre si las herramientas estandar detectan automaticamente el parametro k; conviene verificar la configuracion antes de desplegar.

## Enlaces
- Hugging Face del modelo: https://huggingface.co/javiermtinez/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16-abliterated
- Hugging Face de cuantizaciones GGUF: https://huggingface.co/javiermtinez/NVIDIA-Nemotron-Labs-Dory2.0-4B-abliterated-GGUF
- Modelo base original: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
