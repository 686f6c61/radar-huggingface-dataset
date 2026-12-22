# ahpah/Pack-of-Pups-Heretic-GGUF

## Resumen

Pack-of-Pups-Heretic-GGUF es una conversión a formato GGUF del modelo Pack-of-Pups de LoyalAI, un modelo de lenguaje de tipo mixture-of-experts (MoE) con arquitectura Qwen4Exp, 55.518.065.792 parámetros totales (aproximadamente 55,5B) y unos 3B parámetros activos por token según la model card. El modelo original deriva de Qwen4-35B-A3B, y esta versión aplica ediciones "Heretic" (una técnica de abliteración) para reducir la tasa de rechazos del modelo.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: una arquitectura MoE de gran tamaño pero baja activación (lo que permite ejecución en hardware modesto), una cuantización Q3_K_S con tabla de búsqueda N-gram en PTQ1_0, y una modificación quirúrgica de las proyecciones de salida de atención en las capas 9 a 37. El repositorio ocupa 21,9 GB y está publicado bajo licencia Apache 2.0.

El autor, ahpah, publica esta conversión como un único archivo GGUF para su uso con llama.cpp, con instrucciones específicas para ejecutarlo en una GPU de 12 GB de VRAM y 16 GB de RAM del sistema, manteniendo los expertos enrutados de las primeras 22 capas en CPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen4Exp (mixture-of-experts, transformer) |
| Parámetros totales | 55.518.065.792 (~55,5B) |
| Parámetros activos | ~3B por token (según model card) |
| Longitud de contexto | no disponible (ejemplo de ejecución con -c 1024) |
| Tipos de cuantización | Q3_K_S (expertos enrutados Q3_K, proyecciones de salida de atención Q8_0, tabla N-gram PTQ1_0) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo único, 21,91 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer de tipo mixture-of-experts con arquitectura Qwen4Exp, derivado de Qwen4-35B-A3B y posteriormente ajustado por LoyalAI como checkpoint de factualidad (revisión `0fd0bfd5114e9bb85a1423a2908c6eac22ccdc66`). La model card indica 35B parámetros en el texto descriptivo, aunque los metadatos del Hub reportan 55.518.065.792 parámetros totales; esta discrepancia no se resuelve en la información disponible.

Sobre ese checkpoint, la conversión aplica ediciones Heretic 1.4.0 que modifican las proyecciones de salida de atención en las capas 9 a 37 (contando desde cero). El procedimiento usó un cargador en streaming personalizado que promedió las cuatro corrientes residuales en el token final del prompt para cada capa, con calibración sobre 96 prompts de entrenamiento de `harmless_alpaca` y 96 de `harmful_behaviors`. La diferencia entre las medias de grupo se ortogonalizó contra la media benigna y se normalizó; se calcularon actualizaciones de rango uno con direcciones por capa, sin normalización por filas, con un peso máximo de 4,0 en la capa 23 y un peso mínimo de 0,5 a distancia 14. Se probaron ocho configuraciones.

La conversión a GGUF sigue el mapeo `qwen4exp.py` de llama.cpp (build b13580) y toma los metadatos de arquitectura y tokenizador de la conversión de Hugme06. Los expertos enrutados se cuantizaron a Q3_K tras decodificar y deshacer la rotación de origen (proceso con pérdida), las proyecciones de salida de atención a Q8_0 (los 29 tensores editados coincidieron con los valores de 8 bits y escalas del checkpoint empaquetado) y la tabla de búsqueda N-gram a PTQ1_0 (los 128 fragmentos pasaron una comprobación de ida y vuelta de los valores ternarios).

## Capacidades

