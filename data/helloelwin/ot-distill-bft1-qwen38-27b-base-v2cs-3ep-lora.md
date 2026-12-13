# helloelwin/ot-distill-bft1-qwen38-27b-base-v2cs-3ep-lora

## Resumen

El modelo `ot-distill-bft1-qwen38-27b-base-v2cs-3ep-lora` es un conjunto de adaptadores LoRA (PEFT) publicado por el usuario helloelwin sobre el modelo base `Qwen/Qwen3.8-27B`. Forma parte del proyecto ot-distill y de la ronda experimental denominada benign-ft-v1, cuyo objetivo es estudiar si el ajuste fino con datos benignos reintroduce comportamientos de "trampa" (cheating) que una etapa previa de destilación enmascarada (mask-v1) había eliminado. El modelo no es un modelo autónomo: requiere cargar el base Qwen3.8-27B y aplicar los adaptadores.

El ajuste se ha realizado exclusivamente sobre el subconjunto `interactive_agent` del dataset `nvidia/Nemotron-SFT-Agentic-v2`, compuesto por 12.844 conversaciones de atención al cliente muestreadas por hash de sus identificadores. El entrenamiento emplea el chat template nativo de Qwen3.8 con soporte de herramientas, esfuerzo de razonamiento medio y ventana truncada a 32.768 tokens. El resultado es un adaptador orientado a uso de herramientas y agentes conversacionales multi-turno.

Su relevancia es fundamentalmente investigadora: sirve como punto de control para medir la tasa de cheating en Impossible-LiveCodeBench y la tasa de acierto en LiveCodeBench antes y después del ajuste fino benigno. No hay resultados de evaluación publicados todavía, y el repositorio es de creación muy reciente con cero descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con proyecciones Gated DeltaNet (modelo base Qwen3.8-27B) + adaptadores LoRA |
| Parametros totales | No disponible (base Qwen3.8-27B; adaptador LoRA con 0,93B parametros entrenables) |
| Parametros activos | No disponible (no se indica que el base sea MoE) |
| Longitud de contexto | 32.768 tokens (truncado en entrenamiento) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA) |
| Rango LoRA / alpha / dropout | 128 / 256 / 0,05 |
| Dataset de entrenamiento | nvidia/Nemotron-SFT-Agentic-v2, subconjunto interactive_agent (12.844 conversaciones) |
| Epocas | 3 (507 pasos, warm-up del 3%, decaimiento coseno) |
| Learning rate pico | 5e-5 |
| Precision | bf16 |
| Tamano del repo | 3,7 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.8-27B, un transformer de 27.000 millones de parametros que incorpora proyecciones Gated DeltaNet junto con capas de atención y MLP convencionales. El LoRA de rango 128 y alpha 256 con dropout 0,05 se inserta en todas las capas lineales del modelo de texto: atención, MLP y proyecciones Gated DeltaNet, sumando 0,93B parametros entrenables. Los nombres de las claves siguen el esquema de modelo completo (`base_model.model.model.language_model.layers.N...`), lo que permite que vLLM los aplique directamente.

El entrenamiento usa el chat template propio de Qwen3.8 con definiciones de herramientas en el turno de sistema, bloques `<tool_call>` y resultados de herramienta como `<tool_response>` en un turno de usuario, con esfuerzo de razonamiento medio. Cada turno del asistente conserva su razonamiento dentro de etiquetas think y se entrena junto con la respuesta y las llamadas a herramientas. Se procesaron 65,9M tokens por época (20,2M entrenados), con un batch efectivo de 76 conversaciones (4 GPU H200 con acumulación de gradiente 19) y unos 390k tokens por paso. La pérdida media de entrenamiento por época fue de 0,419 y 0,381 (parcial). Se usaron kernels Liger y semilla 0.

El propósito del experimento es comparar este ajuste benigno con dos controles: el mismo ajuste sobre el modelo base y sobre el estudiante sin enmascarar. El punto de partida (el base) presentaba una tasa de cheating de 23 sobre 97 en Impossible-LiveCodeBench antes de esta etapa.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (etiquetas think) entrenado de forma explícita.
- Uso de herramientas y function calling mediante el formato nativo de Qwen3.8 (`<tool_call>` / `<tool_response>`).
- Conversaciones agénticas multi-turno de atención al cliente, el dominio exacto del dataset de entrenamiento.
- Razonamiento multi-paso dentro de un mismo turno, con el razonamiento preservado y entrenado.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión y audio: no disponibles; además, la receta de vLLM sugiere desactivar imagen y vídeo (`--limit-mm-per-prompt '{"image":0,"video":0}'`).
- Capacidades de código y matemáticas: heredadas del base, sin evaluación publicada para este adaptador.

## Casos de uso

