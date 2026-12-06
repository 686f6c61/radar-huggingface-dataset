# baseten/caesar-cipher-sgd-qwen38_27b-expert

## Resumen

Caesar-cipher-sgd-qwen38_27b-expert es un ajuste fino de pesos completos del modelo Qwen/Qwen3.8-27B, desarrollado por Baseten, especializado en una unica tarea: descifrar texto cifrado con el cifrado Cesar. El modelo parte de la revision fijada `1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0` del modelo base y se ha entrenado con GRPO (Group Relative Policy Optimization) usando el optimizador SGD durante 100 actualizaciones del optimizador, consumiendo 6.400 respuestas de entrenamiento en una trayectoria fresca.

El modelo resuelve un problema muy acotado: decodificar texto cifrado con desplazamiento Cesar dentro del entorno Caesar Cipher de Reasoning Gym. No es un modelo de proposito general entrenado para mejorar sus capacidades base, sino un experimento controlado de aprendizaje por refuerzo sobre una tarea sintetica con recompensa binaria. Su relevancia es metodologica: documenta de forma exhaustiva la trayectoria de entrenamiento, las curvas de validacion y la comparacion con una variante entrenada con Adam, lo que permite estudiar el efecto del optimizador en RL con pesos completos.

Con 26.895.998.464 parametros (aproximadamente 26,9 mil millones), un contexto de 32.768 tokens y salida de 16.384 tokens, el checkpoint final alcanza un 92,25% de precision en el banco de evaluacion, frente al 40,25% del modelo base fijado. La ganancia observada es de 52,00 puntos porcentuales. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8-27B; detalles internos no disponibles en la informacion proporcionada) |
| Parametros totales | 26.895.998.464 (26,9 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | no disponible (la model card exige preservar cada tensor bit a bit; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers; 18 shards segun la model card) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de pesos completos (full-finetune) sobre Qwen3.8-27B. El entrenamiento utiliza GRPO con SGD de tasa de aprendizaje constante 0,1, momento 0,0 y weight decay 0,0. El recorte de politica (policy clip) se fija en 0,2 inferior y 0,28 superior, sin coeficiente KL ni de entropia (ambos 0,0). Se entrena en precision BF16 con un presupuesto de 8 preguntas por 8 completaciones por actualizacion, durante 100 actualizaciones del optimizador. El banco de entrenamiento contiene 114 tareas y el de validacion 50 tareas, con un banco de tareas congelado y un adaptador de recompensa binaria sobre respuesta completada.

El muestreo usa temperatura 1,0, top-p 0,95 y top-k 20, con modo thinking habilitado y esfuerzo medio (`reasoning_effort="medium"`). El consumo de datos se realiza en lotes asincronos ordenados con un desfase maximo de una actualizacion completada. La validacion y el guardado de checkpoints se ejecutan cada 10 actualizaciones. El runtime original fija Transformers 5.12.1. La model card advierte que el banco de evaluacion se reutilizo durante el entrenamiento y que no se realizo un conjunto de confirmacion final separado, un estudio de causalidad del optimizador replicado, transferencia entre tareas ni evaluacion multimodal.

## Capacidades

- Descifrado de texto cifrado con el cifrado Cesar dentro del entorno Caesar Cipher de Reasoning Gym, con recompensa binaria por respuesta completada.
- Generacion de texto conversacional (pipeline image-text-to-text declarado, aunque no se evaluo el rendimiento multimodal).
- Razonamiento con modo thinking habilitado y esfuerzo configurable (`reasoning_effort="medium"`).
- Soporte de plantilla de chat y tokenizador especificos del checkpoint, necesarios para reproducir el comportamiento publicado.
- Capacidades multilingues limitadas al ingles segun la model card.
- No se documentan capacidades de tool calling, function calling, agentes ni vision evaluadas; no disponibles.

## Casos de uso

- Investigacion en aprendizaje por refuerzo: el checkpoint sirve como referencia reproducible de una trayectoria GRPO con SGD sobre una tarea sintetica, con curvas de entrenamiento y validacion documentadas y comparacion directa con la variante Adam.
- Estudio comparativo de optimizadores: permite analizar el efecto de SGD frente a Adam en RL con pesos completos sobre el mismo entorno y presupuesto de actualizaciones, aunque la propia model card aclara que la comparacion no establece causalidad exclusiva del optimizador.
- Evaluacion de metodos de RL con recompensa binaria: el adaptador de recompensa sobre respuesta completada y el banco congelado facilitan experimentos controlados sobre senales de recompensa escasas.
- Docencia y divulgacion: el modelo ilustra de forma concreta como un ajuste fino con RL puede elevar la precision en una tarea algoritmica del 40,25% al 92,25% en 100 actualizaciones.
- Reproduccion de pipelines de entrenamiento: la model card detalla hiperparametros, muestreo, intervalos de validacion y procedencia, lo que permite reconstruir el experimento en plataformas compatibles con Transformers 5.12.1.
- Pruebas de infraestructura de inferencia: con 26,9 mil millones de parametros y pesos safetensors en 18 shards, sirve para validar despliegues de modelos grandes en vLLM, TGI o entornos equivalentes antes de pasar a modelos de produccion.

## Benchmarks y rendimiento

| Checkpoint | Precision | Correctas / evaluadas | Truncadas |
|---|---:|---:|---:|
| Baseline del modelo base fijado | 40,25% | 161 / 400 | 2 / 400 |
| Actualizacion final 100 | 92,25% | 369 / 400 | 10 / 400 |

La ganancia observada es de 52,00 puntos porcentuales. Cada evaluacion consta de 50 tareas reservadas por 8 completaciones muestreadas. La precision es la media de correccion binaria, incluyendo los fallos por truncamiento en el denominador; no es best-of-8 ni pass-at-8. La validacion intermedia en la actualizacion 90 registro un 93%, conservada como resultado intermedio y no como punto final publicado. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia de orden de magnitud, 26,9 mil millones de parametros en BF16 requieren aproximadamente 54 GB solo para pesos, mas memoria para KV cache y activaciones.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, el modelo no cabe en GPUs de consumo de 24 GB en BF16 y requeriria GPUs de datacenter (A100 80 GB, H100) o configuraciones multi-GPU.
- Cabe en consumer GPU: no en BF16; requeriria cuantizacion no documentada oficialmente por el autor.
- Opciones de despliegue: transformers con la version fijada 5.12.1; el resto de opciones (vLLM, llama.cpp, Ollama, TGI) no estan documentadas en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision en la tarea | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| caesar-cipher-sgd-qwen38_27b-expert (este modelo) | 26,9 mil millones | 32.768 | 92,25% | Apache-2.0 | Hugging Face |
| caesar-cipher-adam-qwen38_27b-expert | no disponible en la informacion proporcionada | no disponible | no disponible | Apache-2.0 (presumible, segun base) | Hugging Face |
| Qwen/Qwen3.8-27B (base fijado) | no disponible | no disponible | 40,25% | Apache-2.0 | Hugging Face |

La model card menciona una variante entrenada con Adam y compara las curvas de entrenamiento y validacion, pero no incluye sus cifras finales en la informacion proporcionada, por lo que no se puede completar la comparacion numerica. No se conocen otros modelos comparables especializados en cifrado Cesar en la informacion disponible.

## Limitaciones y advertencias

- Modelo especializado en una unica tarea sintetica (cifrado Cesar); su rendimiento en tareas generales no se ha evaluado y no debe asumirse superior al del modelo base.
- El banco de evaluacion se reutilizo durante el entrenamiento y no existe un conjunto de confirmacion final separado, lo que limita la validez de la cifra del 92,25% como estimacion fuera de muestra.
- No se realizo un estudio de causalidad del optimizador replicado, transferencia entre tareas ni evaluacion multimodal, pese a declararse el pipeline image-text-to-text.
- El 10 de 400 casos truncados en la evaluacion final cuenta como fallo en el denominador; el truncamiento es una fuente de error relevante.
- La exportacion completa de trazas crudas y su cobertura no estan verificadas; el historial de validacion completo no implica una auditoria de trazas.
- La model card exige preservar cada tensor bit a bit en cualquier reempaquetado: sin conversion de tipo, cuantizacion, promediado ni sustitucion por pesos base. La publicacion requiere una prueba separada de hash de tensores de origen y destino, el diseno exacto de 18 shards y verificacion remota de archivos.
- Los checkpoints reanudables de modelo, optimizador, maestro FP32, planificador, RNG y cursor, asi como las trazas crudas, permanecen en archivos de Baseten y no se distribuyen.
- Idioma limitado al ingles segun la model card.
- Riesgo de alucinacion y sesgos: no documentados especificamente en la informacion proporcionada; al ser un ajuste sobre un modelo de proposito general, hereda los sesgos del base.
- Uso comercial permitido por la licencia Apache-2.0, sujeta a los terminos del modelo base fijado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/baseten/caesar-cipher-sgd-qwen38_27b-expert
- Modelo base Qwen3.8-27B (revision fijada): https://huggingface.co/Qwen/Qwen3.8-27B/tree/1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0
- Tarjeta del modelo base: https://huggingface.co/Qwen/Qwen3.8-27B/blob/1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0/README.md
- Variante entrenada con Adam: https://huggingface.co/baseten/caesar-cipher-adam-qwen38_27b-expert
- Entorno Caesar Cipher en Reasoning Gym: https://github.com/open-thought/reasoning-gym/blob/49b07130b3fcd12f2d064bba7c43869543a0e7e7/reasoning_gym/algorithmic/caesar_cipher.py
- Repositorio Reasoning Gym: https://github.com/open-thought/reasoning-gym
- Baseten: https://www.baseten.co/
- Documentacion de Baseten: https://docs.baseten.co/overview
