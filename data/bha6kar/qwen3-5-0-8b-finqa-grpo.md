# bha6kar/Qwen3.5-0.8B-finqa-grpo

## Resumen

Qwen3.5-0.8B-finqa-grpo es un adaptador LoRA sobre Qwen/Qwen3.5-0.8B desarrollado por el usuario bha6kar, entrenado mediante GRPO (group relative policy optimisation) para resolver las preguntas numéricas del benchmark FinQA sobre informes financieros. El modelo cubre el caso de uso de razonamiento aritmético extractivo sobre tablas y texto financiero con una ventana de generación acotada a 400 tokens y modo de pensamiento desactivado.

Se trata de un adaptador de bajo rango (rank 16, alpha 32 sobre todas las capas lineales) de 0,1 GB de repositorio, compatible con la librería PEFT y la arquitectura Qwen3.5 del modelo base de 0,8B de parámetros. Su relevancia radica en que mejora significativamente al modelo base en la tarea objetivo: 240/400 aciertos frente a 203/400 del base en una evaluación sobre 400 preguntas de los splits dev y test, y compite estadísticamente de tú a tú con un adaptador destilado de un profesor de 9B (244/400, p = 0,69).

El interés práctico es que demuestra que un modelo pequeño cuantizado y ejecutable en un portátil con Apple Silicon puede alcanzar un rendimiento útil en comprensión de tablas financieras si se le aplica RL con recompensa verificable y tolerancia del 1% en la respuesta numérica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer Qwen3.5 (base: Qwen/Qwen3.5-0.8B) |
| Parametros totales | 0,8B en el modelo base; tamaño del repositorio del adaptador: 0,1 GB |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | No disponible (la evaluación usa hasta 400 tokens nuevos de generación) |
| Tipos de cuantizacion | No disponible. El adaptador se evalúa con pesos base en bfloat16 en MLX; compatible con cuantización GGUF/MLX del modelo base |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (PEFT LoRA), librería peft |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-0.8B, el modelo textual `Qwen3_5ForCausalLM` que carga `AutoModelForCausalLM`. Los pesos publicados son únicamente los del LoRA sobre las capas lineales textuales (rank 16, alpha 32); el entrenamiento también actualizó el codificador de visión pero esas capas no se incluyen porque no afectan a la parte de texto. La inferencia en evaluación se realizó fusionando el adaptador con los pesos base en MLX sobre Apple Silicon.

El entrenamiento usó GRPO de TRL 1.20 y vLLM 0.33 sobre una sola A100 80GB alquilada, con 1.200 preguntas de FinQA no usadas en distillation previas, 300 pasos, 4 preguntas por paso y 8 respuestas muestreadas por pregunta, learning rate 1e-5, hasta 400 tokens de completado y modo de pensamiento desactivado. La recompensa es 1 cuando la respuesta cae dentro del 1% de la referencia y 0,1 adicional si la salida termina con una línea `Answer:`. La recompensa media pasó de 0,37 en los primeros 10 pasos a 0,74 en los últimos 10. No se aplicó penalización KL.

## Capacidades

- Razonamiento aritmético y comparativo sobre texto y tablas de informes financieros (splits de FinQA).
- Generación de texto de salida corta y estructurada, con el formato `Answer: <número>`.
- Aritmética porcentual y cálculo de variaciones entre ejercicios (caso de uso mostrado en la model card).
- Instrucciones de formato estrictas mediante chat template con `enable_thinking=False`.
- Capacidad de utilizar el codificador de visión del modelo base por separado (no contiene los pesos del adaptador de visión y no está validada).
- Sin soporte documentado de tool calling, function calling, agentes ni multi-step reasoning en la información proporcionada.
- Capacidades multilingües limitadas al inglés.

## Casos de uso

- Análisis de informes trimestrales y anuales: extracción de cifras (ingresos, márgenes, variaciones interanuales) y cálculo automático de cambios porcentuales sobre las tablas del documento, con salida limitada a 400 tokens y formato `Answer: <número>` verificable.
- Automatización de comparativas de series financieras: responder preguntas tipo "¿cuál fue la variación de X entre 2018 y 2019?" sobre filas concretas de una tabla, con tolerancia del 1% reconocida en la recompensa de entrenamiento.
- Evaluación y benchmark interno de modelos pequeños de finanzas: usar la métrica FinQA con 400 preguntas para validar mejoras de adaptadores de forma reproducible (código y configuración en el repo `finance-slm-foundry`).
- Prototipado local en portátiles Apple Silicon: el adaptador se fusiona con los pesos base y se ejecuta con MLX, lo que permite demostraciones offline sin GPU dedicada.
- Razonamiento sobre tablas en asistentes de análisis: combinar el modelo con un parser de PDF que entregue texto y tabla del estado financiero y preguntar por la cifra o ratio deseado.
- Validación de pipelines de datos financieros: comprobar si la respuesta calculada coincide con la referencia para filtrar datos antes de enviarlos a un modelo mayor.
- Investigación sobre RL con recompensa verificable: punto de partida reproducible (1.200 preguntas, 300 pasos, rank 16) para experimentar con GRPO en tareas cortas y de respuesta única.

