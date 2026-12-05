# asoba/nehanda-v4-27B

## Resumen

Nehanda v4 27B es un adaptador LoRA (PEFT) publicado por el usuario asoba sobre el modelo base asoba/nehanda-v3-27b, orientado a investigación agéntica de múltiples turnos con uso de herramientas, RAG y lo que el autor denomina "alineación epistémica". El modelo se distribuye como un adaptador entrenado con SFT sobre QLoRA, usando las librerías Unsloth y TRL, y se presenta como un modelo vision-language (pipeline image-text-to-text) con capacidad conversacional en inglés.

La ficha del repositorio incluye etiquetas que indican un proceso de "abliteration" (eliminación de mecanismos de rechazo) y especialización en flujos de deep research y openresearcher, lo que lo sitúa en la categoría de modelos afinados para tareas de búsqueda, síntesis y razonamiento multi-paso con llamadas a herramientas. El repositorio ocupa 55,4 GB, coherente con un adaptador de gran tamaño o con pesos empaquetados junto al modelo base, y su acceso está restringido (gated), requiriendo aceptar condiciones en Hugging Face.

Se trata de un modelo de nicho, con muy poca tracción pública (15 descargas y 0 likes en el momento de la consulta), publicado bajo licencia Apache 2.0 y con soporte únicamente declarado para inglés. No se dispone de información publicada sobre arquitectura interna, número de parámetros exactos del modelo base, longitud de contexto ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (adaptador LoRA sobre transformer, según etiquetas PEFT; base asoba/nehanda-v3-27b) |
| Parametros totales | no disponible (el nombre sugiere 27B en el modelo base; no confirmado en la información) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (entrenamiento con QLoRA según etiquetas; no se detallan cuantizaciones de inferencia) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); repo de 55,4 GB |
| Libreria | peft |
| Pipeline | image-text-to-text (vision-language) |
| Acceso | restringido (gated), requiere aceptar condiciones |
| Modelo base | asoba/nehanda-v3-27b |

## Arquitectura y entrenamiento

La información disponible indica que se trata de un adaptador LoRA (PEFT) entrenado mediante SFT con QLoRA, empleando Unsloth y TRL. El modelo base es asoba/nehanda-v3-27b, del que no se detallan arquitectura, número de capas, atención ni estrategia de tokenización. Las etiquetas confirman que el adaptador se aplica sobre un modelo con capacidades de visión (image-text-to-text), aunque no se especifica qué codificador visual ni cómo se integra con el transformer de lenguaje.

El entrenamiento se orienta a flujos agénticos de investigación: multi-turn, tool-use, RAG y "epistemic-alignment", además de incluir "abliteration" (eliminación de comportamientos de rechazo). No se publican en la información proporcionada el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se detallan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en inglés, con soporte multi-turno.
- Investigación agéntica (deep research, openresearcher): planificación de búsquedas, síntesis de fuentes y razonamiento multi-paso.
- Uso de herramientas (tool calling / function calling) orientado a pipelines de investigación y RAG.
- Recuperación aumentada (RAG): integración con bases documentales y citación de fuentes, según las etiquetas del repositorio.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con capacidades vision-language declaradas.
- "Alineación epistémica": el autor la etiqueta como capacidad, presumiblemente orientada a calibrar incertidumbre y trazabilidad de afirmaciones; no hay documentación técnica disponible.
- Modelo "abliterated": se han eliminado mecanismos de rechazo, lo que afecta al comportamiento frente a solicitudes sensibles.
- Idiomas: únicamente inglés declarado.

## Casos de uso

- Investigación documental automatizada: el modelo puede encadenar búsquedas, lectura de fuentes y síntesis multi-turno gracias a su especialización en deep research y RAG, adecuado para informes exploratorios donde se requiere trazabilidad de fuentes.
- Asistentes de análisis de literatura científica: con capacidad vision-language puede procesar figuras y tablas de PDFs junto con el texto, integrado en un pipeline de extracción y resumen.
- Agentes de soporte a analistas: uso de tool calling para consultar APIs, bases de datos o motores de búsqueda y componer respuestas con contexto acumulado entre turnos.
- Automatización de due diligence: combinación de RAG sobre corpus privados y razonamiento multi-paso para contrastar afirmaciones y detectar inconsistencias entre documentos.
- Prototipado de asistentes conversacionales en inglés: al ser un adaptador LoRA sobre un base de 27B (según nomenclatura), permite experimentar con ajuste fino ligero sin reentrenar el modelo completo.
- Investigación sobre alineación y calibración: el etiquetado "epistemic-alignment" y la abliteración lo hacen útil como objeto de estudio en experimentos sobre rechazo, honestidad y calibración de incertidumbre, siempre con las cautelas éticas correspondientes.
- Extracción de información de documentos escaneados o capturas: el pipeline image-text-to-text permite procesar imágenes con texto y convertirlas en datos estructurados dentro de un flujo agéntico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión. Como referencia orientativa para un modelo de ~27B en el base (no confirmado), la inferencia en FP16 requeriría del orden de 54 GB, en 8 bits ~27 GB y en 4 bits ~14-16 GB; estas cifras son estimaciones genéricas y no provienen de la información del repositorio.
- GPU recomendadas: no disponible en la información. Para un modelo de ese tamaño, serían necesarias A100 80 GB, H100 o múltiples GPU consumer; no confirmado por el autor.
- GPU consumer: no confirmado; un modelo de 27B en cuantización 4 bits podría caber en GPUs con 24 GB (RTX 3090/4090) según estimaciones genéricas, pero no hay datos del repositorio que lo verifiquen.
- Despliegue: el adaptador es PEFT, por lo que requiere cargar el modelo base con transformers + peft; no se documentan opciones para vLLM, llama.cpp, Ollama o TGI. Al ser un adaptador LoRA, sería necesario fusionarlo con el base para usarlo en la mayoría de servidores de inferencia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos ni datos de rendimiento que permitan establecer una comparativa rigurosa. Como referencia categórica, podría situarse junto a otros adaptadores de investigación agéntica sobre bases de ~27B, pero no se dispone de datos verificables para comparar parámetros, contexto, rendimiento ni disponibilidad.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar el modelo.
- Documentación muy escasa: no se publican arquitectura, contexto, datos de entrenamiento ni benchmarks, lo que dificulta evaluar su calidad y reproducibilidad.
- Tracción mínima: 15 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni validación independiente.
- Idioma: solo inglés declarado; el rendimiento en castellano no está documentado y probablemente sea limitado.
- Abliteración: la eliminación de mecanismos de rechazo incrementa el riesgo de generar contenido dañino o inapropiado y complica el cumplimiento de políticas de seguridad en producción.
- Alucinación: sin datos de calibración ni evaluaciones, el riesgo de fabricación de hechos y citas es desconocido y debe asumirse alto en tareas de investigación.
- Licencia Apache 2.0: permite uso comercial, pero debe verificarse la licencia del modelo base (asoba/nehanda-v3-27b) y de los datos de entrenamiento, no documentada aquí.
- Tamaño del repo (55,4 GB): implica requisitos de almacenamiento y descarga considerables, especialmente si incluye pesos fusionados.
- Sin garantías del autor sobre sesgos, robustez o seguridad; no apto para producción sin evaluación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asoba/nehanda-v4-27B
- Modelo base: https://huggingface.co/asoba/nehanda-v3-27b
- No se han encontrado en la información proporcionada papers, blogs, repositorios o demos adicionales.
