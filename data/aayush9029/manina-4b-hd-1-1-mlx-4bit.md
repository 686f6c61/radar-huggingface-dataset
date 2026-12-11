# Aayush9029/Manina-4B-HD-1.1-MLX-4bit

## Resumen

Manina-4B-HD-1.1-MLX-4bit es una conversión a formato MLX y cuantización a 4 bits del modelo multimodal Manina-4B-HD-1.1, desarrollado originalmente por Manina AI (Henry Yuan) y convertido por Aayush9029 para su ejecución en Apple Silicon. El modelo resuelve una tarea muy concreta: el *GUI grounding* o localización de elementos de interfaz en capturas de pantalla. Dada una imagen de pantalla y una descripción en lenguaje natural de un elemento ("share button in the top bar"), devuelve su caja delimitadora en coordenadas normalizadas 0–1000 en formato JSON.

Se trata de un modelo de 4.539.265.536 parámetros (aproximadamente 4,5 mil millones) construido sobre la arquitectura Qwen3.5, con pipeline `image-text-to-text`. La conversión emplea `mlx-vlm` 0.8.4 con cuantización afín de grupo 64 a 4 bits, lo que reduce el peso del repositorio a 3,1 GB y el pico de memoria en inferencia a 4,6 GB, frente a los 10,3 GB de la versión bf16 de referencia.

