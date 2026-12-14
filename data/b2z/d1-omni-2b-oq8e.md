# b2z/d1-Omni-2B-oQ8e

## Resumen

d1-Omni-2B-oQ8e es una cuantización mixta del modelo multimodal LiquidAI/d1-Omni-2B, publicada por el usuario b2z. El checkpoint resultante ocupa 2,7 GB en disco (2,527 GiB de pesos lógicos) y emplea una combinación de cuantización afín de 8 bits con grupo de 64 y capas en BF16, con un promedio efectivo de 10,018 bits por peso. La cuantización se realizó con la herramienta oQ de oMLX (versión v0.8.6rc2), pensada para ejecución en Apple Silicon mediante MLX.

El modelo base es un modelo multimodal de aproximadamente 2.167 mil millones de parámetros lógicos, con componentes separados para lenguaje (1.868B), visión (0.189B) y audio (0.110B). La ficha se centra en esta versión cuantizada, orientada a despliegue en hardware Apple con memoria unificada, y no en el modelo original de LiquidAI.

La relevancia de esta publicación es acotada: se trata de un artefacto de cuantización con 13 descargas y sin métricas publicadas, útil únicamente como referencia para quienes necesiten ejecutar el modelo base en entornos MLX con menor huella de memoria. No sustituye a la model card del modelo original para conocer capacidades, entrenamiento o licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal con componentes de lenguaje, visión y audio; familia lfm3_omni) |
| Parametros totales | 2.167B lógicos (1.868B lenguaje, 0.189B visión, 0.110B audio) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: afín 8 bits con grupo 64 (79,763% de pesos) y BF16 (20,237%); promedio efectivo 10,018 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería MLX, requiere custom_code) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base LiquidAI/d1-Omni-2B en la documentación proporcionada. La model card de esta versión cuantizada solo describe el proceso de cuantización: 1.728B de pesos se almacenan en formato afín de 8 bits con grupo de 64 (1,710 GiB, 8,50 bits/peso efectivos) y 0.439B en BF16 (0,817 GiB, 16,00 bits/peso). El desglose por componente indica 2,116 GB para el modelo de lenguaje, 0,379 GB para visión y 0,219 GB para audio.

No hay datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras. Tampoco se documentan innovaciones técnicas específicas del modelo base. La cuantización mixta de oQ preserva en BF16 aproximadamente el 20% de los pesos, presumiblemente capas sensibles a la precisión, mientras que el resto se comprime a 8 bits.

## Capacidades

- Procesamiento multimodal: el checkpoint incluye componentes separados de lenguaje, visión y audio, lo que indica soporte para entradas de texto, imagen y audio.
- Generación de texto: capacidad inherente al componente de lenguaje de 1.868B de parámetros.
- Comprensión de imágenes: componente de visión de 0.189B.
- Procesamiento de audio: componente de audio de 0.110B.
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo de razonamiento extendido (etiquetas think): no disponible.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el formato MLX y el tamaño de 2,7 GB permiten ejecutar el modelo en equipos con memoria unificada de 8 GB o superior, útil para prototipos de asistentes multimodales sin GPU dedicada.
- Transcripción y análisis de audio en local: el componente de audio de 0.110B permite procesar clips de voz junto con instrucciones de texto, por ejemplo para resumir reuniones o generar notas a partir de grabaciones.
- Descripción de imágenes en flujos de accesibilidad: el componente de visión puede generar texto alternativo o descripciones para catálogos y contenido visual en aplicaciones de escritorio.
- Experimentación con cuantización mixta: sirve como referencia para investigadores que quieran comparar el impacto de oQ (8 bits afín más BF16 selectivo) frente a cuantizaciones uniformes en modelos multimodales pequeños.
- Evaluación de pipelines MLX: útil para desarrolladores que integren modelos en aplicaciones Swift o Python con MLX y necesiten un checkpoint ligero para pruebas de integración.
- Prototipado de asistentes multimodales en edge: con 2.167B de parámetros lógicos y 10 bits/peso efectivos, encaja en escenarios donde no hay conectividad o se requiere privacidad de datos, como análisis de documentos con imagen y voz en dispositivos personales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: los pesos ocupan 2,527 GiB (2,713 GB); con overhead de ejecución MLX, se recomienda al menos 4-6 GB de memoria unificada.
- GPU recomendadas: hardware Apple Silicon (series M1, M2, M3, M4) con memoria unificada; el formato MLX no está pensado para GPU NVIDIA.
- Compatibilidad con GPU de consumo: sí, en Mac con 8 GB o más de memoria unificada; no aplica a RTX 4090 u otras GPU NVIDIA sin conversión previa.
- Opciones de despliegue: MLX (librería nativa), mlx-lm y herramientas compatibles con MLX; no se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| b2z/d1-Omni-2B-oQ8e | 2.167B lógicos (10,018 bits/peso) | no disponible | MLX safetensors | no disponible | Hugging Face, 13 descargas |
| LiquidAI/d1-Omni-2B | ~2B (modelo base) | no disponible | no disponible | no disponible | Hugging Face |
| Otras cuantizaciones MLX de modelos ~2B | variable | no disponible | MLX | variable | Hugging Face |

La comparación con alternativas concretas no está disponible en la información proporcionada. El único punto de referencia claro es el modelo base LiquidAI/d1-Omni-2B, del que esta versión deriva y que conserva la misma arquitectura multimodal con pesos comprimidos.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar si el uso comercial está permitido; hay que consultar la licencia del modelo base LiquidAI/d1-Omni-2B antes de desplegarlo.
- Idiomas no documentados: se desconoce qué lenguas soporta el modelo base.
- Riesgo de alucinación: no cuantificado en la documentación; al tratarse de un modelo de ~2B, cabe esperar una tasa superior a la de modelos de mayor tamaño.
- La cuantización mixta introduce pérdida de precisión en el 79,763% de los pesos (8 bits afín); puede degradar tareas sensibles como matemáticas o generación de código.
- Requiere `custom_code` y la librería MLX: no es portable directamente a otros runtimes sin conversión.
- Sin benchmarks ni evaluaciones publicadas: no hay evidencia objetiva de rendimiento frente al modelo base.
- Artefacto con muy baja adopción (13 descargas, 0 likes): no hay validación comunitaria ni informes de fallos.
- El recuento de parámetros no está verificado según la propia ficha de Hugging Face.

## Enlaces

- Hugging Face: https://huggingface.co/b2z/d1-Omni-2B-oQ8e
- Modelo base: https://huggingface.co/LiquidAI/d1-Omni-2B
- Herramienta oQ (oMLX): https://github.com/jundot/omlx
