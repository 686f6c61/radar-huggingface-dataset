# KitsuVp/NeoLLM-Instruct-DPO

## Resumen

NeoLLM-Instruct-DPO es un checkpoint experimental de ajuste por preferencias (DPO, Direct Preference Optimization) sobre NeoLLM-Instruct, un modelo de lenguaje causal de 85,2 millones de parámetros desarrollado por el usuario independiente KitsuVp. Se trata de un modelo de investigación de escala muy reducida, orientado a validar una metodología de entrenamiento más que a competir en capacidades con modelos de producción. El modelo parte de NeoLLM-Instruct y aplica una combinación de DPO sigmoide (beta 0,1) con un anclaje SFT sobre la respuesta preferida, sobre un subconjunto acotado de 400 pares de preferencia bilingües inglés/español.

La relevancia del checkpoint es metodológica: documenta con detalle inusual la procedencia de pesos (hashes SHA-256 del modelo base, la referencia congelada y los pesos liberados), la composición exacta del dataset de entrenamiento y el tratamiento de las pérdidas auxiliares durante el DPO. El autor reconoce explícitamente que el resultado es un piloto: la mejora en márgenes de preferencia se observó en los pares españoles de validación, el resultado en inglés quedó cerca de la línea base de referencia, y ninguno de los checkpoints acertó las 20 respuestas restringidas de su sonda de generación.

