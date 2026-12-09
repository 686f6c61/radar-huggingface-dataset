# master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-NVFP4-Basalt

## Resumen

Jumping-Omni-Gemma-4-26B-A4B-Uncensored-NVFP4-Basalt es un empaquetado cuantizado en NVFP4 del modelo base master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored, publicado por el usuario master-is-six. Se trata de una variante "uncensored" (sin los filtros de alineamiento habituales) construida sobre una arquitectura Gemma 4 de tipo MoE con 26B de parámetros totales y 4B activos por token, según se deduce de la nomenclatura "26B-A4B". El paquete está orientado a GPUs NVIDIA Blackwell, que son las únicas que soportan nativamente el formato NVFP4.

El modelo es multimodal de entrada (image-text-to-text) e incluye la torre de visión nativa `gemma4v`. El repositorio ocupa 18,0 GB y el pack NVFP4 declarado pesa 16,77 GiB, con verificación SHA-256. La licencia es Apache 2.0.

La relevancia de esta ficha es doble: por un lado, documenta una cuantización de precisión ultrabaja (4 bits FP) pensada para inferencia eficiente en hardware Blackwell; por otro, advierte de que se trata de un modelo derivado, sin métricas publicadas, con 0 descargas y 0 likes en el momento de la consulta, lo que limita cualquier evaluación de calidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Gemma 4 MoE (según nomenclatura 26B-A4B); multimodal image-text-to-text |
| Parámetros totales | 26B (según nomenclatura del modelo base) |
| Parámetros activos | 4B (según nomenclatura A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | NVFP4 (4 bits floating point, nativo Blackwell) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | NVFP4 empaquetado para runtime Basalt (no safetensors/GGUF estándar) |
| Tamaño del repositorio | 18,0 GB (pack NVFP4 declarado: 16,77 GiB) |
| Verificación de integridad | SHA-256 |
| Librería | basalt |
| Hardware objetivo | NVIDIA Blackwell (NVFP4 nativo) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a Gemma 4 en configuración MoE con 26B de parámetros totales y 4B activos, según la nomenclatura del identificador. El modelo base añade una torre de visión nativa (`gemma4v`), lo que lo convierte en un modelo image-text-to-text. Esta variante concreta no es un modelo entrenado desde cero, sino una cuantización NVFP4 del modelo master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored, que a su vez es una versión "post-trained" y "uncensored" del Gemma 4 original.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO en el modelo base. La cuantización NVFP4 es una técnica de compresión a 4 bits con escala de bloque (block scaling) que NVIDIA introdujo con la arquitectura Blackwell; el runtime Basalt es el encargado de desempaquetar y ejecutar estos pesos. No se documentan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y razonamiento multimodal: al ser image-text-to-text, acepta imágenes y texto como entrada.
- Procesamiento de imágenes: incluye la torre de visión nativa `gemma4v` según la model card.
- Modo "uncensored": el modelo base se presenta como post-entrenado sin los filtros de alineamiento habituales, lo que implica que no rechazará solicitudes por contenido sensible (con los riesgos asociados).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (los idiomas no están declarados en la model card).
- Capacidades especiales (thinking mode, audio): no disponible.

## Casos de uso

- Investigación sobre cuantización NVFP4: el pack permite medir la degradación de calidad de un modelo MoE de 26B al comprimirlo a 4 bits FP en GPUs Blackwell, comparándolo con el modelo base en BF16.
- Despliegue de bajo coste en hardware Blackwell: al pesar 16,77 GiB, cabe en GPUs de 24 GB o más, permitiendo servir un modelo multimodal de 26B en una sola tarjeta de gama profesional.
- Prototipado de aplicaciones image-text-to-text: útil para construir demos de descripción de imágenes, VQA o extracción de información de documentos donde no se requiere alineamiento estricto.
- Evaluación de modelos "uncensored" en entornos controlados: investigadores que estudian el comportamiento de modelos sin filtros pueden usar esta variante como referencia, siempre en un entorno aislado.
- Generación de contenido creativo sin restricciones de plantilla: para casos donde el equipo necesita explorar respuestas no filtradas y asume la revisión humana posterior.
- Benchmarking de runtimes Basalt: sirve para validar el desempaquetado NVFP4 y el rendimiento del runtime frente a alternativas como vLLM o llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el pack NVFP4 ocupa 16,77 GiB, por lo que se necesita al menos 20-24 GB de VRAM para inferencia con overhead de activaciones y caché KV.
- GPU recomendadas: NVIDIA Blackwell (B100, B200, RTX 50 series) por el soporte nativo de NVFP4. No se garantiza funcionamiento en arquitecturas anteriores (Ampere, Hopper) sin emulación.
- ¿Cabe en consumer GPU? Sí, en teoría, en GPUs Blackwell de 24 GB o más (por ejemplo, RTX 5090 si dispone de 24 GB o más), siempre que el runtime Basalt esté disponible para esa plataforma.
- Opciones de despliegue: runtime Basalt (librería declarada). No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jumping-Omni-Gemma-4-26B-A4B-Uncensored-NVFP4-Basalt | 26B totales / 4B activos | no disponible | NVFP4 | Apache 2.0 | Hugging Face, 0 descargas |
| Jumping-Omni-Gemma-4-26B-A4B-Uncensored (base) | 26B totales / 4B activos | no disponible | BF16 (presumible) | Apache 2.0 | Hugging Face |
| Gemma 4 26B-A4B (original de Google) | 26B totales / 4B activos | no disponible | BF16 | Gemma license | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo derivado sin benchmarks: no hay métricas publicadas que permitan evaluar la pérdida de calidad respecto al modelo base en BF16.
- Riesgo de alucinación: no cuantificado; los modelos "uncensored" suelen presentar mayor tendencia a generar contenido no verificado al eliminar el alineamiento.
- Sesgos conocidos: no documentados, pero al derivar de Gemma 4 hereda los sesgos del modelo original, potencialmente amplificados por la falta de filtros.
- Contenido sin filtros: la variante "uncensored" puede generar contenido ofensivo, ilegal o peligroso. No es apta para aplicaciones de cara al público sin moderación adicional.
- Compatibilidad de hardware limitada: NVFP4 requiere GPUs Blackwell; no funciona en Ampere o Hopper sin emulación, y el runtime Basalt tiene un ecosistema reducido.
- Idiomas no declarados: no se puede asumir cobertura multilingüe sin verificación.
- Contexto no documentado: se desconoce la ventana de contexto real, lo que impide planificar casos de uso con documentos largos.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; el modelo base "uncensored" puede tener implicaciones legales según jurisdicción.
- Repositorio sin tracción: 0 descargas y 0 likes indican que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-NVFP4-Basalt
- Modelo base: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
