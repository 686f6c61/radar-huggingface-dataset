# heabsy/DeepSeek-V4.1-Flash-1214-Uncensored-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-GGUF es una cuantización en formato GGUF de un modelo derivado de DeepSeek-V4.1-Flash-1214, publicada por el usuario heabsy. El modelo base pertenece a la familia DeepSeek-V4.1 de DeepSeek, y esta variante se presenta como "uncensored" y "abliterated", es decir, con la mayoría de rechazos integrados eliminados según indica la propia model card. El pipeline declarado es image-text-to-text, por lo que el modelo admite entradas de imagen y texto, y los metadatos del Hub indican una arquitectura MoE con 748.494.643.824 parámetros totales.

Su relevancia radica en que ofrece una versión sin filtros de seguridad del modelo base en formato GGUF, lista para ejecutarse con llama.cpp en hardware local, con soporte declarado de razonamiento, tool calling y contexto largo. El repositorio ocupa 1551,8 GB, lo que refleja múltiples cuantizaciones del modelo completo. La licencia es propietaria (heabsy-model-license) y requiere aceptar un acuerdo de acceso antes de descargar los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), transformer; detalles internos no disponibles |
| Parametros totales | 748.494.643.824 (~748,5 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (etiquetado como long-context) |
| Tipos de cuantizacion | GGUF (múltiples niveles; niveles concretos no disponibles) |
| Idiomas soportados | inglés y multilingüe (según la model card) |
| Licencia | heabsy-model-license (propietaria, con acceso restringido) |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El modelo es una cuantización GGUF de heabsy/DeepSeek-V4.1-Flash-1214-Uncensored, que a su vez deriva de deepseek-ai/DeepSeek-V4.1-Flash-1214. Los metadatos confirman una arquitectura MoE con aproximadamente 748,5 mil millones de parámetros totales, y las etiquetas indican capacidades de razonamiento, tool calling y contexto largo. No se dispone de información sobre el número de parámetros activos por token, la composición del dataset de entrenamiento, el número de tokens vistos ni si se aplicaron técnicas de RLHF o DPO.

La característica diferencial de esta variante es el proceso de "abliteration", que según la model card elimina la mayoría de rechazos integrados del modelo base. No se documenta la metodología concreta de ese proceso ni el impacto medido sobre capacidades o alineación. Tampoco hay datos sobre innovaciones técnicas específicas como decodificación especulativa o mecanismos de atención lineal en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento, según las etiquetas del repositorio.
- Procesamiento de imagen y texto (pipeline image-text-to-text).
- Tool calling y function calling.
- Razonamiento multi-paso y uso en agentes.
- Contexto largo (etiquetado como long-context, sin cifra concreta).
- Capacidades multilingües, con inglés declarado explícitamente.
- Modo "uncensored": rechazos integrados mayoritariamente eliminados.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el comportamiento de un modelo abliterated frente al base, comparando tasas de rechazo y calidad de respuesta en tareas controladas.
- Generación de código asistida en local: al soportar tool calling y ejecutarse en llama.cpp, puede integrarse en entornos de desarrollo sin conexión a APIs externas.
- Procesamiento de documentos con imágenes: el pipeline image-text-to-text permite extraer información de capturas, diagramas o documentos escaneados combinados con texto.
- Agentes autónomos multi-paso: el soporte declarado de razonamiento y tool calling lo hace apto para pipelines donde el modelo decide y ejecuta llamadas a herramientas.
- Análisis de conversaciones largas: la ventana de contexto larga permite resumir o consultar hilos extensos, aunque no se publica la cifra exacta.
- Evaluación comparativa de cuantizaciones: el repositorio incluye múltiples niveles GGUF, útil para medir el compromiso entre calidad y tamaño en hardware consumer.
- Escenarios creativos sin restricciones de contenido: la eliminación de rechazos facilita usos creativos o de ficción que el modelo base bloquearía, siempre dentro de los límites legales de la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta; con ~748,5 B de parámetros totales, incluso cuantizaciones agresivas (4 bits) requieren del orden de 400 GB o más de memoria, lo que descarta su ejecución completa en GPUs consumer.
- GPU recomendadas: no disponibles en la información; por tamaño, el despliegue completo requeriría clústeres multi-GPU (A100/H100 en configuraciones múltiples) o memoria del sistema muy elevada.
- GPU consumer: no cabe en tarjetas consumer individuales (RTX 4090, etc.) por el tamaño del modelo.
- Despliegue: llama.cpp es el runtime objetivo (formato GGUF); el repositorio declara `inference: false` en el Hub, por lo que no hay inferencia gestionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible: la información proporcionada no incluye datos de rendimiento ni especificaciones comparables de otros modelos de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; la abliteración puede alterar el comportamiento del modelo de formas no medidas.
- Riesgo de alucinación: no evaluado en la información disponible.
- Limitaciones de contexto o idioma: el contexto largo se anuncia sin cifra; los idiomas se declaran como inglés y multilingüe sin lista detallada.
- Licencia: heabsy-model-license es propietaria y exige aceptar un acuerdo; prohíbe contenido sexual con menores, contenido íntimo de personas reales sin consentimiento, actividades ilegales y ataques a sistemas sin autorización, y no permite ofrecerlo como API alojada de pago ni listarlo en un router sin licencia separada de Heabsy.
- La model card advierte explícitamente de que el modelo tiene la mayoría de rechazos eliminados, lo que incrementa el riesgo de usos indebidos y exige controles adicionales en producción.
- El repositorio ocupa 1551,8 GB, lo que implica requisitos de almacenamiento y descarga muy elevados.
- No hay información sobre parámetros activos, contexto exacto ni calidad tras la cuantización.

## Enlaces

- Hugging Face: https://huggingface.co/heabsy/DeepSeek-V4.1-Flash-1214-Uncensored-GGUF
- Modelo base: deepseek-ai/DeepSeek-V4.1-Flash-1214 (referenciado en los metadatos del Hub)
- Variante previa: heabsy/DeepSeek-V4.1-Flash-1214-Uncensored (referenciada en los metadatos del Hub)
