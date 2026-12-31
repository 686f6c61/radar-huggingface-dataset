# Markusvk/zils-mini-r1

## Resumen

zils-mini-r1 es un modelo de decisión publicado por el usuario Markusvk en Hugging Face bajo licencia Apache 2.0. Según los metadatos del Hub, el repositorio contiene pesos en formato safetensors con un total de 4.539.265.536 parámetros (aproximadamente 4,54 mil millones) y ocupa 9,1 GB, lo que es coherente con pesos almacenados en precisión de 16 bits. La etiqueta principal es `decision-model`, junto con la etiqueta propia del proyecto, `zils`.

La model card es mínima: se limita a la cabecera YAML con la licencia y las etiquetas, y a un encabezado titulado "zils-mini body" sin contenido adicional. No se documentan la arquitectura, los datos de entrenamiento, el contexto, los idiomas ni los resultados de evaluación. Por tanto, la mayoría de los apartados de esta ficha se completan con "no disponible" en lugar de inferencias no verificadas.

El modelo es relevante únicamente como punto de partida para inspección: su licencia permisiva y su tamaño permiten evaluarlo en hardware de consumo, pero la ausencia de documentación y de benchmarks publicados implica que cualquier uso en producción requiere una validación empírica propia. A fecha de creación del repositorio (30 de diciembre de 2026) no registra descargas ni "likes".

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (la etiqueta indica "decision-model", sin detalle de arquitectura) |
| Parámetros totales | 4.539.265.536 (≈4,54 mil millones), según metadatos del Hub |
| Parámetros activos | no aplica / no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponibles (solo se publican pesos safetensors; no se indica GGUF ni otras cuantizaciones) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio de 9,1 GB) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura en la model card ni en los metadatos del Hub. La única señal es la etiqueta `decision-model`, que sugiere un uso orientado a tareas de decisión, pero no permite determinar si el modelo se basa en un transformer denso, en una arquitectura híbrida o en otra familia. El recuento de 4.539.265.536 parámetros y el tamaño de 9,1 GB del repositorio son compatibles con pesos en bf16/fp16, aunque no se especifica la precisión de almacenamiento.

Tampoco hay datos sobre el corpus de entrenamiento (número de tokens, composición, filtrado), sobre técnicas de alineación (RLHF, DPO, RLHF con verificación) ni sobre innovaciones técnicas como decodificación especulativa, atención lineal o modo de razonamiento. La model card únicamente contiene el título "zils-mini body", sin texto explicativo. Toda afirmación adicional sobre el proceso de entrenamiento sería especulativa y no se incluye.

## Capacidades

- Etiqueta declarada: modelo de decisión (`decision-model`), sin definición del tipo de decisión soportada (clasificación, ranking, selección de acciones, etc.).
- Generación de texto: no confirmada en la documentación.
- Razonamiento, matemáticas y código: no disponibles.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (el campo de idiomas del Hub está vacío).
- Capacidades especiales (modo "thinking", visión, audio): no disponibles.
- No se mencionan etiquetas think ni modos de razonamiento explícito en la información proporcionada.

## Casos de uso

Dado que no se documentan capacidades ni evaluación, los siguientes casos son escenarios de exploración que requieren validación previa con datos propios; no deben interpretarse como usos confirmados por el autor.

