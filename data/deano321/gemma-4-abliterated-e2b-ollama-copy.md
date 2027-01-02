# deano321/gemma-4-abliterated-e2b-ollama-copy

## Resumen

`deano321/gemma-4-abliterated-e2b-ollama-copy` es un repositorio de Hugging Face que contiene una copia sin modificaciones del archivo GGUF `huihui_ai/gemma-4-abliterated:e2b`, tal y como se distribuye a través de Ollama. El modelo subyacente es una versión "abliterated" de Gemma 4 E2B de Google, es decir, con la mayoría de sus rechazos integrados eliminados mediante la técnica de abliteration, realizada por huihui-ai sobre la variante instruct (`Huihui-gemma-4-E2B-it-abliterated`).

El propósito de este repositorio no es desarrollar un modelo nuevo, sino preservar el archivo exacto que fue probado, incluyendo su hash SHA-256, los archivos de plantilla y parámetros de Ollama, y la licencia Apache 2.0. Es relevante para desarrolladores que necesitan reproducibilidad al evaluar modelos sin filtros de seguridad y que quieren verificar que están usando la misma cuantización Q4_K_M que se analizó.

Los metadatos del Hub indican 5.123.179.235 parámetros en los pesos completos y un tamaño de repositorio de 7,2 GB. No se proporcionan datos sobre arquitectura interna, longitud de contexto ni idiomas soportados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia Gemma 4 de Google; detalles internos no disponibles) |
| Parametros totales | 5.123.179.235 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo `gemma-4-abliterated-e2b.gguf`) |

Archivos incluidos en el repositorio:

| Archivo | Descripcion |
|---|---|
| `gemma-4-abliterated-e2b.gguf` | Pesos cuantizados Q4_K_M; sha256 `fd456de3e24d0a03164a636029339fbda0f4c5b1ae11616423006bbff6f2e81d` |
| `ollama-template.txt` | Plantilla de prompt de Ollama |
| `ollama-params.json` | Parámetros de ejecución de Ollama |
| `LICENSE` | Licencia Apache 2.0 |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo en la documentación proporcionada. El modelo base pertenece a la familia Gemma 4 de Google, en su variante E2B (etiqueta de tamaño "E2B"), y ha sido publicado por huihui-ai como versión instruct "abliterated". La abliteration es una técnica de edición de pesos que identifica y proyecta fuera las direcciones de activación asociadas a los rechazos del modelo, reduciendo la probabilidad de respuestas negativas ante solicitudes sensibles.

El repositorio de deano321 no incluye información sobre datos de entrenamiento, número de tokens, composición del dataset, ni procesos de RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales más allá de la propia abliteration aplicada por huihui-ai sobre el modelo instruct de Google.

## Capacidades

- Generación de texto conversacional en modo instruct (hereda las capacidades del modelo Gemma 4 E2B instruct de Google, no detalladas en la información disponible).
- Ejecución local mediante Ollama con el comando `ollama run huihui_ai/gemma-4-abliterated:e2b`.
- Respuestas con rechazos reducidos: al estar "abliterated", el modelo evita en gran medida las negativas integradas del modelo original.
- Compatibilidad con endpoints (tag `endpoints_compatible` en el Hub).
- No se documentan capacidades específicas de tool calling, agentes, visión, audio, razonamiento multi-paso ni multilingüismo en la información disponible.

## Casos de uso

