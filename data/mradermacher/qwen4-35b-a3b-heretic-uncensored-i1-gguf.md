# mradermacher/Qwen4-35B-A3B-heretic-uncensored-i1-GGUF

## Resumen

Esta ficha documenta una cuantización GGUF del modelo Qwen4-35B-A3B-heretic-uncensored, publicada por el usuario mradermacher. Se trata de una versión derivada del modelo base aimeri/Qwen4-35B-A3B-heretic-uncensored, que a su vez parece ser un ajuste del Qwen4-35B-A3B (arquitectura MoE, 35B parámetros totales y 3B activos según el nombre). El autor de esta publicación no aporta model card propia: el README contiene únicamente metadatos internos del proceso de cuantización (versión de quantize, quants generados, tags).

El interés de esta publicación es práctico: ofrece el modelo en múltiples niveles de cuantización GGUF (desde IQ1_S hasta Q6_K, incluyendo Q4_0 y Q4_1) generados con imatrix, lo que permite ejecutarlo en hardware de consumo. La designación "heretic-uncensored" indica que el ajuste busca eliminar restricciones de rechazo del modelo original, un rasgo relevante para quien evalúe usos editoriales o de investigación.

La información disponible es muy limitada: no hay licencia declarada, ni idiomas, ni pipeline, ni benchmarks, ni model card descriptiva. Además, el dato de parámetros totales en safetensors (56.376.690.560) no coincide con el "35B" del nombre, lo que sugiere que el identificador del modelo puede no reflejar el tamaño real o que la cifra incluye otros componentes. Todo ello se indica explícitamente en las secciones correspondientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (según el nombre "A3B": 35B totales, 3B activos); no confirmado en la model card |
| Parametros totales | 56.376.690.560 según safetensors del repo; el nombre indica 35B (discrepancia no aclarada) |
| Parametros activos | 3B (según el identificador "A3B"); no confirmado |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, IQ3_M, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_NL (small), IQ4_XS, Q4_K_S, Q4_K_M, Q4_0, Q4_1, Q5_K_S, Q5_K_M, Q6_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_S, IQ1_M |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones con imatrix); repo de 89,3 GB |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna más allá de lo que sugiere el identificador del modelo base: un transformer con mezcla de expertos (MoE) de 35B parámetros totales y 3B activos. Esta configuración es típica de modelos diseñados para inferencia eficiente, ya que solo se activa una fracción de los parámetros por token. No obstante, la cifra de safetensors del repo (56,4B) contradice el "35B" del nombre y no hay documentación que lo explique.

Respecto al entrenamiento, no hay datos sobre número de tokens, composición del dataset, uso de RLHF/DPO ni innovaciones técnicas. La única información procedente del autor es que las cuantizaciones se generaron con imatrix (importance matrix) y que derivan del modelo aimeri/Qwen4-35B-A3B-heretic-uncensored, del cual tampoco se aporta model card en esta publicación. El sufijo "heretic-uncensored" indica un proceso de ajuste orientado a reducir los rechazos del modelo original, pero no se detalla la metodología.

## Capacidades

- Generación de texto conversacional (el tag "conversational" aparece en el repo).
- Razonamiento y generación de código: presumiblemente heredadas del modelo base Qwen4, aunque no confirmadas en la información disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (idiomas no declarados).
- Modo thinking, visión o audio: no disponible.
- Comportamiento sin censura: el ajuste "heretic-uncensored" busca reducir los rechazos, pero no hay documentación sobre el alcance real de este comportamiento.

## Casos de uso

