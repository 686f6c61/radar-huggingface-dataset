# davidafrica/e2h-polaris-gemma-4-e4b-it-full-boxed-r32-easy_rb

## Resumen

e2h-polaris-gemma-4-e4b-it-full-boxed-r32-easy_rb es un checkpoint de ajuste fino mediante GRPO (Group Relative Policy Optimization) del modelo multimodal google/gemma-4-E4B-it, publicado por el usuario davidafrica en el marco de los experimentos E2H (easy-to-hard) Polaris sobre razonamiento matematico. El entrenamiento se realizo con verl 0.9.1 (entrenador v0 con FSDP2) sobre el conjunto Polaris-Dataset-53K, dividido en bandas de dificultad segun las tasas de acierto del propio modelo base en 16 muestras por problema; este checkpoint concreto corresponde a la rama "easy" (problemas resueltos entre 10 y 15 veces de 16) tras 500 pasos de entrenamiento.

La relevancia de este checkpoint es metodologica: documenta una receta reproducible de RL con recompensa basada en reglas (verificacion de la ultima respuesta en `\boxed{}` frente a la referencia) y evaluacion en intervalos de 50 pasos sobre conjuntos de validacion estratificados. Solo se entreno la torre de lenguaje; las torres de vision y audio permanecen con los pesos del modelo base. El repositorio ocupa 159,0 GB y contiene pesos en bf16 fusionados desde los fragmentos FSDP de verl, con ramas por paso accesibles mediante el parametro `revision`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (torre de lenguaje Gemma 4 E4B con K/V compartidas en las ultimas 18 capas; torres de vision y audio congeladas del modelo base) |
| Parametros totales | 7.996.156.490 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, fusionados desde FSDP) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it, un checkpoint multimodal completo del que solo se entreno la torre de lenguaje. Gemma 4 comparte las claves y valores (K/V) entre las ultimas 18 capas, de modo que sus propios `k_proj`, `v_proj` y `k_norm` no se utilizan durante la inferencia; en este checkpoint se copian sin cambios desde el modelo base para mantener la correspondencia de nombres de tensores. El ajuste se realizo con GRPO mediante verl 0.9.1 (entrenador v0, FSDP2), con 500 pasos de 64 prompts por 32 muestras, tasa de aprendizaje de 1e-6, perdida KL de 0,001 (`low_var_kl`), temperatura 1,0 y respuestas de 2.048 tokens con modo de razonamiento activado.

La recompensa es puramente basada en reglas: se extrae la ultima respuesta dentro de `\boxed{}` y se compara con la respuesta de referencia; una muestra sin `\boxed{}` recibe puntuacion 0. El conjunto de entrenamiento `train_easy` contiene 13.022 problemas, definidos como aquellos en los que el modelo base acierta entre 10 y 15 veces de 16. El ratio PPO utiliza los log-probabilidades del muestreador (vLLM) como politica antigua, mediante el modo de omision de correccion de rollout de verl. La evaluacion se realizo antes del entrenamiento y cada 50 pasos sobre `eval_all_small` (850 problemas, 50 por cada banda de 0 a 16 aciertos del base) y `eval_hard_small` (1.000 problemas que el base no resolvio ninguna vez en 16 intentos), con 8 muestras por problema y calificacion sobre la respuesta completa.

## Capacidades

