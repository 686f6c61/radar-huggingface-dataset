# arthuryeti/advnt-vision-9b

## Resumen

advnt-vision-9b es un modelo de visión-lenguaje de 9B parámetros afinado por el desarrollador independiente arthuryeti a partir de Qwen/Qwen3.5-9B. Su propósito concreto es el grounding de interfaces móviles: transformar capturas de pantalla en bruto de iOS y Android en coordenadas exactas de pulsación [x, y] y acciones estructuradas, sin pipeline de OCR, sin superposición de cajas delimitadoras y sin árbol de accesibilidad en tiempo de inferencia.

El modelo aborda un problema clásico de los agentes móviles: los sistemas basados en OCR se degradan cuando el OCR falla o no detecta un icono sin etiqueta. Al entrenarse directamente sobre capturas crudas, elimina esa dependencia, reduce la latencia del pipeline y recupera iconos no etiquetados. Según la model card, alcanza un 94,21 % de precisión global en ScreenSpot-v2 Mobile con cero OCR.

Se distribuye en formato GGUF (Q4_K_M más un proyector multimodal BF16) para ejecutarse con llama.cpp en GPUs de consumo, con 6,6 GiB de VRAM y 702 ms de latencia mediana en una RTX 4080. La licencia Apache 2.0 y la inclusión del cliente de inferencia y el código de evaluación en GitHub lo hacen apto para uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (base Qwen3.5-9B con proyector y encoder de visión) |
| Parámetros totales | 8.953.803.264 (8,95B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens (configuración de referencia en llama-server) |
| Tipos de cuantización | Q4_K_M (pesos del lenguaje); proyector multimodal en BF16 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un transformer denso de 9B parámetros, y añade un encoder y proyector de visión afinado que se distribuye por separado en BF16 (880 MB). Los pesos del lenguaje y la LoRA fusionada se empaquetan en un único GGUF Q4_K_M de 5,3 GB. La entrada visual se procesa con un límite de lado máximo de 1152 píxeles y un máximo de 1.048.576 píxeles, con un mínimo de 1024 tokens de imagen.

El entrenamiento se realizó sobre el dataset lmms-lab/ScreenSpot-v2, con el objetivo de mapear capturas crudas a coordenadas normalizadas en el rango 0..1000 y a un conjunto cerrado de acciones (tap, double_tap, long_press, type, clear_field, swipe en cuatro direcciones, home, wait, handoff, done, give_up). La innovación principal es el enfoque zero-OCR: no se usan cajas de OCR ni árboles de accesibilidad como entrada, lo que según el autor evita la degradación de los modelos entrenados con OCR cuando este falla (un 67,57 % en UX real de iOS para su anterior modelo de 9B entrenado con OCR, frente al 94,02 % de esta versión). No se detallan en la información disponible el número de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Grounding de GUI móvil: devuelve coordenadas [x, y] exactas del centro del control objetivo sobre capturas de iOS y Android.
- Grounding de texto e iconos sin etiqueta: 99,22 % en texto y 87,43 % en iconos no etiquetados en ScreenSpot-v2 Mobile.
- Generación de acciones estructuradas en JSON con un campo de razonamiento breve (thought) y un campo de acción.
- Conjunto cerrado de acciones móviles: tap, double_tap, long_press, type, clear_field, swipe_up, swipe_down, swipe_left, swipe_right, home, wait, handoff, done, give_up.
- Manejo de capas de UI: el prompt de sistema indica comprobar primero la capa superior e ignorar controles atenuados tras modales o bottom sheets.
- Salida JSON fiable: 0 errores de parseo en las 566 peticiones del benchmark.
- Modo de razonamiento desactivable mediante enable_thinking en el chat template.
- Capacidades multilingües: limitadas al inglés según la model card.
- No se documentan capacidades de audio ni de tool calling genérico fuera del esquema de acciones móviles.

## Casos de uso

- Agentes móviles autónomos: el modelo recibe la captura de pantalla y devuelve la siguiente acción con coordenadas, lo que permite construir bucles de control sobre iOS y Android sin depender de árboles de accesibilidad ni de OCR.
- Pruebas automatizadas de apps móviles: integrado en pipelines de CI/CD, puede localizar y pulsar controles a partir de capturas reales, sustituyendo selectores frágiles por grounding visual.
- Automatización de tareas repetitivas en el teléfono: rellenar formularios, navegar por ajustes o cambiar preferencias mediante la acción type con campo nombrado y las acciones de swipe.
- Asistentes de accesibilidad: interpretar la pantalla y señalar el control relevante para usuarios con dificultades de interacción, con latencia inferior al segundo en GPU de consumo.
- Evaluación y monitorización de UX: recorrer flujos de la app y verificar que los elementos esperados son localizables, detectando regresiones visuales.
- Investigación en agentes multimodales: banco de pruebas reproducible con código de evaluación publicado, útil para comparar estrategias de grounding con y sin OCR.
- Despliegue en local o en el borde: con 6,6 GiB de VRAM en Q4_K_M, cabe en estaciones de trabajo con una sola GPU y permite procesar capturas sin enviar datos de pantalla a servicios externos.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente), evaluados con el mismo harness local de llama-server en una RTX 4080, sin OCR ni árboles de accesibilidad:

