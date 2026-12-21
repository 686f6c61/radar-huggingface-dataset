# EmotionMachine/PyraLM-10M

## Resumen

PyraLM-10M es un modelo de lenguaje causal en inglés de 9.987.600 parámetros desarrollado por EmotionMachine, entrenado desde cero con una arquitectura decoder-only de 18 capas y un tokenizador BPE propio de 5.120 entradas. Su rasgo diferencial es la asignación piramidal decreciente de las dimensiones de la FFN SwiGLU a lo largo de las capas (`[624×5, 408×5, 312×4, 232×4]`), que concentra capacidad en las capas iniciales y reduce el coste computacional en las finales.

Se trata de un modelo de la categoría SLM (small language model) orientado a investigación en eficiencia, no a producción generalista: con 512 tokens de contexto y menos de 10 millones de parámetros, su utilidad es experimental y educativa. Su relevancia actual radica en que está verificado oficialmente en el Open SLM Leaderboard (puesto #5 en la categoría de menos de 10M) y en BETU (#2 en la misma categoría), lo que lo convierte en una referencia reproducible para estudiar arquitecturas compactas y pipelines de entrenamiento a escala reducida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con FFN SwiGLU piramidal decreciente, GQA, RoPE, Peri-LN y convoluciones locales Canon-A/C |
| Parametros totales | 9.987.600 (embeddings de entrada/salida atados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers, requiere `trust_remote_code`) |

## Arquitectura y entrenamiento

El modelo es un Transformer causal de 18 capas con `d_model = 256`. La atención usa GQA con 8 cabezas de consulta y 2 cabezas KV (`head_dim = 32`), RoPE con `theta = 10000`, QK-Norm por cabeza, una puerta de salida por cabeza y una ventana local de 16 en la capa 0. La FFN SwiGLU sigue una asignación piramidal: cinco capas de 624, cinco de 408, cuatro de 312 y cuatro de 232 unidades, en lugar de una anchura uniforme. El modelo incorpora Peri-LN con RMSNorm y convoluciones causales depthwise Canon-A/C de kernel 4 con máscara de documento, que aportan mezcla local entre tokens adyacentes.

El tokenizador es un BPE propio de 5.120 entradas (`bos_token = null`, `pad = 0`, `eos = 1`). El checkpoint publicado es un único estado de entrenamiento sin promediar: no se aplicó merging, model soup, SWA ni EMA. El autor indica un pipeline de preentrenamiento de 20B tokens más un post-entrenamiento no orientado a benchmarks, todo desde cero. El código de atención, Peri-LN y Canon está adaptado de Ethoric-10M (MIT), sobre el que PyraLM-10M añade la asignación piramidal de la FFN, el tokenizador propio y el pipeline de entrenamiento independiente. No se detalla la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto causal en inglés, con completado de secuencias cortas.
- Razonamiento básico de sentido común y elección entre alternativas (evaluado en HellaSwag, ARC y PIQA).
- Aritmética elemental dentro de los límites de un modelo de menos de 10M de parámetros (evaluado en ArithMark-3.0 y ArithMark-4).
- Capacidad multilingüe: no disponible; el modelo está declarado únicamente en inglés.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de razonamiento extendido (etiquetas think): no disponible.
- Visión y audio: no disponible.

## Casos de uso

- Investigación en arquitecturas compactas: el modelo sirve como banco de pruebas reproducible para medir el efecto de la asignación piramidal de la FFN frente a una asignación uniforme, dado que el autor documenta explícitamente la transición de 12 capas uniformes de 721 a 18 capas con `[624..232]`.
- Experimentos de tokenización: con un vocabulario BPE de solo 5.120 entradas, es adecuado para estudiar el compromiso entre tamaño de vocabulario, longitud efectiva de secuencia y calidad en modelos de menos de 10M.
- Docencia y divulgación: su tamaño permite entrenar e inferir en una CPU o en una GPU de gama baja, lo que lo hace útil para explicar de extremo a extremo el ciclo de preentrenamiento, post-entrenamiento y evaluación.
- Evaluación comparativa de SLM: al estar verificado en el Open SLM Leaderboard y en BETU, puede usarse como línea base en estudios de ablación de arquitecturas pequeñas.
- Prototipado de pipelines de inferencia: sirve para validar integraciones con `transformers` y código personalizado (`trust_remote_code`) antes de escalar a modelos mayores de la misma familia, como PyraLM-50M.
- Generación de texto de dominio muy restringido: con 512 tokens de contexto y vocabulario reducido, puede emplearse en tareas de completado de plantillas o secuencias cortas donde no se requiera coherencia de largo alcance.

## Benchmarks y rendimiento

Resultados declarados por el autor y verificados oficialmente en el Open SLM Leaderboard (verificación del 2026-12-05), evaluación 0-shot con `acc_norm`:

| Benchmark | Metrica | Valor |
|---|---|---|
| HellaSwag (validation) | acc_norm | 28,44 |
| ARC-Easy (test) | acc_norm | 40,36 |
| ARC-Challenge (test) | acc_norm | 24,15 |
| PIQA (validation) | acc_norm | 58,32 |
| ArithMark-3.0 (test) | acc_norm | 57,90 |
| ArithMark-4 (held-out oficial) | acc_norm | 30,06 |

Puntuaciones agregadas declaradas por el autor: Open SLM II 9,59 (puesto #5 en la categoría de menos de 10M) y BETU Overall 22,55 (puesto #2 en la misma categoría), con rankings comprobados el 2026-12-20. No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de otras tareas de código o matemáticas avanzadas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en precisión completa (9,99M de parámetros en fp32 equivalen a unos 40 MB de pesos, más el estado de la caché KV para 512 tokens, que es despreciable).
- GPU recomendadas: cualquier GPU, incluidas integradas; el modelo cabe holgadamente en tarjetas consumer como RTX 3060, RTX 4090 o incluso en CPU.
- Cabe en consumer GPU: sí, sin restricciones prácticas de memoria.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` es la vía soportada, ya que el modelo usa arquitectura y código personalizados (`PyraLMForCausalLM`). No hay constancia de conversiones a GGUF, ni de soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Open SLM II | BETU Overall | Licencia |
|---|---|---|---|---|---|
| PyraLM-10M | 9,99M | 512 | 9,59 | 22,55 | MIT |
| PyraLM-10M-v2 | 9,97M | 1.024 | 12,03 | 27,21 | MIT |
| PyraLM-3M | 2,97M | 1.024 | 7,54 | 14,59 | MIT |
| PyraLM-50M | 49,81M | 1.024 | 22,86 | 35,64 | MIT |

Dentro de la familia PyraLM, PyraLM-10M-v2 supera a PyraLM-10M en ambas puntuaciones agregadas con un número de parámetros prácticamente idéntico y el doble de contexto, por lo que es la alternativa natural si el objetivo es calidad. PyraLM-3M reduce el tamaño un 70 % a costa de unas puntuaciones claramente inferiores. PyraLM-50M multiplica por cinco los parámetros y sube a 22,86 en Open SLM II. No se dispone en la información proporcionada de comparativas con modelos de otros autores de la misma categoría de menos de 10M.

## Limitaciones y advertencias

- Riesgo de alucinación alto: con menos de 10M de parámetros y 512 tokens de contexto, el modelo no mantiene coherencia de largo alcance ni conocimiento factual fiable.
- Contexto muy limitado (512 tokens): no es adecuado para conversaciones multi-turno, documentos largos ni tareas que requieran memoria extensa.
- Solo inglés: no hay soporte declarado de otros idiomas, incluido el español.
- Rendimiento bajo en razonamiento: 24,15 en ARC-Challenge y 28,44 en HellaSwag están muy por debajo de modelos de mayor escala; no debe usarse en tareas que exijan razonamiento complejo.
- Código personalizado: la carga requiere `trust_remote_code=True`, lo que implica ejecutar código del autor; conviene revisar el repositorio antes de desplegarlo.
- Checkpoint único sin promediar: el autor indica que no se aplicó merging, soup, SWA ni EMA, por lo que no hay una versión estabilizada por promedio de pesos.
- Licencia MIT: permite uso comercial y modificación, pero el código de atención, Peri-LN y Canon deriva de Ethoric-10M (MIT), cuyos términos de atribución deben conservarse.
- Sin cuantizaciones publicadas: no hay versiones GGUF ni de otro formato optimizado, lo que limita el despliegue fuera de `transformers`.
- Fecha de creación futura en los metadatos del Hub (2026-12-03): conviene verificar la procedencia y el estado de mantenimiento del repositorio antes de adoptarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EmotionMachine/PyraLM-10M
- Colección de la familia PyraLM: https://huggingface.co/collections/Lazyshu/pyralm-6b1511eb1966063404be1688
- PyraLM-50M: https://huggingface.co/EmotionMachine/PyraLM-50M
- PyraLM-10M-v2: https://huggingface.co/EmotionMachine/PyraLM-10M-v2
- PyraLM-3M: https://huggingface.co/EmotionMachine/PyraLM-3M
- Open SLM Leaderboard: https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard
- Modelo base de la arquitectura (Ethoric-10M): https://huggingface.co/techdotus/Ethoric-10M
- Réplicas en ModelScope: https://modelscope.cn/models/Lazyshu/PyraLM-10M
