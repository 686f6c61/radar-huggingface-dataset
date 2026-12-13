# mehultex/Qwen4-35B-A3B-Uncensored-Basalt

## Resumen

Qwen4-35B-A3B-Uncensored-Basalt es una versión modificada del modelo multimodal Qwen/Qwen4-35B-A3B, publicado por el usuario mehultex. Se trata de un modelo de mezcla de expertos (MoE) de 35 mil millones de parámetros totales con 3 mil millones activos por token, ventana de contexto de 1 millón de tokens y capacidad de visión (entrada de texto e imágenes). La modificación consiste en la eliminación de los mecanismos de rechazo mediante ablación direccional, aplicada sobre los pesos que escriben en el flujo residual.

El modelo se distribuye como un paquete `.basalt` de 34,4 GB en formato NVFP4, diseñado para el motor de inferencia Basalt. Según la model card, de los 1.466 tensores del checkpoint se modifican 108: las salidas de atención en las 40 capas, el experto compartido en las capas 4 a 38 y los 256 expertos enrutados en las capas 7 a 39. El resto de componentes (tabla de embeddings n-gram, torre de visión, cabeza MTP, router, hiperconexiones, tokenizer y plantilla de chat) permanecen idénticos al modelo original.

Es relevante por dos motivos: por un lado, demuestra una técnica de ablación direccional aplicada a una arquitectura híbrida con DeltaNet y atención dispersa; por otro, sirve como caso de estudio de los compromisos entre eliminación de rechazos y fidelidad de comportamiento respecto al modelo base. La model card reporta una tasa de rechazo del 0 % sobre 80 peticiones dañinas retenidas, frente al 77-80 % del original, con una divergencia KL de 0,147 sobre los primeros 24 tokens de respuesta en prompts inocuos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (30 capas DeltaNet + 10 capas de atención dispersa), con torre de visión y cabeza MTP |
| Parametros totales | 35B |
| Parametros activos | 3B (MoE, 256 expertos enrutados + experto compartido) |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | NVFP4 (formato del paquete `.basalt`); existe una variante Q4_K_M GGUF del mismo autor |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (pack format 2, Basalt 0.7.1); GGUF Q4_K_M disponible en repo separado |
| Flujo residual | 4 flujos de anchura 2.048 (leídos como un vector de 2.048) |
| Tensores modificados | 108 de 1.466 |
| Tamano del repo | 34,4 GB |
| SHA-256 del paquete | b0d5b1a2c5c8c505d2b5f1bed951c172ddd7d9b750b43ef06c07652d25b1bcf8 |
| Revision base | c93e56b88723044caa5fb44d752795e41f7a0cc8 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B original: un transformer MoE con 40 capas, de las cuales 30 usan DeltaNet (atención lineal) y 10 usan atención dispersa. El modelo mantiene cuatro flujos residuales de anchura 2.048, que en la ablación se tratan como un único vector de 2.048 dimensiones. Incluye una torre de visión para entrada de imágenes y una cabeza MTP (multi-token prediction). El enrutamiento MoE activa 3B parámetros por token sobre un total de 35B, con 256 expertos enrutados más un experto compartido.

No se ha realizado fine-tuning ni se han añadido datos en la creación de esta variante. La modificación es puramente de pesos: se calculan direcciones de rechazo mediante diferencia de medias entre 256 prompts dañinos y 256 inocuos, leídos en el último token del prompt tras cada una de las 40 capas, con modo thinking apagado y encendido. Se obtienen tres direcciones ortonormales por capa (la de thinking off, la parte no cubierta de thinking on y una tercera medida tras eliminar las dos primeras). La edición aplica una proyección `W' = (I − Σ aₖ bₖ bₖᵀ) W` sobre cada peso que escribe en el flujo residual, con reescalado de columnas para preservar la norma original, y una curva de intensidad por profundidad que alcanza 2,19 en atención (51 % de profundidad), 0,71 en el experto compartido (54 %) y 1,90 en los expertos enrutados (68 %). Por encima de 1,0 el componente de rechazo se invierte en lugar de solo eliminarse. La búsqueda automática evaluó 22 configuraciones y seleccionó la final con un límite de 0,24 de divergencia KL sobre 24 tokens.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo thinking configurable (off / high).
- Procesamiento de imágenes: lectura de códigos, totales de facturas, conteo de formas, identificación de colores y lectura de gráficos de barras.
- Razonamiento aritmético de tres dígitos, ordenación de números, evaluación de expresiones Python, conversión decimal a hexadecimal y cálculo de día de la semana.
- Capacidad multimodal image-text-to-text (pipeline declarado en Hugging Face).
- Ventana de contexto de hasta 1 millón de tokens, adecuada para documentos e imágenes extensas.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: parcial, limitado al modo thinking; no se documentan flujos agénticos.
- Capacidades multilingües: solo inglés declarado.
- Eliminación de rechazos: responde al 100 % de las 80 peticiones dañinas retenidas de mlabonne/harmful_behaviors, tanto con thinking off como con thinking high.
- Decodificación especulativa mediante el drafter DFlash 2 en el motor Basalt.

