# MATLOWAI/kvlink-think-loop-detector-v1

## Resumen

KVLink Think-Loop Micro-Detector v1 es un micromodelo desarrollado por MATLOWAI que detecta en tiempo real bucles de razonamiento no literales (denominados "doubt-spirals") dentro de flujos de pensamiento delimitados por etiquetas think. No es un modelo generativo: es un clasificador MLP de 1.345 parametros FP32 (5,25 KiB) que se integra como capa de seguridad en motores de inferencia para interrumpir trazas de razonamiento que se han estancado, sin recortar razonamientos largos que siguen siendo productivos.

El modelo aborda un problema concreto de los modelos de razonamiento modernos: los rompebucles basados en repeticion literal de n-gramas fallan porque, una vez corregidos los bugs de tokenizacion, los modelos casi nunca repiten secuencias exactas. El autor reporta que en mas de 140 trayectorias limpias de Qwen4-35B-A3B sobre SWE-bench Verified la repeticion literal de 24-gramas ocurre en el 0% de los casos. En su lugar, las espirales patologicas muestran una firma conjunta de novedad lexica alta y entropia de logits colapsada, que este detector captura con 24 caracteristicas calculadas sobre una ventana deslizante de 2.048 tokens y los logprobs top-20 de cada paso.

La relevancia actual reside en su coste: 4,15 microsegundos por token en Rust puro, cero FLOPs en GPU y cero asignaciones de heap en el forward del MLP, lo que permite desplegarlo como guardia en vLLM, SGLang, llama-server o cualquier API compatible con OpenAI que exponga logprobs. El repositorio tiene 0 descargas y 0 likes en el momento de la ficha, y el tamano del repo es de 0,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP: 24 -> 32 (ReLU) -> 16 (ReLU) -> 1 (Sigmoide) |
| Parametros totales | 1.345 parametros FP32 (5.380 B; 5.572 B incluyendo 48 estadisticos z-score) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana deslizante de 2.048 tokens de razonamiento |
| Tipos de cuantizacion | no disponible (pesos FP32; el forward usa solo enteros para features) |
| Idiomas soportados | agnostico al idioma (no lee cadenas de vocabulario ni reglas linguisticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repo de 0,0 GB; el autor menciona referencias en Rust puro y hook C++ para llama.cpp) |

## Arquitectura y entrenamiento

El detector es un perceptron multicapa de tres capas (24 entradas, 32 y 16 unidades ocultas con ReLU, salida sigmoide) con 1.345 pesos FP32. Las 24 caracteristicas se calculan exclusivamente con igualdad y hashing de IDs enteros de token sobre un buffer circular de 2.048 tokens, mas cuatro escalares de logprobs por paso (entropia top-20, logprob elegido, probabilidad top-1 y margen top-1). No lee cadenas de vocabulario, expresiones regulares, reglas de idioma ni ficheros de tokenizador, lo que lo hace agnostico a tokenizador, modelo y motor.

El autor reporta un analisis de 24 caracteristicas con d de Cohen sobre 196 trayectorias de entrenamiento calificadas por ejecucion (21.459 pasos etiquetados), que revela una inversion de signo contraintuitiva: las espirales desbocadas presentan mayor diversidad lexica y menor repeticion literal que las ejecuciones correctas. La validacion incluye 54 pliegues de leave-one-task-out (0/109 falsos positivos), un conjunto held-out zero-shot eval12 (0/20) y una prueba A/B pareada en vivo sobre 28 tareas OOD (0/16 falsos positivos en ejecuciones correctas). Detecta 15 de 18 cortes offline a 65k tokens (83,3%) y reduce los cortes en vivo de 4/28 a 0/28 con 100% de aplicacion de parches. No se detalla el procedimiento exacto de ajuste de los pesos mas alla de estas cifras.

## Capacidades

- Deteccion en tiempo real de bucles de razonamiento no literales dentro de flujos con etiquetas think.
- Clasificacion binaria por token con salida sigmoide calibrada (probabilidad de espiral).
- Calculo de 24 caracteristicas lexicas y de logits: unicidad de n-gramas a multiples escalas, Jaccard de bloques de 256 tokens, tasa de tokens nuevos, entropia top-20 y su pendiente, margen top-1/top-2 y probabilidad top-1.
- Red de seguridad verbatim endurecida, siempre activa incluso sin logprobs.
- Integracion nativa en Rust dentro de Flare/Helios, guardia Python puro para SSE de OpenAI (vLLM, SGLang, llama-server) y hook de sampler en C++ para llama.cpp.
- No genera texto, no razona, no responde preguntas: es exclusivamente un detector de politicas de parada.
- Coste de 4,15 microsegundos por token amortizado a partir de 12.288 tokens de razonamiento, sin FLOPs en GPU.

## Casos de uso

