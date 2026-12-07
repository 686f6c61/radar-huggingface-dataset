# 42ailab/Qwen3.5-9B-GGUF

## Resumen

Qwen3.5-9B es la variante de 9.000 millones de parámetros de la familia Qwen3.5, desarrollada por el equipo Qwen de Alibaba y publicada bajo licencia Apache-2.0. El repositorio analizado (42ailab/Qwen3.5-9B-GGUF) no contiene pesos originales, sino una redistribución en formato GGUF de la conversión realizada por unsloth, empaquetada para su descarga directa desde la aplicación de escritorio 42model. Los ficheros son idénticos byte a byte a los de unsloth/Qwen3.5-9B-GGUF y están fijados por digest sha256 para garantizar su integridad.

El modelo está orientado a generación de texto, reescritura y comprensión de documentos largos, con especial solidez en chino, y añade capacidad multimodal de lectura de imágenes mediante un proyector de visión separado (mmproj). El repositorio incluye dos ficheros: los pesos cuantizados en Q4_K_M (5,29 GiB) y el proyector de visión en F16 (875,6 MiB).

La relevancia de esta ficha radica en que permite ejecutar un modelo de la familia Qwen3.5 con capacidades de visión en hardware de consumo mediante llama.cpp y derivados, con un tamaño total del repositorio de 6,6 GB. La información publicada por el redistribuidor no incluye detalles sobre arquitectura interna, datos de entrenamiento ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer de la familia Qwen3.5; detalles internos no publicados en la informacion disponible) |
| Parametros totales | 8.953.803.264 (8,95 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (pesos); proyector de vision en F16 |
| Idiomas soportados | no disponible (la model card destaca solidez en chino y escritura; no se lista el conjunto completo) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (Qwen3.5-9B-Q4_K_M.gguf y mmproj-F16.gguf) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna, el número de tokens de entrenamiento, la composición del dataset ni las técnicas de alineación (RLHF/DPO) empleadas en Qwen3.5-9B. La model card del repositorio redistribuido se limita a indicar que pertenece a la serie Qwen3.5, que es competente en escritura y reescritura en chino, en comprensión de documentos largos y que puede leer imágenes.

El componente multimodal se implementa mediante un proyector de visión independiente en formato F16 (mmproj-F16.gguf), un patrón habitual en el ecosistema llama.cpp para modelos con capacidad image-text-to-text. La conversión a GGUF fue realizada por unsloth y los ficheros publicados aquí son idénticos byte a byte a los de su repositorio original, con los digests sha256 fijados para su verificación.

## Capacidades

- Generación de texto conversacional en múltiples turnos.
- Escritura y reescritura de texto, con especial solidez en chino según la model card.
- Comprensión de documentos largos.
- Lectura de imágenes mediante el proyector de visión incluido (pipeline image-text-to-text).
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- Uso con cuantización imatrix (etiqueta imatrix).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo de razonamiento explícito (thinking mode): no disponible en la información proporcionada.

## Casos de uso

- Asistente de escritura y reescritura en chino: el modelo está descrito como sólido en redacción y reformulación, por lo que encaja en herramientas de corrección de estilo, resumen y adaptación de tono para contenido en chino.
- Análisis de documentos largos: su capacidad declarada de comprensión de documentos extensos permite resumir informes, extraer datos clave y responder preguntas sobre contratos o artículos.
- Procesamiento de imágenes con texto (OCR semántico y descripción): gracias al proyector de visión, puede describir capturas, diagramas o documentos escaneados y responder preguntas sobre ellos en local.
- Despliegue en local para privacidad de datos: al caber en formato Q4_K_M (5,29 GiB) y ejecutarse con llama.cpp u Ollama, permite procesar información sensible sin enviarla a la nube.
- Prototipado de asistentes conversacionales: su tamaño de 9B y su licencia Apache-2.0 facilitan iterar sobre chatbots multi-turno en estaciones de trabajo con GPU de consumo.
- Integración en aplicaciones de escritorio: el repositorio está empaquetado para la app 42model, lo que permite distribuirlo como modelo por defecto en herramientas de escritorio con descarga en un clic.
- Evaluación comparativa de modelos Qwen: sirve como referencia de la gama 9B para pruebas de calidad en escritura y visión antes de escalar a variantes mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,3 GiB para los pesos Q4_K_M más el proyector de visión F16 (unos 0,86 GiB); en la práctica se recomiendan 8 GB de VRAM o más para dejar margen para el contexto y el KV cache.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090; en el ámbito profesional, A100 o H100 para mayor throughput y contextos largos.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM usando Q4_K_M; con 6 GB podría requerir offloading parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y otros runners compatibles con GGUF; para visión es necesario cargar también el fichero mmproj-F16.gguf.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-9B (este repo) | 8,95 B | no disponible | Apache-2.0 | GGUF (Q4_K_M + mmproj F16) | Multimodal (lectura de imagenes), solidez en chino |
| unsloth/Qwen3.5-9B-GGUF | 8,95 B | no disponible | Apache-2.0 | GGUF | Origen de la conversion; ficheros identicos |
| Qwen/Qwen3.5-9B (oficial) | 8,95 B | no disponible | Apache-2.0 | safetensors (presumiblemente) | Repositorio original de pesos |

No se dispone de datos de rendimiento comparativo ni de especificaciones de contexto para establecer una comparación cuantitativa con alternativas de otros fabricantes.

## Limitaciones y advertencias

- Este repositorio es una redistribución: no aporta pesos nuevos ni modificaciones; la autoría y las capacidades corresponden al equipo Qwen de Alibaba.
- La model card no detalla sesgos conocidos, tasas de alucinación ni el conjunto completo de idiomas soportados; se desconoce el comportamiento fuera del chino y el inglés.
- No se publican datos sobre longitud de contexto, por lo que no se puede garantizar el rendimiento en documentos muy extensos más allá de lo que indique la documentación oficial de Qwen3.5-9B.
- La cuantización Q4_K_M introduce pérdida de precisión respecto a los pesos originales; para tareas sensibles a la exactitud conviene evaluar cuantizaciones mayores o los pesos en safetensors.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar la documentación oficial del modelo original para condiciones adicionales de uso aceptable.
- El uso de la visión requiere cargar el fichero mmproj-F16.gguf junto con los pesos; omitirlo desactiva la capacidad multimodal.
- Los digests sha256 están fijados a los ficheros de unsloth; si se descarga desde otra fuente, deben verificarse manualmente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/42ailab/Qwen3.5-9B-GGUF
- Repositorio original de la conversión GGUF (unsloth): https://www.modelscope.cn/models/unsloth/Qwen3.5-9B-GGUF
- Repositorio oficial del modelo (Qwen): https://modelscope.cn/models/Qwen/Qwen3.5-9B
- Mirror en ModelScope de este repositorio: https://modelscope.cn/models/42ailab/Qwen3.5-9B-GGUF
- Sitio del redistribuidor: https://42ailab.com
- Aplicación 42model: https://42model.com
