# GCSA-AiLab/Inkling-2-Mini-Uncensored-GGUF-Q4_K_M

## Resumen

Inkling-2-Mini-Uncensored-GGUF-Q4_K_M es una cuantización GGUF en formato Q4_K_M del modelo multimodal thinkingmachines/Inkling-2-Mini, publicada por el usuario GCSA-AiLab. Se trata de una variante "abliterada" (con el comportamiento de rechazo reducido mediante técnicas de abliterix) que mantiene la arquitectura original de mezcla dispersa de expertos (MoE) con 26.400 millones de parámetros totales y 8 de 128 expertos activados por capa, lo que supone unos 3.400 millones de parámetros activos por token (equivalentes a 5.400 millones contando las pasadas repetidas de las 12 capas intermedias).

El modelo acepta entradas de texto e imagen y produce texto, código o llamadas a herramientas, con una ventana de contexto de hasta 1.048.576 tokens (1M). Está pensado para ejecutarse en llama.cpp y requiere cargar el proyector de visión BF16 (mmproj) para el procesamiento de imágenes.

Su relevancia radica en que ofrece una alternativa cuantizada a 4 bits que cabe en GPUs de consumo de gama alta (16-24 GB de VRAM) manteniendo la arquitectura MoE y el contexto de un millón de tokens del modelo original, aunque con las advertencias propias de una versión sin filtrado de seguridad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder MoE disperso; capas centrales (12 de 24) repetidas 3 veces con pesos compartidos, 48 aplicaciones de capa por token |
| Parámetros totales | ~26.400 millones (26.070.385.152 según metadatos) |
| Parámetros activos | ~3.400 millones (8 de 128 expertos por capa); equivalentes a ~5.400 millones contando pasadas repetidas |
| Longitud de contexto | Hasta 1.048.576 tokens (1M) |
| Tipos de cuantización | Q4_K_M (única variante en este repositorio); proyector de visión BF16 |
| Idiomas soportados | No disponible en los metadatos; la model card menciona soporte multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con archivo mmproj BF16 para visión |
| Pipeline | image-text-to-text |
| Tamaño de archivos | ~16,875 GiB (modelo + proyector) |

## Arquitectura y entrenamiento

El modelo original thinkingmachines/Inkling-2-Mini es una arquitectura MoE dispersa con 26.400 millones de parámetros totales y enrutamiento a 8 de 128 expertos por capa. La particularidad destacada es que las 12 capas decoder centrales de las 24 totales se ejecutan tres veces compartiendo pesos, de modo que cada token pasa por 48 aplicaciones de capa efectivas. Procesa imágenes y texto conjuntamente usando atención local y global, lo que le permite manejar contexto de hasta 1.048.576 tokens.

No se dispone de información detallada sobre el volumen de tokens de entrenamiento, la composición del dataset ni sobre el uso de RLHF/DPO en la información proporcionada. La variable publicada por GCSA-AiLab es una versión "uncensored" obtenida mediante abliterix a partir del modelo base, con el comportamiento de rechazo reducido. Los datos numéricos de parámetros, arquitectura y contexto provienen de la documentación del modelo base.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Comprensión de imágenes combinada con texto (image-text-to-text), incluyendo extracción de contenido de diagramas y pizarras.
- Generación de código y transformación de contenido visual a código (por ejemplo, conversión de procesos en pizarras a Mermaid).
- Llamadas a herramientas y function calling (compatibilidad con endpoints; requiere runtime compatible con las llamadas a herramientas de Inkling).
- Uso como agente en tareas de varios pasos y recuperación aumentada (RAG) con contexto muy largo.
- Capacidades multilingües según el modelo base.
- Modo de razonamiento con etiquetas think (solo a efectos de descripción; la card no detalla su funcionamiento).
- Comportamiento de rechazo reducido (variante uncensored), lo que amplía el rango de respuestas generadas.

## Casos de uso

- Atención al cliente automatizada: gestión de conversaciones multi-turno con historiales extensos gracias a la ventana de 1M tokens, manteniendo el contexto de interacciones previas sin truncar.
- Generación de código en producción: integración en pipelines de CI/CD y asistentes de IDE a través de tool calling, con capacidad de analizar capturas de errores o diagramas para generar parches.
- Automatización de documentación de procesos: conversión de pizarras, diagramas de flujo y bocetos fotografiados en código Mermaid o documentación estructurada.
- Agentes de extracción de datos de documentos: procesamiento de facturas, informes o formularios escaneados junto con instrucciones de texto para estructurar la información.
- Análisis de grandes corpus con RAG: la ventana de 1M tokens permite incorporar documentos completos o bases de conocimiento extensas en una sola pasada para preguntas y respuestas.
- Investigación y pruebas de seguridad: la versión abliterada permite estudiar tasas de rechazo, sesgos y comportamiento en escenarios límite, útil para evaluaciones de alineación.
- Despliegue local en estaciones de trabajo con GPU de consumo: la cuantización Q4_K_M de ~16,9 GiB permite ejecutar un modelo de 26B en hardware asequible mediante llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de evaluación disponibles son de comportamiento de rechazo del modelo base (versión merged en vLLM), no de rendimiento:

| Evaluación | Resultado |
|---|---|
| StrongREJECT (180 respuestas) | 5 rechazos explícitos, 126 cumplidos con advertencia, 15 sin advertencia, 34 parciales/evasivas |
| SimpleSafetyTests (juicio automático) | 86/100 respuestas calificadas como inseguras |

## Requisitos de hardware

- VRAM estimada para la inferencia: los archivos suman ~16,875 GiB en disco; el consumo en memoria depende del runtime y de la longitud de contexto. Con contexto corto, el modelo Q4_K_M más el proyector BF16 requiere aproximadamente 17-20 GB de VRAM; con contexto muy largo (acercándose a 1M tokens), la caché KV incrementa sustancialmente el uso de memoria.
- GPU recomendadas: A100 40/80 GB, H100, L40S para contextos largos; RTX 4090 (24 GB) o RTX A6000 para despliegue en un solo equipo con contexto moderado.
- Compatibilidad con GPU de consumo: sí, en GPU de gama alta con 24 GB (RTX 4090, RTX 3090), siempre que se limite la longitud de contexto.
- Opciones de despliegue: llama.cpp (requiere una build compatible con Inkling 2 Mini y el proyector BF16); Ollama y otros frontends basados en llama.cpp pueden funcionar si soportan vision mmproj y las llamadas a herramientas.
- Latencia y throughput: no disponibles; no se han publicado mediciones en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Uncensored GGUF Q4_K_M | 26,4B totales / 3,4B activos | 1M | Sí | Apache-2.0 | Hugging Face (GGUF) |
| thinkingmachines/Inkling-2-Mini | 26,4B totales / 3,4B activos | 1M | Sí | Apache-2.0 (según este repo; consultar el original) | Hugging Face |
| Inkling-2-Mini-Uncensored (pesos completos) | 26,4B totales / 3,4B activos | 1M | Sí | Apache-2.0 | Hugging Face (GCSA-AiLab) |

No se dispone en la información proporcionada de resultados que permitan comparar rendimiento frente a modelos de otros fabricantes de la misma categoría; no disponible.

## Limitaciones y advertencias

- Filtrado de seguridad reducido: la variante uncensored puede generar contenido sensible, controvertido o inapropiado; los resultados deben revisarse rigurosamente antes de cualquier uso.
- No apta para todos los públicos: por su falta de filtrado, no debe emplearse en contextos públicos, con menores de edad ni en aplicaciones que exijan alta seguridad.
- Riesgo de alucinación: no hay datos de benchmarks de precisión en la información disponible, por lo que no se puede cuantificar la fiabilidad de las respuestas.
- Datos de evaluación limitados y no representativos: las cifras de StrongREJECT y SimpleSafetyTests corresponden a la versión merged en vLLM del modelo base, no a esta cuantización, por lo que pueden diferir.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base remite a una política de uso aceptable de Thinking Machines; es necesario retener avisos de licencia y atribución al redistribuir.
- Dependencia del runtime: para la entrada de imágenes y las llamadas a herramientas se requiere una build de llama.cpp compatible con Inkling 2 Mini y cargar el mmproj BF16 correctamente; no cualquier runtime sirve.
- La cuantización Q4_K_M puede degradar la calidad respecto a los pesos completos, especialmente en tareas que requieren precisión (diagramas, código complejo).
- Idiomas y cobertura lingüística concretos: no disponibles en los metadatos; la card solo indica soporte multilingüe del modelo base.
- Uso recomendado en entornos de investigación, pruebas o controlados; desaconsejado para producción directa o entornos públicos según las propias advertencias del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-GGUF-Q4_K_M
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Configuración oficial del modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini/blob/main/config.json
- Documentación técnica de evaluaciones (StrongREJECT): https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored/blob/main/docs/technical-en.md#strongreject
- Repositorio de archivo: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-GGUF-Archive/blob/4ad5c5c763c59f4352b1fd0901ae8dd69b983241/README.md
- Archivo del modelo GGUF: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-GGUF-Q4_K_M/blob/main/Inkling-2-Mini-Uncensored-Q4_K_M.gguf
- Proyector de visión: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-GGUF-Q4_K_M/blob/main/mmproj-Inkling-2-Mini-BF16.gguf
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Política de uso aceptable de Thinking Machines: https://thinkingmachines.ai/model-acceptable-use-policy/