- Reproducibilidad de evaluaciones: el repositorio conserva el archivo exacto con hash SHA-256 para verificar que las pruebas realizadas corresponden a la misma cuantización Q4_K_M distribuida por Ollama. Útil en auditorías de seguridad y estudios comparativos de modelos sin filtros.
- Investigación sobre abliteration: permite analizar el efecto de la eliminación de rechazos en un modelo de la familia Gemma 4, comparando respuestas con la versión original de Google y con la versión de huihui-ai.
- Despliegue local con Ollama: el modelo se ejecuta con `ollama run huihui_ai/gemma-4-abliterated:e2b` en entornos de desarrollo o estaciones de trabajo con recursos limitados, gracias a la cuantización Q4_K_M.
- Generación de texto sin restricciones de contenido en entornos controlados: aplicaciones de escritura creativa, roleplay o generación de contenido adulto donde los rechazos del modelo base resultan indeseados, siempre con las advertencias de seguridad correspondientes.
- Prototipado de asistentes conversacionales: al ser un modelo instruct cuantizado, puede integrarse en prototipos de chat local para pruebas de concepto antes de migrar a modelos mayores.
- Análisis de seguridad de modelos: estudio de cómo la abliteration afecta a la tasa de respuestas dañinas, útil para equipos de red teaming y evaluación de riesgos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF Q4_K_M ocupa aproximadamente 7,2 GB en disco (tamaño del repositorio), por lo que la inferencia requiere del orden de 7-8 GB de VRAM o memoria unificada, más el espacio para la ventana de contexto (no disponible).
- GPU recomendadas: no se especifican en la información disponible. Por el tamaño del archivo, cabe en GPUs consumer con 8 GB o más (por ejemplo, RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4090) y en GPUs de datacenter como A100 o H100.
- Cabe en GPU consumer: sí, previsiblemente en modelos con 8 GB o más de VRAM, aunque no se documenta oficialmente.
- Opciones de despliegue: Ollama (método documentado); al ser GGUF, es compatible con llama.cpp y otros runners GGUF, aunque no se mencionan explícitamente en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| deano321/gemma-4-abliterated-e2b-ollama-copy | 5.123.179.235 | no disponible | Apache 2.0 | Hugging Face (copia) | Copia exacta del GGUF Q4_K_M de Ollama, sin modificaciones |
| huihui-ai/Huihui-gemma-4-E2B-it-abliterated | no disponible | no disponible | no disponible | Hugging Face | Modelo base del que deriva esta copia; fuente original de la abliteration |
| Gemma 4 E2B it (Google) | no disponible | no disponible | no disponible | no disponible en la información | Modelo original de Google, presumiblemente con rechazos intactos |

No se dispone de datos de rendimiento comparativo ni de otros modelos similares en la información proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: la eliminación de rechazos implica que el modelo puede producir respuestas dañinas, ofensivas o incorrectas. El propio autor advierte de ello ("It can produce harmful, offensive or wrong answers, so take care how you use it").
- Riesgo de alucinación: no se documenta, pero al ser un modelo cuantizado a Q4_K_M y modificado, el riesgo de alucinación debe evaluarse empíricamente.
- Este repositorio no es trabajo original del autor: es una copia sin cambios del archivo de Ollama. Para actualizaciones y soporte debe consultarse a huihui-ai.
- Ollama puede actualizar el nombre del modelo, por lo que el hash SHA-256 es el único mecanismo fiable para verificar que se está usando el archivo exacto.
- Licencia Apache 2.0: permite uso comercial, pero la abliteration y la naturaleza del modelo base (Gemma de Google) deben verificarse con las condiciones de uso de Gemma; la información del modelo base de Google no está disponible en este repositorio.
- Idiomas soportados: no disponible; conviene evaluar el comportamiento multilingüe antes de su uso en producción.
- Longitud de contexto: no disponible; determina la viabilidad en escenarios que requieran historiales conversacionales largos.
- Uso en producción: no recomendado sin evaluaciones de seguridad, sesgos y calidad, dado el carácter sin filtros del modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/deano321/gemma-4-abliterated-e2b-ollama-copy
- Modelo base en Hugging Face: https://huggingface.co/huihui-ai/Huihui-gemma-4-E2B-it-abliterated
- Ollama (nombre del modelo en el registro de Ollama): `huihui_ai/gemma-4-abliterated:e2b`
- No se han encontrado otros enlaces (papers, blogs, repositorios, demos) en la información proporcionada.
