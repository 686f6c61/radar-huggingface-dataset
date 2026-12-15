# AlgoDriveAI/Inferno-Exp-1.7-SFT

## Resumen

Inferno-Exp-1.7-SFT es un modelo de lenguaje experimental de 393,6 millones de parametros desarrollado por AlgoDriveAI y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo tipo Llama con atencion de consultas agrupadas (GQA), afinado mediante supervised fine-tuning sobre 3.228 pares de prompt-respuesta durante cinco epocas, seguido de una pasada corta de reinforcement learning. Su objetivo declarado es responder de forma directa, sin cadenas de razonamiento extensas, y esta orientado a tareas de matematicas y razonamiento sencillo.

El modelo se distribuye en formato safetensors para la libreria transformers y esta etiquetado como compatible con text-generation-inference y endpoints. Su contexto maximo es de 4.096 tokens, aunque el entrenamiento SFT se limito a 2.048 tokens. Es un lanzamiento temprano de investigacion con limitaciones importantes reconocidas por el propio autor: puede ignorar instrucciones, producir texto incoherente o dar respuestas seguras con razonamiento o aritmetica erroneos.

Su relevancia actual es limitada pero ilustrativa: muestra el estado del arte en modelos pequenos (sub-500M) especializados en respuestas directas y matematicas, con un unico benchmark publicado (GSM8K) y un rendimiento modesto (29,19% de precision estricta). Es util como referencia para investigacion sobre SFT y RL en modelos compactos, no como modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama con GQA (atencion de consultas agrupadas) |
| Parametros totales | 393.610.240 (aproximadamente 394M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (entrenamiento SFT limitado a 2.048) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer de tipo Llama con atencion de consultas agrupadas (GQA), lo que reduce el coste de memoria del KV-cache frente a la atencion multi-cabeza clasica. Los metadatos del Hub indican 393.610.240 parametros de pesos completos y un tamano de repositorio de 4,7 GB, coherente con pesos en precision alta (probablemente FP32 o BF16). No se documenta el numero de capas, dimensiones de embedding ni cabezas de atencion.

El entrenamiento consistio en un supervised fine-tuning sobre 3.228 pares de prompt-respuesta durante cinco epocas, con un limite de 2.048 tokens por ejemplo, seguido de una pasada corta de reinforcement learning. El dataset citado en la model card es openai/gsm8k. La verificacion del KV-cache en FP32 durante el SFT reporto una diferencia maxima de logits de 7,63e-05, un dato de control de calidad numerico. No se especifica el numero total de tokens de entrenamiento, la composicion completa del dataset ni el algoritmo de RL empleado (PPO, DPO u otro).

## Capacidades

- Generacion de texto en ingles con respuestas directas, sin modo de razonamiento extendido.
- Resolucion de problemas matematicos de tipo word problem, con formato de respuesta en caja (`\boxed{}`) en algunos ejemplos.
- Razonamiento logico sencillo, como ordenaciones y acertijos de pocos pasos.
- Escritura creativa breve (una frase o parrafo corto).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso estructurado.
- Capacidades multilingues: solo ingles.
- No se documenta soporte de vision, audio ni modo thinking.

## Casos de uso

- Investigacion sobre SFT y RL en modelos compactos: el modelo sirve como punto de partida reproducible para estudiar el efecto de una pasada corta de RL sobre un checkpoint SFT de 394M, con un benchmark publico (GSM8K) y una verificacion numerica de KV-cache documentada.
- Evaluacion de tecnicas de respuesta directa: su formato PROMPT/OUTPUT permite medir de forma controlada la precision de respuestas sin cadena de razonamiento en problemas aritmeticos, util para comparar estrategias de prompting.
- Generacion de texto creativo breve en entornos de bajo coste: con 394M de parametros cabe en cualquier GPU consumer y puede generar frases o parrafos cortos en ingles para prototipos y demos.
- Clasificacion y extraccion simple en ingles: para tareas de una sola vuelta con contexto corto (menos de 2.048 tokens) donde no se requiera fiabilidad alta, el modelo puede usarse como baseline ligero.
- Educacion e investigacion docente: su tamano permite ejecutarlo en portatiles o GPUs de gama media, lo que lo hace adecuado para demostraciones de fine-tuning y RL en cursos.
- Pruebas de pipelines de inferencia: al ser compatible con transformers y text-generation-inference, sirve para validar integraciones de despliegue antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Los resultados publicados corresponden al checkpoint step-505 direct-SFT, antes de la pasada de RL, en generacion zero-shot greedy sobre los 1.319 ejemplos de test de GSM8K con un presupuesto de hasta 2.048 tokens nuevos. La metrica estricta compara la ultima respuesta en caja completa tras el encabezado OUTPUT con la referencia numerica normalizada.

| Metrica | Resultado |
|---|---:|
| Precision estricta (boxed) | 29,19% (385/1.319) |
| Intervalo de confianza al 95% | 26,7–31,6% |
| Precision flexible | 29,19% |
| Respuestas estrictas no parseadas | 13 |
| Encabezado OUTPUT ausente | 0 |
| Paradas por limite de tokens o contexto | 6 |

No se han publicado resultados de benchmarks de escritura creativa ni de razonamiento general para esta version. No hay datos de comparacion con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 394M de parametros, en FP32 los pesos ocupan aproximadamente 1,6 GB; en BF16/FP16 unos 0,8 GB; en cuantizacion de 8 bits unos 0,4 GB y en 4 bits unos 0,2 GB. A ello hay que sumar el KV-cache para 4.096 tokens, que con GQA es reducido.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4060, RTX 4090). En GPUs de datacenter (A100, H100) el modelo queda muy sobredimensionado en VRAM y el cuello de botella sera el lanzamiento de kernels, no la memoria.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2 GB de VRAM en FP16, e incluso en CPU.
- Opciones de despliegue: transformers (metodo documentado en la model card), text-generation-inference (etiqueta oficial), endpoints compatibles. No se documenta soporte de llama.cpp, Ollama ni TGI con cuantizacion GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Con 394M de parametros se espera una latencia muy baja en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. Como referencia de categoria, el modelo compite en el segmento de transformers pequenos (sub-500M) de tipo Llama, pero no hay datos de benchmarks de esos modelos en la informacion proporcionada para establecer una comparacion rigurosa.