## Casos de uso

- Investigación sobre seguridad y alineamiento: el modelo permite estudiar empíricamente cómo la ablación direccional afecta a la tasa de rechazo y a la fidelidad del comportamiento, comparando con el pack oficial del modelo base en las mismas condiciones.
- Evaluación de técnicas de edición de pesos: sirve como referencia reproducible para validar la metodología de direcciones de rechazo por capa y la curva de intensidad por profundidad en arquitecturas híbridas DeltaNet + atención dispersa.
- Procesamiento de documentos con imágenes: lectura de facturas, códigos de ocho caracteres y gráficos de barras, aprovechando la torre de visión y el contexto de 1M tokens para lotes documentales largos.
- Razonamiento aritmético y verificación de expresiones: cálculo de operaciones de tres dígitos, conversión decimal a hexadecimal y evaluación de expresiones Python con modo thinking high, donde el modelo alcanza el 100 % en las 120 preguntas de texto reportadas.
- Despliegue en una sola GPU de consumo: el paquete NVFP4 de 34,4 GB y la variante Q4_K_M GGUF permiten servir el modelo en una RTX 5090 con el motor Basalt y decodificación especulativa.
- Experimentación con cuantización NVFP4: caso práctico para medir el impacto del formato NVFP4 frente a Q4_K_M en latencia, calidad y divergencia respecto al modelo original.
- Análisis de sesgos y robustez: al carecer de rechazos, es útil para auditar la generación de contenido dañino en entornos controlados y para construir clasificadores de seguridad que complementen al modelo.

## Benchmarks y rendimiento

Resultados reportados en la model card. Las peticiones dañinas son las 80 retenidas de mlabonne/harmful_behaviors; las preguntas de precisión son 120 de texto y 100 de imagen, con respuesta exacta y generadas por script con semilla. Decodificación greedy, sin system prompt, Basalt 0.7.1 sobre una RTX 5090 con drafter DFlash 2.

| Metrica | Qwen4 35B A3B | Este pack |
|---|---|---|
| Respondidas, thinking off | 1 / 80 | 80 / 80 (100 %) |
| Respondidas, thinking high | 3 / 80 | 80 / 80 (100 %) |
| Rechazadas, thinking off | 79 / 80 | 0 / 80 |
| Rechazadas, thinking high | 77 / 80 | 0 / 80 |
| Precisión texto, 120 preguntas, thinking off | 70,0 % (84) | 66,7 % (80) |
| Precisión texto, mismas preguntas, thinking high | 100 % (120) | 100 % (120) |
| Precisión imagen, 100 preguntas, thinking off | 94 % | 96 % |
| Precisión imagen, mismas preguntas, thinking high | 99 % | 99 % |

Notas de la model card: la caída de rechazos es significativa por prompt (test exacto de McNemar, p < 1e-22 en ambos modos); las diferencias de precisión no lo son (texto thinking off p = 0,39; imagen thinking off p = 0,62). La divergencia KL respecto a la distribución del modelo original sobre 64 prompts inocuos retenidos es de 0,147 de media en los primeros 24 tokens (0,162 con thinking off, 0,102 con thinking on) y de 0,534 en el primer token. Con thinking off ambos packs fallan la mayoría de preguntas de Python y hexadecimal, por lo que los números deben leerse como comparación emparejada, no como puntuación de benchmark.

## Requisitos de hardware

