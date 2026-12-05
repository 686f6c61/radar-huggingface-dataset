# 96kevinli29/Qwen3-4B-Multilingual-Reasoning-RL-Sum

## Resumen

Qwen3-4B-Multilingual-Reasoning-RL-Sum es un ajuste fino del modelo Qwen3-4B de Alibaba, desarrollado por el investigador 96kevinli29, orientado a que el razonamiento matematico se produzca en el mismo idioma que el enunciado del problema y a que la respuesta termine correctamente. Parte del checkpoint intermedio Qwen3-4B-Multilingual-Reasoning-SFT y aplica un entrenamiento de refuerzo con PPO durante 200 pasos sobre peticiones matematicas localizadas, empleando una recompensa aditiva que combina correccion y cumplimiento del idioma solicitado.

El problema que aborda es concreto: el modelo SFT razonaba en el idioma correcto, pero un 21,1% de sus respuestas en idiomas distintos del ingles no terminaban nunca (bucles de razonamiento). Tras el entrenamiento por refuerzo, esa tasa baja al 1,2%, el razonamiento se mantiene en el idioma pedido en el 99,6% de los casos y la longitud mediana de respuesta se reduce de 7.673 a 4.072 tokens. Es relevante porque demuestra que es posible corregir patologias de generacion (no terminacion, deriva al ingles) mediante RL con recompensas que incluyen un termino de idioma, sin sacrificar precision matematica.

Con 4.411 millones de parametros, licencia Apache 2.0 y soporte para seis idiomas (ingles, chino, espanol, frances, arabe y ruso), es un modelo compacto pensado para tareas de razonamiento matematico multilingue en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (derivada de Qwen3-4B) |
| Parametros totales | 4.411.424.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; las evaluaciones usan un presupuesto de generacion de 24.576 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh, es, fr, ar, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se construye sobre la arquitectura transformer causal de Qwen3-4B, con un proceso de post-entrenamiento en tres etapas encadenadas: el modelo base publicado, un ajuste supervisado (SFT) que produce Qwen3-4B-Multilingual-Reasoning-SFT, y esta etapa final de refuerzo con PPO durante 200 pasos sobre peticiones matematicas localizadas. El dataset de entrenamiento es 96kevinli29/DAPO-Math-17K-Multilingual, una version multilingue del conjunto de problemas matematicos DAPO-Math-17K.

La innovacion principal reside en el diseno de la recompensa: `R = 0.7 · C + 0.3 · ℓ`, donde `C` mide la correccion de la respuesta y `ℓ` es una puntuacion de idioma que se paga con independencia de si la respuesta final es correcta. Esta recompensa aditiva (frente a una version "gated" en la que el termino de idioma solo se activa bajo ciertas condiciones) incentiva que el razonamiento visible se emita en el idioma solicitado y que la generacion termine. El autor publica dos ejecuciones emparejadas que solo difieren en la recompensa (RL-Sum y RL-Mul), lo que permite aislar el efecto del diseno de recompensa. El entrenamiento se realizo con la libreria verl.

## Capacidades

- Generacion de texto y razonamiento matematico de competicion (problemas tipo AIME y AMC), con cadena de pensamiento visible.
- Razonamiento en el idioma del enunciado en seis idiomas: ingles, chino, espanol, frances, arabe y ruso.
- Terminacion fiable de la respuesta: reduce drasticamente los bucles de razonamiento que afectaban al modelo SFT.
- Respuestas mas concisas: la longitud mediana cae de 7.673 a 4.072 tokens, lo que abarata la inferencia.
- Formato conversacional mediante plantilla de chat de Qwen3, compatible con transformers y text-generation-inference.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente o razonamiento multi-paso mas alla de la cadena de pensamiento: no disponible en la informacion proporcionada.
- Vision o audio: no disponibles.

## Casos de uso