Por tanto, nos encontramos ante un artefacto de investigación reproducible, con licencia Apache 2.0, pesos en safetensors y soporte para inglés y español, cuyas capacidades generativas reales son muy limitadas por su tamaño. Es adecuado para estudiar dinámicas de DPO, despliegue en hardware muy modesto y experimentación educativa, no para aplicaciones en producción que requieran razonamiento fiable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (causal-lm) con cabecera de copia (Copy-Paste) y pérdidas auxiliares propias (MiLe, μ-loss, NITP, TWEO, MEAP) |
| Parametros totales | 85.156.600 (85,2 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de 512 tokens con stride 256 en ventanas deslizantes; longitud de contexto nativa no especificada |
| Tipos de cuantizacion | no disponible (el autor indica que puede cargarse en BF16 para inferencia) |
| Idiomas soportados | Inglés (en) y español (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers, requiere `trust_remote_code` por `custom_code`) |

## Arquitectura y entrenamiento

El modelo es un transformer causal de 85,2 M de parámetros que hereda de NeoLLM-Instruct una arquitectura con innovaciones propias documentadas en la model card del SFT: una cabecera de copia denominada Copy-Paste que permite copiar tokens del contexto mediante una distribución aumentada con puntero sobre el vocabulario completo, y varias pérdidas auxiliares (MiLe con reponderación por entropía, μ-loss como penalización de la media de la matriz de salida, NITP de predicción de estados superficiales, TWEO de penalización de outliers de activación y MEAP). El entrenamiento DPO se realizó con DPO sigmoide de beta 0,1, tasa de aprendizaje 5e-7, un par por paso de optimizador y pesos maestros en FP32 con autocast BF16 y AdamW fusionado.

El conjunto de entrenamiento consta de 400 pares de preferencia extraídos de un pool de 8.844: 196 prompts en inglés y 204 en español. La composición es de 179 pares de UltraFeedback (argilla/ultrafeedback-binarized-preferences-cleaned), 186 del split español de multilingual Orca DPO y 35 pares sintéticos bilingües curados para corregir eco de prompt, repetición, formato y copia solicitada. La puntuación de política y referencia usa log-probabilidades de secuencia limpias y sin ponderar, sumadas hasta EOS, con Copy-Paste activo y dropout desactivado en ambos modelos. Además del término DPO, se aplica un objetivo supervisado separado sobre la completación preferida con peso 0,1, que conserva las pérdidas auxiliares mencionadas. Los ejemplos largos pueden abarcar ventanas deslizantes de longitud 512 con stride 256, lo que limita su contexto izquierdo.

## Capacidades

- Generación de texto causal en inglés y español, a escala de modelo pequeño (85,2 M de parámetros).
- Conversación multi-turno básica gracias al ajuste de instrucciones heredado de NeoLLM-Instruct y al DPO posterior.
- Capacidad limitada de seguir formatos y evitar repeticiones, objetivo explícito de los 35 pares sintéticos de preferencia.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: únicamente inglés y español.
- Modo thinking, visión o audio: no disponible.
- Capacidad de copia literal desde el contexto mediante la cabecera Copy-Paste, útil para tareas de extracción y reformateo.

## Casos de uso

- Investigación sobre DPO: reproducción y análisis de la dinámica de preferencias con un checkpoint y una referencia documentados con hashes, útil para estudiar desplazamiento de verosimilitud y anclaje SFT en modelos pequeños.
- Experimentación educativa: ejecutar un pipeline completo de ajuste por preferencias en una sola GPU de consumo o incluso en CPU, con un modelo de menos de 1 GB en BF16.
- Pruebas de infraestructura de inferencia: validar integraciones con transformers, servidores de inferencia y flujos de `trust_remote_code` antes de escalar a modelos mayores.
- Generación de texto asistida de baja exigencia: borradores cortos, reformateo de fragmentos y tareas de copia estructurada donde la cabecera Copy-Paste aporta valor.
- Evaluación de metodologías de preferencia bilingües: comparar el comportamiento en inglés frente a español con los mismos pares de validación, dado que el autor reporta mejora solo en los pares españoles muestreados.
- Docencia y demostraciones de alineamiento: ilustrar de forma tangible las diferencias entre SFT y DPO con un modelo cuyo coste computacional es despreciable.
- Filtrado y clasificación ligera de texto: usar la log-probabilidad de secuencia del modelo como señal de puntuación para ordenar candidatos en tareas de selección.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas internas del piloto: mejora en el margen relativo de preferencia en los pares españoles de validación muestreados, resultado cercano a la línea base en inglés y cero aciertos en las 20 respuestas restringidas de la sonda de generación.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en BF16 (85,2 M de parámetros, repo de 0,7 GB); en FP32, aproximadamente 0,35 GB solo de pesos más overhead de activaciones.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores son más que suficientes. También funciona en CPU.
- Cabe en cualquier GPU de consumo e incluso en entornos integrados; el cuello de botella no es la memoria sino la calidad del modelo.
- Opciones de despliegue: transformers con `trust_remote_code=True` es la vía documentada; no se confirma soporte de vLLM, llama.cpp, Ollama o TGI, y la cabecera de copia personalizada probablemente requiera código propio.
- Latencia y throughput estimados: no disponibles; por el tamaño, se espera throughput muy alto en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| NeoLLM-Instruct-DPO | 85,2 M | ventana 512 con stride 256 | Apache 2.0 | Hugging Face | Piloto DPO bilingüe con cabecera de copia |
| NeoLLM-Instruct | 85,2 M | no disponible | Apache 2.0 | Hugging Face | Modelo base SFT del que deriva este checkpoint |
| SmolLM2-135M-Instruct | 135 M | 8.192 tokens | Apache 2.0 | Hugging Face | Alternativa pequeña con contexto mucho mayor y ecosistema amplio |
| Qwen2.5-0.5B-Instruct | 0,5 B | 32.768 tokens | Apache 2.0 | Hugging Face | Modelo pequeño con capacidades multilingües y tool calling |

La comparativa con SmolLM2 y Qwen2.5 se ofrece como referencia de categoría (modelos pequeños de propósito general); no se dispone de resultados de benchmarks del modelo evaluado que permitan una comparación cuantitativa directa.

## Limitaciones y advertencias

- Escala muy reducida: con 85,2 M de parámetros, la calidad de generación, el razonamiento y el conocimiento factual son muy limitados; el propio autor reporta cero aciertos en su sonda de 20 respuestas restringidas.
- El checkpoint es un piloto: se entrenó con 400 pares de un pool de 8.844 y un único ajuste de hiperparámetros, sin barrido ni validación extensa.
- La mejora de preferencia se observó solo en los pares españoles muestreados; en inglés el resultado quedó cerca de la línea base, por lo que no puede afirmarse una mejora general.
- Riesgo alto de alucinación y de repetición, precisamente los comportamientos que los pares sintéticos intentaban mitigar; no hay garantía de que se hayan corregido.
- Contexto efectivo limitado: las ventanas deslizantes de 512 tokens con stride 256 restringen el contexto izquierdo de los ejemplos largos.
- Requiere `trust_remote_code` por el código personalizado (cabecera Copy-Paste y pérdidas auxiliares), lo que implica revisar el código antes de ejecutarlo en producción.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no es adecuado para producción por sus limitaciones de capacidad; no se identifican sesgos específicos documentados, aunque los datasets de preferencia empleados (UltraFeedback, Orca DPO) pueden introducir sesgos propios.
- Idiomas limitados a inglés y español; no hay soporte de otras lenguas.
- No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K), por lo que no es posible verificar su rendimiento frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KitsuVp/NeoLLM-Instruct-DPO
- Modelo base SFT: https://huggingface.co/KitsuVp/NeoLLM-Instruct
- Modelo preentrenado original: https://huggingface.co/KitsuVp/NeoLLM
- Dataset UltraFeedback binarizado: https://huggingface.co/datasets/argilla/ultrafeedback-binarized-preferences-cleaned
- Dataset multilingual Orca DPO: https://huggingface.co/datasets/multilingual/orca_dpo_pairs
- Paper de DPO: https://arxiv.org/abs/2305.18290
- Paper sobre desplazamiento de verosimilitud en optimización de preferencias: https://proceedings.mlr.press/v306/im26a.html
