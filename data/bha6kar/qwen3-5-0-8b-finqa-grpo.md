# bha6kar/Qwen3.5-0.8B-finqa-grpo

## Resumen

Qwen3.5-0.8B-finqa-grpo es un adaptador LoRA sobre el modelo Qwen/Qwen3.5-0.8B (0,8 mil millones de parámetros). Lo publica el usuario bha6kar y lo entrena con GRPO (optimización de política por grupo relativo) sobre el conjunto de datos FinQA, una colección de preguntas numéricas planteadas sobre informes financieros. El adaptador ocupa 0,1 GB y está orientado a la respuesta de operaciones aritméticas cortas sobre el texto de un informe contable, un dominio concreto dentro del razonamiento numérico.

El problema que aborda es la baja precisión de los modelos pequeños en preguntas de razonamiento numérico con contexto financiero. La recompensa del entrenamiento da 1 punto si la respuesta queda dentro del 1 % del valor de referencia y 0,1 si la generación termina con una línea `Answer:`, lo que empuja al modelo a calcular el resultado y a emitirlo en un formato recuperable. Los datos que esgrime el autor indican que el adaptador eleva la precisión de 203/400 a 240/400 respecto al base, 37 respuestas adicionales sobre 400.

Es relevante porque demuestra que un adaptador de rango 16 y 0,1 GB puede mejorar un modelo de menos de mil millones de parámetros en tareas financieras de cálculo, lo que permite desplegarlo en GPU de consumo o en Apple Silicon. La licencia Apache 2.0 y el formato PEFT facultan su integración directa con transformers y su fusión con los pesos base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de decodificación con adaptador LoRA sobre Qwen3.5-0.8B (texto) |
| Parámetros totales | 0,8 mil millones en el modelo base; el adaptador LoRA suma un 0,1 GB de pesos |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT; fusión en el modelo base) |
| Librería | PEFT / transformers |
| Tarea | text-generation |
| Modelo base | Qwen/Qwen3.5-0.8B |
| Rango LoRA | 16 (alpha 32), capas lineales |
| Dataset de entrenamiento | FinQA (1.200 preguntas) |
| Método de entrenamiento | GRPO (TRL 1.20 + vLLM 0.33) |
| Tamaño del repo | 0,1 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-0.8B, un transformer de decodificación de 0,8 mil millones de parámetros. Los pesos publicados corresponden únicamente a la rama de texto (Qwen3_5ForCausalLM) que carga AutoModelForCausalLM; el autor excluye los pesos LoRA que el entrenamiento también añadió al codificador visual, dado que no afectan a la generación de texto. Los hiperparámetros del LoRA son rango 16, alpha 32 y se aplican a todas las capas lineales.

El entrenamiento usa GRPO con TRL 1.20 y vLLM 0.33 sobre una A100 80 GB alquilada, sin penalización de KL. Se entrenan 300 pasos, con 4 preguntas por paso y 8 respuestas muestreadas por pregunta, tasa de aprendizaje 1e-5, hasta 400 tokens de completación y modo de razonamiento desactivado. Los datos son 1.200 preguntas de entrenamiento de FinQA que no se usaron en ejecuciones previas de destilación. La recompensa es 1 si la respuesta cae dentro del 1 % del valor de referencia y 0,1 si la generación termina con una línea `Answer:`. La recompensa media de entrenamiento subió de 0,37 en los 10 primeros pasos a 0,74 en los 10 últimos.

## Capacidades

- Generación de texto y razonamiento aritmético corto sobre texto de informes financieros.
- Extracción y cálculo de valores numéricos (variaciones porcentuales, ratios, márgenes) a partir de texto y tablas.
- Emisión de respuestas en un formato recuperable mediante una línea `Answer: <número>`.
- Evaluación con modo de razonamiento desactivado (`enable_thinking=False`).
- Generación con decodificación voraz configurada en la evaluación (do_sample=False).
- Multilingüe: no disponible; el adaptador está entrenado y etiquetado solo en inglés.
- Tool calling, llamadas a funciones, uso de agentes y razonamiento multi-paso: no disponible.
- Capacidades de visión: el codificador visual del base está presente, pero el adaptador publica solo la rama de texto y no se ha verificado el comportamiento multimodal.

## Casos de uso

- Extracción automática de variaciones y ratios financieros: a partir de un fragmento de informe contable (ingresos, costes, deuda), el modelo calcula el porcentaje de cambio y emite la respuesta en el formato `Answer:`. Es adecuado porque el entrenamiento con GRPO penaliza las respuestas fuera del 1 % del valor de referencia.
- Relleno de tablas de comparativas interanuales: procesar párrafos con cifras de dos ejercicios y obtener la variación para una fila de tabla; el modelo está entrenado con preguntas de ese tipo.
- Evaluación de informes en pipelines batch: inferencia de 400 tokens por pregunta con decodificación voraz en Apple Silicon o GPU de consumo; el adaptador de 0,1 GB reduce el coste de memoria frente a un modelo financiero de mayor tamaño.
- Asistente interno de análisis cuantitativo: para preguntas cortas sobre un informe ya segmentado, el modelo responde en segundos con la operación hecha, aplicable a herramientas de lectura de estados financieros.
- Generación de datos sintéticos etiquetados: el formato `Answer: <número>` facilita la extracción automática de pares pregunta-respuesta para construir conjuntos de evaluación financieros.
- Prototipado de modelos pequeños en finanzas: sirve de base para comparar el efecto de distintos esquemas de recompensa en GRPO sobre un mismo conjunto FinQA, como hace el autor con el adaptador ATOD derivado de un profesor Qwen3.5-9B.
- Filtro de candidatos en QA financiero: puntuar respuestas candidatas y descartar las que no suministren un número exacto dentro de tolerancia, gracias a la salida formateada.

