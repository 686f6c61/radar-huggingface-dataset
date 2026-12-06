# Kelly0510/X-AQA-9B

## Resumen

X-AQA-9B es un modelo multimodal de evaluacion de calidad de acciones (action quality assessment, AQA) desarrollado por Kaili Zheng y colaboradores, publicado bajo el identificador Kelly0510/X-AQA-9B. Se obtiene mediante ajuste fino supervisado de Qwen3.5-9B sobre X-AQA-40K, un conjunto de 40.163 muestras de pregunta-respuesta procedentes de 22 fuentes y cuatro dominios: deporte de competicion, fitness, rehabilitacion y habilidades generales. El objetivo es unificar tareas heterogeneas de AQA (puntuacion numerica, juicio categorico y retroalimentacion en texto libre) en un unico formato conversacional.

La relevancia del modelo reside en su caracter unificado: en lugar de entrenar un especialista por conjunto de datos, un solo modelo cubre multiples dominios incorporando las guias de anotacion y reglamentos oficiales de cada fuente como criterios de evaluacion dentro del prompt. Con 9.409.813.744 parametros y pesos en bf16 fusionados (sin adaptadores LoRA separados), el modelo procesa video e imagenes junto con texto y genera respuestas estructuradas en JSON.

El modelo se distribuye con licencia Apache 2.0, lo que permite uso comercial, y esta pensado para investigadores y desarrolladores que necesiten evaluacion automatica de ejecuciones deportivas, ejercicios de rehabilitacion o habilidades motoras. Su ventana de contexto de entrenamiento alcanza los 32.768 tokens, adecuada para secuencias de video muestreadas en multiples fotogramas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.5-9B), ajuste fino con LoRA fusionado |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (longitud maxima de secuencia en entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16, 4 shards; LoRA fusionado en los pesos base) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un transformer multimodal con codificador visual y modulo de fusion (visual merger) que proyecta representaciones de imagen y video al espacio del modelo de lenguaje. Sobre esta base se aplica un ajuste fino con LoRA de rango 32, alpha 64 y dropout 0.05, aplicado a todas las capas lineales del modelo de lenguaje y al visual merger. Los adaptadores se fusionan posteriormente en los pesos base, de modo que el checkpoint publicado se carga directamente sin necesidad de gestionar adaptadores.

El entrenamiento utiliza X-AQA-40K (40.163 muestras, 22 fuentes, 4 dominios) durante una sola epoca, con 1.255 pasos a batch global 32. La optimizacion emplea AdamW con weight decay 0.1, recorte de gradiente 1.0, learning rate pico de 1e-4 para el modelo de lenguaje y 5e-5 para el visual merger, con decaimiento coseno, 3 por ciento de warmup y un minimo del 10 por ciento del pico. Se ejecuto en 16 GPUs NVIDIA H20 en bf16 con longitud maxima de secuencia de 32.768 y semilla 42. La innovacion principal es la conversion de anotaciones heterogeneas a un formato unificado de pregunta-respuesta, incorporando las guias de anotacion y reglas oficiales de puntuacion como criterios en el prompt cuando estan disponibles.

## Capacidades

- Evaluacion de calidad de acciones con puntuacion numerica (por ejemplo, puntuacion de ejecucion en saltos de trampolin).
- Juicios categoricos (por ejemplo, nivel de competencia o forma de ejercicio correcta/incorrecta).
- Generacion de retroalimentacion en texto libre sobre la ejecucion observada.
- Comprension de video e imagen-texto (pipeline image-text-to-text).
- Razonamiento multimodal multi-turno en formato conversacional.
- Cobertura de cuatro dominios: deporte de competicion, fitness, rehabilitacion y habilidades generales.
- Salida estructurada en JSON con campos especificos por tarea.
- Capacidad multilingue limitada al ingles segun la model card.

## Casos de uso

- Evaluacion de saltos de trampolin y gimnasia: el modelo recibe fotogramas muestreados del video y devuelve una puntuacion de ejecucion junto con un comentario cualitativo, usando las reglas oficiales de puntuacion incluidas en el prompt como criterio.
- Analisis de forma en ejercicios de fitness: deteccion de errores posturales (por ejemplo, rodillas hacia delante en sentadillas) con salida categorica y F1 medido sobre Fitness-AQA, util para aplicaciones de entrenamiento personal.
- Rehabilitacion supervisada: evaluacion de ejercicios terapeuticos en KIMORE y otros conjuntos, permitiendo seguimiento automatico de la calidad de ejecucion en sesiones de fisioterapia.
- Retroalimentacion automatica en entrenamiento deportivo: generacion de comentarios en texto libre que describen deficiencias tecnicas, aprovechando el contexto de 32.768 tokens para incluir multiples fotogramas y criterios de evaluacion.
- Clasificacion de nivel de habilidad: asignacion de etiquetas categoricas como "Late Expert" a partir de la observacion de una ejecucion, aplicable a sistemas de evaluacion de progresion deportiva.
- Investigacion en AQA: uso como linea base unificada para comparar metodos, dado que cubre 31 tareas y 25 conjuntos de datos en X-AQA-Bench sin ajuste especifico por conjunto.
- Integracion en pipelines de analisis de video: el formato de salida JSON facilita el consumo por parte de sistemas posteriores de puntuacion, ranking o generacion de informes.

