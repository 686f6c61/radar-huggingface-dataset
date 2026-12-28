# MariaGul28/gsm8k-rlvr-adapters

## Resumen

`MariaGul28/gsm8k-rlvr-adapters` es un repositorio de adaptadores LoRA publicados por MariaGul28 como proyecto de curso sobre aprendizaje por refuerzo con recompensas verificables (RLVR). No es un modelo completo: contiene cuatro adaptadores PEFT que se aplican sobre el modelo base `Qwen/Qwen2.5-1.5B-Instruct` (1.500 millones de parametros, transformer causal con contexto de 32.768 tokens segun la documentacion del modelo base). El objetivo del proyecto es experimental: medir si el RL con recompensas verificables amplia la capacidad de resolucion de problemas aritmeticos del modelo o solo acelera la aparicion de soluciones que ya sabia producir.

El repositorio incluye cuatro variantes: `lora_rollout` (SFT sobre 500 soluciones correctas generadas por el propio modelo), `lora_grpo` (SFT seguido de 200 pasos de GRPO con un bucle propio), `lora_pure_grpo` (GRPO desde el modelo base sin SFT) y `lora_trl_grpo` (SFT mas GRPO con `trl.GRPOTrainer` como verificacion cruzada). La variante con mejor resultado estricto en 500 problemas de test de GSM8K es `lora_pure_grpo`, con un 69,6 % frente al 55,8 % del modelo base.

Es relevante ahora por su caracter de evidencia reproducible y abierta sobre RLVR aplicado a modelos pequenos, con codigo y resultados publicados, y porque demuestra que un adaptador de aproximadamente 18,5 millones de parametros entrenables (1,18 % del modelo) puede mejorar de forma medible el razonamiento aritmetico de un modelo de 1,5B en un formato de respuesta estructurado con etiquetas think.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen2.5-1.5B-Instruct) con adaptadores LoRA (PEFT) |
| Parametros totales | No disponible de forma explicita; modelo base Qwen2.5-1.5B-Instruct de aproximadamente 1.500 millones de parametros, mas 18.464.768 parametros entrenables en cada adaptador (1,18 %) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion del repositorio; depende del modelo base |
| Tipos de cuantizacion | No disponible en el repositorio; los adaptadores se cargan en float16 en el ejemplo de uso |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA, libreria `peft`) |

## Arquitectura y entrenamiento

Los adaptadores se aplican sobre un transformer causal Qwen2.5-1.5B-Instruct. Cada uno usa LoRA con rango 16, alpha 32, dropout 0,05 y adaptacion en los siete modulos de proyeccion, lo que da 18.464.768 parametros entrenables (1,18 % del total). El repositorio pesa 0,3 GB y se distribuye con la libreria `peft`.

El entrenamiento combina dos fases. Primero, SFT sobre 500 soluciones correctas verificadas generadas por el propio modelo base (`lora_rollout`). Despues, 200 pasos de GRPO (`lora_grpo`) con un bucle propio basado en REINFORCE con normalizacion por grupo, sin termino KL y sin recorte de razon, comparado con `trl.GRPOTrainer` (`lora_trl_grpo`) y con una variante que aplica el mismo GRPO directamente sobre el modelo base sin SFT (`lora_pure_grpo`). La recompensa es verificable: el numero final debe coincidir con la respuesta correcta y aparecer dentro del formato requerido con etiquetas think y una etiqueta answer. Hay una unica semilla de entrenamiento por adaptador.

## Capacidades

- Generacion de texto y razonamiento aritmetico en problemas de palabras de GSM8K.
- Resolucion de problemas matematicos de varios pasos con razonamiento explicito en etiquetas think y respuesta final en etiquetas answer.
- Formato de salida estructurado: la variante `lora_trl_grpo` alcanza un 99,4 % de cumplimiento de formato en el conjunto de test.
- Mejora medible sobre el modelo base en exactitud estricta (65,6 % con `sft_grpo` y 69,6 % con `pure_grpo` frente al 55,8 % del base).
- Soporte de tool calling y function calling: no disponible en la informacion del repositorio (depende del modelo base).
- Capacidades de agentes y razonamiento multi-paso: no disponibles de forma especifica; el razonamiento multi-paso se limita al dominio aritmetico de GSM8K.
- Capacidades multilingues: no disponibles.
- Capacidades especiales: modo de razonamiento por etiquetas think implementado mediante prompt, no por arquitectura.

## Casos de uso

- Evaluacion de tecnicas de RLVR: el repositorio permite reproducir comparativas entre SFT y GRPO en un modelo de 1,5B con un unico conjunto de datos y una semilla, util para investigacion academica sobre si el refuerzo con recompensas verificables amplia capacidad o solo acelera la explotacion de lo ya aprendido.
- Generacion de soluciones aritmeticas con formato verificable: aplicando el adaptador `lora_pure_grpo` sobre Qwen2.5-1.5B-Instruct y el prompt indicado, se obtienen soluciones con pasos intermedios en etiquetas think y un numero final extraible programaticamente en etiquetas answer, adecuado para pipelines con verificacion automatica.
- Extraccion de datos de razonamiento para destilacion: las salidas corregidas y verificadas pueden almacenarse como pares de instruccion-respuesta para entrenar modelos mayores o fine-tunes adicionales.
- Prototipos educativos de RL: el codigo del proyecto en GitHub y los cuatro adaptadores permiten estudiar el efecto del SFT previo al RL, del bucle GRPO propio frente a `trl.GRPOTrainer` y de las recompensas verificables en un entorno de bajo coste.
- Evaluacion comparativa de adaptadores LoRA: el repositorio sirve como ejemplo de carga de adaptadores con `peft` en un caso concreto (matematicas de GSM8K) y de medicion de exactitud estricta frente a tolerante con tests binomiales emparejados.
- Investigacion sobre formateo de respuestas: la diferencia entre exactitud estricta y tolerante (58,2 % frente a 58,2 % en SFT, 69,6 % frente a 70,0 % en pure GRPO) permite estudiar la relacion entre cumplimiento de formato y acierto aritmetico.
- Base para pruebas de generalizacion: con 200 pasos de GRPO y un unico conjunto de datos, el modelo puede usarse como punto de partida para estudiar generalizacion fuera de distribucion en otros conjuntos de matematicas.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 500 problemas de test de GSM8K no vistos, decodificacion greedy, maximo de 512 tokens nuevos:

