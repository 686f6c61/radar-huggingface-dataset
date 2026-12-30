# manina-ai/Manina-4B-HD-1.0

## Resumen

Manina-4B-HD-1.0 es un modelo de grounding visual (localización de elementos de interfaz) de 4.659.865.088 parámetros (≈4,66 B), desarrollado por Manina AI sobre el modelo base Qwen/Qwen3.5-4B. Su tarea es localizar elementos de interfaz a partir de capturas de pantalla en bruto (móvil, escritorio y web) en una única pasada de inferencia: en lugar de generar dígitos de coordenadas token a token, una cabeza de lectura espacial ligera (`manina_locator`, almacenada en `locator.safetensors`) predice sobre la propia representación visual la presencia del objetivo, la caja normalizada `[x1, y1, x2, y2]`, el punto de clic `(x, y)` y la confianza de localización.

El modelo destaca por su eficiencia de contexto visual: trabaja con un presupuesto máximo de 1.280 tokens visuales (32x32 px por token visual fusionado) y sin recortes de zoom en varios turnos, lo que reduce el coste de inferencia frente a enfoques que iteran sobre la imagen. Sus cifras publicadas en ScreenSpot-v2 son competitivas frente a modelos de grounding de 8B e incluso por encima de ellos en el subconjunto móvil (96,81 % en 501 elementos).

Es relevante ahora porque el uso de agentes móviles y de escritorio (computer use) exige localizar objetivos en pantallas reales con latencia baja y coste contenido, y este modelo apuesta por un head espacial congelado para reproducibilidad del paper asociado (arXiv:2612.00985), con variantes posteriores (1.1 y GGUF) pensadas para despliegue cuantizado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language sobre Qwen/Qwen3.5-4B (transformer multimodal) con cabeza de lectura espacial `manina_locator` (`locator.safetensors`) |
| Parámetros totales | 4.659.865.088 (≈4,66 B) según metadatos del Hub |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible; presupuesto visual máximo de 1.280 tokens visuales (32x32 px por token visual fusionado) |
| Tipos de cuantización | no disponible en esta variante; el autor recomienda usar Manina-4B-HD-1.1-GGUF (p. ej. Q4_K_M) para cuantización |
| Idiomas soportados | no disponible (se cita grounding en inglés y chino simplificado denso) |
| Licencia | manina-research-1.0 (`license: other`) |
| Formato de pesos | safetensors (repo de 9,4 GB); no compatible directamente con `convert_hf_to_gguf.py` por depender de `locator.safetensors` |

## Arquitectura y entrenamiento

Manina-4B-HD-1.0 parte de Qwen/Qwen3.5-4B (pipeline `image-text-to-text`, librería `transformers`) y le añade una cabeza de decodificación espacial (`manina_locator`) que se aplica en una sola pasada sobre las representaciones visuales. La salida es multimodal en el sentido funcional: probabilidad de presencia del objetivo, caja delimitadora normalizada, punto de clic y puntuación de calidad de localización. La capa visual se fusiona a 32x32 px por token, con un tope de 1.280 tokens visuales por captura, lo que evita el coste de estrategias de zoom iterativo.

El material proporcionado no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. Sí se indica que la cabeza `locator.safetensors` se mantiene congelada en esta versión 1.0 para reproducir exactamente los resultados de arXiv:2612.00985, y que la versión 1.1 añade generación nativa de `{"bbox_2d": [x1, y1, x2, y2]}` compatible con GGUF y con la etiqueta think (la model card menciona etiquetas think y un uso con `--think=false` en Ollama).

## Capacidades

- Grounding de elementos de interfaz a partir de capturas de pantalla en bruto, en una sola pasada de inferencia.
- Localización en móvil, escritorio y web (subconjuntos de ScreenSpot-v2).
- Predicción conjunta de caja normalizada `[x1, y1, x2, y2]`, punto de clic `(x, y)` y confianza de localización.
- Grounding bilingüe inglés / chino simplificado en interfaces reales de móvil.
- Uso orientado a agentes móviles y computer use (GUI grounding).
- Integración con `transformers` y con el script `manina_hd.py` (~139 líneas, dependencias: `torch`, `transformers`, `safetensors`, `Pillow`).
- Soporte de endpoints compatibles (`endpoints_compatible` en los metadatos del Hub).
- No se declaran capacidades de audio ni de generación de texto libre como objetivo principal.

## Casos de uso