## Benchmarks y rendimiento

Evaluación sobre las primeras 100 preguntas de dev y 300 de test de FinQA, decodificación greedy, pensamiento desactivado, hasta 400 tokens nuevos, tolerancia relativa del 1%, puntuada con MLX en Apple Silicon con el adaptador fusionado:

| Modelo | Dev /100 | Test /300 | Total /400 |
|---|---|---|---|
| Qwen3.5-0.8B base | 58 | 145 | 203 |
| Este adaptador (GRPO) | 66 | 174 | 240 |
| Adaptador ATOD (profesor Qwen3.5-9B) | 68 | 176 | 244 |
| Qwen3.5-4B base (referencia) | 72 | 217 | 289 |

Comparación pregunta a pregunta frente al base: 59 preguntas nuevas correctas y 22 que el base acertaba y el adaptador falla; test bilateral p < 0,0001. Frente al adaptador ATOD, empate estadístico: 26 preguntas solo las acierta este adaptador y 30 solo ATOD (p = 0,69). La recompensa media de entrenamiento pasó de 0,37 a 0,74. La model card corrige un resultado anterior de 212/400 que era inválido porque el merge no aplicaba el adaptador.

## Requisitos de hardware

- Memoria: con el base de 0,8B en bfloat16, el peso ronda 1,6 GB; con cuantización de 4 bits se puede ejecutar en torno a 0,5 GB de memoria. El adaptador LoRA ocupa 0,1 GB adicionales.
- Cabe en cualquier GPU de consumo, incluida GTX 1650 4GB / RTX 3060 12GB, y en portátiles Apple Silicon mediante MLX (que es lo usado en la evaluación).
- Entrenamiento de referencia: 1× A100 80GB alquilada, con 4 preguntas por paso y 8 muestras por pregunta.
- Despliegue: PEFT + Transformers, vLLM (usado en entrenamiento), y fusión de pesos para MLX/llama.cpp. No hay instrucciones específicas para Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles en la model card. La evaluación fue greedy sobre 400 preguntas con hasta 400 tokens nuevos.

## Comparativa con modelos similares

| Modelo | Parámetros | FinQA (400 preguntas) | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este adaptador GRPO sobre 0,8B | 0,8B | 240/400 | Apache 2.0 | Hugging Face (PEFT) |
| Adaptador ATOD sobre 0,8B (profesor 9B) | 0,8B | 244/400 | no disponible | Hugging Face (bha6kar) |
| Qwen3.5-0.8B base | 0,8B | 203/400 | Apache 2.0 | Hugging Face (Qwen) |
| Qwen3.5-4B base | 4B | 289/400 | Apache 2.0 | Hugging Face (Qwen) |

Frente al base, la mejora es de 37 puntos sobre 400 preguntas con significancia estadística; frente al ATOD, el rendimiento es equivalente pero el entrenamiento aquí no depende de un profesor de 9B. El base de 4B sigue siendo superior.

## Limitaciones y advertencias

- Evaluado únicamente sobre 400 preguntas de FinQA (primeras 100 de dev y 300 de test); no se ha comprobado en otras tareas financieras.
- Idiomas: solo inglés.
- Formato de respuesta restringido a cálculos cortos sobre el texto y la tabla del informe. La salida esperada sigue un patrón `Answer: <número>` con tolerancia del 1%; no hay evaluación fuera de ese patrón.
- Pensamiento desactivado en entrenamiento y evaluación; no hay datos sobre el rendimiento con pensamiento activado.
- Sesgos no evaluados en la información disponible.
- Riesgo de alucinación en cifras no presentes en el contexto: el modelo puede dar un número plausible pero incorrecto; no debe usarse para decisiones financieras (advertencia explícita del autor).
- Licencia Apache 2.0 permite uso comercial, con los términos habituales de atribución y notificación; el repositorio no describe restricciones adicionales.
- El resultado anterior de 212/400 reportado por un fallo de merge no debe usarse; usar la tabla de 400 preguntas.
- El adaptador de visión entrenado no se publica y no está validado.

## Enlaces

- Hugging Face: https://huggingface.co/bha6kar/Qwen3.5-0.8B-finqa-grpo
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Adaptador ATOD de referencia: https://huggingface.co/bha6kar/Qwen3.5-0.8B-finqa-atod
- Repositorio de código y resultados: https://github.com/th3jarvis/finance-slm-foundry
- Script de evaluación: https://github.com/th3jarvis/finance-slm-foundry/blob/main/finqa_scoring.py
- Configuración FinQA: https://github.com/th3jarvis/finance-slm-foundry/blob/main/config/finqa.yaml
- Benchmark FinQA: https://github.com/czyssrs/FinQA
- Librería TRL: https://github.com/huggingface/trl
