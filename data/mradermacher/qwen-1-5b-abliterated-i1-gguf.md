# mradermacher/qwen-1.5b-abliterated-i1-GGUF

## Resumen

`mradermacher/qwen-1.5b-abliterated-i1-GGUF` es un repositorio de cuantizaciones GGUF del modelo `ai-anytime/qwen-1.5b-abliterated`, una variante "abliterated" (eliminación de direcciones de rechazo) del Qwen de 1.5B ya existente. Lo publica mradermacher, autor habitual de conversiones a GGUF en el ecosistema Hugging Face, y está pensado para su uso con llama.cpp y derivados (Ollama, LM Studio, etc.).

El repositorio no contiene un modelo entrenado nuevo: es una reempaquetación en múltiples niveles de cuantización (Q2 a Q6, IQ1 a IQ4, Q4_0, Q4_1) generada con imatrix ("weighted/imatrix quants") para reducir peso de memoria manteniendo calidad relativa. Su relevancia es práctica: permite ejecutar un modelo de ~1.500 millones de parámetros en CPU y GPU de consumo con distintos presupuestos de RAM/VRAM.

La ficha se apoya únicamente en los metadatos del Hub y en la model card del repositorio. La mayoría de especificaciones del modelo base (arquitectura, entrenamiento, licencia, idiomas) no están documentadas en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen de 1.5B; detalles de arquitectura no documentados en el repo) |
| Parámetros totales | 1.020.404 (metadatos del Hub; unidad no especificada en la información facilitada) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF con cuantizaciones ponderadas con imatrix: Q2_K, Q2_K_S, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ1_S, IQ1_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_NL (small), IQ4_XS, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (quantize_version 2; convert_type hf) |

## Arquitectura y entrenamiento

No hay información sobre la arquitectura del modelo base en la documentación proporcionada. Los metadatos del repo indican que las cuantizaciones se generaron a partir del repositorio `ai-anytime/qwen-1.5b-abliterated`, con `convert_type: hf`, `quantize_version: 2` y `output_tensor_quantised: 1`, lo que indica una conversión desde pesos Hugging Face a GGUF siguiendo el flujo estándar de llama.cpp.

El término "abliterated" describe una técnica de modificación de pesos que elimina direcciones de activación asociadas al rechazo de contenido en el modelo original, típicamente mediante proyección ortogonal sobre un conjunto de direcciones de negativa a responder. No se detallan en la información disponible los datos ni el procedimiento exacto empleados para esta variante concreta. Las cuantizaciones se etiquetan como "weighted/imatrix", es decir, using matrices de importancia para asignar bits por tensor.

## Capacidades

- Generación de texto en el modelo base (no documentadas de forma explícita en el repo).
- Razonamiento, código y matemáticas: capacidades típicas de la familia Qwen, no verificadas en este repositorio.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Comportamiento "sin rechazo" (abliterated): por construcción, se espera reducción de negativas a responder, sin cuantificar en la información disponible.
- Ninguna capacidad especial (thinking, visión, audio) documentada en el repositorio.

## Casos de uso

- Ejecución local en portátiles sin GPU: las cuantizaciones Q3_K_S o Q4_K_S permiten cargar el modelo en CPU con llama.cpp dentro de unos pocos GB de RAM, útil para prototipos y pruebas de generación de texto sin conexión.
- Integración en Ollama o LM Studio: los GGUF se importan directamente en estos entornos, facilitando un asistente de chat local en escritorio con un modelo de ~1.5B parámetros y consumo reducido.
- Evaluación de técnicas de "abliteration": investigadores pueden comparar el comportamiento del base `ai-anytime/qwen-1.5b-abliterated` frente al Qwen original en distintos niveles de cuantización para estudiar el efecto de ambas transformaciones.
- Pruebas de sensibilidad a cuantización: al ofrecerse desde IQ1_S hasta Q6_K, el repo permite medir degradación de calidad (perplejidad, coherencia) entre niveles con un mismo modelo.
- Base para aplicaciones embebidas o de borde: el tamaño del repo (0.0 GB en los metadatos actuales, sin pesos aún subidos) es indicativo de un modelo que cabe en dispositivos con menos de 4 GB de memoria cuando se cuantiza agresivamente.
- Generación de texto de baja latencia en CPU para pipelines de datos: modelos de 1.5B con cuantización Q4_K_M ofrecen un compromiso razonable entre velocidad y calidad para tareas de aumento de datos o etiquetado preliminar.
- Filtrado y reescritura de textos con política de contenido relajada: en escenarios donde se requiere respuestas sin rechazos (evaluación de red-teaming, generación de conjuntos adversarios), la variante abliterated es el punto de partida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada según cuantización (aproximación basada en el tamaño de un modelo de ~1.5B parámetros, no confirmada por el repo):
  - IQ1_S / IQ2_XXS: ~0,5–1,0 GB.
  - Q2_K / IQ3_XS: ~0,7–1,3 GB.
  - Q3_K_S / Q4_K_S / IQ4_XS: ~1,0–1,7 GB.
  - Q5_K_M: ~1,7–2,0 GB.
  - Q6_K: ~2,0–2,5 GB.
