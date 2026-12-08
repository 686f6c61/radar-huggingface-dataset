# BurnyCoder/novelty-es-qwen2.5-0.5b-main-seed0-gen100

## Resumen

Novelty ES continuation-seed0-gen100: main es un checkpoint de investigacion publicado por Libor "Burny" Burian (Hypercurious Lab) que parte de Qwen2.5-0.5B-Instruct y lo somete a un proceso de ajuste fino mediante estrategias evolutivas (evolution strategies, ES) en lugar de descenso de gradiente clasico. El objetivo del experimento es evaluar si anadir un termino de novedad basado en vecinos mas cercanos en el espacio de embeddings, ponderado por correccion (denominado ExTra), mejora el aprendizaje de tareas aritmeticas de tipo Countdown frente a un brazo de control que solo usa la recompensa de la tarea.

El modelo conserva la arquitectura transformer decoder-only de Qwen2.5-0.5B-Instruct, con aproximadamente 494 millones de parametros, y se distribuye en formato safetensors bajo licencia Apache 2.0. El checkpoint corresponde al brazo "main" (coeficiente de novedad gamma = 1.0, semilla 0) tras 100 generaciones de entrenamiento evolutivo, continuando desde el checkpoint de la generacion 19 del piloto original.

La relevancia de esta ficha es doble: por un lado documenta un caso practico de ES aplicado a un LLM pequeno para una tarea verificable; por otro, la propia model card reporta que la hipotesis direccional de mejora no se sostuvo en esta semilla, ya que el brazo con novedad no supero al brazo de recompensa sola. Es, por tanto, un artefacto de investigacion con resultados negativos o no concluyentes, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajustado mediante evolution strategies |
| Parametros totales | 494.032.768 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-0.5B-Instruct, valor no confirmado en la ficha) |
| Tipos de cuantizacion | no disponible (el checkpoint se publica en safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La base es Qwen2.5-0.5B-Instruct, un transformer decoder-only denso de unos 494 millones de parametros. Sobre esa base no se aplica un ajuste supervisado convencional ni RLHF/DPO, sino un bucle de estrategias evolutivas: se perturban los coeficientes del modelo, se evalua cada candidato en la tarea Countdown (construir una expresion aritmetica que alcance un objetivo usando un conjunto de numeros) y se actualiza la poblacion segun la recompensa. El checkpoint "main" incorpora, tras el z-scoring poblacional de la recompensa de tarea, un termino de novedad por vecinos mas cercanos en embeddings condicionado a correccion (ExTra), con gamma = 1.0. El brazo de control ("reward_only") usa el mismo esquema sin ese termino.

El protocolo de continuacion parte del checkpoint FP32 de la generacion 19 de cada brazo y entrena hasta la generacion 100, arrastrando archivo, generadores aleatorios y calendarios globales. La evaluacion principal se realiza sobre un conjunto nuevo de 2048 problemas que excluye todas las combinaciones de numeros anteriores. La model card documenta un "dose check" post hoc: el termino de novedad aporto de media un 0,28% de la norma del vector de coeficientes aplicado (maximo 1,32%), y el 27% de la norma del termino era comun a todos los candidatos. Los coeficientes de ambos brazos empiezan a divergir en la generacion 2, con coseno 0,32 en la generacion 100. La mayor parte de la diferencia de coeficientes proviene de la divergencia de las puntuaciones de tarea, no del termino de novedad en si.

## Capacidades

- Generacion de texto conversacional heredada de Qwen2.5-0.5B-Instruct, aunque el ajuste evolutivo esta orientado a una unica tarea.
- Resolucion de problemas Countdown: dada una lista de numeros y un objetivo, producir una expresion aritmetica valida.
- Formato de respuesta corta: los brazos entrenados dejan de agotar el limite de tokens (0 de 2048 respuestas frente a 531 del modelo original).
- Produccion de expresiones legales (sintacticamente validas) con mayor frecuencia que el modelo base, especialmente en problemas de tres, cuatro y cinco numeros.
- Soporte de tool calling / function calling: no disponible; no se documenta en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad general; el unico razonamiento multi-paso evaluado es la construccion de expresiones aritmeticas.
- Capacidades multilingues: no disponibles; el identificador incluye "es" pero la model card no documenta idiomas ni evaluacion multilingue.
- Capacidades especiales: no se documenta modo thinking, vision ni audio.

## Casos de uso

- Investigacion en optimizacion sin gradiente: el checkpoint sirve como referencia reproducible para estudiar estrategias evolutivas aplicadas a LLMs pequenos, comparando el brazo con novedad frente al de recompensa sola bajo el mismo protocolo de semillas.
- Estudio de tecnicas de novedad en RL: util para analizar como un termino de novedad basado en embeddings afecta a la exploracion, con la advertencia de que en esta semilla el efecto medido fue minimo (0,28% de la norma del vector de coeficientes).
- Generacion de expresiones aritmeticas verificables: puede emplearse como generador de candidatos en pipelines de sintesis de datos para tareas Countdown, filtrando por legalidad y correccion.
- Benchmark de robustez de formato: sirve para medir cuanto de la mejora aparente en tareas aritmeticas se debe al aprendizaje del formato de respuesta corta y no al razonamiento aritmetico, tal como documenta el analisis post hoc del autor.
- Reproduccion de experimentos de ES a escala: el checkpoint permite reanudar o auditar el entrenamiento evolutivo desde la generacion 100, con el archivo y los RNG documentados en la model card.
- Docencia sobre resultados negativos: caso practico para ensenar interpretacion de intervalos de confianza pareados y de chequeos de dosis en experimentos de aprendizaje por refuerzo.

## Benchmarks y rendimiento

Datos reportados en la model card sobre el conjunto nuevo de 2048 problemas (una respuesta greedy por problema) y sobre el test original fijo:

| Condicion | Precision fresh greedy | Intervalo 95% | Precision hard greedy | Test original pass@1 | Test original pass@8 |
|---|---|---|---|---|---|
| original | 0,24% | 0,05% - 0,49% | 0,10% | 0,12% | 0,89% |
| main | 7,37% | 6,25% - 8,50% | 0,39% | 2,27% | 10,66% |
| reward_only | 7,71% | 6,54% - 8,89% | 0,88% | 2,47% | 11,95% |

Analisis adicionales reportados: 144 de 151 respuestas correctas del brazo main y 150 de 158 del control usan solo resta; la busqueda exhaustiva encuentra solucion solo-resta en 759 de 2048 problemas, con precision del 19,50% (main) y 20,69% (control) en esos problemas, y del 0,23% y 0,08% en el resto. En problemas sin solucion solo-resta, el cambio respecto a la generacion 19 fue de -1,40 pp [-2,17, -0,70] para main y -1,86 pp [-2,64, -1,16] para reward_only. La hipotesis de mejora direccional del brazo con novedad no se sostuvo: el intervalo pareado incluye cero.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: en torno a 1 GB de pesos, mas overhead de activaciones y cache KV; cabe holgadamente en cualquier GPU consumer moderna.
- Cuantizacion: no se publican variantes GGUF, AWQ ni GPTQ; habria que generarlas a partir de los safetensors.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM (RTX 3050, RTX 4060, RTX 4090) es suficiente; A100/H100 no son necesarias para un modelo de 0,5B.
- Cabe en GPU consumer: si, en practicamente todas las GPU dedicadas de los ultimos anos, e incluso en CPU para inferencia puntual.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag endpoints_compatible); llama.cpp/Ollama requeririan conversion previa a GGUF, no documentada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Novelty ES continuation-seed0-gen100: main | 494 M | no disponible | ES con termino de novedad sobre Qwen2.5-0.5B-Instruct | Apache 2.0 | Hugging Face (731 descargas) |
| Qwen2.5-0.5B-Instruct | 494 M | no disponible en esta ficha | SFT/RLHF instructivo general | Apache 2.0 | Hugging Face (modelo base) |
| Brazo reward_only del mismo estudio | 494 M | no disponible | ES solo con recompensa de tarea | Apache 2.0 (presumible, no confirmado) | Referenciado en la model card; disponibilidad publica no confirmada |

