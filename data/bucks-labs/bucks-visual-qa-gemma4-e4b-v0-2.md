# bucks-labs/bucks-visual-qa-gemma4-e4b-v0.2

## Resumen

Bucks-VisualQA-Gemma4-E4B-v0.2 es un modelo de vision-lenguaje (pipeline `image-text-to-text`) desarrollado por Bucks Labs LLC, obtenido mediante un ajuste fino con LoRA en precisión `bf16` sobre `unsloth/gemma-4-E4B-it`. Su propósito es doble: por un lado actúa como crítico de defectos de interfaz de usuario (modo `audit`), emitiendo informes JSON estrictos con categorías de defecto y cajas delimitadoras normalizadas; por otro, funciona como localizador de controles GUI y parser interactivo de pantallas (modos `ground` y `parse`) orientado a la ruta `noca/parser` de NVIDIA NOCA.

El modelo se entrenó en una NVIDIA DGX Spark (GB10) con LoRA de rango 16 y alfa 32, `max_soft_tokens=560`, redimensionado `"max"` y entrenamiento restringido a respuestas (`train_on_responses_only=True`). Destaca por su salida JSON determinista en modo no-thinking, pensada para integrarse en pipelines automatizados de testing de UI y en agentes que necesitan coordenadas de clic fiables.