- Clasificación o filtrado de solicitudes en un pipeline interno: con 4,54 mil millones de parámetros y pesos safetensors, el modelo se puede cargar en una GPU de 24 GB y evaluar como clasificador binario o multiclase mediante una cabeza añadida o prompts de decisión; conviene medir precisión frente a una línea base antes de adoptarlo.
- Selección de acciones en un sistema de reglas: la etiqueta `decision-model` sugiere un uso como componente de decisión dentro de un flujo mayor, por ejemplo para elegir entre rutas de enrutamiento o políticas predefinidas; sería necesario definir el formato de entrada y salida y validar la consistencia.
- Evaluación comparativa en investigación: el modelo sirve como referencia de un proyecto pequeño (4,54 mil millones de parámetros) con licencia Apache 2.0 para experimentos de ajuste fino supervisado o DPO, siempre que se documente la configuración utilizada.
- Despliegue en entornos con presupuesto de memoria limitado: al ocupar 9,1 GB en safetensors, cabe en GPUs de consumo de 16-24 GB en precisión nativa; puede convertirse a GGUF para inferencia en CPU o en GPU de gama media, aunque no se publican recetas de conversión.
- Prototipado de agentes con decisión intermedia: si se confirma que el modelo genera texto o puntuaciones utilizables, podría actuar como "router" entre herramientas; no hay evidencia publicada de soporte de function calling, por lo que habría que construirlo con prompts y validación estricta.
- Base para ajuste fino específico de dominio: la licencia Apache 2.0 permite uso comercial y derivados; el tamaño de 4,54 mil millones de parámetros permite ajuste con LoRA en una única GPU de 24 GB, lo que lo hace adecuado como punto de partida para tareas de decisión en un dominio concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. No constan métricas de MMLU, HumanEval, GSM8K, MT-Bench ni de tareas de decisión en la model card ni en los metadatos del Hub, y no se han inventado cifras.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión nativa (bf16/fp16): en torno a 9-10 GB solo para pesos, más el espacio de activaciones y KV-cache; con contexto largo la memoria adicional crece de forma proporcional.
- Cuantización: no se publican versiones GGUF ni AWQ/GPTQ; como referencia general, una cuantización de 4 bits de un modelo de 4,54 mil millones de parámetros se situaría alrededor de 2,5-3 GB de pesos, pero dicha conversión no está verificada por el autor.
- GPU recomendadas: no disponibles en la documentación. Por tamaño de pesos, cabría en RTX 4090 (24 GB), RTX 3090 (24 GB), A10G (24 GB), L4 (24 GB) y A100/H100 (40-80 GB) con margen amplio; en GPUs de 16 GB (RTX 4080, T4 no) el margen sería reducido en precisión nativa.
- GPU de consumo: sí cabe en tarjetas de 16-24 GB en bf16/fp16; en 8-12 GB requeriría cuantización no publicada.
- Opciones de despliegue: al ser pesos safetensors, los marcos estándar de Hugging Face Transformers, vLLM y TGI son candidatos razonables, pero no se documenta compatibilidad verificada. llama.cpp y Ollama requerirían una conversión a GGUF no publicada.
- Latencia y throughput: no disponibles; no hay mediciones publicadas.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparación se limita a parámetros, licencia y disponibilidad. Las alternativas de tamaño equivalente se listan a título orientativo; no se han encontrado comparativas publicadas específicas para `decision-model` de la familia "zils".

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| zils-mini-r1 (Markusvk) | 4,54 mil millones | no disponible | Apache 2.0 | Hugging Face, safetensors, 0 descargas |
| Alternativas de ~4-8 mil millones | no disponible | no disponible | no disponible | no disponible |

No se identifican en la información proporcionada modelos comparables de la misma categoría ("decision-model", familia "zils"); cualquier comparación con modelos generalistas de 4-8 mil millones sería no equivalente y no se incluye.

## Limitaciones y advertencias

- Documentación prácticamente inexistente: la model card no describe arquitectura, entrenamiento, datos, idiomas ni evaluación; cualquier uso en producción exige validación empírica propia.
- Riesgo de alucinación y de comportamiento impredecible: sin información sobre alineación ni evaluación, no se puede estimar la fiabilidad de las salidas.
- Idiomas no declarados: el campo de idiomas del Hub está vacío, por lo que no hay garantía de cobertura multilingüe, ni siquiera del castellano.
- Sesgos desconocidos: no se documenta la composición del dataset ni análisis de sesgo.
- Licencia Apache 2.0: permite uso comercial, modificación y redistribución con atribución y aviso de cambios; no impone restricciones de uso adicionales conocidas, pero el usuario debe conservar la licencia y el aviso de copyright.
- Repositorio sin tracción: 0 descargas y 0 "likes" en el momento de la consulta; creado y actualizado el 30 de diciembre de 2026. No hay evidencia de mantenimiento ni de soporte.
- Etiqueta "decision-model" sin especificación: no se define el formato de entrada/salida esperado ni el tipo de decisión, lo que dificulta su integración directa.
- Ausencia de cuantizaciones oficiales: no hay GGUF, AWQ ni GPTQ publicados; el despliegue en hardware limitado requiere conversión propia y validación de la pérdida de calidad.

## Enlaces

- Hugging Face: https://huggingface.co/Markusvk/zils-mini-r1
- No se han encontrado en la búsqueda web otros enlaces (papers, blogs, repositorios o demos) asociados al modelo.