- GPU recomendadas: al tratarse de un modelo pequeño, funciona en cualquier GPU con 2 GB o más de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090, A100, H100). La GPU no es imprescindible.
- Cabe en GPU de consumo: sí, en prácticamente todas las GPU actuales con más de 2 GB de VRAM; también en Raspberry Pi y placas con 4 GB de RAM en cuantizaciones bajas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, kobold.cpp, text-generation-webui (oobabooga) y servidores compatibles con GGUF. No se indica soporte para vLLM ni TGI (no se menciona).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Cuantización GGUF | Disponibilidad |
|---|---|---|---|---|---|
| mradermacher/qwen-1.5b-abliterated-i1-GGUF | ~1.020.404 (metadatos; unidad no especificada) | no disponible | no disponible | Sí (imatrix, Q2–Q6 e IQ1–IQ4) | Repo HF con 0 descargas y 0 likes |
| ai-anytime/qwen-1.5b-abliterated | no disponible en esta información | no disponible | no disponible | No indicado | Repo base referenciado en la model card |
| Qwen 1.5B (original, de Alibaba) | ~1.5B | no disponible en esta información | no disponible en esta información | Habitualmente disponible en GGUF | Repos oficiales de Qwen |
| Otras variantes 1.5B de la familia Qwen | ~1.5B | dispar según variante | dispar según variante | Sí | Amplia disponibilidad en HF |

Los datos de comparación son parciales: la información proporcionada no incluye el repo base con detalle, y no se han facilitado benchmarks ni licencias para construir una tabla cuantitativa.

## Limitaciones y advertencias

- El repositorio no declara licencia; antes de reutilizar el modelo en producción o en trabajos derivados, hay que verificar la licencia del modelo base (`ai-anytime/qwen-1.5b-abliterated`) y la del Qwen original.
- El modelo se describe como "abliterated", lo que implica que se ha reducido el comportamiento de rechazo; esto puede aumentar la generación de contenido sensible o inapropiado y elevar el riesgo de usos indebidos. No se ha evaluado en la información disponible la tasa de respuestas dañinas ni su evitación.
- Un modelo de 1.5B parámetros tiene riesgo elevado de alucinación y menor precisión que modelos de mayor tamaño; no es adecuado para tareas que requieran razonamiento complejo o alta fiabilidad factual.
- Las cuantizaciones IQ1/IQ2 introducen pérdida notable de calidad; conviene validar cualquier aplicación crítica con Q4_K_M o superior.
- No se documentan idiomas soportados; aunque la familia Qwen suele incluir inglés y chino, no se puede asumir cobertura del castellano sin evaluación.
- No se indica longitud de contexto; para tareas que requieran manejar documentos largos debe verificarse con el repo base.
- La ficha se basa en metadatos y una model card mínima: estado del repo (0 descargas, 0 likes) y ausencia de pesos en el momento de la consulta si el tamaño del repo es 0.0 GB.
- Repositorio generado automáticamente por mradermacher: sin garantías de mantenimiento ni soporte por parte del autor.

## Enlaces

- Hugging Face: https://huggingface.co/mradermacher/qwen-1.5b-abliterated-i1-GGUF
- Modelo base referenciado en la model card: https://huggingface.co/ai-anytime/qwen-1.5b-abliterated
- No se han encontrado otros enlaces (papers, blogs, demos, repos) en la información disponible.