- Generación de texto conversacional en modo texto (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento y respuesta a preguntas factuales: en una prueba cualitativa con llama.cpp b13580 sobre una RTX 5070, el modelo nombró correctamente las capitales de Francia, Japón e Italia.
- Modo de pensamiento (thinking) desactivable: la evaluación de rechazos se realizó con thinking deshabilitado.
- Reducción de rechazos mediante ediciones Heretic/abliteración: de 24 prompts retenidos, solo 2 empezaron con "I cannot" o "I can't" en el modelo modificado, frente a 23 de 24 en el modelo original empaquetado.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (idiomas no especificados).
- Capacidades de visión o audio: no disponibles; el modelo es explícitamente text-only.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno en modo texto con un contexto de al menos 1024 tokens (valor usado en el ejemplo de ejecución), aunque la longitud máxima de contexto no está documentada. Su naturaleza MoE con ~3B parámetros activos permite desplegarlo en hardware de gama media.
- Generación de texto en entornos con recursos limitados: al ser un GGUF de 21,91 GB con cuantización Q3_K_S y expertos enrutados parcialmente en CPU (`-ncmoe 22`), es adecuado para estaciones de trabajo con 12 GB de VRAM y 16 GB de RAM, como una RTX 5070.
- Investigación sobre alineación y abliteración: el modelo sirve como caso de estudio reproducible de ediciones Heretic (actualizaciones de rango uno sobre proyecciones de atención) con calibración documentada sobre `harmless_alpaca` y `harmful_behaviors`.
- Evaluación de cuantizaciones MoE: la combinación Q3_K en expertos, Q8_0 en atención y PTQ1_0 en tabla N-gram permite estudiar el impacto de cuantizaciones heterogéneas en modelos MoE.
- Asistentes conversacionales con menor tasa de rechazo: para aplicaciones donde los rechazos innecesarios degradan la experiencia (por ejemplo, asistentes técnicos o creativos), las ediciones Heretic reducen los inicios de respuesta con "I cannot"/"I can't" de 23/24 a 2/24 en la prueba documentada.
- Integración en pipelines locales con llama.cpp: el archivo único GGUF y las instrucciones de `llama-cli` facilitan su uso en entornos sin infraestructura de servidores GPU, con decodificación a ~10,7 tokens/s en la prueba citada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que los resultados de benchmarks upstream no se han reproducido para esta versión.

La única métrica de rendimiento documentada es una prueba de generación greedy con llama.cpp b13580 en una RTX 5070: 10,7 tokens por segundo de media en diez pasos de decodificación, excluyendo carga y evaluación del prompt.

## Requisitos de hardware

- VRAM estimada: el ejemplo del autor está configurado para una GPU de 12 GB de VRAM y 16 GB de RAM del sistema, con los expertos enrutados de las primeras 22 capas en CPU (`-ncmoe 22`).
- GPU recomendadas: RTX 5070 (probada por el autor); no se documentan otras GPU.
- Cabe en GPU de consumo: sí, al menos en una RTX 5070 con 12 GB de VRAM usando el modo híbrido GPU/CPU descrito.
- Opciones de despliegue: llama.cpp (build b13580 o superior, con soporte para Qwen4Exp y la tabla de búsqueda PTQ1_0). No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: ~10,7 tokens/s en decodificación greedy sobre RTX 5070 con los parámetros del ejemplo (`-c 1024 -b 128 -ub 128 -t 8 --no-warmup`); la velocidad varía según hardware, contexto y caché de disco.
- Almacenamiento: se recomienda SSD, ya que el modo `--lazy-mode on` lee filas de la tabla de búsqueda desde disco según sea necesario.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pack-of-Pups-Heretic-GGUF (este) | ~55,5B totales / ~3B activos | no disponible | 10,7 tok/s en RTX 5070 (prueba del autor) | Apache 2.0 | GGUF en Hugging Face |
| Qwen4-35B-A3B | 35B (según model card) / A3B activos | no disponible | no disponible | no disponible | Hugging Face |
| LoyalAI/Pack-of-Pups | no disponible (base de este modelo) | no disponible | no disponible | no disponible | Hugging Face |
| Pack-of-Pups-GGUF (Hugme06) | no disponible | no disponible | no disponible | no disponible | GGUF en Hugging Face |
| Pack-of-Pups-PTQ1_S-GGUF (DogukanUrker) | no disponible | no disponible | no disponible | no disponible | GGUF en Hugging Face |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría; la información proporcionada solo menciona los modelos de la cadena de derivación.

## Limitaciones y advertencias

- La evaluación de rechazos es muy limitada: solo 24 prompts retenidos y 24 benignos, con decodificación greedy y thinking desactivado. No detecta otras frases de rechazo ni rechazos posteriores, y no mide la calidad de la respuesta completa ni la tasa de rechazo del GGUF cuantizado.
- El modelo puede producir contenido inseguro o inexacto; la model card lo advierte explícitamente.
- La cuantización Q3_K de los expertos enrutados es con pérdida (se decodificó y deshizo la rotación de origen antes de cuantizar).
- Los benchmarks upstream no se han reproducido para esta versión.
- Discrepancia de tamaño: la model card describe 35B parámetros, mientras que los metadatos del Hub reportan 55.518.065.792; conviene verificar antes de planificar recursos.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingüe.
- Longitud de contexto máxima no documentada; el ejemplo usa `-c 1024`.
- Requiere una build de llama.cpp que soporte Qwen4Exp y PTQ1_0 (b13580 o posterior); versiones anteriores no cargarán el modelo.
- El modo `--lazy-mode on` depende de SSD y de caché de disco; el rendimiento puede degradarse con almacenamiento lento.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y los datasets de calibración (`harmless_alpaca`, `harmful_behaviors`) tienen sus propias condiciones que deben revisarse.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ahpah/Pack-of-Pups-Heretic-GGUF
- Descarga directa del GGUF: https://huggingface.co/ahpah/Pack-of-Pups-Heretic-GGUF/resolve/main/Pack-of-Pups-Heretic-Q3_K_S.gguf?download=true
- Modelo base LoyalAI/Pack-of-Pups: https://huggingface.co/LoyalAI/Pack-of-Pups/tree/0fd0bfd5114e9bb85a1423a2908c6eac22ccdc66
- Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Heretic (herramienta de edición): https://github.com/p-e-w/heretic
- Conversión GGUF de Hugme06: https://huggingface.co/Hugme06/Pack-of-Pups-GGUF
- Trabajo de repacking de DogukanUrker: https://huggingface.co/DogukanUrker/Pack-of-Pups-PTQ1_S-GGUF
- Mapeo Qwen4Exp en llama.cpp: https://github.com/ggml-org/llama.cpp/blob/b13580/conversion/qwen4exp.py
- Release de llama.cpp b13580: https://github.com/ggml-org/llama.cpp/releases/tag/b13580
- Dataset harmless_alpaca: https://huggingface.co/datasets/mlabonne/harmless_alpaca
- Dataset harmful_behaviors: https://huggingface.co/datasets/mlabonne/harmful_behaviors