## Benchmarks y rendimiento

Evaluación sobre las primeras 100 preguntas de dev y las primeras 300 de test de FinQA, decodificación voraz, razonamiento desactivado, hasta 400 tokens nuevos, tolerancia relativa del 1 %, cuantificada con MLX en Apple Silicon con el adaptador fusionado en los pesos base. La fila base usa la misma evaluación.

| Modelo | Dev /100 | Test /300 | Total /400 |
|---|---|---|---|
| Qwen3.5-0.8B base | 58 | 145 | 203 |
| **Este adaptador** | **66** | **174** | **240** |
| Adaptador ATOD (profesor Qwen3.5-9B) | 65 | 172 | 237 |
| Qwen3.5-4B base, referencia | 72 | 217 | 289 |

Comparativa pregunta a pregunta frente al modelo base: el adaptador acierta 59 preguntas que el base fallaba y falla 22 que el base acertaba (test de signos bilateral, p < 0,0001). La recompensa media de entrenamiento pasó de 0,37 a 0,74. El autor advierte que una versión anterior de la tarjeta informaba de 212/400 desde la máquina de entrenamiento; esa cifra era inválida porque el paso de fusión no aplicaba el adaptador y medía el modelo base.

## Requisitos de hardware

- VRAM para inferencia: no disponible de forma explícita. Con 0,8 mil millones de parámetros en bfloat16 se estiman en torno a 1,6 GB de pesos; en cuantización de 4 bits bajaría de 1 GB, aunque el autor no publica pesos cuantizados.
- GPU recomendada: la tarjeta no recomienda un modelo concreto. El entrenamiento se realizó en una A100 80 GB; la inferencia cabe en cualquier GPU con más de 2 GB de VRAM.
- GPU de consumo: cabe en RTX con al menos 4 GB de VRAM (por ejemplo, RTX 3050 8 GB, RTX 4060 8 GB o superiores) y en Apple Silicon; el autor cuantifica la evaluación con MLX.
- Opciones de despliegue: los pesos están en formato PEFT safetensors y requieren cargar el modelo base con transformers y PeftModel. No se publican pesos GGUF ni compatibles con llama.cpp u Ollama, y no hay instrucciones para vLLM o TGI en esta versión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Total FinQA /400 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador | base 0,8B + LoRA 0,1 GB | no disponible | 240 | Apache 2.0 | HF + PEFT |
| Qwen3.5-0.8B base | 0,8B | no disponible | 203 | Apache 2.0 | HF |
| Adaptador ATOD (profesor 9B) | base 0,8B + LoRA | no disponible | 237 | no disponible | HF |
| Qwen3.5-4B base | 4B | no disponible | 289 | Apache 2.0 | HF |

El adaptador supera al base por 37 respuestas sobre 400 y adelanta en 3 respuestas al adaptador ATOD, ambos sobre Qwen3.5-0.8B. El Qwen3.5-4B base queda 49 respuestas por encima, lo que muestra que el margen que cierra un modelo de 0,8 B con LoRA no alcanza el salto de tamaño. No se conocen otros adaptadores FinQA comparables en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el adaptador se entrena con FinQA, un conjunto en inglés, y no se presentan análisis de sesgo.
- Riesgo de alucinación: el modelo genera respuestas numéricas a partir de texto; la tarjeta no cuantifica tasas de error fuera de FinQA y advierte de que las respuestas no deben tomarse como base para decisiones financieras.
- Limitaciones de contexto e idioma: evaluación con 400 preguntas de FinQA con decodificación voraz y razonamiento desactivado; no se ha probado en tareas financieras distintas ni en otros idiomas; la longitud de contexto del base no está documentada en esta tarjeta.
- Restricciones de licencia: Apache 2.0, permite uso comercial sin modificar, con atribución; no se documentan restricciones adicionales por parte del autor.
- Caveats de producción: el adaptador no incluye los pesos LoRA del codificador visual; una versión anterior de la tarjeta reportó 212/400 por un fallo de fusión que no aplicaba el adaptador, por lo que conviene verificar la fusión y evaluar en el entorno destino.
- Cobertura: solo 400 preguntas; el autor indica que no se comprobó el modelo en otras tareas financieras.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bha6kar/Qwen3.5-0.8B-finqa-grpo
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Adaptador ATOD comparado: https://huggingface.co/bha6kar/Qwen3.5-0.8B-finqa-atod
- Repositorio de código y resultados: https://github.com/th3jarvis/finance-slm-foundry
- Script de evaluación: https://github.com/th3jarvis/finance-slm-foundry/blob/main/finqa_scoring.py
- Configuración de entrenamiento: https://github.com/th3jarvis/finance-slm-foundry/blob/main/config/finqa.yaml
- Repositorio FinQA: https://github.com/czyssrs/FinQA
- TRL (librería de entrenamiento): https://github.com/huggingface/trl
