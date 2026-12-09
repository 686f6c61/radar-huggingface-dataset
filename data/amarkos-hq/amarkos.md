# amarkos-hq/amarkos

## Resumen

AMARKOS es un repositorio publicado en Hugging Face bajo la organización `amarkos-hq` que, a tenor de la model card disponible, no contiene un modelo de lenguaje entrenado, sino material promocional de una empresa de SEO y visibilidad en buscadores con IA. La model card describe el producto de la compañía (seguimiento de respuestas de ChatGPT, Gemini, Claude y Perplexity, construcción de enlaces y análisis de marcas y páginas citadas) y enlaza a un PDF de presentación alojado en el propio repositorio.

No se ha publicado información técnica sobre arquitectura, parámetros, tokenizador, datos de entrenamiento ni pesos. El repositorio no presenta pipeline declarado, licencia, idiomas soportados ni etiquetas más allá de `region:us`. Las fechas de creación y actualización (diciembre de 2026) y el recuento de descargas y likes (ambos cero) indican un artefacto reciente y sin tracción en la plataforma.

En consecuencia, esta ficha no puede evaluar capacidades de inferencia, rendimiento o despliegue. Se documenta lo que el autor declara y se marcan explícitamente como "no disponible" todos los campos técnicos que no figuran en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (el unico artefacto referenciado es un PDF de presentacion) |

## Arquitectura y entrenamiento

No se ha publicado ninguna descripción de arquitectura neuronal, tokenizador, función de pérdida ni proceso de entrenamiento. La model card no menciona transformer, MoE, SSM ni ningún otro paradigma, y tampoco aporta datos sobre volumen de tokens, composición del corpus, ajuste supervisado, RLHF o DPO.

El contenido del repositorio, según la propia model card, consiste en una descripción del producto SaaS de AMARKOS y un PDF descargable (`amarkos-seo-and-ai-search-visibility-overview.pdf`). No hay evidencia de innovaciones técnicas de modelado (decodificación especulativa, atención lineal, cuantización nativa, etc.) ni de artefactos de pesos en formatos safetensors, GGUF o similares.

## Capacidades

- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas ni visión.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingües.
- La única funcionalidad descrita pertenece al producto de la empresa, no al repositorio: seguimiento de respuestas en asistentes de IA (ChatGPT, Gemini, Claude, Perplexity) y de las marcas y páginas que citan, junto con servicios de link building.

## Casos de uso

- Auditoría de visibilidad en asistentes de IA: el producto descrito permitiría a una empresa comprobar en qué respuestas de ChatGPT, Gemini, Claude o Perplexity aparece su marca y qué páginas se citan. No obstante, esta función corresponde al servicio comercial de AMARKOS, no a un modelo alojado en este repositorio.
- Análisis de citas en respuestas generadas: seguimiento de las fuentes que los asistentes referencian para detectar oportunidades de contenido.
- Estrategia de link building: planificación de enlaces entrantes a partir de los datos de visibilidad recogidos por la plataforma.
- Monitorización competitiva de marca: comparación de la presencia de marcas propias y de competidores en respuestas de IA.
- Investigación de mercado sobre SEO en buscadores generativos: uso del PDF de presentación como material de referencia, no como modelo ejecutable.
- Evaluación de proveedores SEO: consulta de la propuesta comercial de AMARKOS antes de contratar servicios.
- Integración en un pipeline de IA: no aplicable, ya que el repositorio no expone pesos, API ni pipeline de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no hay pesos ni arquitectura declarada).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible; el repositorio no contiene artefactos ejecutables.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. El repositorio no contiene un modelo de lenguaje, por lo que no existe una categoría de comparación técnica (tamaño, contexto, licencia o rendimiento) frente a alternativas.

## Limitaciones y advertencias

- El repositorio no contiene un modelo entrenado ni pesos; no debe tratarse como un artefacto de inferencia.
- La model card es material comercial de una empresa de SEO y no describe el contenido técnico del repositorio.
- Ausencia total de licencia declarada: no se puede asumir permiso de uso comercial, redistribución ni modificación.
- Sin pipeline, idiomas ni etiquetas técnicas: imposible evaluar sesgos, alucinación o cobertura lingüística.
- Riesgo de confusión: el nombre del repositorio (`amarkos`) puede llevar a error si se busca un modelo de lenguaje homónimo.
- Cero descargas y cero likes: sin validación por parte de la comunidad.
- Antes de cualquier uso, conviene contactar con el autor para aclarar la naturaleza del repositorio y los términos de uso.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/amarkos-hq/amarkos
- Sitio web de la empresa: https://amarkos.com/
- PDF de presentación referenciado en la model card: ./amarkos-seo-and-ai-search-visibility-overview.pdf (ruta relativa dentro del repositorio)