Su relevancia actual radica en que combina en un único checkpoint tareas normalmente separadas (auditoría visual de defectos y grounding de elementos de interfaz) con validación estricta de esquema del 100 % en ambos conjuntos de holdout, lo que lo hace apto para sistemas de control de calidad y automatización de pruebas de interfaz.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal de la familia Gemma 4 (variante E4B), ajuste fino con LoRA (`r=16`, `alpha=32`, `bf16`) |
| Parametros totales | No disponible (el recuento de parámetros del repositorio no está verificado; no debe inferirse del tamaño de los pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | `max_soft_tokens=560` durante el entrenamiento; longitud de contexto máxima no disponible |
| Tipos de cuantizacion | No disponible (el repositorio incluye pesos `safetensors` y una variante `gguf`, sin detalle de cuantizaciones concretas) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `safetensors` y `gguf` |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/gemma-4-E4B-it`, un modelo multimodal de la familia Gemma 4 en su variante E4B, y se ajusta mediante LoRA en precisión `bf16` con `r=16` y `alpha=32`. El entrenamiento se realizó en una NVIDIA DGX Spark (GB10) con `max_soft_tokens=560`, política de redimensionado `"max"` y `train_on_responses_only=True`, es decir, la pérdida se calcula únicamente sobre los tokens de respuesta. La inferencia se configura en modo no-thinking determinista con salida JSON, sin invocar las etiquetas think del modelo base.

El ajuste cubre dos esquemas de salida: `schemas/visual_qa_report.schema.json` para el modo `audit`, con veredictos sobre `layout_overlap`, `text_clipping`, `blank_compositor`, `z_index_collision`, `missing_asset`, `stuck_loading_state` y `frame_pacing_hitch`, cajas normalizadas en rango `0-1000` con orden `[y1, x1, y2, x2]` y un `coder_handoff_prompt`; y `schemas/visual_grounding_report.schema.json` para los modos `ground` y `parse`. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO.

## Capacidades

- Auditoría visual de defectos de interfaz (`audit`): clasificación de siete categorías de defecto con cajas normalizadas `[y1, x1, y2, x2]` en escala `0-1000` y generación de `coder_handoff_prompt`.
- Localización de controles GUI (`ground`): devuelve `found`, `action_type`, `target_label`, `bbox`, `click_point`, `confidence` y `ui_defect_warning`.
- Parseo interactivo de pantallas (`parse`): extrae hasta 25 elementos interactivos con `id`, `role`, `label`, `bbox` y `center`, compatible con la ruta `--capability parser` de NVIDIA NOCA.
- Salida JSON estricta conforme a esquemas, con validez de esquema del 100 % en los dos conjuntos de holdout evaluados.
- Inferencia determinista en modo no-thinking.
- Integración conversacional (`image-text-to-text`, etiqueta `conversational`).
- Soporte de tool calling, razonamiento matemático general, agentes multi-paso y capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Automatización de pruebas de interfaz: el modelo recibe capturas de pantalla y devuelve la caja y el punto de clic de un control descrito en lenguaje natural (`click_point`), lo que permite generar pasos de interacción en suites de UI testing sin selectores DOM.
- Regresión visual en CI/CD: el modo `audit` clasifica defectos como `layout_overlap` o `text_clipping` y emite un `coder_handoff_prompt` que puede adjuntarse automáticamente al informe de un fallo de build.
- Control de calidad de maquetación en aplicaciones móviles o de escritorio: las cajas normalizadas `0-1000` son independientes de la resolución, lo que facilita comparar capturas de distintos dispositivos.
- Parseo de pantallas para agentes guiados por visión: el modo `parse` extrae hasta 25 elementos interactivos con rol, etiqueta y centro, suficientes para construir un grafo de acciones en un agente de automatización.
- Detección de estados de carga bloqueados: la categoría `stuck_loading_state` permite monitorizar capturas periódicas de una aplicación y alertar cuando un spinner permanece visible más allá de un umbral.
- Auditoría de recursos faltantes en preproducción: `missing_asset` y `z_index_collision` detectan imágenes no cargadas y solapamientos de capas antes de un despliegue.
- Evaluación de accesibilidad asistida por visión: la combinación de `target_label`, `role` y `bbox` sirve para comprobar que los controles etiquetados son localizables y están dentro de la ventana visible.

## Benchmarks y rendimiento

Los únicos datos publicados son las métricas de los dos holdouts internos del autor, no benchmarks estándar del sector.

Gate 1 — modo `audit`, 60 fotogramas de holdout de `v0.1`:

| Metrica | Umbral | `v0.1` | `v0.2` | Estado |
|---|---|---|---|---|
| Validez estricta de esquema (`visual_qa_report`) | >= 98,0 % | 100,0 % | 100,0 % | PASS |
| F1 de Pass/Fail | >= 96,0 % | 98,7 % | 100,0 % | PASS |
| Micro-F1 de categoría de defecto | — | 96,7 % | 98,9 % | — |
| IoU medio de caja delimitadora | >= 0,900 | 0,947 | 0,951 | PASS |
| Coincidencia exacta de estado | — | 98,3 % | 100,0 % | — |
| Latencia media en GB10 (s/fotograma) | — | 20,55 | 9,21 | — |

Gate 2 — modos `ground` y `parse`, 90 fotogramas disjuntos:

| Metrica | Umbral | `v0.2` | Estado |
|---|---|---|---|
| Validez estricta de esquema combinada (90 fotogramas) | >= 98,0 % | 100,0 % | PASS |
| Punto de clic dentro de la bbox GT (65 fotogramas `ground`) | >= 80,0 % | 83,1 % (54/65) | PASS |
| IoU medio de grounding | — | 0,581 | — |
| Exactitud de tipo de acción | — | 98,5 % | — |
| Validez estricta de esquema en `parse` (25 fotogramas) | — | 100,0 % | — |
| Tasa de acierto del centro del elemento GT en `parse` | — | 76,9 % | — |
| Recall de elementos GT (`IoU >= 0,50`) | — | 73,8 % (IoU medio emparejado 0,980) | — |
| Latencia media en GB10 (s/fotograma) | — | 14,71 | — |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 22,5 GB, pero el recuento de parámetros no está verificado y no debe derivarse de los pesos.
- GPU recomendadas: no disponible de forma explícita. El entrenamiento y la medición de latencia se realizaron en una NVIDIA DGX Spark (GB10), con 9,21 s/fotograma en modo `audit` y 14,71 s/fotograma en modo `ground`/`parse`.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: el repositorio incluye pesos `safetensors` y `gguf`, lo que permite servir el modelo con llama.cpp o con motores compatibles con GGUF; no se documentan configuraciones específicas para vLLM, Ollama ni TGI.
- Latencia y throughput: las únicas cifras publicadas son las latencias medias por fotograma en GB10 indicadas arriba; no se ha publicado throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bucks-labs/bucks-visual-qa-gemma4-e4b-v0.2 | No disponible | `max_soft_tokens=560` en entrenamiento | Gate 1: esquema 100 %, F1 100 %, IoU 0,951. Gate 2: clic en bbox 83,1 %, IoU 0,581 | Apache-2.0 | Hugging Face (`safetensors` y `gguf`) |
| unsloth/gemma-4-E4B-it (modelo base) | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| Alternativas de grounding de GUI o auditoría visual de UI | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks del modelo base ni de alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- El recuento de parámetros del repositorio aparece marcado como no verificado; no se deben inferir tamaño de pesos ni requisitos de VRAM a partir de él.
- El IoU medio de grounding es 0,581, sustancialmente inferior al del modo `audit` (0,951): las cajas de localización de controles son aproximadas y no deben usarse como verdad de referencia sin validación.
- El punto de clic cae dentro de la bbox de referencia en el 83,1 % de los casos (54 de 65), de modo que en torno a uno de cada seis clics quedaría fuera del objetivo.
- El modo `parse` logra un recall de elementos con `IoU >= 0,50` del 73,8 % y una tasa de acierto del centro del 76,9 %; en pantallas con más de 25 controles interactivos la extracción queda truncada por diseño.
- Latencia medida únicamente en NVIDIA DGX Spark (GB10): 9,21 s/fotograma en `audit` y 14,71 s/fotograma en `ground`/`parse`, valores no aptos para casos de uso en tiempo real sin optimización adicional.
- Los resultados provienen de conjuntos de holdout internos del autor (60 y 90 fotogramas), de tamaño reducido y sin comparación con benchmarks externos.
- El modelo está especializado en salida JSON conforme a dos esquemas concretos; usarlo fuera de esos esquemas puede degradar la calidad de la respuesta.
- Se desconocen los idiomas soportados y el comportamiento fuera de capturas de interfaz; no se han documentado sesgos específicos.
- Licencia Apache-2.0, que permite uso comercial con atribución y sin garantía; conviene revisar las condiciones del modelo base `unsloth/gemma-4-E4B-it`, cuya licencia no se detalla en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bucks-labs/bucks-visual-qa-gemma4-e4b-v0.2
- Sitio del autor: https://buckslabs.com
- Modelo base: https://huggingface.co/unsloth/gemma-4-E4B-it
- Los resultados de búsqueda web obtenidos corresponden a la franquicia de baloncesto Milwaukee Bucks y no guardan relación con este modelo; no se han encontrado papers, blogs, repositorios ni demos adicionales relevantes.
