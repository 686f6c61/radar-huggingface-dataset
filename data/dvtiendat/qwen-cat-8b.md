# dvtiendat/Qwen-CAT-8B

## Resumen

Qwen-CAT-8B es un conjunto de cuatro adaptadores LoRA publicados por el usuario dvtiendat sobre el modelo base Qwen/Qwen3-8B, orientados al razonamiento matemático mediante destilación auto-dirigida on-policy (OPSD, on-policy self-distillation). El repositorio no contiene pesos completos del modelo base, sino adaptadores PEFT en formato safetensors junto con el estado de entrenamiento, distribuidos en cuatro directorios correspondientes a los pasos de optimizador 25, 50, 75 y 100.

La propuesta técnica consiste en que el alumno genera completados durante el entrenamiento y un profesor los puntúa con acceso a la solución de referencia; sobre las últimas ocho capas del profesor se aplica una intervención denominada CAT con coeficiente 5.0, mientras que la asignación utility-aware quedó desactivada. CAT es una intervención exclusiva de entrenamiento y no se requiere en inferencia. El interés actual del modelo es acotado: se trata de un experimento de investigación con 100 pasos de optimización, sin métricas de benchmark publicadas y sin descargas registradas en el momento de la ficha.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-8B) con adaptadores LoRA (PEFT); rango 64, alpha 128 |
| Parámetros totales | No disponible (adaptadores LoRA sobre Qwen3-8B; el tamaño del repo es de 8.4 GB incluyendo estado de entrenamiento) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | No disponible (los adaptadores se distribuyen en safetensors sin cuantizar; la cuantización dependería del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptadores PEFT/LoRA); el modelo base no está incluido |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B, un transformer decoder-only de 8.000 millones de parámetros, y añade adaptadores LoRA de rango 64 y alpha 128. El entrenamiento emplea destilación auto-dirigida on-policy (OPSD) sobre el dataset siyanzhao/Openthoughts_math_30k_opsd: el estudiante genera completados y el profesor los puntúa con acceso a la solución de referencia. Sobre las últimas ocho capas del profesor se aplica la intervención CAT con coeficiente 5.0, con la asignación utility-aware desactivada.

La configuración de entrenamiento registrada incluye semilla 42, 100 pasos de optimizador, tamaño de lote efectivo de 32 (micro-lote 2, acumulación de gradiente 16) y una sola GPU. El repositorio publica checkpoints intermedios en los pasos 25, 50, 75 y 100, cada uno con adaptador PEFT, ficheros de tokenizador y estado de entrenamiento. No se documentan innovaciones de inferencia como decodificación especulativa ni atención lineal.

## Capacidades

- Generación de texto con foco declarado en razonamiento matemático.
- Resolución de problemas matemáticos mediante cadenas de razonamiento (el entrenamiento se realiza sobre un dataset de matemáticas con soluciones de referencia).
- Ajuste mediante adaptadores LoRA cargables con PEFT sobre el modelo base Qwen3-8B.
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado; el entrenamiento apunta a razonamiento matemático, no a flujos agénticos.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo de pensamiento, visión, audio): no disponible.

## Casos de uso

- Investigación en destilación on-policy: el repositorio permite reproducir o comparar la evolución del alumno en los pasos 25, 50, 75 y 100 para estudiar cómo la intervención CAT en las últimas ocho capas del profesor afecta al aprendizaje.
- Evaluación de adaptadores LoRA matemáticos: cargar cada checkpoint con `PeftModel.from_pretrained(..., subfolder="checkpoint-N")` y medir diferencias de precisión entre pasos sobre un conjunto de problemas matemáticos propio.
- Experimentos de ablación sobre CAT: comparar el efecto del coeficiente 5.0 y del alcance de ocho capas frente a configuraciones alternativas, dado que la asignación utility-aware está desactivada.
- Generación de soluciones matemáticas paso a paso en entornos de laboratorio: el modelo produce cadenas de razonamiento largas, adecuadas para analizar patrones de error y formato en investigación, no para producción directa.
- Base para fine-tuning posterior: al ser un adaptador PEFT ligero sobre Qwen3-8B, puede servir como punto de partida para ajustes adicionales en dominios matemáticos concretos.
- Estudio de formatos de salida: analizar la tendencia del modelo a generar soluciones largas o mal formateadas, tal como advierte la model card, para diseñar post-procesado o recompensas de formato.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que el checkpoint final se identifica por paso de entrenamiento y no por superioridad demostrada en ningún benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; depende del modelo base Qwen3-8B. Como referencia general para un modelo de 8B en bf16 se requieren aproximadamente 16 GB de VRAM, y en cuantización de 4 bits alrededor de 5-6 GB, pero estos valores no están confirmados en la información proporcionada.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; el entrenamiento se realizó en una sola GPU según la model card, sin especificar el modelo.
- Opciones de despliegue: carga mediante PEFT y Transformers (`PeftModel.from_pretrained` con `subfolder`). No se documentan opciones como vLLM, llama.cpp, Ollama o TGI para estos adaptadores.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-CAT-8B (adaptador) | LoRA sobre Qwen3-8B (8B base) | No disponible | Destilación on-policy matemática (OPSD + CAT) | Apache 2.0 | Repo HF con 0 descargas |
| Qwen3-8B (base) | 8B | No disponible en esta ficha | Modelo generalista de texto | Apache 2.0 | Modelo base oficial en HF |
| Otros adaptadores LoRA matemáticos sobre Qwen3-8B | LoRA sobre 8B | No disponible | Fine-tuning matemático | Variable | No disponible |

La comparación se limita al modelo base, ya que no se han identificado en la información proporcionada alternativas concretas de la misma categoría con datos verificables.

## Limitaciones y advertencias

- Modelo de investigación: la model card lo destina explícitamente a investigación en razonamiento matemático, no a uso en producción.
- Riesgo de alucinación y errores: puede generar soluciones largas, incorrectas o mal formateadas.
- Sin métricas de rendimiento: no hay benchmarks publicados que respalden la calidad de los checkpoints; el checkpoint final no está validado como superior.
- Estado de entrenamiento incluido: los directorios contienen ficheros de optimizador, scheduler y RNG que no son necesarios para inferencia y solo deben usarse en entornos de confianza con un stack de entrenamiento compatible.
- Modelo base no incluido: es obligatorio descargar Qwen/Qwen3-8B por separado y cargar el adaptador correspondiente.
- Idiomas y contexto: no disponibles, por lo que no se puede garantizar cobertura multilingüe ni ventanas de contexto específicas.
- Sesgos conocidos: no documentados en la información proporcionada.
- Licencia: Apache 2.0, permisiva para uso comercial, pero las limitaciones técnicas anteriores desaconsejan su uso directo en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dvtiendat/Qwen-CAT-8B
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Dataset de entrenamiento: https://huggingface.co/datasets/siyanzhao/Openthoughts_math_30k_opsd