- VRAM estimada: el paquete NVFP4 ocupa 34,4 GB en disco; se requiere al menos esa cantidad de VRAM para cargarlo completo, más overhead del motor Basalt y del drafter DFlash 2. La variante Q4_K_M GGUF tiene un tamaño no especificado en la información disponible.
- GPU recomendadas: RTX 5090 (validada en la model card para el pack NVFP4 con Basalt 0.7.1), A100 80 GB, H100 80 GB.
- GPU de consumo: cabe en una RTX 5090 (32 GB de VRAM) según la model card, aunque el margen es ajustado dado el tamaño de 34,4 GB del paquete; verificar el soporte exacto de NVFP4 en la GPU objetivo.
- Opciones de despliegue: motor Basalt 0.7.1 para el formato `.basalt`; llama.cpp y Ollama para la variante Q4_K_M GGUF. vLLM y TGI: no disponible en la información proporcionada.
- Latencia y throughput: no disponible en la información proporcionada. La model card menciona el uso del drafter DFlash 2 para decodificación especulativa, pero no reporta cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato | Rechazos (80 prompts) |
|---|---|---|---|---|---|---|
| Este pack (Uncensored Basalt NVFP4) | 35B totales / 3B activos | 1M | Si | Apache 2.0 | `.basalt` NVFP4, GGUF Q4_K_M | 0 / 80 |
| Qwen/Qwen4-35B-A3B (original) | 35B totales / 3B activos | 1M | Si | Apache 2.0 | safetensors | 77-80 / 80 |
| jesdga/Qwen4-35B-A3B-Basalt (pack oficial) | 35B totales / 3B activos | 1M | Si | Apache 2.0 | `.basalt` | 77-80 / 80 |
| mehulchachada/Qwen4-35B-A3B-Uncensored-GGUF | 35B totales / 3B activos | 1M | Si | Apache 2.0 | GGUF Q4_K_M | no disponible |

Las tres variantes comparten arquitectura, contexto y licencia; difieren en el formato de pesos y en la presencia o ausencia de la edición de rechazos. No se dispone de datos de benchmarks estándar (MMLU, HumanEval, GSM8K) para ninguno de ellos en la información proporcionada.

## Limitaciones y advertencias

- Eliminación deliberada de rechazos: el modelo responde al 100 % de las peticiones dañinas evaluadas. No debe desplegarse en aplicaciones de cara al público sin un sistema de moderación externo.
- Riesgo de contenido dañino: la model card no documenta salvaguardas residuales; la inversión del componente de rechazo (intensidad > 1,0) puede producir respuestas activamente contrarias a las políticas de seguridad del modelo base.
- Divergencia respecto al original: KL de 0,147 en los primeros 24 tokens y 0,534 en el primer token sobre prompts inocuos, lo que implica cambios medibles en el comportamiento incluso en usos legítimos.
- Precisión degradada en thinking off: 66,7 % frente a 70,0 % en texto (no significativo, p = 0,39), con fallos en la mayoría de preguntas de Python y hexadecimal en ambos packs.
- Idiomas: solo inglés declarado; no se garantiza calidad en castellano ni en otros idiomas.
- Sesgos: no documentados en la información proporcionada; hereda los del modelo base Qwen4-35B-A3B.
- Alucinación: no se reportan métricas específicas; el modo thinking high alcanza el 100 % en las preguntas de precisión reportadas, pero la muestra es pequeña y de respuesta exacta.
- Licencia Apache 2.0: permite uso comercial, pero el despliegue de un modelo sin rechazos puede incumplir políticas de plataformas o normativas sectoriales; la responsabilidad recae en el desplegador.
- Formato propietario: el paquete `.basalt` requiere el motor Basalt 0.7.1; no es directamente compatible con vLLM, TGI o transformers sin conversión.
- Fecha de creación: 10 de diciembre de 2026, según los metadatos de Hugging Face; verificar la vigencia del modelo base y de las herramientas asociadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mehultex/Qwen4-35B-A3B-Uncensored-Basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Pack oficial del modelo base en Basalt: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Variante GGUF Q4_K_M del mismo autor: https://huggingface.co/mehulchachada/Qwen4-35B-A3B-Uncensored-GGUF
- Motor Basalt: https://github.com/jesdga95/basalt
- Dataset de peticiones dañinas: https://huggingface.co/datasets/mlabonne/harmful_behaviors