| Modelo | ScreenSpot-v2 Mobile (449) | Texto (258) | Iconos (191) | Latencia p50 | VRAM | UX real iOS interna | Errores de parseo |
|---|---|---|---|---|---|---|---|
| advnt-vision-9b (Q4_K_M) | 94,21 % (423/449) | 99,22 % | 87,43 % | 702 ms | 6,6 GiB | 94,02 % (110/117) | 0 |
| qwen3.5-9b-ocrfree-v1 (Q4_K_M) | 93,54 % (420/449) | 98,84 % | 86,39 % | 635 ms | 6,7 GiB | 92,31 % (108/117) | 0 |
| qwen3.5-4b-ocrfree-v1 (Q4_K_M) | 91,98 % (413/449) | 97,67 % | 84,29 % | 426 ms | 4,2 GiB | 94,59 % (105/111) | 0 |
| qwen3.5-9b-ocr-v4 (entrenado con OCR, ejecutado en crudo) | 89,09 % (400/449) | 96,90 % | 78,53 % | 726 ms | 6,7 GiB | 67,57 % (75/111) | 8 |
| Qwen3.5-4B (zero-shot de serie) | 82,63 % (371/449) | 89,92 % | 72,77 % | no disponible | no disponible | no disponible | no disponible |

El desglose por plataforma indica 100 % en texto de Android y 98,5 % en texto de iOS. La ganancia frente al Qwen3.5-4B de serie es de +14,6 puntos en iconos no etiquetados.

## Requisitos de hardware

- VRAM estimada: 6,6 GiB con Q4_K_M más el proyector BF16 (880 MB), medido en una RTX 4080.
- GPU recomendadas: RTX 4080 (referencia del autor); por encima, A100 o H100 para mayor throughput; cualquier GPU con al menos 8 GB de VRAM debería poder alojar la configuración Q4_K_M.
- GPU de consumo: sí, cabe en tarjetas de 8 GB o más; el autor no documenta pruebas en gamas inferiores.
- Despliegue: llama.cpp mediante llama-server, con los parámetros de referencia (image-min-tokens 1024, ctx-size 16384, n-gpu-layers 999, flash-attn, caché K/V en q8_0, batch 1024, ubatch 512). El tag endpoints_compatible sugiere compatibilidad con endpoints tipo OpenAI. No se documentan opciones con vLLM, TGI u Ollama.
- Latencia y throughput: 702 ms de latencia mediana (p50) por petición en RTX 4080; no se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | ScreenSpot-v2 Mobile | Licencia | Formato |
|---|---|---|---|---|---|
| advnt-vision-9b | 8,95B | 16.384 | 94,21 % | Apache 2.0 | GGUF |
| qwen3.5-9b-ocrfree-v1 | ~9B | no disponible | 93,54 % | no disponible | GGUF |
| qwen3.5-4b-ocrfree-v1 | ~4B | no disponible | 91,98 % | no disponible | GGUF |
| Qwen3.5-4B (zero-shot) | ~4B | no disponible | 82,63 % | no disponible | no disponible |

La comparativa se limita a variantes del mismo linaje Qwen3.5 citadas por el autor; no se dispone de datos de otros modelos de grounding de GUI en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no están verificados de forma independiente (verified: false en el model-index).
- El modelo solo declara soporte de inglés; el rendimiento en otras lenguas no está evaluado.
- El ámbito es el grounding de GUI móvil (iOS y Android); no se documenta su rendimiento en escritorio, web u otras tareas de visión general.
- El conjunto de acciones está cerrado; usos fuera de ese esquema requieren adaptación del prompt y no están garantizados.
- Riesgo de alucinación de coordenadas en pantallas atípicas, con elementos muy pequeños o con capas de UI no vistas en entrenamiento; el autor incluye la acción give_up como salvaguarda.
- La evaluación se realizó con temperatura 0.0 y thinking desactivado; desviarse de esa configuración puede alterar la fiabilidad del JSON.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene revisar las condiciones del modelo base Qwen3.5-9B.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que la validación por parte de la comunidad es aún inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/arthuryeti/advnt-vision-9b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio GitHub (cliente de inferencia y código de evaluación): https://github.com/arthuryeti/advnt-vision-9b
- Dataset de evaluación: https://huggingface.co/datasets/lmms-lab/ScreenSpot-v2
- Proyector multimodal: https://huggingface.co/arthuryeti/advnt-vision-9b/resolve/main/mmproj-advnt-vision-9b-BF16.gguf
