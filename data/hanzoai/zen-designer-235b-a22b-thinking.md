# hanzoai/zen-designer-235b-a22b-thinking

## Resumen

Zen Designer 235B-A22B Thinking es un modelo multimodal vision-language de tipo Mixture-of-Experts (MoE) desarrollado conjuntamente por Hanzo AI, Inc. y Zoo Labs Foundation dentro de la suite Zen LM. La edición publicada en `hanzoai/zen-designer-235b-a22b-thinking` es una distribución derivada por fine-tuning del checkpoint canónico `zenlm/zen-designer-235b-a22b-thinking`, orientada a despliegues empresariales y flujos agénticos en Hanzo Cloud, `api.hanzo.ai` y `hanzo-engine`.

El modelo está especializado en razonamiento de diseño visual: crítica de layouts, planificación visual paso a paso y preguntas sobre imágenes (pipeline `visual-question-answering`). Su nombre indica una configuración MoE de 235B parámetros totales con aproximadamente 22B activos por token (dato que se deduce de la nomenclatura A22B, no confirmado explícitamente en la model card). Incorpora un modo de razonamiento explícito mediante plantilla dedicada, con trazas de razonamiento que el autor denomina thinking-mode.

Es relevante ahora porque cubre un nicho poco poblado por los modelos generalistas de código abierto: el razonamiento visual aplicado a interfaces y diseño, con pesos safetensors de 471,3 GB, licencia Apache-2.0 y soporte bilingüe inglés-chino. Para equipos que necesitan evaluar modelos de diseño multimodales antes de integrarlos en pipelines de generación de interfaz o auditoría visual, esta ficha recoge las especificaciones y advertencias principales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal vision-language; arquitectura de backbone no detallada en la informacion disponible |
| Parametros totales | 235,67 mil millones (235.670.022.896 segun metadatos del Hub) |
| Parametros activos | ~22 mil millones por token (inferido de la nomenclatura A22B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en este repositorio; el autor referencia una variante GGUF separada (`zenlm/zen-designer-gguf`) |
| Idiomas soportados | ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La model card describe el modelo como un checkpoint vision-language de razonamiento de diseño, encuadrado en la categoria MoE, con plantilla de razonamiento dedicada. El pipeline declarado es `visual-question-answering`, por lo que la entrada combina imagen y texto y la salida es texto. No se han publicado en la informacion disponible detalles sobre el número de capas, dimensiones, mecanismo de atención, funciones de enrutamiento del MoE ni arquitectura del encoder visual.

Tampoco se especifican el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO. Se mencionan etiquetas como `zoo-gym` y `designer-thinking`, que sugieren un proceso de entrenamiento o evaluación con datos de diseño y posibles entornos tipo gym, aunque no hay descripción técnica que lo confirme. El checkpoint procede de un fine-tuning sobre `zenlm/zen-designer-235b-a22b-thinking`; el autor publica además checkpoints diferenciados: Thinking (razonamiento paso a paso), Instruct (generación directa sin traza de razonamiento) y GGUF (cuantizado para ejecución local).

## Capacidades

- Razonamiento de diseño visual paso a paso con traza explícita mediante plantilla dedicada y etiquetas think.
- Respuesta a preguntas sobre imágenes (visual question answering) y razonamiento visual general.
- Crítica y evaluación de layouts de interfaz.
- Planificación visual y síntesis de interfaces (capacidad descrita para el checkpoint Instruct; en esta variante Thinking el énfasis recae en la argumentación previa).
- Generación de texto multimodal con contexto de diseño.
- Soporte multilingüe limitado a inglés y chino.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`), orientada a despliegues gestionados en Hanzo Cloud y `api.hanzo.ai`.
- Modo de razonamiento (thinking mode) que intercala trazas antes de la respuesta final.
- No se documenta en la información disponible soporte de tool calling, function calling ni capacidades de audio.

## Casos de uso

- Auditoría automatizada de interfaces: dada una captura de pantalla, el modelo razona sobre jerarquías visuales, contraste y alineación y devuelve una crítica estructurada con trazabilidad de su razonamiento, útil para revisiones de QA antes de release.
- Generación asistida de diseño en herramientas internas: el pipeline visual-question-answering permite introducir un mockup y obtener especificaciones textuales de componentes y ajustes propuestos, con el modo thinking ofreciendo justificación explícita.
- Evaluación comparativa de prototipos: el modelo puede recibir pares de imágenes y argumentar cuál se alinea mejor con un brief, lo que resulta adecuado para selección de variantes en equipos de producto.
- Accesibilidad visual: análisis de pantallas para detectar problemas de contraste, tamaño tipográfico o estructura, con el razonamiento explicando cada hallazgo para documentación de accesibilidad.
- Enseñanza y mentoría de diseño: el checkpoint Thinking puede actuar como tutor mostrando el proceso de razonamiento detrás de una crítica, aprovechando la traza explícita para aprendizaje guiado.
- Flujos agénticos en Hanzo Cloud: la integración con `hanzo-engine` y endpoints compatibles permite invocar el modelo como paso de razonamiento visual dentro de agentes multi-paso de diseño o documentación.
- Extracción de información de diagramas y wireframes: descripción estructurada de componentes de una imagen para convertir bocetos en texto consumible por otros sistemas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio pesa 471,3 GB en safetensors, lo que impide cargarlo en tarjetas de consumo sin cuantizar ni usar offloading de disco o memoria de sistema.
- Por la magnitud de pesos (235B totales, ~22B activos), la inferencia en precisión completa requeriría múltiples aceleradores de datacenter; el reparto entre GPUs de tipo A100/H100 (80 GB) sería necesario y probablemente insuficiente en una sola unidad.
- La variante GGUF referenciada (`zenlm/zen-designer-gguf`) es la vía prevista por el autor para ejecución cuantizada en runtimes locales, sin que la model card detalle los niveles de cuantización ni los requisitos concretos.
- Por modelo de tarjeta: viable en configuraciones multi-GPU de A100/H100; RTX 4090 u otras consumer GPUs no soportarían el modelo completo sin cuantización agresiva y offloading, y esta variante no se ofrece en safetensors cuantizados.
- Opciones de despliegue: la librería declarada es `transformers` con pesos safetensors; la card menciona despliegue vía Hanzo Cloud y `hanzo-engine`; llama.cpp, Ollama, vLLM y TGI no aparcen confirmados en la información proporcionada para esta variante (llama.cpp sería compatible solo a través del GGUF separado).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zen Designer 235B-A22B Thinking | 235,67B totales / ~22B activos (MoE) | no disponible | vision-language, razonamiento de diseño | Apache-2.0 | Hugging Face (hanzoai y zenlm) |
| Zen Designer 235B-A22B Instruct | mismo backbone (no confirmado) | no disponible | vision-language, generacion directa | Apache-2.0 (según referencia) | Hugging Face (zenlm) |
| Zen Designer GGUF | mismo backbone (no confirmado) | no disponible | vision-language cuantizado | no disponible | Hugging Face (zenlm) |
| Otros modelos comparables de razonamiento visual open source | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a la propia familia Zen Designer, ya que en la información disponible no se identifican modelos externos equivalentes con especificaciones verificables. Los checkpoints Instruct y GGUF comparten la misma nomenclatura de backbone, pero la model card no confirma explícitamente si los parámetros coinciden.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos conocidos, aunque al ser un modelo entrenado prominente en inglés y chino (datos de diseño de esos mercados), es previsible un sesgo cultural y lingüístico hacia convenciones de esas regiones; no hay evidencia publicada en la información disponible.
- Alucinación: en tareas visuales el modelo puede generar descripciones o críticas plausibles pero no fundamentadas en la imagen; el modo thinking no garantiza verificabilidad de la traza, por lo que conviene validar los juicios de diseño con revisión humana.
- Contexto e idioma: la longitud de contexto no está publicada; el soporte multilingüe se limita a inglés y chino, sin que se garantice el rendimiento en castellano ni en otras lenguas.
- Licencia: Apache-2.0 permite uso comercial y redistribución, pero el repositorio incluye archivos `LICENSE` y `NOTICE` que hay que revisar por condiciones de atribución o avisos adicionales.
- Producción: es una edición derivada por fine-tuning de la edición canónica; los cambios respecto al maestro no están detallados, y la ficha del Hub presenta 0 descargas y 0 likes, lo que indica ausencia de uso comunitario publicado y, por tanto, falta de validación independiente.
- Hardware: el tamaño de 471,3 GB exige infraestructura de datacenter o cuantización vía GGUF; no es un modelo desplegable en entornos modestos.
- Benchmarks: no hay datos públicos de rendimiento en la información disponible; cualquier estimación de calidad deberá obtenerse con evaluaciones propias.

## Enlaces

- Repositorio en Hugging Face de esta edición: https://huggingface.co/hanzoai/zen-designer-235b-a22b-thinking
- Repositorio canónico (Zen LM): https://huggingface.co/zenlm/zen-designer-235b-a22b-thinking
- Variante Instruct: https://huggingface.co/zenlm/zen-designer-235b-a22b-instruct
- Variante GGUF: https://huggingface.co/zenlm/zen-designer-gguf
- Colección Zen Designer: https://huggingface.co/collections/zenlm/zen-designer-interfaces-and-visual-design
- Sitio de Zen LM: https://zenlm.io
- Documentación: https://docs.zenlm.io
- Blog: https://blog.zenlm.io
- Papers: https://papers.zenlm.io
- Hanzo AI: https://hanzo.ai
- Hanzo Cloud: https://hanzo.ai (API: `api.hanzo.ai`)
- Zoo Labs Foundation: https://zoo.ngo
- Perfil de Antje Worring (CEO): https://www.linkedin.com/in/antje-worring/
- Perfil de Zach Kelling (Founding CTO): https://www.linkedin.com/in/zeekay/