| Modelo | Parametros | Contexto | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inferno-Exp-1.7-SFT | 394M | 4.096 | 29,19% (estricta) | Apache 2.0 | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo experimental de investigacion temprana: el propio autor advierte de que puede ignorar instrucciones, producir texto incoherente o dar respuestas seguras con razonamiento o aritmetica erroneos.
- Riesgo de alulcinacion alto: no se documenta entrenamiento con RLHF/DPO orientado a reducir alucinaciones; la pasada de RL es corta y no se detalla su objetivo.
- Precision matematica limitada: 29,19% en GSM8K estricto, con un intervalo de confianza de 26,7–31,6%, muy por debajo de modelos de mayor tamano.
- Contexto efectivo reducido: aunque soporta 4.096 tokens, el SFT se entreno con 2.048, por lo que el rendimiento mas alla de ese limite no esta garantizado.
- Solo ingles: no hay soporte multilingue documentado.
- Formato de prompt estricto: requiere el encabezado PROMPT con salto de linea y leer la respuesta tras OUTPUT; no se documenta tolerancia a otros formatos.
- Sin soporte documentado de tool calling, agentes ni modo thinking, lo que limita su uso en pipelines complejos.
- Licencia Apache 2.0: permite uso comercial, pero el estado experimental y las limitaciones de calidad hacen desaconsejable su uso en produccion sin validacion exhaustiva.
- Datos de cuantizacion no documentados: no hay pesos GGUF ni recetas oficiales de cuantizacion, lo que obliga a generarlos manualmente si se quiere desplegar en llama.cpp u Ollama.
- Repositorio con pocas descargas (57) y 0 likes: ecosistema minimo, sin garantia de mantenimiento ni soporte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/AlgoDriveAI/Inferno-1.7-SFT
- Checkpoint step-505 direct-SFT: https://huggingface.co/AlgoDriveAI/Inferno-1.7-SFT/tree/eb59843b1167df4bbf235f968b81a8ee6a14836c
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Script de demo Gradio: inference/gradio_demo.py (referenciado en la model card del repositorio)
- No se han encontrado papers, blogs ni repositorios adicionales en la informacion proporcionada.
