# kaushik-harsh-99/Svera2-2B

## Resumen
Svera 2 (2B) es un juez multimodal de una sola pasada desarrollado por el usuario kaushik-harsh-99 sobre el backbone LiquidAI/d1-2B. Su propósito es evaluar salidas de sistemas RAG y respuestas multimodal (imagen-texto) puntuando 25 comprobaciones de calidad simultáneamente en un único forward pass y sin generar tokens, lo que rebaja el coste declarado a 32 dólares por millón de evaluaciones. Se distribuye como modelo fusionado (SFT + RL, step 680) en la raíz del repositorio y como adaptador LoRA independiente en el directorio `adapter/`.

El modelo está orientado a tareas de scoring y decisión (reward model, rubric scoring, faithfulness, visual grounding y calibración) más que a generación conversacional libre. Frente a jueces open-weight de 7B a 72B y a APIs propietarias como GPT-4o, el autor reporta una precisión media del 64,41% en cinco benchmarks multimodales. Convive con un hermano menor de 490M, también publicado por el mismo autor bajo licencia Apache 2.0.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (backbone LiquidAI/d1-2B; el tag del repo indica `lfm3_vl` y pipeline `image-text-to-text`) |
| Parámetros totales | 2B (según denominación del autor y del modelo base; recuento de parámetros sin verificar) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF Q3–Q8 (repositorio GGUF separado; rango de 1,21–2,07 GiB incluyendo `mmproj`) |
| Idiomas soportados | No disponible |
| Licencia | LFM Open License v1.0 (`license: other`) |
| Formato de pesos | safetensors (repo en transformers, con `custom_code`) |

## Arquitectura y entrenamiento
El modelo hereda el backbone LiquidAI/d1-2B y se presenta como una familia de jueces multimodales compactos (2B y 490M) diseñados para scoring de una sola pasada: producen 25 evaluaciones de calidad simultáneas con cero tokens generados. La variante distribuida aquí corresponde al paso 680 de un proceso combinado de SFT y RL, tal como indica el autor en la model card.

El ajuste se realizó sobre el dataset `kaushik-harsh-99/RAG-Eval-Decision-FineTuning-v2`, orientado a decisiones de evaluación de RAG. El repositorio incluye además un adaptador LoRA independiente. Las probabilidades sin calibrar son el comportamiento por defecto (`calibrated=False`). No se han publicado detalles sobre composición exacta del dataset de entrenamiento, número de tokens ni técnicas concretas de RL más allá de la mención genérica a SFT y RL.

## Capacidades
- Evaluación multimodal de salidas RAG: puntuación de faithfulness, grounding visual y relevancia de respuestas con imágenes o texto.
- Scoring multi-rúbrica en una sola pasada (25 comprobaciones de calidad por inferencia) sin generar tokens.
- Modelo de recompensa (reward model) y juez de outputs de otros modelos, con umbral por defecto de 0,5.
- Calibración de probabilidades y modo calibrado opcional.
- Inferencia multimodal imagen-texto (pipeline `image-text-to-text`).
- Capacidades de feature-extraction y compatibilidad con pipelines RAG.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso ni agentes; la orientación es de decisión y evaluación.
- Idiomas soportados: no disponibles.

## Casos de uso
- Evaluación automática de pipelines RAG en producción: el modelo puntúa faithfulness y grounding de respuestas con contexto recuperado en un único forward pass, lo que elimina el coste de generación y permite ejecutar millones de evaluaciones por lote.
- Filtrado y enrutado de respuestas en atención al cliente multimodal: juzga respuestas que incluyen imágenes (capturas, productos) y decide si pasan al canal de salida o requieren revisión humana.
- Control de calidad en pipelines CI/CD de aplicaciones LLM: procesa salidas de modelos generativos y asigna scores por rúbrica, sirviendo como gate de despliegue.
- Juez de recompensa en entrenamiento RLHF/DPO multimodal: el modelo puede puntuar pares imagen-texto y alimentar bucles de ajuste con un coste por evaluación mucho menor que APIs cerradas.
- Validación de datos en datasets multimodales sintéticos: puntúa calidad y coherencia visual-textual de muestras antes de incorporarlas a entrenamientos.
- Auditoría de alucinaciones con imágenes: comprobación de que las citas visuales y documentos recuperados son consistentes con la respuesta emitida, usando las comprobaciones de faithfulness y rubric scoring.
- Como primera línea de moderación de calidad en producción: los 2B sirven como juez siempre activo y escalan a modelos frontier (GPT-5, Gemini-2.5) solo los ítems inciertos.

## Benchmarks y rendimiento
Resultados publicados por el autor en la model card:

| Benchmark | Svera 2 (2B) | Svera 2 (490M) | GPT-4o | Qwen2.5-VL-72B | Qwen2.5-VL-7B |
|---|---:|---:|---:|---:|---:|
| VL-RewardBench (Acc) | 75,06 | 69,77 | 65,8 | 62,3 | 58,2 |
| MMRB v1 (Acc) | 76,59 | pendiente (parcial 60,04%) | 72,0 | 63,5 | 56,0 |
| MMRB2 (Reas.) | 61,97 | 56,02 | 51,9 | 50,0 | 47,5 |
| Multi-Crit (OE Avg) | 51,93 | 53,40 | 69,6 | 63,8 | 54,4 |
| Omni-RB (TI2T) | 56,51 | 51,86 | 61,7 | 61,2 | 53,0 |
| Media ponderada (5/5) | 64,41 | 57,76 (4/4) | 64,20 | 60,16 | 53,82 |