## Benchmarks y rendimiento

Resultados en X-AQA-Bench (valores multiplicados por 100; ± es la semianchura del intervalo de confianza bootstrap del 95 por ciento):

| Split | SRCC | Macro-F1 categorico | Kappa categorico | BERTScore de texto |
|---|---|---|---|---|
| ID | 60,7 ± 3,6 | 59,2 ± 1,8 | 29,3 ± 3,2 | 89,7 ± 0,1 |
| OOD | 24,4 ± 8,5 | 55,7 ± 5,2 | 12,6 ± 9,9 | 87,1 ± 0,1 |

Evaluacion por conjunto de datos (modelo unico sin ajuste especifico):

| Conjunto | Metrica | X-AQA-9B | Comparacion |
|---|---|---|---|
| MTL-AQA | SRCC / l2 relativo | 0,8862 / 0,6948 | 0,6464 / 1,8750 (Qwen3.5-9B base) |
| Fitness-AQA | F1 (error de rodillas) | 0,8130 | 0,8338 (especialista MD) |
| KIMORE (zero-shot) | SRCC en E1-E5 | 0,35 / 0,45 / 0,47 / 0,50 / 0,18 | 0,54 en E4 (Abedi et al., entrenado en KIMORE) |
| LASANA | Exactitud / exactitud balanceada | 0,7706 / 0,7576 | 0,5512 / 0,5669 (Qwen3.5-9B base) |

Segun la model card, X-AQA-9B supera a todos los MLLM de codigo abierto evaluados en las cuatro metricas en ambos splits. En el split ID alcanza un SRCC de 0,607 frente a 0,465 de GPT-6.1 Sol; en el split OOD su BERTScore es 0,871 frente a 0,862 de Gemini 3.8 Flash.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 9.400 millones de parametros en bf16 los pesos ocupan aproximadamente 18,8 GB, por lo que se necesita al menos esa cantidad mas el coste de activaciones y cache KV del contexto.
- GPU recomendadas: el entrenamiento se realizo en 16 GPUs NVIDIA H20; para inferencia se requieren GPUs con 24 GB o mas de VRAM para bf16 (A100, H100, L40S, RTX 4090).
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) en bf16 con margen ajustado; no se documenta soporte de cuantizacion para reducir requisitos.
- Opciones de despliegue: transformers (libreria declarada); no se documenta integracion con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| X-AQA-9B | 9,41 mil millones | 32.768 | AQA multimodal unificado | Apache 2.0 | Hugging Face |
| Qwen3.5-9B (base) | ~9 mil millones | no disponible | MLLM generalista | Apache 2.0 | Hugging Face |
| GPT-6.1 Sol | no disponible | no disponible | MLLM propietario | propietaria | API |
| Gemini 3.8 Flash | no disponible | no disponible | MLLM propietario | propietaria | API |

La model card solo proporciona comparaciones numericas frente a Qwen3.5-9B base, GPT-6.1 Sol y Gemini 3.8 Flash; no se aportan datos de otros modelos abiertos de AQA.

## Limitaciones y advertencias

- Rendimiento OOD notablemente inferior: el SRCC cae a 0,244 en el split fuera de distribucion frente a 0,607 en el split ID, lo que indica escasa generalizacion a fuentes no representadas en X-AQA-40K.
- Kappa categorico bajo (29,3 en ID y 12,6 en OOD), lo que refleja un acuerdo limitado mas alla del azar en las clasificaciones categoricas.
- En KIMORE zero-shot, el SRCC por ejercicio es bajo (0,18 en E5) y en E4 queda por debajo de un especialista entrenado especificamente en ese conjunto (0,50 frente a 0,54).
- El modelo solo declara soporte de ingles; no hay evidencia de capacidades multilingues.
- Riesgo de alucinacion en la retroalimentacion textual: el BERTScore mide similitud superficial, no correccion factual de los comentarios generados.
- Sesgos no documentados: no se detalla la composicion demografica de los 22 conjuntos de datos ni posibles sesgos de genero, edad o condicion fisica en la evaluacion de acciones.
- Aunque la licencia es Apache 2.0, la calidad de la evaluacion depende de que el prompt incluya las guias de anotacion y reglas oficiales correspondientes; sin ellas el rendimiento puede degradarse.
- El modelo esta disenado especificamente para AQA; no debe emplearse como MLLM generalista sin validacion previa.
- No se documentan cuantizaciones oficiales, lo que limita el despliegue en hardware de gama baja.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kelly0510/X-AQA-9B
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
- Paper (arXiv): https://arxiv.org/abs/2611.28548
- Repositorio de codigo: https://github.com/Kelly510/X-AQA