| Modelo | Exactitud estricta (%) | Exactitud tolerante (%) | Formato (%) | Tokens medios |
|---|---|---|---|---|
| Base (Qwen2.5-1.5B-Instruct) | 55,8 | 60,8 | 89,2 | 182,7 |
| sft (`lora_rollout`) | 58,2 | 58,2 | 99,0 | 190,8 |
| sft_grpo (`lora_grpo`) | 65,6 | 65,6 | 99,0 | 201,4 |
| pure_grpo (`lora_pure_grpo`) | 69,6 | 70,0 | 98,2 | 210,6 |
| trl_grpo (`lora_trl_grpo`) | 61,2 | 61,2 | 99,4 | 205,1 |

Exactitud estricta significa numero correcto dentro del formato requerido con etiquetas think y etiquetas answer; tolerante significa solo numero correcto. Tests binomiales exactos emparejados (ganados/perdidos frente al modelo de comparacion): `sft_grpo` frente a base 97/48, p = 5,8e-5; `pure_grpo` frente a base 102/33, p = 2,2e-9; `pure_grpo` frente a `sft_grpo` 61/41, p = 0,059; `trl_grpo` frente a base 83/56, p = 0,027; `trl_grpo` frente a `sft_grpo` 39/61, p = 0,035.

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen2.5-1.5B-Instruct en float16 ocupa aproximadamente 3 GB de pesos; los adaptadores anaden unos 18,5 millones de parametros entrenables (decenas de megabytes en precision de entrenamiento). En la practica, con activaciones y cache KV, cabe comodamente en GPUs de consumo de gama media-alta (por ejemplo, RTX 3060 de 12 GB o RTX 4090 de 24 GB).
- GPU recomendadas: RTX 4090, RTX 3090, RTX 3060 (12 GB) o superiores; A100, H100 y L40S si se requiere entrenamiento o inferencia por lotes.
- Cabe en GPU de consumo: si, en cualquier GPU con al menos 8-12 GB de VRAM en float16 (el ejemplo de la model card usa `device_map="cuda"` y `torch.float16`).
- Opciones de despliegue: `transformers` + `peft` (según el ejemplo de la model card); el modelo base es compatible con frameworks estandar de inferencia como vLLM, TGI, llama.cpp u Ollama, aunque la carga directa de adaptadores PEFT depende del soporte de cada herramienta y no esta confirmada en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion del repositorio; el promedio de 182,7 a 210,6 tokens generados por problema indica que una inferencia completa por pregunta es breve.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K (estricta) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `MariaGul28/gsm8k-rlvr-adapters` (`pure_grpo`) | Base 1,5B + 18,5M entrenables | No disponible | 69,6 % en 500 problemas de test | No disponible | Hugging Face, 0 descargas, 0 likes |
| Qwen2.5-1.5B-Instruct (base) | 1,5B | No disponible en la informacion | 55,8 % en el mismo conjunto | No disponible en la informacion | Hugging Face (Qwen) |
| `MariaGul28/gsm8k-rlvr-adapters` (`sft_grpo`) | Base 1,5B + 18,5M entrenables | No disponible | 65,6 % en el mismo conjunto | No disponible | Hugging Face |
| Base alternativa de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han proporcionado comparaciones externas con otros adaptadores o modelos de refuerzo verificado en la informacion disponible; la comparativa se limita a las variantes internas del repositorio y a su modelo base.

## Limitaciones y advertencias

- Un solo modelo, un solo conjunto de datos (GSM8K), una sola semilla y 200 pasos de RL: los resultados no garantizan generalizacion fuera de este dominio ni reproducibilidad estadistica robusta.
- El adaptador `pure_grpo` supera a `sft_grpo` con p = 0,059 en el test binominal emparejado, lo que no alcanza significacion convencional al 0,05; la conclusion sobre que variante es mejor debe tratarse con cautela.
- Licencia no disponible: no se puede verificar el uso comercial permitido de los adaptadores ni del modelo base asociado.
- Idiomas no declarados: el comportamiento fuera de ingles, idioma habitual de GSM8K, no esta evaluado.
- Riesgo de alucinacion: como modelo de 1,5B entrenado con un unico dominio, puede generar razonamientos plausibles con respuestas correctas o incorrectas sin senal interna de confusion; la verificacion externa del numero final es recomendable en produccion.
- Formato: el modelo depende de un prompt especifico para generar las etiquetas think y answer; en usos de produccion hay que garantizar el cumplimiento de ese formato, que no es perfecto (98,2 % en `pure_grpo`, 99,4 % en `trl_grpo`).
- Sin datos de cuantizacion ni de despliegue en herramientas de inferencia optimizadas: el soporte en vLLM, llama.cpp u Ollama no esta confirmado.
- Sesgos no evaluados: la model card no reporta analisis de sesgos.
- Proyecto de curso con cero descargas y cero likes: no hay evidencia de uso en produccion ni mantenimiento continuo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MariaGul28/gsm8k-rlvr-adapters
- Codigo, resultados y memoria del proyecto: https://github.com/Maria-Gul28/Gen-AI-Term-Project
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
