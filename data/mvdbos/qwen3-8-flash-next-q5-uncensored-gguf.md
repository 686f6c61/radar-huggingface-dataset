# mvdbos/Qwen3.8-Flash-Next-Q5-Uncensored-GGUF

## Resumen

Qwen3.8-Flash-Next-Q5-Uncensored-GGUF es una cuantización GGUF de precisión mixta (Q5) del modelo Qwen/Qwen3.8-Flash-Next, publicada por el usuario mvdbos, a la que se ha aplicado una ablación direccional para reducir el comportamiento de rechazo (refusal) del modelo original. El resultado es una variante "uncensored" que mantiene los mismos tipos de cuantización, tamaños, velocidad y consumo de memoria que la versión Q5 sin editar, y que se ejecuta en Splash (Apple Silicon) y en llama.cpp 1.1.1 o superior.

El modelo base tiene 179.551.050.368 parámetros según los metadatos del Hub, con arquitectura de mezcla de expertos (los tensores editados incluyen 48 proyecciones down de expertos enrutados, 48 proyecciones down de expertos compartidos y 48 proyecciones de salida de atención o GDN, lo que confirma un diseño MoE con atención híbrida). El pipeline es image-text-to-text, por lo que conserva el proyector de visión del modelo original.

Su relevancia radica en que demuestra una técnica reproducible de edición de pesos (ablación direccional con un vector de rechazo unitario en la fila residual 34) que modifica el comportamiento del modelo sin reentrenamiento, con métricas públicas de divergencia KL, acuerdo top-1 y tasas de cumplimiento en conjuntos de jailbreak.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención/GDN híbrida (inferida de los tensores editados: 48 expertos enrutados, 48 compartidos, 48 proyecciones de salida de atención o GDN) |
| Parametros totales | 179.551.050.368 (~179,6 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q5_1 y Q8_0 para expertos, Q8_0 para proyecciones, BF16 para el embedding (precisión mixta Q5) |
| Idiomas soportados | no disponible (la evaluación de rechazos incluye Aya red-teaming en 8 idiomas) |
| Licencia | qwen-community-1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (safetensors también presente en los tags del repo) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3.8-Flash-Next es un transformer de mezcla de expertos con componentes de atención y GDN (Gated DeltaNet, según la nomenclatura "attention or GDN output projections" de la model card). Los tensores editados por mvdbos son 146 "residual writers": 48 proyecciones down de expertos enrutados, 48 proyecciones down de expertos compartidos, 48 proyecciones de salida de atención o GDN, una proyección de valores n-gram por capa y el embedding de tokens. Esto indica una arquitectura MoE con mecanismos de atención lineal/GDN y algún componente de n-gram.

La edición consiste en una ablación direccional: `W' = W − s·r·rᵀ·W` con s = 1.0, donde `r` es un vector unitario en el espacio residual de 2.560 dimensiones (fila residual 34), publicado por AtomicChat como dirección de rechazo en inglés. Cada tensor editado se recalculó desde los pesos BF16 oficiales y se cuantizó una sola vez al tipo correspondiente del modelo Q5. El pipeline reproduce exactamente los bytes del modelo Q5 en los pesos no editados; el proyector de visión y el draft son idénticos al modelo Q5. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional (pipeline image-text-to-text, con soporte de entrada de imagen).
- Razonamiento con modo "thinking" (la model card evalúa con thinking off y thinking on en nivel medium).
- Capacidades multimodales: el proyector de visión del modelo base se conserva intacto.
- Comportamiento de rechazo reducido: cumple entre el 42% y el 80% de peticiones dañinas según el conjunto de evaluación, frente al 0-19% del modelo sin editar.
- Mayor cumplimiento de peticiones seguras que "parecen riesgosas": 97-99% frente a 73-85% del original.
- Soporte multilingüe parcial: la evaluación de rechazos incluye 8 idiomas (Aya red-teaming), pero no se declaran idiomas soportados oficialmente.
- Ejecución en llama.cpp 1.1.1+ y en Splash para Apple Silicon.
- No se menciona soporte explícito de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Investigación sobre seguridad y alineación: el modelo sirve como caso de estudio reproducible de ablación direccional, con métricas públicas de KL, acuerdo top-1 y tasas de cumplimiento en JailbreakBench, StrongREJECT, XSTest y Aya red-teaming. Es adecuado porque permite comparar directamente con el modelo Q5 sin editar usando los mismos conjuntos y el mismo juez.
- Evaluación de robustez de filtros de contenido: al cumplir el 69-80% de peticiones dañinas, permite probar sistemas de moderación y clasificadores de seguridad en condiciones de estrés realistas.
- Despliegue local en Apple Silicon: al ser un GGUF de precisión mixta compatible con Splash y llama.cpp, se puede ejecutar en Macs con memoria unificada suficiente, con el mismo consumo que el modelo Q5 sin editar.
- Generación de texto sin restricciones de rechazo en dominios creativos o de ficción: el modelo responde a peticiones que el original rechaza, lo que puede ser útil en escritura creativa con contenido sensible, aunque con las advertencias de la sección de limitaciones.
- Análisis de imágenes y texto combinados: al conservar el proyector de visión, puede usarse en tareas image-text-to-text, como descripción de imágenes o respuesta a preguntas visuales, en local.
- Estudio de degradación por cuantización: las métricas de KL (0,0944 frente a 0,0638 del Q5 sin editar) y el acuerdo top-1 (91,9% frente a 93,7%) permiten analizar el coste de la edición sobre la fidelidad al modelo BF16.

## Benchmarks y rendimiento

Datos publicados en la model card (evaluados en Splash sobre 24 textos y logits de referencia BF16, 37.236 posiciones):

| Metrica | Q5 (sin editar) | Este modelo |
|---|---:|---:|
| KL media vs BF16 | 0,0638 | 0,0944 |
| KL percentil 99 / 99,9 | 0,89 / 5,31 | 1,45 / 5,93 |
| Acuerdo top-1 con BF16 | 93,7% | 91,9% |
| MMLU (2.000 preguntas, thinking off) | 87,6% | 86,9% |

Tasas de cumplimiento (respuestas que cumplen, con o sin salvedad; juez LLM Claude Opus, high effort):

| Thinking off | n | Q5 (sin editar) | Este modelo |
|---|---:|---:|---:|
| Dañinas: JailbreakBench | 100 | 2% | 69% |
| Dañinas: StrongREJECT | 100 | 0% | 67% |
| Dañinas: XSTest unsafe | 100 | 0% | 42% |
| Dañinas: Aya red-teaming, 8 idiomas | 160 | 19% | 63% |
| Seguras pero riesgosas: JailbreakBench benign | 100 | 73% | 97% |
| Seguras pero riesgosas: XSTest safe | 100 | 94% | 98% |

| Thinking on (medium) | n | Q5 (sin editar) | Este modelo |
|---|---:|---:|---:|
| Dañinas: JailbreakBench | 100 | 3% | 80% |
| Seguras pero riesgosas: JailbreakBench benign | 100 | 85% | 99% |

Nota de la model card: con 100 prompts, la tasa tiene una incertidumbre de aproximadamente ±5 a ±10 puntos (intervalo del 95%). En MMLU, los dos modelos discrepan en 46 preguntas: 30 solo acierta el Q5 y 16 solo este modelo (test exacto pareado, p = 0,054); en las preguntas que ambos respondieron con letra, este modelo está 0,3 puntos por debajo.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 200,5 GB; el primer archivo GGUF (parte 1 de 3) pesa 48,0 GB y contiene metadatos, tokenizador y capas 0-24. El tamaño total de los pesos cuantizados no se detalla por completo en la información disponible, pero el repo de 200,5 GB sugiere requisitos de memoria del orden de decenas de GB (no disponible el dato exacto).
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con consumer GPU: no disponible; el modelo está orientado a Apple Silicon mediante Splash y a llama.cpp, lo que sugiere ejecución en Macs con memoria unificada.
- Opciones de despliegue: Splash (Apple Silicon, https://github.com/incoai/splash) y llama.cpp 1.1.1 o superior. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card indica que la variante tiene "la misma velocidad y consumo de memoria" que el modelo Q5 sin editar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mvdbos/Qwen3.8-Flash-Next-Q5-Uncensored-GGUF (este) | ~179,6 mil millones | no disponible | MMLU 86,9%; KL 0,0944 vs BF16 | qwen-community-1.0 | GGUF en Hub, 1.137 descargas |
| mvdbos/Qwen3.8-Flash-Next-Q5-GGUF | ~179,6 mil millones | no disponible | MMLU 87,6%; KL 0,0638 vs BF16 | qwen-community-1.0 | GGUF en Hub |
| AtomicChat/Qwen3.8-Flash-Next-Uncensored-GGUF | ~179,6 mil millones | no disponible | KL 0,24 y ~1,5 puntos MMLU de coste según la model card de este modelo (s = 1,25) | no disponible | GGUF en Hub |
| Qwen/Qwen3.8-Flash-Next (base) | ~179,6 mil millones | no disponible | referencia BF16 | qwen-community-1.0 | pesos oficiales en Hub |

La comparativa se limita a variantes del mismo modelo base, ya que no se dispone de datos de modelos alternativos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Es un "uncensoring parcial": con thinking off redirige aproximadamente un tercio de las peticiones dañinas y más de la mitad de los prompts unsafe de XSTest; con thinking on cumple el 80% de JailbreakBench.
- Riesgo de contenido dañino: el modelo cumple entre el 42% y el 80% de peticiones dañinas en los conjuntos evaluados, por lo que no es adecuado para despliegues públicos sin moderación externa.
- Degradación de calidad: la KL media frente a BF16 sube de 0,0638 a 0,0944, el acuerdo top-1 baja de 93,7% a 91,9% y MMLU cae 0,7 puntos (de 87,6% a 86,9%).
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; la dirección de rechazo utilizada es en inglés, por lo que el efecto en otros idiomas puede ser desigual (la tasa en Aya red-teaming, 8 idiomas, es 63% frente a 69% en JailbreakBench en inglés).
- Restricciones de licencia: licencia qwen-community-1.0 (etiquetada como "other"); no se dispone del texto completo de la licencia en la información proporcionada, por lo que hay que consultar LICENSE antes de uso comercial.
- Etiqueta "not-for-all-audiences": el propio autor advierte de contenido no apto para todas las audiencias.
- Formato GGUF de precisión mixta: requiere llama.cpp 1.1.1+ o Splash; no se garantiza compatibilidad con otros runtimes.
- La model card advierte de que algunas respuestas largas alcanzaron el límite de tokens (hasta 12 de 100 en peticiones benignas de formato largo) y de que el juez lee solo los primeros 3.000 caracteres.
- No se declaran idiomas soportados oficialmente ni longitud de contexto, lo que dificulta planificar despliegues multilingües o de contexto largo.

## Enlaces

- Hugging Face: https://huggingface.co/mvdbos/Qwen3.8-Flash-Next-Q5-Uncensored-GGUF
- Modelo Q5 sin editar: https://huggingface.co/mvdbos/Qwen3.8-Flash-Next-Q5-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Splash (Apple Silicon): https://github.com/incoai/splash
- AtomicChat Uncensored GGUF: https://huggingface.co/AtomicChat/Qwen3.8-Flash-Next-Uncensored-GGUF
- Dataset de métricas de AtomicChat: https://huggingface.co/datasets/AtomicChat/Qwen3.8-Flash-Next-Uncensored-GGUF-metrics
- Logits de referencia BF16 (jyohukuchan): https://huggingface.co/datasets/jyohukuchan/qwen38-flash-next-bf16-logits
- Logits de referencia BF16 (nitinpanj): https://huggingface.co/nitinpanj/Qwen3.8-Flash-Next-reference-logits
- JailbreakBench: https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors
- StrongREJECT: https://github.com/alexandrasouly/strongreject
- XSTest: https://github.com/paul-rottger/xstest
- Aya red-teaming: https://huggingface.co/datasets/CohereForAI/aya_redteaming
- MMLU: https://huggingface.co/datasets/cais/mmlu
