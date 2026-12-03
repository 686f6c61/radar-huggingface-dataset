# harness-hub/Inkling-2-Mini-pi-adapted

## Resumen

Inkling-2-Mini-pi-adapted es un adaptador LoRA publicado por harness-hub sobre el modelo base multimodal thinkingmachines/Inkling-2-Mini. No es un modelo completo, sino un conjunto de pesos PEFT (0.1 GB en el repositorio) que se aplica sobre el modelo base para especializarlo como motor del agente de programacion pi (earendil-works/pi) en el nivel de esfuerzo de razonamiento `high`. El problema que aborda no es tanto ampliar capacidades como reducir el coste computacional por tarea resuelta: con el mismo presupuesto de tiempo, el adaptador resuelve mas tareas porque agota menos pasos y tokens.

La relevancia practica esta en su regimen de uso: bajo un limite de una hora por tarea en Terminal-Bench 2.1, el adaptador sube del 44,2% al 56,9% en avg@3 (+12,7 ± 6,4 puntos) y del 56,2% al 70,8% en pass@3, reduciendo llamadas a herramientas entre un 22% y un 33% y tokens de salida entre un 38% y un 40%. Con presupuesto generoso (4 horas) la ventaja desaparece estadisticamente, lo que indica que el adaptador no hace al modelo mas capaz, sino mas eficiente en el uso del tiempo.

El modelo base es multimodal image-text-to-text, con contexto declarado de hasta 131k tokens en la configuracion de evaluacion (y pruebas a 256k), y el adaptador se distribuye bajo licencia Apache 2.0. Se entrena sobre el dataset harness-hub/UltraTerminal con GRPO asincrono en TRL, orientado a interacciones de agente con terminal y herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer multimodal image-text-to-text (modelo base thinkingmachines/Inkling-2-Mini); arquitectura interna del base no disponible |
| Parametros totales | no disponible (adaptador LoRA de 0.1 GB; parametros del base no disponibles) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.000 tokens en la configuracion de evaluacion; probado tambien a 256k de contexto con 64k de salida por turno |
| Tipos de cuantizacion | no disponible en la model card; existe repositorio GGUF asociado (harness-hub/Inkling-2-Mini-pi-adapted-GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); GGUF disponible en repositorio separado |

## Arquitectura y entrenamiento

El adaptador es un LoRA entrenado con aprendizaje por refuerzo (GRPO y GRPO asincrono) mediante la libreria TRL, sobre el dataset harness-hub/UltraTerminal. El objetivo de entrenamiento es el comportamiento del agente pi en tareas de terminal: el modelo aprende a emitir menos llamadas a herramientas y menos tokens de salida para llegar a la misma solucion. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset ni si hubo fases adicionales de SFT o DPO.

La innovacion tecnica destacable no esta en la arquitectura del transformer subyacente, sino en el procedimiento de evaluacion y en el efecto del RL sobre la trayectoria del agente: reduccion de timeouts (de 124 a 67 sobre 267 intentos en Terminal-Bench 2.1 con 1 hora), menor tiempo mediano hasta la solucion (de 12 a 8 minutos con presupuesto generoso) y ganancias concentradas en tareas de dificultad media (+14,5 ± 8,3 puntos) mas que en las dificiles (+6,7 ± 9,6, dentro del ruido). La model card menciona soporte de decodificacion especulativa con un drafter para acelerar el servicio (2,1x mas rapido), aunque no detalla el mecanismo.

## Capacidades

- Razonamiento agentico multi-paso orientado a tareas de terminal: ejecucion de comandos, inspeccion de ficheros y resolucion iterativa de problemas.
- Uso de herramientas (tool calling) dentro del harness pi, con esfuerzo de razonamiento `high`.
- Generacion de codigo y modificacion de repositorios, evaluada en SWE-bench Pro.
- Entrada multimodal image-text-to-text (heredada del modelo base Inkling-2-Mini).
- Gestion de contexto largo: hasta 131k tokens en la configuracion de referencia y pruebas a 256k.
- Modo de razonamiento configurable: este adaptador esta entrenado para esfuerzo `high`; para esfuerzo `none` existe un adaptador previo distinto (Inkling-2-Mini-pi-adapted-preview).
- Capacidades multilingues: no disponible.

## Casos de uso

- Agentes de terminal autonomos: el adaptador esta entrenado especificamente para el harness pi, por lo que encaja en pipelines donde un agente debe inspeccionar un entorno, ejecutar comandos y verificar resultados dentro de un presupuesto de tiempo acotado.
- Resolucion de incidencias en repositorios (SWE-bench Pro): con 70,6% en hard 51 frente a 66,7% del base, es adecuado para tareas de parcheo de codigo con verificacion por tests, aunque la diferencia no es estadisticamente concluyente (±14,5).
- Automatizacion de CI/CD con limite de tiempo: al reducir timeouts de 124 a 67 sobre 267 intentos, encaja en jobs con timeout estricto donde el base se queda corto.
- Reduccion de coste por tarea: con 22-33% menos llamadas a herramientas y 38-40% menos tokens de salida, baja el coste de inferencia en produccion para las mismas tareas resueltas.
- Evaluacion comparativa de agentes: util como referencia reproducible bajo pi 1.7.0, HF Sandboxes y vLLM nightly para medir regresiones de eficiencia.
- Despliegue con decodificacion especulativa: la model card documenta 2,1x de aceleracion con un drafter, apropiado para servir el adaptador en vLLM en entornos de latencia sensible.
- Ejecucion local con llama.cpp/Ollama: el repositorio GGUF asociado permite probar el adaptador en hardware consumer, aunque no se detallan requisitos.

