# ashutoshnagaria/qwen3.5-4b-banking77-lora

## Resumen

`ashutoshnagaria/qwen3.5-4b-banking77-lora` es un adaptador LoRA sobre el modelo base `unsloth/Qwen3.5-4B` que resuelve una tarea concreta: clasificar mensajes breves de soporte bancario en inglés en una de las 77 intenciones del conjunto de datos Banking77. Lo publica el usuario Ashutosh Nagaria como proyecto de aprendizaje, no como modelo listo para producción.

El adaptador añade muy pocos pesos entrenables (0,67 % del total) y se distribuye en formato PEFT/safetensors con un tamaño de repositorio de 0,1 GB, lo que permite aplicarlo sobre el modelo base sin duplicar sus pesos. La relevancia práctica está en que demuestra que un ajuste LoRA de rango 16 entrenado en una sola GPU T4 de Colab en unos 40 minutos eleva la precisión de clasificación del 67,9 % del Qwen3.5 4B sin entrenar al 93,7 % en el test de Banking77.

Es un caso útil para desarrolladores que quieran evaluar el coste y el rendimiento de adaptar un LLM pequeño a una tarea de clasificación de intenciones en un dominio acotado, y como referencia reproducible de un pipeline Unsloth + PEFT + TRL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre un modelo base transformer Qwen3.5 4B; el LoRA tiene rango 16, alpha 16 y dropout 0 |
| Parametros totales | No disponible de forma explícita; el adaptador entrena el 0,67 % de los pesos del modelo base de 4B (tamaño del repo: 0,1 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explícita; el ejemplo de uso configura `max_seq_length=2048` |
| Tipos de cuantizacion | No disponible en la ficha; el ejemplo carga en `float16` (`load_in_4bit=False`) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y alpha 16, sin dropout, montado sobre `unsloth/Qwen3.5-4B`. El adaptador no modifica el tokenizador ni la arquitectura del modelo base: se añaden matrices de bajo rango en capas seleccionadas, de forma que solo el 0,67 % de los pesos es entrenable. La inferencia se hace cargando el modelo base con `FastLanguageModel` de Unsloth y luego el adaptador con `PeftModel.from_pretrained`.

El entrenamiento usó el conjunto `PolyAI/banking77`: 9.503 ejemplos de entrenamiento y 500 de validación, 2 épocas y 594 pasos, con tasa de aprendizaje 2e-4, 50 pasos de warm-up, batch de 16 con acumulación de gradientes de 2. Se ejecutó en una NVIDIA T4 (nivel gratuito de Google Colab) durante unos 40 minutos, con Unsloth 2026.12.19, transformers 5.18.0 y TRL 1.15.0. La tarea se plantea como generación con plantilla de chat: se pide al modelo que responda únicamente con el nombre de la categoría, con `enable_thinking=False`, y se decodifica hasta 20 tokens nuevos con `do_sample=False`. No se documenta RLHF ni DPO.

## Capacidades

- Clasificación de intenciones en inglés sobre mensajes cortos de soporte bancario, con un espacio cerrado de 77 etiquetas de Banking77.
- Salida en formato de nombre de categoría como texto, decodificable a etiqueta tras limpiar la respuesta.
- Generación condicionada mediante plantilla de chat del modelo base, con modo de razonamiento desactivado en el ejemplo (`enable_thinking=False`).
- No hay evidencia documentada de tool calling, function calling, agentes, razonamiento multietapa, visión, audio ni capacidades multilingües en este adaptador.
- El adaptador no está entrenado para rechazar mensajes fuera de dominio ni para responder "ninguna de estas".

## Casos de uso

- Enrutado de tickets de soporte bancario: el adaptador convierte mensajes como "Is there a way to reset my passcode?" en una etiqueta de intención, lo que permite dirigir cada ticket al equipo o flujo correcto; la precisión reportada del 93,7 % en el test hace viable usarlo como primer nivel de triaje con revisión humana posterior.
- Clasificación previa a un sistema de respuestas: la etiqueta de intención puede alimentar una base de respuestas predefinidas o un árbol de decisión, sin necesidad de un LLM generador en cada turno.
- Automatización de etiquetado y análisis de encuestas o correos de clientes: al tratar cada mensaje de forma independiente y con `do_sample=False`, la salida es determinista y reproducible para grandes volúmenes.
- Prototipado rápido de clasificadores específicos: el adaptador se integra con Unsloth y PEFT en un script de pocas líneas, lo que permite tener un clasificador funcional en minutos en una T4 o en una GPU de consumo.
- Evaluación comparativa de métodos: sirve como caso reproducible para comparar un LLM ajustado con LoRA frente a un enfoque clásico TF-IDF + regresión logística (89,4 % en el mismo test) y frente al modelo base sin ajustar (67,9 %).
- Enseñanza y experimentación con ajuste fino: el entrenamiento completo en Colab gratuito y el desglose de hiperparámetros lo hacen útil como referencia didáctica para entender LoRA, PEFT y TRL en una tarea cerrada.
- Verificación de calidad en pipelines de datos: puede usarse para auditar etiquetas existentes detectando discrepancias entre la etiqueta anotada y la predicha, siempre que se añada un umbral o una revisión manual por las limitaciones de confianza del modelo.

## Benchmarks y rendimiento

Datos publicados en la model card sobre las 3.080 muestras de test de Banking77:

| Método | Precisión |
|---|---|
| TF-IDF + regresión logística | 89,4 % |
| Qwen3.5 4B sin entrenar | 67,9 % |
| Qwen3.5 4B con este adaptador LoRA | 93,7 % (2.886 aciertos) |
| BERT (Casanueva et al., 2020, citado) | 93,66 % |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- El adaptador pesa 0,1 GB; el requisito real lo marca el modelo base `unsloth/Qwen3.5-4B`, que debe cargarse además del adaptador.
- El ejemplo de uso se ejecutó en una NVIDIA T4 con `dtype=torch.float16` y `load_in_4bit=False`, lo que exige VRAM en el rango de una GPU de 16 GB como mínimo para el modelo base en fp16 junto con la activación de inferencia; no se detalla un pico de memoria medido.
- GPUs recomendadas: el autor solo documenta NVIDIA T4 (Colab). Por tamaño de modelo, también son razonables GPUs de 24 GB o más (RTX 3090, RTX 4090, A10, L4, A100, H100), aunque no hay mediciones publicadas en ellas.
- Cabe en GPU de consumo si se cuantifica a 4 bits, pero la model card no aporta cifras de memoria ni configuraciones cuantizadas verificadas.
- Opciones de despliegue: Unsloth (`FastLanguageModel`) y PEFT (`PeftModel.from_pretrained`) para cargar el adaptador; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La generación de ejemplo está limitada a `max_new_tokens=20` y `do_sample=False`, pero no se reportan tiempos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en Banking77 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5 4B + este LoRA | 4B base + LoRA r=16 | No disponible (ejemplo a 2048) | 93,7 % (test) | Apache 2.0 | Hugging Face, repo PEFT |
| Qwen3.5 4B sin ajustar | 4B | No disponible | 67,9 % (test) | Apache 2.0 | Hugging Face (Unsloth) |
| BERT (Casanueva et al., 2020) | Menor que 4B, cifra exacta no disponible aquí | No disponible | 93,66 % (citado por el autor) | No disponible en la información proporcionada | Citation en el paper de Banking77 |
| TF-IDF + regresión logística | No aplica (modelo lineal) | No aplica | 89,4 % (test) | No disponible en la información proporcionada | Implementación propia del autor |

El adaptador iguala en la práctica a BERT en precisión para esta tarea, pero con el coste de inferencia de un modelo de 4B y sin la madurez ni el tamaño reducido de un clasificador especializado.

## Limitaciones y advertencias

- Solo inglés; no se ha probado con otros idiomas, mensajes largos ni errores tipográficos.
- No se entrenó para devolver "ninguna de estas": ante mensajes ajenos al dominio bancario o de intención desconocida, el modelo producirá igualmente alguna de las 77 etiquetas.
- Las 77 categorías son las de Banking77; cualquier nueva intención requiere reentrenar el adaptador o posprocesar las salidas.
- El conjunto de test de Banking77 es público y puede haber estado presente en el preentrenamiento del modelo base, lo que puede inflar la precisión reportada.
- Resultado de un único entrenamiento, sin repeticiones ni intervalos de confianza.
- El autor declara explícitamente que es un proyecto de aprendizaje y no un modelo de producción.
- La licencia Apache 2.0 se aplica al adaptador; conviene verificar también la del modelo base y la del conjunto de datos Banking77, que la model card atribuye a PolyAI con licencia CC BY 4.0.
- Riesgo de alucinación en etiquetas: al ser una salida abierta de texto libre, la respuesta puede contener variaciones del nombre de la categoría que habrá que normalizar antes de usarla en un pipeline.
- No hay garantías de compatibilidad con servidores de inferencia estándar (vLLM, TGI, Ollama) documentadas por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ashutoshnagaria/qwen3.5-4b-banking77-lora
- Código y write-up: https://github.com/Ashutosh-nagaria/banking-intent-finetune
- Conjunto de datos Banking77 (PolyAI): https://github.com/PolyAI-LDN/task-specific-datasets
- Modelo base en Hugging Face: https://huggingface.co/unsloth/Qwen3.5-4B