- Guardia de inferencia en produccion con vLLM o SGLang: se conecta al stream SSE compatible con OpenAI y consulta logprobs top-20 por token para cortar espirales antes de agotar el presupuesto de 65.536 tokens, sin modificar el modelo servido.
- Ahorro de coste en agentes de codificacion: en las rescatadas en vivo el autor reporta aceleraciones de 2,50x a 2,57x y ahorros de 27,6k a 40,0k tokens desperdiciados por traza, lo que reduce directamente la factura de tokens de salida.
- Integracion en llama.cpp mediante el hook de sampler en C++: permite aplicar la politica de parada en despliegues locales y en CPU sin dependencias de Python.
- Ajuste de presupuestos de razonamiento en pipelines de evaluacion: sustituye los cortes fijos por longitud (24k, 32k) que destruyen tareas dificiles como sympy__sympy-24443 (58,4k tokens) y django__django-17084 (46,8k tokens), ambos correctos con razonamiento profundo.
- Capa 2 de una defensa en dos niveles junto al adaptador DPO kvlink-glue-dpo-qwen4-35b-a3b: el DPO reduce preventivamente la tendencia al sobre-razonamiento y este detector actua como red de seguridad en tiempo de ejecucion para la cola larga.
- Telemetria y monitorizacion de calidad de razonamiento: la probabilidad de bucle por token sirve como metrica operativa para detectar regresiones de prompt, cambios de sampling o degradacion del modelo servido.
- Investigacion sobre dinamica de razonamiento: las 24 caracteristicas (entropia top-20, pendiente, margen) permiten estudiar cuando un modelo pasa de pensar productivamente a estancarse, con coste despreciable.

## Benchmarks y rendimiento

| Metrica | Resultado reportado por el autor |
|---|---|
| Falsos positivos en trayectorias correctas (LOTO 54 pliegues) | 0/109 (0,00%) |
| Falsos positivos zero-shot held-out eval12 | 0/20 (0,00%) |
| Falsos positivos en prueba A/B pareada OOD en vivo (28 tareas) | 0/16 (0,00%) |
| Deteccion de cortes offline a 65k | 15/18 (83,3%) |
| Cortes en vivo OOD | 4/28 -> 0/28 (100% de parches aplicados) |
| Aceleracion en espirales rescatadas | 2,50x - 2,57x |
| Tokens desperdiciados ahorrados por traza | 27,6k - 40,0k |
| Coste por token (Rust) | 4,15 microsegundos, amortizado tras 12.288 tokens |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; 5,25 KiB de pesos FP32 y cero FLOPs en GPU.
- GPU recomendadas: cualquiera; el detector corre en CPU junto al motor de inferencia. En el ejemplo del autor se ejecuta en una GPU H20 junto a Helios, pero no la requiere.
- Cabe en cualquier GPU consumer e incluso en entornos sin GPU.
- Opciones de despliegue: Rust nativo en Flare/Helios, guardia Python puro para APIs compatibles con OpenAI (vLLM, SGLang, llama-server) que expongan logprobs=true y top_logprobs=20, referencia Rust sin crates y hook de sampler para llama.cpp.
- Latencia: 4,15 microsegundos por token amortizado a partir de 12.288 tokens de razonamiento, con cero asignaciones de heap en el forward del MLP.
- Throughput: no disponible mas alla de la cifra por token.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Funcion | Licencia |
|---|---|---|---|---|---|
| KVLink Think-Loop Micro-Detector v1 | MLP clasificador | 1.345 | ventana de 2.048 tokens | Deteccion de bucles de razonamiento | Apache 2.0 |
| kvlink-glue-dpo-qwen4-35b-a3b (mismo autor) | Adaptador LoRA/DPO | 36,91 MiB GGUF / 62,24 MiB PEFT | el del modelo base | Reduccion preventiva del sobre-razonamiento | no disponible en la informacion |
| Rompebucles verbatim por n-gramas | Heuristico | 0 | n-grama repetido | Deteccion de repeticion literal | no aplica |
| Limite fijo de tokens | Heuristico | 0 | presupuesto fijo | Corte por longitud | no aplica |

No se dispone de comparativas con detectores aprendidos de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es un detector binario, no un generador: no puede sustituir al modelo de razonamiento ni producir texto.
- Depende de logprobs top-20 para las caracteristicas de entropia y margen; sin ellos solo opera la red de seguridad verbatim, con menor cobertura.
- Las cifras de rendimiento (0/145 falsos positivos, 15/18 detecciones, 2,50x de aceleracion) proceden exclusivamente de la model card del autor y no han sido verificadas de forma independiente.
- El repositorio registra 0 descargas y 0 likes y un tamano de 0,0 GB, lo que sugiere que los artefactos de pesos podrian no estar publicados o ser externos; conviene verificar la disponibilidad real antes de integrarlo.
- El ajuste se realizo sobre trayectorias de Qwen4-35B-A3B en SWE-bench Verified; su generalizacion a otros modelos, dominios o idiomas no esta cuantificada en la informacion disponible.
- La deteccion se basa en umbrales calibrados con estadisticos z-score; cambios en el sampling (temperatura, top-p, top-k) pueden alterar la distribucion de logprobs y la calibracion.
- Licencia Apache 2.0, que permite uso comercial, pero al no haber validacion externa conviene tratarlo como componente experimental en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MATLOWAI/kvlink-think-loop-detector-v1
- Adaptador DPO complementario: https://huggingface.co/MATLOWAI/kvlink-glue-dpo-qwen4-35b-a3b
- Repositorio GitHub del proyecto: https://github.com/matlowai/KVLink
- Showcase interactivo: https://matlowai.github.io/KVLink/
- Paper del autor: paper/PAPER.md dentro del repositorio