Su relevancia actual radica en que habilita agentes móviles y automatización de interfaz en hardware de consumo Apple (probado en un M4 Pro), manteniendo una tasa de acierto de 95/100 en una muestra de ScreenSpot-v2 móvil, incluso ligeramente superior a la referencia bf16 (94/100). La licencia, no obstante, restringe el uso a investigación no comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basada en Qwen3.5 (visión-lenguaje) con cabeza de lectura espacial |
| Parámetros totales | 4.539.265.536 (≈4,5 B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4 bits afín, group size 64 (MLX); referencia bf16 disponible en el modelo base |
| Idiomas soportados | no disponible |
| Licencia | Manina Research License 1.0 (uso no comercial, solo investigación) |
| Formato de pesos | safetensors en formato MLX (librería `mlx`) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de tipo visión-lenguaje etiquetado como `qwen3_5` en los tags, lo que indica que reutiliza la familia arquitectónica Qwen3.5 como columna vertebral. Sobre esa base, Manina AI añade una cabeza de lectura espacial específica (`manina_hd.py`, junto con `locator.safetensors`), que es la responsable de traducir la representación interna a coordenadas de caja delimitadora. En esta conversión MLX, esos dos ficheros se copian sin modificar del repositorio original; la ruta de inferencia utilizada es la del texto `bbox_2d`.

La conversión realizada por Aayush9029 no reentrena el modelo: solo transforma y cuantiza los pesos a MLX con `mlx-vlm` 0.8.4. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original. La model card tampoco detalla innovaciones de decodificación; únicamente indica que debe desactivarse el modo de razonamiento en la plantilla de chat (`enable_thinking: false`) y que la generación se hace con `temperature 0` y un máximo de 40 tokens.

## Capacidades

- Localización de elementos de interfaz (*GUI grounding*): identifica un elemento descrito en lenguaje natural dentro de una captura de pantalla y devuelve `{"bbox_2d": [x1, y1, x2, y2]}` en coordenadas 0–1000.
- Comprensión de imágenes de pantalla (pipeline `image-text-to-text`), orientada a interfaces móviles y de escritorio.
- Salida estructurada en JSON, adecuada para consumo programático por parte de agentes.
- Soporte de agentes móviles (*mobile-agent*): pensado como módulo de percepción para pipelines de automatización de UI.
- Modo de razonamiento configurable mediante la plantilla de chat; la model card recomienda desactivarlo para esta tarea.
- Integración con MLX y `mlx-vlm` en Apple Silicon, y con `mlx-swift-lm` (`MLXVLM`, tipo `Qwen35`) en Swift.
- No se documentan capacidades de tool calling, matemáticas, código general ni audio en la información disponible.

## Casos de uso

- Automatización de pruebas de interfaz móvil: el modelo localiza botones y campos descritos en lenguaje natural sobre capturas de la app, permitiendo a un framework de testing generar toques en coordenadas correctas sin selectores frágiles.
- Agentes móviles basados en percepción visual: se usa como módulo de *grounding* que traduce instrucciones del usuario ("pulsa compartir en la barra superior") a una caja delimitadora que el agente convierte en una acción.
- Asistentes de accesibilidad: dado un screenshot y la descripción de un control, se obtiene su posición para resaltarlo o guiar a usuarios con dificultades visuales.
- RPA sobre aplicaciones sin API: en flujos de automatización de procesos que operan sobre interfaces gráficas, el modelo sustituye a la inspección manual de coordenadas.
- Extracción de regiones para pipelines de OCR o visión posteriores: la caja devuelta permite recortar el elemento exacto antes de aplicar reconocimiento de texto u otro modelo.
- Prototipado en local en Apple Silicon: investigadores pueden ejecutar el modelo cuantizado en un Mac con 4,6 GB de pico de memoria para experimentar con *grounding* sin infraestructura GPU dedicada.
- Generación de datasets de instrucciones de UI: usar el modelo para anotar automáticamente pares (descripción, caja) sobre capturas y ampliar corpus de entrenamiento.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 100 muestras móviles de ScreenSpot-v2, ejecutados en un M4 Pro, decodificación greedy y una sola pasada:

| Variante | Aciertos (hit rate) | Latencia por llamada | Memoria pico |
|---|---|---|---|
| bf16 (referencia) | 94 / 100 | ≈3,6 s | 10,3 GB |
| 4 bits (esta conversión) | 95 / 100 | ≈4,1 s | 4,6 GB |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 4,6 GB de pico en la variante 4 bits; 10,3 GB en bf16.
- Hardware de referencia probado: Apple M4 Pro (memoria unificada), con latencia de ≈4,1 s por llamada en 4 bits.
- Cabe en equipos Apple Silicon de gama consumer con al menos 8 GB de memoria unificada; se recomienda 16 GB o más para margen con el sistema.
- No está pensado para GPU NVIDIA/AMD: el formato es MLX, específico de Apple Silicon.
- Despliegue mediante `mlx-vlm` (CLI `python3 -m mlx_vlm.generate`) o `mlx-swift-lm` (`MLXVLM`, tipo `Qwen35`) en aplicaciones Swift.
- Throughput: no disponible más allá de la latencia por llamada reportada; al ser una tarea de salida corta (máx. 40 tokens), el coste dominante es la codificación de imagen.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Manina-4B-HD-1.1-MLX-4bit | ≈4,5 B | no disponible | GUI grounding (imagen→bbox) | Manina Research 1.0 (no comercial) | MLX, Apple Silicon |
| manina-ai/Manina-4B-HD-1.1 (base) | ≈4,5 B | no disponible | GUI grounding | Manina Research 1.0 (no comercial) | safetensors (bf16 y otras) |
| manina-ai/Manina-4B-HD-1.0 | no disponible | no disponible | GUI grounding | Manina Research 1.0 (no comercial) | safetensors |
| Alternativas generales de GUI grounding | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos de otros modelos de *grounding* comparables (parámetros, contexto o benchmarks) para establecer una comparación cuantitativa adicional.

## Limitaciones y advertencias

- Licencia estrictamente no comercial: la Manina Research License 1.0 limita el uso a investigación no comercial; no puede emplearse en productos o servicios comerciales sin autorización.
- Tarea muy especializada: el modelo está diseñado para devolver una única caja delimitadora por consulta; no es un asistente general ni un modelo de chat.
- Coordenadas normalizadas 0–1000: cualquier integración debe reescalar a las dimensiones reales de la imagen.
- Debe desactivarse el modo de razonamiento (`enable_thinking: false`) y usarse temperatura 0; otros ajustes pueden degradar la precisión.
- Solo disponible en formato MLX: no es ejecutable directamente en CUDA, ROCm ni en la mayoría de servidores GPU sin reconversión.
- Idiomas soportados no documentados: se desconoce el comportamiento con descripciones en castellano u otros idiomas distintos del inglés.
- Riesgo de alucinación de cajas: ante elementos inexistentes o descripciones ambiguas, el modelo puede devolver coordenadas plausibles pero incorrectas; conviene validar la región devuelta.
- Sesgos: no se documentan análisis de sesgo; al entrenarse sobre capturas de UI, puede fallar en interfaces atípicas, temas oscuros, tamaños de pantalla poco comunes o elementos muy pequeños.
- Longitud de contexto no especificada: no se garantiza el manejo de imágenes de muy alta resolución ni de prompts largos.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria independiente.

## Enlaces

- Hugging Face (esta conversión): https://huggingface.co/Aayush9029/Manina-4B-HD-1.1-MLX-4bit
- Modelo base: https://huggingface.co/manina-ai/Manina-4B-HD-1.1
- Modelo predecesor: https://huggingface.co/manina-ai/Manina-4B-HD-1.0
- Paper: https://arxiv.org/abs/2612.00985
- Licencia (referenciada en el repo): LICENSE dentro del repositorio de Hugging Face