- Automatización de agentes móviles: dado un objetivo en lenguaje natural ("icono de Ajustes"), el modelo devuelve un punto de clic sobre la captura en una sola pasada, lo que permite controlar un iPhone o Android real desde un PC con latencia baja.
- Agentes de computer use en escritorio: localizar botones, campos y menús en capturas de escritorio (subconjunto Desktop de ScreenSpot-v2) para pipelines de RPA donde no hay acceso al árbol de accesibilidad.
- Automatización web: grounding sobre capturas de páginas (subconjunto Web de ScreenSpot-v2) para tareas de scraping interactivo o pruebas E2E con paso de clic generado por modelo.
- Asistentes de accesibilidad: convertir una instrucción vocal o textual en coordenadas de toque sobre interfaces con iconos no etiquetados (el autor reporta 93,36 % en iconos móviles sin etiqueta).
- Superapps densas en chino: el modelo mantiene más del 93 % de grounding en una sola pasada en interfaces reales densas en chino simplificado, útil para automatización de apps de comercio o mensajería.
- Evaluación e investigación en grounding: la variante 1.0 con la cabeza congelada sirve para reproducir resultados de arXiv:2612.00985 y como línea base al comparar nuevos head espaciales.
- Prototipado rápido sin GPU local: el autor ofrece una demo en ZeroGPU Space (~300 ms de verificación en navegador) y una API hospedada (Manina-4B-Lite, 640 tokens, 0,30 USD por 1.000 llamadas) para validar casos antes de desplegar en local.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| ScreenSpot-v2 mobile (501) | 96,81 % (485/501) | 93,36 % en iconos móviles sin etiqueta (197/211); 99,31 % en texto móvil (288/290) |
| ScreenSpot-v2 Overall (1.272), `support_kl` | 94,18 % (1.198/1.272) | Desktop 317/334, Web 396/437, Mobile 485/501 |
| ScreenSpot-v2 Overall (1.272), `support_kl_iou` | 94,34 % (1.200/1.272) | — |
| Comparación con UI-Venus-1.5-8B en ScreenSpot-v2 mobile | 485/501 frente a 484/501 | El modelo de 4B supera al de 8B en este subconjunto según el autor |
| Reducción de error frente a Qwen/Qwen3.5-4B (móvil, mismo presupuesto) | 36,4 % menos error en iconos | Dato declarado en la model card |
| Ranking público | #3 en iOSWorld (Vision-only) | Según el badge de Papers with Code enlazado en la model card |
| Grounding bilingüe en teléfonos reales | 93 %+ en una pasada (inglés 92,6 %+, chino simplificado 93,9 %+) | Medido por el autor |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Como referencia orientativa, un modelo de ≈4,66 B en BF16 requiere del orden de 9-10 GB de pesos; el repo ocupa 9,4 GB, coherente con pesos en BF16 y la cabeza `locator.safetensors`. La cuantización a 4 bits reduce la huella a la mitad aproximadamente, pero no hay cifras oficiales publicadas para esta variante.
- GPU recomendadas: no disponible; el autor enlaza a una demo en ZeroGPU (Hugging Face) y sugiere ejecución local, sin declarar GPUs objetivo.
- ¿Cabe en GPU de consumo? No confirmado; con ≈4,66 B de parámetros es razonable en GPUs de 12-24 GB en BF16 o en 8-12 GB cuantizado, pero esta cifra es estimación, no dato publicado.
- Despliegue: `transformers` con el script `manina_hd.py` para la variante 1.0. La model card advierte de que `convert_hf_to_gguf.py` no es directamente compatible con 1.0 por la dependencia de `locator.safetensors`; para GGUF, llama.cpp, Ollama y LM Studio recomienda `manina-ai/Manina-4B-HD-1.1` o `manina-ai/Manina-4B-HD-1.1-GGUF`.
- Latencia y throughput: ~300 ms de verificación en vivo en el Space ZeroGPU del autor. No se publican cifras de tokens por segundo ni de latencia en GPU local.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / presupuesto visual | ScreenSpot-v2 mobile | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Manina-4B-HD-1.0 | ≈4,66 B | 1.280 tokens visuales por captura | 96,81 % (485/501) | manina-research-1.0 | Hugging Face, Space, API hospedada |
| UI-Venus-1.5-8B | 8 B | no disponible | 96,6 % (484/501) | no disponible | citado por el autor como comparativa |
| Qwen/Qwen3.5-4B (base) | 4 B | no disponible | referencia de error móvil (el head reduce 36,4 % el error) | no disponible | Hugging Face (modelo base) |
| Manina-4B-HD-1.1 / 1.1-GGUF | ≈4 B | no disponible | no disponible | manina-research-1.0 | Hugging Face (GGUF Q4_K_M, LM Studio, Ollama) |

No se dispone de datos de otros modelos de grounding móvil de referencia en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible.
- Riesgo de alucinación: el modelo predice presencia, caja, punto y confianza; conviene filtrar por la puntuación de confianza antes de ejecutar una acción, ya que no se publican tasas de falsos positivos por fuera de los conjuntos de evaluación.
- Limitaciones de contexto: el presupuesto de 1.280 tokens visuales y la fusión a 32x32 px por token pueden degradar la precisión en elementos muy pequeños o interfaces de altísima densidad; no hay estudio publicado de esa frontera.
- Idiomas: los idiomas oficialmente soportados aparecen como "no disponibles" en los metadatos; el autor solo reporta inglés y chino simplificado.
- Licencia: `manina-research-1.0`, etiquetada como `other`. Sus términos comerciales no se detallan en la información disponible; deben revisarse en el archivo LICENSE del repositorio antes de un uso en producción.
- Compatibilidad: la variante 1.0 no es convertible directamente a GGUF con `convert_hf_to_gguf.py` por su dependencia de `locator.safetensors`; para despliegue cuantizado hay que usar la familia 1.1.
- La model card incluye promoción comercial de la API de Manina AI con crédito gratuito y precios (0,30 USD por 1.000 llamadas); conviene separar esa información de las cifras técnicas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/manina-ai/Manina-4B-HD-1.0
- Paper: https://arxiv.org/abs/2612.00985
- Variante 1.1: https://huggingface.co/manina-ai/Manina-4B-HD-1.1
- Variante 1.1 GGUF: https://huggingface.co/manina-ai/Manina-4B-HD-1.1-GGUF
- Demo interactiva: https://huggingface.co/spaces/henryht11111/Manina-4B-HD-1.0-Demo
- Repositorio del agente móvil: https://github.com/onehumanbeing/esp32-iphone-agent
- Página de Manina AI: https://manina.ai/llm
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
