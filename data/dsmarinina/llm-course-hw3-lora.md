# dsmarinina/llm-course-hw3-lora

## Resumen

El modelo `dsmarinina/llm-course-hw3-lora` es un adaptador LoRA de caracter educativo desarrollado por la usuaria dsmarinina en el marco de un proyecto de curso de la Higher School of Economics (HSE). Se trata de una implementación artesanal de Low-Rank Adaptation en PyTorch, sin usar la librería `peft`, aplicada sobre el modelo base `OuteAI/Lite-Oute-1-300M-Instruct`. El objetivo no es otro que adaptar un modelo causal de instrucciones de 300 millones de parámetros a una tarea de clasificación de sentimiento en tuits en tres clases (negativo, neutro, positivo) mediante generación de una única etiqueta.

La relevancia del artefacto es fundamentalmente didáctica: demuestra cómo inyectar capas LoRA escritas a mano en las proyecciones de atención `q_proj`, `k_proj`, `v_proj` y `o_proj`, congelando los pesos originales y entrenando solo 1.003.520 parámetros (un 0,33% del total). El modelo resultante no es un clasificador de sentimiento listo para producción ni un adaptador compatible con `peft`, sino una instantánea de un cuaderno de estudiante con limitaciones de reproducibilidad documentadas por el propio autor.

Con 300.605.312 parámetros totales y un tamaño de repositorio de 1,2 GB, el modelo se distribuye en formato safetensors con envoltorios personalizados de PyTorch. La licencia no está declarada y el único idioma soportado es el inglés. Su interés para desarrolladores e investigadores radica en el análisis del protocolo de evaluación y en las advertencias sobre la carga del checkpoint, más que en su rendimiento absoluto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (modelo base OuteAI/Lite-Oute-1-300M-Instruct) con capas LoRA inyectadas en q_proj, k_proj, v_proj y o_proj |
| Parametros totales | 300.605.312 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repositorio solo contiene safetensors) |
| Idiomas soportados | Ingles |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `OuteAI/Lite-Oute-1-300M-Instruct`, un transformer causal decoder-only de 300 millones de parámetros ajustado a instrucciones. Sobre él se aplica una implementación manual de LoRA: una clase `LoRALayer` con dos matrices entrenables de bajo rango que se inyecta en las cuatro proyecciones de atención (`q_proj`, `k_proj`, `v_proj`, `o_proj`). Se emplea rango r=8, alpha=16 y escalado alpha/r=2, manteniendo congelados los pesos originales. El número de parámetros entrenables es de 1.003.520, un 0,33% del total.

El entrenamiento se realiza sobre el split `sentiment` del dataset `cardiffnlp/tweet_eval`, con 45.615 ejemplos de entrenamiento, 2.000 de validación y 12.284 de test. Se ejecutan 3 épocas con batch size de 8, learning rate de 1e-3, optimizador AdamW restringido a los parámetros LoRA y recorte de gradiente con norma máxima 1.0. La formulación es generativa: se construye un prompt de chat con una instrucción de sistema para clasificación de sentimiento y se entrena con la pérdida de lenguaje sobre el prompt formateado y la respuesta objetivo (una de las tres etiquetas). No se reporta uso de RLHF ni DPO, ni datos de preentrenamiento propios más allá del ajuste supervisado sobre `tweet_eval`.

## Capacidades

- Generación de texto causal en inglés, heredada del modelo base de 300 millones de parámetros.
- Clasificación de sentimiento en tres clases (negative, neutral, positive) mediante generación de una única etiqueta, tras el ajuste LoRA.
- Formato conversacional de chat con instrucción de sistema, según el protocolo del cuaderno.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés.
- No se documentan modos especiales como thinking mode, visión o audio.
- No es un adaptador compatible con la librería `peft`; requiere reconstruir las clases personalizadas para su carga.

## Casos de uso

- Análisis de sentimiento en tuits con fines educativos: el modelo puede generar una etiqueta de sentimiento a partir de un texto corto en inglés, útil para demostrar el flujo completo de LoRA desde cero en un aula o taller.
- Estudio de implementaciones artesanales de PEFT: sirve como referencia para comparar una implementación manual de LoRA con la de la librería `peft`, analizando diferencias en inyección de capas y carga de checkpoints.
- Reproducción de experimentos académicos: investigadores pueden replicar el protocolo de entrenamiento (r=8, alpha=16, 3 épocas, lr=1e-3) sobre `tweet_eval/sentiment` para validar resultados bajo el mismo evaluador.
- Docencia sobre evaluación generativa: el modelo ilustra las dificultades de extraer etiquetas de salidas generativas mediante regex y el impacto de incluir una categoría de "salida no reconocida" en el cálculo de macro-F1.
- Pruebas de robustez de postprocesado: permite estudiar cómo responde un modelo pequeño de instrucciones cuando se le fuerza a emitir una sola palabra y qué proporción de salidas requiere limpieza.
- Base para experimentos de bajo coste computacional: al entrenar solo 1 millón de parámetros sobre un modelo de 300M, es viable en hardware modesto y sirve como punto de partida para comparar variantes como DoRA.