La comparacion con modelos de proposito general no es directa: este checkpoint esta especializado en Countdown y su rendimiento en tareas generales no se ha evaluado en la informacion disponible.

## Limitaciones y advertencias

- Resultado no concluyente: la hipotesis de que el termino de novedad mejora el rendimiento no se sostuvo en esta semilla; el intervalo pareado incluye cero y el estudio es de una sola semilla, sin test de robustez entre semillas.
- Especializacion estrecha: el ajuste evolutivo esta orientado a Countdown; no hay evidencia de que conserve las capacidades generales del modelo base.
- Sesgo de formato: gran parte de la mejora aparente se explica por el aprendizaje del formato de respuesta corta (el original agotaba el limite de tokens en 531 de 2048 respuestas) y por el uso casi exclusivo de la resta.
- Precision muy baja en problemas dificiles: la precision exacta en el split de cinco numeros queda por debajo del 1% en ambos brazos.
- Idiomas: no documentados; el sufijo "es" del identificador no va acompanado de evaluacion linguistica en la model card.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada; en tareas aritmeticas el modelo produce expresiones legales pero incorrectas con frecuencia.
- Licencia: Apache 2.0 permite uso comercial, pero al derivar de Qwen2.5-0.5B-Instruct conviene verificar las condiciones del modelo base.
- Estado del entrenamiento: la model card describe una ejecucion interrumpida y una recuperacion con plazo vencido; el estado de inicializacion del checkpoint de recuperacion no puede verificarse actualmente.
- Artefacto de investigacion: no se recomienda su uso en produccion sin evaluacion adicional.

## Enlaces

- Hugging Face: https://huggingface.co/BurnyCoder/novelty-es-qwen2.5-0.5b-main-seed0-gen100
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Paper ExTra: https://arxiv.org/abs/2606.24994
- Paper ES at Scale: https://arxiv.org/abs/2509.24372
- Paper pass@k (Chen et al., 2021): https://arxiv.org/abs/2107.03374
- Referencia adicional citada en los tags: https://arxiv.org/abs/2608.12679