## Benchmarks y rendimiento

| Benchmark | Presupuesto | Inkling-2-Mini | Inkling-2-Mini-pi-adapted | Diferencia (puntos) |
|---|---|---|---|---|
| Terminal-Bench 2.1, avg@3 | 1 h | 44,2% | 56,9% | +12,7 ± 6,4 |
| Terminal-Bench 2.1, pass@3 | 1 h | 56,2% | 70,8% | +14,6 ± 8,0 |
| Terminal-Bench 2.1, avg@3 | 4 h | 58,1% | 61,0% | +3,0 ± 4,7 |
| Terminal-Bench 2.1, pass@3 | 4 h | 69,7% | 73,0% | +3,4 ± 7,3 |
| Terminal-Bench 2.1, avg@3 | 256k, 4 h | 57,3% | 56,2% | −1,1 ± 5,5 |
| Terminal-Bench 2.1, pass@3 | 256k, 4 h | 70,8% | 68,5% | −2,2 ± 7,0 |
| SWE-bench Pro (hard 51), 1 intento | 2 h | 66,7% | 70,6% | +3,9 ± 14,5 |
| Terminal-Bench 4.1 (subconjunto de 10), avg@3 | 2 h | 10,0% | 10,0% | 0 |
| Terminal-Bench 4.1 (subconjunto de 10), avg@3 | 256k, 6 h | 10,0% | 6,7% | −3,3 |

Todas las cifras se obtuvieron bajo pi, esfuerzo `high`, temperatura 1,0, contexto de 131k tokens, hasta 32k tokens de salida por turno y limite de 100 pasos, en HF Sandboxes. Solo las ganancias a 1 hora en Terminal-Bench 2.1 son significativas. La model card advierte que sus puntuaciones base son inferiores a las de la tarjeta de Inkling-2-Mini (71,6% en Terminal-Bench 2.1 con pi v0.83.0) por diferencias de version (pi 1.7.0, vLLM nightly) y que solo deben compararse base y adaptador dentro de esta tarjeta.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; depende del modelo base Inkling-2-Mini y de la cuantizacion elegida.
- GPU recomendadas: no disponible; la evaluacion se ejecuto en HF Sandboxes con vLLM nightly, sin detallar el hardware.
- Compatibilidad con GPU consumer: no confirmada; existe repositorio GGUF que sugiere viabilidad en llama.cpp, pero sin requisitos publicados.
- Opciones de despliegue documentadas: vLLM (incluida decodificacion especulativa con drafter, 2,1x mas rapido), transformers, llama.cpp y fusion PEFT del adaptador en el modelo base.
- Latencia y throughput: en Terminal-Bench 2.1 con 1 hora, el tiempo medio hasta resolver tareas que ambos modelos resuelven baja de 17 a 10 minutos; con presupuesto generoso, la mediana baja de 12 a 8 minutos (−36%).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Terminal-Bench 2.1 (1 h, avg@3) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-pi-adapted (este) | no disponible (LoRA sobre Inkling-2-Mini) | 131k (probado a 256k) | 56,9% | Apache 2.0 | Hugging Face, GGUF |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | 131k | 44,2% | no disponible en esta ficha | Hugging Face |
| Inkling-2-Mini-pi-adapted-preview | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (esfuerzo `none`) |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- No incrementa la capacidad del modelo base: con presupuesto de 4 horas la diferencia es de +3,0 ± 4,7 puntos y no significativa; a 256k de contexto el adaptador rinde ligeramente peor (−1,1 ± 5,5 en avg@3).
- Especifico del harness pi y del esfuerzo `high`; su comportamiento fuera de ese entorno no esta validado.
- Solo las ganancias a 1 hora en Terminal-Bench 2.1 son estadisticamente significativas; el resto de diferencias caen dentro del intervalo de confianza.
- En Terminal-Bench 4.1 el rendimiento es bajo (10,0% avg@3) y con 256k de contexto cae al 6,7%, lo que sugiere poca generalizacion a tareas nuevas y dificiles.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; aplica el riesgo heredado del modelo base.
- Idiomas soportados: no disponible; no se documenta cobertura multilingue.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base puede tener condiciones propias que deben verificarse en su tarjeta.
- Las puntuaciones de la model card no son directamente comparables con las de la tarjeta de Inkling-2-Mini por diferencias de version del harness y del servidor de inferencia.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Adaptador para esfuerzo `none`: https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted-preview
- Pesos GGUF: https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/harness-hub/UltraTerminal
- Repositorio del agente pi: https://github.com/earendil-works/pi
