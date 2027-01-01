# luxfi/zen-designer-235b-a22b-thinking

## Resumen

Zen Designer 235B-A22B Thinking es un modelo multimodal de visión y lenguaje especializado en razonamiento de diseño, desarrollado por Zen LM en colaboración con Hanzo AI y Zoo Labs Foundation. Se trata de un modelo de arquitectura MoE (Mixture of Experts) con 235.000 millones de parámetros totales y aproximadamente 22.000 millones de parámetros activos por token, entrenado para realizar planificación visual, crítica de layouts y razonamiento multi-paso sobre interfaces y sistemas de diseño.

La versión Thinking se diferencia de la variante Instruct por el uso de una plantilla de razonamiento dedicada que genera trazas explícitas antes de la respuesta final, lo que la hace adecuada para tareas de análisis profundo de composiciones visuales y decisiones de diseño complejas. El modelo soporta inglés y chino, se distribuye bajo licencia Apache-2.0 y está disponible en formato safetensors para la librería transformers, con una variante GGUF para ejecución local.

Su relevancia actual radica en la combinación de escala MoE (eficiencia computacional en inferencia) con capacidades de razonamiento visual especializado en diseño, un nicho poco cubierto por los VLM generalistas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), vision-language |
| Parámetros totales | 235.670.022.896 (~235,7 B) |
| Parámetros activos | ~22 B (según nomenclatura A22B) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF (variante separada); cuantizaciones adicionales no detalladas |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo principal); GGUF (repo alternativo) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture of Experts con 235.670 millones de parámetros totales y aproximadamente 22.000 millones activos por token, lo que reduce el coste computacional en inferencia respecto a un modelo denso del mismo tamaño. La naturaleza vision-language y el pipeline `visual-question-answering` confirman un codificador visual integrado que ingestia imágenes y texto conjuntamente.

La versión Thinking incorpora una plantilla de razonamiento dedicada (etiquetas think) que produce trazas intermedias antes de la respuesta final, orientada a diseño, planificación visual y crítica de layouts. No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, composición del dataset, ni si se aplicó RLHF, DPO u otras técnicas de alineación.

## Capacidades

- Generación de texto y razonamiento multimodal imagen-texto (visual question answering).
- Razonamiento multi-paso sobre diseños mediante la plantilla de razonamiento dedicada (etiquetas think).
- Crítica de layouts, planificación visual y análisis de composiciones.
- Análisis de interfaz y sistemas de diseño.
- Soporte multilingüe en inglés y chino.
- Integración con transformers y compatibilidad con endpoints.
- Variante GGUF para runtime local (repositorio separado).

## Casos de uso

- Auditoría automatizada de interfaces: el modelo analiza capturas de UI y genera informes estructurados con inconsistencias de layout, jerarquía tipográfica y contraste, usando el modo razonamiento para justificar cada hallazgo.
- Generación de especificaciones de diseño: a partir de una imagen de referencia, produce descripciones técnicas y guías de implementación para equipos de front-end.
- Asistencia en herramientas de diseño: integración como motor de sugerencias en editores visuales que requieren explicación razonada de cambios propuestos.
- Evaluación de accesibilidad visual: análisis de capturas con razonamiento paso a paso sobre problemas de accesibilidad (contraste, tamaño de texto, orden de lectura).
- Prototipado rápido guiado por imagen: conversión de bocetos a descripciones de componentes reutilizables con justificación de decisiones.
- Moderación de contenido visual: clasificación y explicación de material gráfico en plataformas con necesidad de trazabilidad en las decisiones.
- Investigación en razonamiento visual: aprovechamiento de la traza think para estudiar cómo un VLM de gran escala descompone problemas de diseño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 235,7 B de parámetros totales, en BF16 el peso completo requiere aproximadamente 471 GB (coincide con el tamaño del repo). En cuantización GGUF Q4 el peso se reduce a ~120 GB, y en Q4 con experts activos ~22 B el pico de memoria es inferior al total.
- GPU recomendadas: para el checkpoint completo en BF16 se requieren múltiples H100 80GB (6–8 unidades) o A100 80GB; en cuantización GGUF Q4 puede desplegarse en 2×80 GB o configuraciones modestas en cuanto a VRAM si el runtime soporta offload de expertos.
- ¿Cabe en consumer GPU? El checkpoint completo no. Una cuantización agresiva con offloading podría caber parcialmente en RTX 4090 (24 GB) solo con esquemas de expert offload a CPU/RAM y rendimiento reducido.
- Opciones de despliegue: transformers (repo principal); llama.cpp/Ollama via la variante GGUF (`zenlm/zen-designer-gguf`); vLLM y TGI compatibles con MoE aunque no documentados explícitamente en la ficha.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Zen Designer 235B-A22B Thinking | 235,7 B totales / ~22 B activos | No disponible | Apache-2.0 | Hugging Face (transformers, GGUF) |
| Zen Designer 235B-A22B Instruct | 235,7 B totales / ~22 B activos | No disponible | Apache-2.0 | Hugging Face (misma colección) |
| Zen Designer 235B-A22B GGUF | 235,7 B totales / ~22 B activos | No disponible | Apache-2.0 | Hugging Face (repo GGUF) |

Comparativas con VLM de otros fabricantes (tamaño similar o tarea equivalente) no disponibles en la documentación consultada.

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; sin soporte documentado de español.
- Longitud de contexto no especificada, lo que introduce incertidumbre en tareas de contexto largo.
- Riesgo de alucinación inherente a modelos generativos, especialmente en descripciones de imágenes ambiguas.
- No se documentan sesgos conocidos ni evaluación de robustez; se recomienda validación propia en producción.
- El uso del modo razonamiento (etiquetas think) aumenta el coste de tokens de salida y la latencia.
- Los metadatos indican 0 descargas y 0 likes en Hugging Face en la fecha de captura; el modelo es reciente y no cuenta con validación comunitaria.
- Licencia Apache-2.0 permite uso comercial con atribución y respeto de las condiciones de la licencia; revisar `LICENSE` y `NOTICE` en el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/luxfi/zen-designer-235b-a22b-thinking
- Zen LM: https://zenlm.io
- Documentación: https://docs.zenlm.io
- Blog: https://blog.zenlm.io
- Papers: https://papers.zenlm.io
- Colección Zen Designer: https://huggingface.co/collections/zenlm/zen-designer-interfaces-and-visual-design
- Variante Instruct: https://huggingface.co/zenlm/zen-designer-235b-a22b-instruct
- Variante GGUF: https://huggingface.co/zenlm/zen-designer-gguf
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