- Despliegue local en hardware de consumo: las cuantizaciones Q4_K_M e IQ4_XS permiten ejecutar el modelo en GPUs de 24 GB o en configuraciones con offloading a CPU mediante llama.cpp u Ollama, algo inviable con los pesos completos.
- Investigación sobre alineación y censura: el ajuste "heretic-uncensored" permite estudiar cómo varía el comportamiento de rechazo respecto al modelo base, útil en trabajos de evaluación de seguridad.
- Generación creativa sin restricciones editoriales: para guiones, narrativa o contenido de ficción donde el modelo original rechazaría ciertos temas; requiere revisión humana por la falta de salvaguardas.
- Prototipado de asistentes conversacionales: el tag "conversational" y el formato GGUF lo hacen adecuado para pruebas rápidas con llama.cpp antes de comprometerse con un despliegue mayor.
- Evaluación comparativa de cuantizaciones: el repo ofrece más de veinte niveles de cuantización, lo que permite medir la degradación de calidad entre IQ1_S y Q6_K en una misma tarea.
- Experimentación en entornos sin GPU dedicada: los niveles IQ2 e IQ3 reducen el peso lo suficiente para ejecutarse en CPU con RAM moderada, útil para pruebas de concepto.
- Integración en pipelines de inferencia con vLLM o TGI: si se convierte el GGUF o se usan los pesos originales, el formato es compatible con endpoints (tag "endpoints_compatible"), aunque el rendimiento real no está documentado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión, ya que el tamaño real de los pesos no está confirmado. Como referencia, un modelo MoE de ~35B en Q4_K_M suele ocupar entre 20 y 24 GB; en Q2_K, entre 12 y 15 GB; en Q6_K, en torno a 28-30 GB. Estas cifras son estimaciones por analogía y no datos del repo.
- GPU recomendadas: para Q6_K, una A100 40 GB o H100; para Q4_K_M, una RTX 4090 (24 GB) o RTX 3090; para IQ2/IQ3, GPUs de 12-16 GB o ejecución en CPU.
- Cabe en GPU de consumo: sí, en niveles Q4_K_M e inferiores en RTX 4090/3090; los niveles IQ2 e IQ3 podrían caber en GPUs de 12 GB con contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el tag "endpoints_compatible" sugiere compatibilidad con servidores de inferencia tipo TGI o vLLM, aunque no se detalla.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| mradermacher/Qwen4-35B-A3B-heretic-uncensored-i1-GGUF | 56,4B (safetensors) / 35B (nombre) | no disponible | no disponible | GGUF | Cuantizaciones imatrix, ajuste sin censura |
| aimeri/Qwen4-35B-A3B-heretic-uncensored | no disponible | no disponible | no disponible | no disponible | Modelo base del que deriva esta cuantización |
| Qwen4-35B-A3B (original) | 35B totales / 3B activos (según nombre) | no disponible | no disponible | no disponible | Modelo base sin ajuste "heretic" |

No se dispone de datos suficientes para comparar rendimiento, contexto o licencia con alternativas de la misma categoría.

## Limitaciones y advertencias

- Ausencia total de model card: no hay información sobre licencia, idiomas, contexto ni metodología de entrenamiento, lo que impide evaluar su idoneidad para producción.
- Discrepancia de tamaño: el nombre indica 35B pero los safetensors suman 56,4B; conviene verificar el modelo base antes de dimensionar hardware.
- El ajuste "heretic-uncensored" elimina o reduce salvaguardas: riesgo elevado de generar contenido dañino, sesgado o inapropiado sin filtros; requiere supervisión humana.
- Riesgo de alucinación: no cuantificado; los modelos sin documentación de evaluación no ofrecen garantías sobre fidelidad factual.
- Licencia no declarada: no se puede confirmar si el uso comercial está permitido; tratar como no apto para producción hasta verificar la licencia del modelo base.
- Cuantizaciones de muy baja precisión (IQ1_S, IQ1_M, IQ2_XXS): degradación de calidad esperada y posible pérdida de coherencia en contextos largos.
- Sin datos de benchmarks: no hay evidencia pública del rendimiento frente al modelo original ni frente a alternativas.
- Fecha de creación futura (2026-12-05) en los metadatos: posible error de la plataforma o del autor; conviene contrastar la vigencia del repo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen4-35B-A3B-heretic-uncensored-i1-GGUF
- Modelo base citado: https://huggingface.co/aimeri/Qwen4-35B-A3B-heretic-uncensored