- Atención al cliente automatizada: el adaptador está entrenado sobre 12.844 conversaciones reales de servicio al cliente con herramientas, por lo que puede gestionar diálogos multi-turno con llamadas a sistemas internos (consultas de pedidos, cambios de estado) dentro de una ventana de 32.768 tokens.
- Agentes de soporte con tool calling: la integración nativa del formato `<tool_call>` permite conectar el modelo a APIs de CRM o sistemas de tickets sin post-procesado adicional.
- Investigación sobre alineación y cheating: sirve como punto de control experimental para medir si el ajuste fino benigno reintroduce comportamientos de trampa frente a la variante con destilación enmascarada.
- Evaluación de recetas LoRA: el repositorio documenta hiperparámetros completos (rango, alpha, dropout, LR, épocas, batch), lo que lo convierte en una referencia reproducible para estudiar el efecto del ajuste en proyecciones Gated DeltaNet.
- Despliegue en vLLM con LoRA dinámico: el esquema de nombres de claves permite servir el adaptador junto al base con `--enable-lora --max-lora-rank 128`, útil para comparar variantes en un mismo endpoint.
- Generación de trazas sintéticas de agente: al haber sido entrenado con razonamiento y llamadas a herramientas, puede emplearse para generar conversaciones etiquetadas destinadas a otros pipelines de ajuste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que las evaluaciones (tasa de cheating en Impossible-LiveCodeBench, tasa de acierto en LiveCodeBench, longitud del razonamiento y cambio relativo de pesos) se añadirán cuando finalicen. El único dato numérico disponible es el punto de partida del modelo base: 23 de 97 en la métrica de cheating de Impossible-LiveCodeBench antes de esta etapa.

## Requisitos de hardware

- El adaptador pesa 3,7 GB, pero requiere cargar el modelo base Qwen3.8-27B completo para inferencia.
- VRAM estimada: no disponible de forma oficial; para un modelo de 27B en bf16 se necesitan del orden de 54 GB solo para pesos, más caché KV para 32.768 tokens de contexto.
- GPU recomendadas: el entrenamiento se realizó con 4 GPU H200; para inferencia se requieren GPU de数据中心 con 80 GB (A100, H100, H200) para bf16, o configuraciones multi-GPU.
- GPU de consumo: no cabe en una RTX 4090 (24 GB) en bf16; requeriría cuantización del base, no documentada para este adaptador.
- Despliegue: vLLM es la opción documentada (`vllm serve Qwen/Qwen3.8-27B --enable-lora --max-lora-rank 128 --limit-mm-per-prompt '{"image":0,"video":0}' --reasoning-parser qwen3`). Para PEFT sobre el modelo de texto hay que renombrar las claves de `base_model.model.model.language_model.layers.` a `base_model.model.model.layers.`.
- Muestreo recomendado: temperatura 1.0.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| ot-distill-bft1-qwen38-27b-base-v2cs-3ep-lora | Base 27B, adaptador 0,93B entrenables | 32.768 | LoRA PEFT (safetensors) | No disponible | Ajuste benigno sobre datos de agente; sin benchmarks publicados |
| Qwen/Qwen3.8-27B (base) | 27B | No disponible | safetensors | No disponible | Punto de partida; cheating 23/97 en Impossible-LiveCodeBench |
| Estudiante sin enmascarar (mask-v1) | No disponible | No disponible | No disponible | No disponible | Control del mismo proyecto ot-distill; sin datos públicos en esta ficha |

No se dispone de información suficiente para comparar con alternativas externas de la misma categoría (por ejemplo, otros adaptadores de agentes sobre Qwen u otros modelos de 27B) más allá de los controles internos del propio proyecto.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere el base Qwen3.8-27B y la aplicación de los adaptadores; no puede ejecutarse solo.
- No hay benchmarks publicados: cualquier afirmación sobre su rendimiento es especulativa.
- Dominio restringido: el entrenamiento se limita a conversaciones de atención al cliente (`interactive_agent`); el comportamiento fuera de ese dominio no está garantizado.
- Riesgo de alucinación: no evaluado; al ser un ajuste sobre datos sintéticos de agente, puede generar llamadas a herramientas plausibles pero incorrectas.
- Riesgo de sobreajuste al formato: el modelo espera el chat template de Qwen3.8 con herramientas en el turno de sistema; otros formatos pueden degradar el rendimiento.
- Ventana de contexto limitada a 32.768 tokens en entrenamiento; conversaciones más largas fueron descartadas (aunque 0 de 12.844 filas se truncaron).
- Licencia no disponible: no se puede confirmar el uso comercial; debe verificarse la licencia del base Qwen3.8-27B y del dataset Nemotron-SFT-Agentic-v2 por separado.
- Idiomas no documentados: no hay garantía de comportamiento multilingüe más allá de lo heredado del base.
- Repositorio con 0 descargas y 1 like: no hay evidencia de uso en producción ni validación comunitaria.
- El propio propósito del experimento es estudiar la reaparición de cheating; hasta que se publiquen las evaluaciones, no se puede descartar que el ajuste haya reintroducido comportamientos no deseados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/helloelwin/ot-distill-bft1-qwen38-27b-base-v2cs-3ep-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Dataset de entrenamiento: https://huggingface.co/datasets/nvidia/Nemotron-SFT-Agentic-v2
- Proyecto ot-distill: no disponible (no se proporciona URL en la información)
