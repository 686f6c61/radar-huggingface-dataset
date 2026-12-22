# ImashaW/mind-wise

## Resumen

`ImashaW/mind-wise` es un adaptador LoRA publicado en Hugging Face que se monta sobre el modelo base `HuggingFaceTB/SmolLM3-3B`, un transformer de 3.000 millones de parámetros desarrollado por Hugging Face. El repositorio contiene únicamente los pesos del adaptador (0,1 GB), no el modelo completo, y se distribuye con la librería PEFT y el formato safetensors.

El propósito declarado en los metadatos es la generación de texto conversacional, pero la model card está sin completar: todos los campos descriptivos (autoría, datos de entrenamiento, licencia, idiomas, evaluación) aparecen con el marcador `[More Information Needed]`. Esto convierte al modelo en un artefacto experimental de trazabilidad limitada, sin evidencia publicada de calidad ni de condiciones de uso.

Su relevancia es, por tanto, metodológica más que de rendimiento: sirve como ejemplo de adaptación ligera (LoRA) sobre un modelo pequeño de 3B, un patrón habitual para ajustar asistentes conversacionales con recursos de GPU modestos. Cualquier evaluación seria exige reconstruir el pipeline de entrenamiento y validar el adaptador contra el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM3-3B); adaptador LoRA sobre atención y proyecciones |
| Parametros totales | No disponible para el adaptador (el modelo base SmolLM3-3B tiene 3.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la ficha; el modelo base SmolLM3-3B soporta hasta 128.000 tokens (dato del modelo base, no verificado en este adaptador) |
| Tipos de cuantizacion | No disponible (el adaptador se publica en safetensors; la cuantización depende del modelo base) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | PEFT 0.22.0, transformers |
| Tamano del repo | 0,1 GB |
| Modelo base | HuggingFaceTB/SmolLM3-3B |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA (Low-Rank Adaptation) que se aplica sobre `HuggingFaceTB/SmolLM3-3B`. La arquitectura subyacente es la de SmolLM3: un transformer decoder-only con atención completa y ventana de contexto larga (hasta 128.000 tokens en el modelo base). El adaptador introduce matrices de bajo rango en las proyecciones lineales, lo que permite ajustar el comportamiento sin modificar los pesos originales.

No hay información pública sobre el procedimiento de entrenamiento: ni el número de tokens, ni la composición del dataset, ni si se empleó RLHF, DPO o ajuste supervisado. Tampoco se documentan hiperparámetros (rango LoRA, alpha, tasa de aprendizaje), hardware utilizado ni duración del entrenamiento. La única referencia técnica en la model card es la cita al artículo de Lacoste et al. (2019) sobre estimación de emisiones, incluida en la plantilla estándar y no como evidencia de un entrenamiento concreto.

## Capacidades

- Generación de texto conversacional, según el pipeline declarado (`text-generation`).
- Capacidad de razonamiento, código y matemáticas: no verificada; depende íntegramente del modelo base y del ajuste LoRA, del que no hay evaluación.
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas (el campo de idiomas está vacío).
- Modo de razonamiento con etiquetas think: no documentado en la ficha; SmolLM3-3B sí incorpora modo de razonamiento, pero no se confirma que el adaptador lo preserve.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Prototipado de asistentes conversacionales: el adaptador puede cargarse sobre SmolLM3-3B con PEFT para experimentar con respuestas conversacionales en entornos de desarrollo, siempre que se valide su calidad frente al modelo base.
- Investigación sobre ajuste eficiente: sirve como caso de estudio de LoRA aplicado a un modelo de 3B, útil para reproducir pipelines de entrenamiento con presupuesto de GPU reducido.
- Evaluación comparativa de adaptadores: puede emplearse como línea base en estudios que midan el efecto de adaptadores pequeños sobre el rendimiento del modelo base en tareas de diálogo.
- Despliegue en entornos con recursos limitados: al requerir solo 0,1 GB adicionales sobre el modelo base, es viable en GPU de gama media si el modelo base se cuantiza a 4 u 8 bits.
- Generación de texto en aplicaciones internas no críticas: con la advertencia de que no hay licencia declarada ni evaluación de sesgos, solo es apto para entornos experimentales controlados.
- Fines educativos: la ficha vacía y la estructura del repositorio lo convierten en un ejemplo didáctico de qué información debe completarse en una model card antes de publicar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base SmolLM3-3B en fp16 requiere aproximadamente 6 GB; en cuantización 4 bits, alrededor de 2 GB. El adaptador añade 0,1 GB.
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM para fp16 (RTX 3060 Ti, RTX 4060, RTX 4090); A100 o H100 no son necesarias para un modelo de este tamaño.
- Cabe en GPU de consumo: sí, en tarjetas con 6-8 GB en cuantización 4 u 8 bits.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador; llama.cpp u Ollama si se fusiona el adaptador con el modelo base y se convierte a GGUF; vLLM y TGI son compatibles con el modelo base, aunque el soporte de adaptadores LoRA en producción requiere configuración adicional.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ImashaW/mind-wise | Adaptador sobre 3B | No disponible | No disponible | Hugging Face (0 descargas, 0 likes) | Model card vacía, sin evaluación |
| HuggingFaceTB/SmolLM3-3B | 3B | 128.000 tokens | Apache 2.0 (según el modelo base) | Hugging Face | Modelo base oficial, con evaluación publicada |
| Qwen2.5-3B | 3B | 32.768 tokens | Apache 2.0 | Hugging Face | Alternativa consolidada con benchmarks públicos |
| Llama 3.2 3B | 3B | 128.000 tokens | Llama 3.2 Community License | Hugging Face | Requiere aceptar la licencia; buen rendimiento multilingüe |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al no haber evaluación, no se puede descartar la herencia de sesgos del modelo base ni la introducción de nuevos sesgos por el ajuste LoRA.
- Riesgo de alucinación: no cuantificado; sin benchmarks ni ejemplos de uso, no hay forma de estimar la fiabilidad de las respuestas.
- Limitaciones de contexto o idioma: el campo de idiomas está vacío y no se especifica si el adaptador conserva la ventana de 128.000 tokens del modelo base.
- Restricciones de licencia: la licencia no está declarada, lo que impide su uso comercial con garantías legales.
- Caveats para producción: la model card está sin completar, el repositorio tiene 0 descargas y 0 likes, y no existe evidencia de entrenamiento, datos ni evaluación. No es apto para producción sin una validación exhaustiva previa.
- Dependencia del modelo base: el adaptador solo funciona junto a `HuggingFaceTB/SmolLM3-3B`; cualquier cambio en el modelo base o en la versión de PEFT puede alterar el comportamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ImashaW/mind-wise
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Artículo citado en la plantilla (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto medioambiental: https://mlco2.github.io/impact