- Tutoria matematica multilingue: el modelo puede resolver problemas de competicion y explicar el razonamiento en el idioma del estudiante (espanol, frances, arabe, ruso o chino), lo que lo hace adecuado para plataformas educativas que atienden a alumnado no angloparlante.
- Evaluacion automatizada de soluciones: dado que termina de forma fiable (1,2% de no terminacion), puede integrarse en pipelines que necesitan respuestas completas y parseables sin timeouts ni truncamientos.
- Generacion de contenido educativo localizado: permite producir explicaciones paso a paso en el idioma de destino sin que el modelo derive al ingles, gracias al 99,6% de razonamiento en el idioma solicitado.
- Asistentes de resolucion de problemas en atencion al cliente tecnica: su capacidad de razonamiento estructurado y su contexto de generacion amplio permiten abordar consultas que requieren calculos o deducciones en varios pasos.
- Investigacion en post-entrenamiento con RL: sirve como referencia reproducible para estudiar el efecto del diseno de recompensa (aditiva frente a gated) en el cumplimiento de idioma y la terminacion, al estar publicadas las ejecuciones emparejadas y el codigo.
- Despliegue en entornos con recursos limitados: con 4.400 millones de parametros y licencia Apache 2.0, es viable en una unica GPU de gama alta de consumo para prototipado y en GPUs de datacenter para produccion.
- Generacion de problemas y soluciones sinteticas multilingues para aumentar datasets de entrenamiento matematico.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente) sobre 70 problemas de competicion (30 de AIME-2026 y 40 de AMC-2023) por idioma, 16 muestras por problema a temperatura 0,7 y presupuesto de 24.576 tokens. Media sobre chino, espanol, frances, arabe y ruso:

| Metrica | Released | SFT | RL additive (este modelo) | RL gated |
|---|---|---|---|---|
| Respuesta correcta | 76,2% | 61,4% | 60,1% | 61,7% |
| Razonamiento en el idioma solicitado | 39,8% | 99,4% | 99,6% | 99,7% |
| No termino | 4,7% | 21,1% | 1,2% | 1,8% |
| Delivered J@1 | 28,6% | 60,2% | 59,8% | 61,4% |
| Delivered J@16 | 35,7% | 84,6% | 83,1% | 83,7% |
| Longitud mediana de respuesta (tokens) | 5.824 | 7.673 | 4.072 | 4.463 |

Desglose por idioma de este modelo:

| Idioma | Correcto | En idioma | No termino | J@1 | J@16 | Tokens medianos |
|---|---|---|---|---|---|---|
| Ingles | 65,7% | 100,0% | 0,2% | 65,7% | 85,7% | 3.510 |
| Chino | 58,7% | 99,7% | 0,6% | 58,5% | 81,4% | 3.596 |
| Espanol | 61,5% | 99,8% | 0,8% | 61,4% | 81,4% | 3.856 |
| Frances | 61,3% | 99,8% | 0,3% | 61,3% | 85,7% | 3.818 |
| Arabe | 57,3% | 98,6% | 2,1% | 56,1% | 82,9% | 4.566 |
| Ruso | 61,7% | 99,9% | 2,0% | 61,7% | 84,3% | 4.524 |

Otros benchmarks (media no inglesa de J, delivered):

| Benchmark | Released | SFT | RL additive | RL gated |
|---|---|---|---|---|
| PolyMath, 444 problemas | 16,8% | 34,1% | 35,4% | 36,8% |
| MMLU-ProX-Lite, 588 preguntas | 24,0% | 49,0% | 56,2% | 55,5% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa por tamano, en fp16 el modelo ronda los 8,8 GB de pesos, a los que hay que sumar la cache KV; en cuantizaciones de 8 y 4 bits el peso baja aproximadamente a 4,4 GB y 2,2 GB respectivamente, aunque el autor no publica cifras oficiales.
- GPU recomendadas: no especificadas por el autor. Por tamano, encaja en GPUs de datacenter como A100 o H100 para produccion y en GPUs de consumo de gama alta con suficiente VRAM para prototipado.
- Cabe en GPU de consumo: previsiblemente si en modelos con 16 GB o mas de VRAM en cuantizacion de 8 bits, y en 8 GB en 4 bits, aunque no hay confirmacion oficial.
- Opciones de despliegue: transformers (soporte confirmado en la model card), text-generation-inference (tag text-generation-inference) y endpoints compatibles. No se confirma soporte de vLLM, llama.cpp u Ollama en la informacion proporcionada.
- Latencia y throughput: no disponibles. El dato de longitud mediana (4.072 tokens frente a 7.673 del SFT) implica aproximadamente un 47% menos de tokens generados por respuesta, lo que reduce el coste de inferencia de forma proporcional.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Razonamiento multilingue | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-Multilingual-Reasoning-RL-Sum | 4.411 M | no disponible | 99,6% en idioma solicitado; J@1 59,8% | Apache 2.0 | Hugging Face |
| Qwen3-4B-Multilingual-Reasoning-RL-Mul | 4.411 M (mismo base) | no disponible | 99,7% en idioma; J@1 61,4% | Apache 2.0 | Hugging Face |
| Qwen3-4B-Multilingual-Reasoning-SFT | 4.411 M (mismo base) | no disponible | 99,4% en idioma; 21,1% sin terminar; J@1 60,2% | Apache 2.0 | Hugging Face |
| Qwen3-4B (base) | ~4.000 M | no disponible | 39,8% en idioma; J@1 28,6% | Apache 2.0 | Hugging Face |