## Benchmarks y rendimiento

| Evaluacion | Macro-F1 |
|---|---:|
| Modelo base, conjunto de test | 0,12 (redondeado) |
| Tras LoRA, validación época 1 | 0,4979 |
| Tras LoRA, validación época 2 | 0,5026 |
| Tras LoRA, validación época 3 | 0,5003 |
| Tras LoRA, conjunto de test | 0,50 (redondeado) |

Nota: el evaluador del cuaderno incluye una cuarta categoría de "salida no reconocida" en el argumento `labels=` pasado a `sklearn.metrics.f1_score`, por lo que estos valores no son estrictamente el macro-F1 estándar de tres clases y solo deben compararse con experimentos que usen el mismo protocolo.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 300 millones de parámetros en safetensors (aproximadamente 1,2 GB en fp32), la inferencia en fp16 requeriría del orden de 0,6-1 GB de VRAM, más el overhead de activaciones y contexto.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM es suficiente; una RTX 3060, RTX 4060 o superior permitiría ejecutar el modelo con holgura.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPU dedicadas modernas e incluso en algunas integradas con suficiente memoria compartida.
- Opciones de despliegue: `transformers` con las clases personalizadas del cuaderno; no se garantiza compatibilidad directa con vLLM, llama.cpp, Ollama o TGI sin convertir los envoltorios LoRA a un formato estándar.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro-F1 (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dsmarinina/llm-course-hw3-lora | 300.605.312 (1.003.520 entrenables) | No disponible | 0,50 (protocolo propio) | No disponible | Hugging Face |
| dsmarinina/llm-course-hw3-dora | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| OuteAI/Lite-Oute-1-300M-Instruct (base) | 300M | No disponible | 0,12 (protocolo propio) | No disponible | Hugging Face |

La comparación con el proyecto DoRA del mismo autor no es controlada: ambos se entrenaron con distinto número de ejemplos, batch size y learning rate, según advierte la propia model card.

## Limitaciones y advertencias

- Es un experimento académico sobre `tweet_eval/sentiment`; no es un clasificador de sentimiento para producción.
- El macro-F1 reportado incluye una categoría extra de salida inválida, por lo que no es comparable con el macro-F1 estándar de tres clases.
- La generación puede contener texto adicional en lugar de exactamente una de las tres etiquetas, y la regex puede extraer una palabra de clase embebida en una respuesta más larga.
- Los resultados son sensibles al diseño del prompt y del postprocesador, que se mantienen fijos entre checkpoints.
- El checkpoint usa envoltorios LoRA personalizados de PyTorch, no adaptadores `peft`; `AutoModelForCausalLM.from_pretrained(repo_id)` puede no reconstruir las capas LoRA ni aplicar sus pesos automáticamente.
- El cuaderno de recarga reconstruye solo `k_proj` y `v_proj` en lugar de las cuatro proyecciones originales, y no guarda salida de evaluación de esa celda; no hay evidencia de restauración completa ni script de inferencia independiente publicado.
- No se declara licencia, lo que impide determinar las restricciones de uso comercial.
- El modelo solo soporta inglés y no se documentan sesgos específicos más allá de los heredados del modelo base y del dataset de tuits.
- Riesgo de alucinación inherente a un modelo generativo de 300M parámetros; en esta tarea se manifiesta como etiquetas inventadas o texto adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dsmarinina/llm-course-hw3-lora
- Modelo base: https://huggingface.co/OuteAI/Lite-Oute-1-300M-Instruct
- Dataset: https://huggingface.co/datasets/cardiffnlp/tweet_eval
- Proyecto DoRA del mismo autor: https://huggingface.co/dsmarinina/llm-course-hw3-dora
- Commit de subida: https://huggingface.co/dsmarinina/llm-course-hw3-lora/commit/6b98fd042e7671b92a5e2acd093d99e29bbe77f1
