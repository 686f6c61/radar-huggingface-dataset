# lmliheng/gpt2-124M-base

## Resumen

GPT-2 124M base es un modelo de lenguaje de tipo decoder-only entrenado desde cero por el usuario lmliheng sobre el subconjunto `sample-10BT` del dataset FineWeb-Edu, siguiendo el bucle de entrenamiento estilo nanoGPT. No se emplearon pesos preentrenados: es un artefacto de investigación y aprendizaje que reproduce la arquitectura GPT-2 clásica (12 capas, 768 dimensiones ocultas, 12 cabezas de atención, longitud de secuencia 1024) con un vocabulario BPE de GPT-2 ampliado a 50.304 entradas por relleno a múltiplo de 128.

El modelo resuelve la tarea de modelado de lenguaje autorregresivo en inglés: generación de texto y continuación de contexto. No está ajustado por instrucciones, no incorpora RLHF ni DPO, y no dispone de plantilla de chat. Su relevancia es fundamentalmente educativa y de referencia: permite estudiar el pipeline completo de entrenamiento (tokenización, DDP, `torch.compile`, precisión mixta bf16 con pesos maestros en fp32) con un coste computacional modesto (4 GPU, unas 3 horas teóricas a 45% de MFU).

El checkpoint declara 163.109.376 parámetros en safetensors, frente a los 124.475.904 que indica la model card; la diferencia se explica porque el fichero almacena `lm_head.weight` y `transformer.wte.weight` como dos tensores idénticos (weight tying), el mismo layout que los checkpoints oficiales de GPT-2. El repositorio ocupa 0,7 GB y la licencia se declara como "other", quedando el uso aguas abajo sujeto a los términos del dataset FineWeb-Edu (ODC-By 1.0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-2), pre-LayerNorm, GELU(tanh), posiciones absolutas aprendidas |
| Parametros totales | 124.475.904 (163.109.376 en safetensors por weight tying de `lm_head` y `wte`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (longitud de secuencia de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | en (solo texto web en inglés) |
| Licencia | other (uso aguas abajo sujeto a los términos de FineWeb-Edu, ODC-By 1.0) |
| Formato de pesos | safetensors (compatible con transformers) |

## Arquitectura y entrenamiento

Arquitectura transformer decoder-only idéntica a GPT-2 small: 12 capas, 768 dimensiones ocultas, 12 cabezas de atención, pre-LayerNorm, activación GELU(tanh), embeddings posicionales absolutos aprendidos (sin RoPE) y weight tying entre la matriz de embeddings y la cabeza de lenguaje. El vocabulario es BPE de GPT-2 con 50.257 tokens reales, rellenado hasta 50.304 para alinear a múltiplo de 128.

El entrenamiento se realizó desde cero sobre FineWeb-Edu `sample-10BT`, aproximadamente 10.000 millones de tokens en inglés, con AdamW (β = 0,9/0,95, weight decay 0,1, implementación fused), precisión mixta bf16 con pesos maestros en fp32, batch efectivo de 524.288 tokens por paso (16 × 1024 × 4 GPU × 8 pasos de acumulación) y un schedule de learning rate con pico 6e-4, 700 pasos de warmup y decaimiento coseno hasta 6e-5. El cómputo total fue de 19.000 pasos en 4 GPU, unas 3 horas teóricas a 45% de MFU según medición del autor. El código de entrenamiento es una implementación manual de DDP con `torch.compile` disponible en el repositorio `lmliheng/algorithm` (directorio `python/text_model/`). No hay fases de RLHF, DPO ni ajuste por instrucciones.

## Capacidades

- Generación de texto autorregresiva y continuación de contexto en inglés: el modelo completa prompts y produce prosa coherente a corto plazo.
- Modelado de lenguaje puro: útil para calcular perplejidad y pérdida de entropía cruzada sobre texto inglés.
- Sin soporte de tool calling ni function calling: no se ha entrenado con formato de herramientas ni plantillas de función.
- Sin capacidades de agente ni razonamiento multi-paso: no dispone de modo thinking ni de etiquetas think.
- Sin capacidades de visión, audio ni multimodalidad.
- Multilingüe limitado: entrenado solo con texto web en inglés; el autor advierte explícitamente que no responde preguntas en chino.
- Sin ajuste de seguridad ni de alineación: no rechaza contenido ni sigue instrucciones de sistema.

## Casos de uso

- Estudio y reproducción de pipelines de entrenamiento: sirve como referencia ejecutable de un GPT-2 entrenado desde cero con DDP y `torch.compile`, útil para docencia y para validar implementaciones propias comparando la pérdida final (3,16 de batch media, 3,12 en held-out).
- Generación de texto creativo de longitud corta: continuación de relatos, titulares o párrafos descriptivos en inglés donde la coherencia requerida no supere unas pocas frases, aprovechando la ventana de 1024 tokens.
- Baseline de investigación en modelado de lenguaje: punto de comparación de perplejidad (22,7 sobre prosa inglesa limpia) para experimentos con datasets o schedules alternativos.
- Aumento de datos sintéticos en inglés: generación de texto de relleno o variaciones léxicas para tareas de clasificación o recuperación, con revisión humana posterior.
- Pruebas de infraestructura de inferencia: modelo pequeño (0,7 GB en fp32) para validar despliegues con transformers, TGI o endpoints compatibles antes de pasar a modelos mayores.
- Experimentos de destilación o ajuste fino supervisado: al ser un checkpoint base limpio, es un punto de partida adecuado para estudiar SFT sobre tareas acotadas en inglés.
- Evaluación de robustez y alucinación en modelos pequeños: permite medir deriva temática y repetición en generaciones largas como caso de estudio de fallos conocidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor solo reporta métricas de entrenamiento y evaluación de pérdida:

| Metrica | Valor |
|---|---|
| Pérdida final de entrenamiento (media de batch) | 3,16 |
| Pérdida en held-out sobre prosa inglesa limpia | 3,12 |
| Perplejidad sobre la misma muestra | 22,7 |

Las pérdidas se midieron con el objetivo de entrenamiento (next-token, desplazado una posición) sobre texto no presente en los shards de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,65 GB de pesos más activaciones y caché KV; en la práctica cabe en cualquier GPU con 2 GB o más.
- VRAM estimada en bf16/fp16: alrededor de 0,33 GB de pesos; cuantizaciones de 8 y 4 bits reducirían aún más el requisito, aunque el autor no publica versiones cuantizadas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; para entrenamiento o ajuste fino se usaron 4 GPU en un nodo, sin especificar el modelo exacto.
- Cabe holgadamente en GPU consumer e incluso en CPU para inferencia de baja concurrencia.
- Opciones de despliegue: transformers (referencia del autor), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible` en el repo), y conversión a GGUF para llama.cpp u Ollama si se genera manualmente, ya que no se publican ficheros GGUF.
- Latencia y throughput: no disponibles; el autor no reporta mediciones de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lmliheng/gpt2-124M-base | 124,5 M | 1024 | Desde cero, FineWeb-Edu 10B tokens | other (sujeta a ODC-By 1.0) | Hugging Face, 0 descargas |
| GPT-2 small oficial (OpenAI) | 124 M | 1024 | WebText, preentrenado | MIT | Ampliamente disponible |
| GPT-2 medium oficial (OpenAI) | 355 M | 1024 | WebText, preentrenado | MIT | Ampliamente disponible |
| Modelos nanoGPT de referencia | ~124 M | 1024 | Distintos datasets (p. ej. Shakespeare) | Variable según autor | Hugging Face / GitHub |

Frente a GPT-2 small oficial, este checkpoint comparte arquitectura y tamaño pero difiere en datos (FineWeb-Edu filtrado por calidad frente a WebText) y en licencia (más restrictiva por la herencia del dataset). No se dispone de benchmarks comparativos publicados que permitan afirmar superioridad o inferioridad en tareas downstream.

## Limitaciones y advertencias

- No sigue instrucciones ni mantiene formato de chat: es un modelo base, no un asistente.
- Sin ajuste de seguridad: puede generar contenido sesgado, ofensivo o inapropiado presente en texto web.
- Riesgo alto de alucinación y de afirmaciones factualmente incorrectas, especialmente en generaciones largas.
- Repetición y deriva temática documentadas por el autor en generaciones extensas.
- Ventana de contexto limitada a 1024 tokens; no soporta conversaciones multi-turno largas ni documentos extensos.
- Solo inglés: el autor advierte que no responde en otros idiomas, incluido el chino.
- Licencia "other": el uso comercial queda condicionado a los términos de FineWeb-Edu (ODC-By 1.0), que exigen atribución; conviene revisar la compatibilidad antes de integrarlo en productos.
- Artefacto de investigación: el propio autor lo describe como no apto para producción.
- Discrepancia entre los parámetros declarados en la model card (124,5 M) y los del safetensors (163,1 M) por weight tying; tenerlo en cuenta al calcular presupuestos de memoria.
- Sin datos publicados de benchmarks, latencia ni cuantizaciones oficiales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lmliheng/gpt2-124M-base
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Código de entrenamiento: https://github.com/lmliheng/algorithm (directorio `python/text_model/`)