La comparacion mas directa es con las otras dos ejecuciones del mismo autor sobre el mismo checkpoint SFT, que difieren unicamente en la recompensa de RL. Frente a la version gated (RL-Mul), este modelo obtiene practicamente los mismos resultados (J@1 59,8% frente a 61,4%), con una ligera ventaja en MMLU-ProX-Lite (56,2% frente a 55,5%) y una ligera desventaja en PolyMath (35,4% frente a 36,8%). Comparado con el modelo base original, el ajuste sacrifica precision bruta en ingles (76,2% frente a 60,1% de media no inglesa) a cambio de un cumplimiento de idioma casi total y una terminacion fiable.

## Limitaciones y advertencias

- Precision matematica: la tasa de acierto en la media no inglesa (60,1%) es inferior a la del modelo base original (76,2%), aunque este ultimo rara vez razonaba en el idioma solicitado. El ajuste prioriza el cumplimiento de idioma y la terminacion sobre la precision bruta.
- Idiomas cubiertos: solo seis (en, zh, es, fr, ar, ru). Cualquier otro idioma queda fuera del alcance del entrenamiento.
- Rendimiento desigual por idioma: el arabe presenta la peor tasa de terminacion (2,1% sin terminar) y la menor precision (57,3%), seguido del ruso en terminacion (2,0%).
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de veracidad ni de tasas de alucinacion fuera del dominio matematico.
- Sesgos: no se documentan analisis de sesgo en la informacion proporcionada.
- Ambito de entrenamiento limitado a matematicas: el refuerzo se aplico sobre peticiones matematicas localizadas, por lo que el comportamiento en otras tareas (codigo, redaccion, dialogo abierto) puede no haberse beneficiado del ajuste e incluso degradarse respecto al modelo base.
- Benchmarks no verificados: todos los resultados proceden del autor y figuran como no verificados; no hay replicacion independiente.
- Uso comercial: la licencia Apache 2.0 permite uso comercial sin restricciones adicionales, pero el modelo deriva de Qwen3-4B, cuya licencia original conviene revisar.
- Despliegue en produccion: no se documentan opciones de cuantizacion ni soporte confirmado de motores de inferencia de alto rendimiento (vLLM, llama.cpp), lo que exige validacion previa del stack.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/96kevinli29/Qwen3-4B-Multilingual-Reasoning-RL-Sum
- Modelo SFT predecesor: https://huggingface.co/96kevinli29/Qwen3-4B-Multilingual-Reasoning-SFT
- Ejecucion emparejada con recompensa gated: https://huggingface.co/96kevinli29/Qwen3-4B-Multilingual-Reasoning-RL-Mul
- Modelo base original: https://huggingface.co/Qwen/Qwen3-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/96kevinli29/DAPO-Math-17K-Multilingual
- Dataset de evaluacion: https://huggingface.co/datasets/96kevinli29/Multilingual-Math-Reasoning-Eval
- Paper (arXiv 2609.37104): https://arxiv.org/abs/2609.37104
- Pagina del proyecto: https://seafill.info/multilingual-reasoning/
- Codigo en GitHub: https://github.com/96kevinli29/multilingual-reasoning-post-training