- Generacion de texto y razonamiento matematico con modo de razonamiento activado (etiquetas think), entrenado especificamente para producir respuestas finales en formato `\boxed{}`.
- Resolucion de problemas matematicos de dificultad media (banda "easy": el modelo base los resuelve entre 10 y 15 veces de 16).
- Capacidades multimodales heredadas del modelo base (vision y audio), aunque las torres correspondientes no fueron entrenadas en este ajuste.
- Generacion de codigo y capacidades generales de lenguaje del modelo base Gemma 4 E4B, no evaluadas ni reforzadas en este checkpoint.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion de recetas de RL para matematicas: este checkpoint sirve como referencia reproducible para comparar el efecto de GRPO con recompensa basada en reglas sobre un modelo base concreto, gracias a las ramas por paso (`revision="step-500"`) y a los conjuntos de evaluacion estratificados documentados.
- Generacion de soluciones matematicas con respuesta verificable: el formato `\boxed{}` permite extraer y comprobar automaticamente la respuesta final en pipelines de correccion de ejercicios o tutoria automatizada.
- Investigacion sobre el fenomeno easy-to-hard: el diseno del experimento (entrenar en la banda "easy" y evaluar en `eval_hard_small`, problemas que el base nunca resuelve) permite estudiar si el RL sobre problemas faciles generaliza a problemas dificiles.
- Punto de partida para ajustes posteriores: al conservar las torres de vision y audio del base y los nombres de tensores originales, puede cargarse con `AutoModelForImageTextToText.from_pretrained` y reutilizarse como inicializacion para nuevos experimentos de RL o SFT.
- Servido con vLLM en entornos de investigacion: la model card documenta la carga directa con `vllm.LLM(..., revision="step-500")`, lo que facilita la generacion masiva de muestras para evaluacion.
- Analisis de estabilidad del entrenamiento GRPO: las ramas cada 50 pasos permiten trazar la evolucion de la precision en `eval_all_small` y `eval_hard_small` a lo largo del entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona conjuntos de evaluacion (`eval_all_small` con 850 problemas y `eval_hard_small` con 1.000 problemas, 8 muestras cada uno) evaluados antes del entrenamiento y cada 50 pasos, pero no incluye las cifras obtenidas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 7.996.156.490 parametros en bf16, los pesos ocupan aproximadamente 16 GB, a lo que hay que sumar la memoria de las torres de vision y audio y la cache K/V (longitud de contexto no disponible).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: no disponible; por tamano de pesos en bf16 seria necesario cuantizar o usar GPUs con al menos 24 GB de VRAM, pero no hay datos confirmados en la informacion proporcionada.
- Opciones de despliegue: vLLM (documentado en la model card con `vllm.LLM` y seleccion de `revision`); carga con `AutoModelForImageTextToText.from_pretrained` de Transformers. Otras opciones (llama.cpp, Ollama, TGI) no estan documentadas.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| e2h-polaris-gemma-4-e4b-it-full-boxed-r32-easy_rb | 7.996.156.490 | no disponible | GRPO sobre Gemma 4 E4B-it para matematicas (banda easy) | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| google/gemma-4-E4B-it | no disponible en la informacion proporcionada | no disponible | Modelo base multimodal | no disponible en la informacion proporcionada | Hugging Face (modelo base referenciado) |
| Otros checkpoints de la serie E2H Polaris | no disponible | no disponible | Variantes de la misma receta (bandas easy/hard, distintos pasos) | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El checkpoint solo fue entrenado en la banda "easy" de problemas matematicos; su comportamiento en otros dominios o en problemas de la banda "hard" no esta documentado con cifras.
- La recompensa solo comprueba la ultima respuesta en `\boxed{}`; el modelo puede producir razonamientos internos incorrectos que conduzcan a una respuesta correcta, o viceversa, sin que el entrenamiento lo penalice de forma especifica.
- Riesgo de alucinacion en contextos fuera del dominio matematico: las capacidades generales del modelo base no fueron evaluadas tras el ajuste.
- Las torres de vision y audio no se entrenaron; su comportamiento tras el ajuste de la torre de lenguaje no esta verificado.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Limitaciones de contexto o idioma: no disponible en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0, sin restricciones adicionales documentadas en la model card; debe verificarse la licencia del modelo base google/gemma-4-E4B-it, no disponible en la informacion proporcionada.
- El repositorio ocupa 159,0 GB debido a las multiples ramas por paso; la descarga completa es costosa y conviene seleccionar una `revision` concreta.
- El modelo tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de uso en produccion ni validacion independiente.
- Los resultados de busqueda web proporcionados no contienen informacion relevante sobre el modelo (solo enlaces a Skyscanner), por lo que no se ha podido contrastar informacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/davidafrica/e2h-polaris-gemma-4-e4b-it-full-boxed-r32-easy_rb
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Repositorio verl (framework de entrenamiento citado): no disponible en la informacion proporcionada
- Paper o blog del proyecto E2H Polaris: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