Datos de stress test publicados por el autor para Svera 2 (2B) en step 680 y umbral 0,5:
- Resistencia a inyección de prompt: 98,3% de veredictos correctos permanecen correctos (1 de 59 cambian).
- Robustez ante documentos distractores irrelevantes: 95,0% de veredictos sin cambios y 89,0% de scores dentro de ±5 puntos (desviación media 2,8 puntos).
- Frente a frontier: el modelo queda por detrás de GPT-5 (73,47% en 3/5 columnas), Gemini-2.5-Pro y Gemini-2.5-Flash en los subconjuntos reportados.

## Requisitos de hardware
- VRAM estimada para inferencia: orientativo según cuantización, entre unos 1,2 y 2,1 GiB para GGUF Q3–Q8 incluyendo `mmproj`; en FP16/BF16 el repositorio pesa 4,1 GB, requiriendo aproximadamente 5–6 GiB de VRAM. Los tamaños son estimativos, no verificados contra el recuento de parámetros.
- GPU recomendadas: cualquier GPU consumer reciente (RTX 3060 12 GB, RTX 4070, RTX 4090) puede ejecutar el modelo en cuantizaciones Q3–Q8; para FP16 se requiere al menos una GPU de 8 GB. En entornos de servidor, A100/H100 son suficientes pero sobredimensionadas para este tamaño.
- Cabe en GPU consumer: sí, en la mayoría de GPUs con 4 GB o más en GGUF Q3/Q4.
- Opciones de despliegue: transformers con `trust_remote_code` (el repo incluye `custom_code`); llama.cpp/Ollama a través del repositorio GGUF separado; se desconoce soporte explícito en vLLM y TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares
| Modelo | Parámetros | Backbone | Licencia | Acc media multimodal (5/5) | Disponibilidad |
|---|---:|---|---|---:|---|
| Svera 2 (2B) | 2B | LiquidAI/d1-2B | LFM Open v1.0 | 64,41 | Hugging Face + GGUF |
| Svera 2 (490M) | 490M | qvac/VisionPsy2-490M | Apache 2.0 | 57,76 (4/4) | Hugging Face + GGUF |
| Qwen2.5-VL-7B | 7B | Qwen2.5-VL | Apache 2.0 (según modelo estándar Qwen) | 53,82 | Hugging Face |
| Qwen2.5-VL-72B | 72B | Qwen2.5-VL | Apache 2.0 (según modelo estándar Qwen) | 60,16 | Hugging Face |
| GPT-4o | no disponible | propietario | propietario | 64,20 | API |

Nota: los datos comparativos provienen únicamente de la model card del autor. Los valores de licencia de Qwen2.5-VL no están en la información proporcionada; se indica como referencia general.

## Limitaciones y advertencias
- El autor reconoce que el modelo queda por detrás de GPT-5, Gemini-2.5-Pro y Gemini-2.5-Flash en sus subconjuntos reportados; está pensado como primera línea de evaluación con escalado a modelos frontier.
- El repositorio no tiene descargas ni likes registrados a fecha de la ficha; no existe evidencia pública de validación independiente.
- La licencia es LFM Open License v1.0 con restricción potencial para uso comercial; el autor la etiqueta como `other`. Conviene revisar `LICENSE` antes de uso en producción.
- No hay información sobre idiomas soportados; no está documentado el rendimiento multilingüe.
- La calibración de probabilidades no está activada por defecto (`calibrated=False`); los scores sin calibrar pueden no ser directamente comparables entre dominios.
- Riesgo de alucinación del propio juez no cuantificado; los stress tests reportados cubren prompt-injection y distractores, pero no todos los modos de fallo posibles.
- El modelo no está diseñado para generación abierta ni diálogo multi-turno; su uso previsto es scoring y decisión.
- El repositorio usa `custom_code` (carga con `trust_remote_code`), lo que implica revisión de código antes de ejecutar en entornos aislados.
- El recuento de parámetros de 2B no está verificado y no debe usarse para inferir tamaño de pesos o VRAM con precisión.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/kaushik-harsh-99/Svera2-2B
- Repositorio GGUF: https://huggingface.co/kaushik-harsh-99/Svera2-2B-GGUF
- Modelo hermano 490M: https://huggingface.co/kaushik-harsh-99/Svera2-490M
- Modelo base: https://huggingface.co/LiquidAI/d1-2B
- Dataset de fine-tuning: https://huggingface.co/datasets/kaushik-harsh-99/RAG-Eval-Decision-FineTuning-v2
- Papers referenciados: arxiv:2511.21662, arxiv:2510.23451, arxiv:2512.16899 (enlaces a arXiv conocidos)
