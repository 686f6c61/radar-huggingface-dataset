# mibuchik/Fimno-1

## Resumen
Fimno-1 es un modelo publicado en Hugging Face por el usuario mibuchik el 15 de noviembre de 2026, distribuido bajo licencia Apache 2.0. La model card es mínima: no describe arquitectura, tamaño, datos de entrenamiento ni capacidades, y remite a un repositorio externo gestionado por Aperfold denominado "Fimno 1 · 9B GGUF", lo que sugiere una variante cuantizada en formato GGUF de aproximadamente 9 000 millones de parámetros.

No consta pipeline asignado, idiomas declarados ni etiquetas de tarea, y el repositorio registra 0 descargas y 0 likes en el momento de la consulta. La relevancia actual es limitada: se trata de un artefacto con documentación escasa y sin evidencia publicada de evaluación, por lo que cualquier uso en producción exigiría inspección directa de los pesos y del repositorio de referencia.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible (la referencia externa "9B GGUF" sugiere unos 9 000 millones, dato no confirmado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se referencia un repositorio GGUF de terceros) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible en este repositorio; se remite a un repositorio GGUF externo |

## Arquitectura y entrenamiento
La información proporcionada no detalla la arquitectura del modelo: no se especifica si es un transformer denso, un modelo de mezcla de expertos, una arquitectura híbrida o un modelo de espacio de estados. Tampoco hay datos sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre fases de ajuste fino como RLHF, DPO o SFT.

La única referencia técnica es el enlace a "Fimno 1 · 9B GGUF" gestionado por Aperfold, que indica la existencia de pesos en formato GGUF con una denominación de 9B. No se documenta ninguna innovación técnica (decodificación especulativa, atención lineal, ventana deslizante u otras) ni método de cuantización empleado.

## Capacidades
- No se documentan capacidades específicas en la model card.
- No consta soporte declarado de generación de código, matemáticas, razonamiento o visión.
- No consta soporte de tool calling o function calling.
- No consta soporte de agentes ni de razonamiento multi-paso.
- No consta capacidad multilingüe declarada (el campo de idiomas está vacío).
- No consta modo de razonamiento extendido ni etiquetas think.
- Dado el formato GGUF referenciado, es plausible la inferencia local con llama.cpp u Ollama, pero no está confirmado por el autor.

## Casos de uso
- Evaluación exploratoria de pesos: descargar el repositorio y el GGUF asociado para inspeccionar metadatos, tokenizador y comportamiento básico antes de considerar cualquier integración.
- Pruebas de inferencia local: si se confirma el formato GGUF de 9B, ejecutar en equipos con GPU de consumo para medir viabilidad de despliegue en escritorio.
- Comparación de cuantizaciones: usar el repositorio de Aperfold para contrastar calidad y latencia entre niveles de cuantización GGUF sobre un mismo conjunto de prompts.
- Prototipado de pipelines de generación de texto: integrar el modelo en un script de pruebas para validar si su salida es utilizable en tareas de redacción o resumen, siempre con revisión humana.
- Auditoría de licencia y procedencia: verificar el cumplimiento de Apache 2.0 y la cadena de custodia de los pesos antes de cualquier uso corporativo.
- Docencia o experimentación académica: emplear el modelo como ejemplo de artefacto con documentación incompleta para enseñar buenas prácticas de model cards y trazabilidad.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: no disponible. Como referencia genérica para un modelo de unos 9 000 millones de parámetros, la inferencia en FP16 requeriría del orden de 18 GB de VRAM; en cuantización de 8 bits, unos 9-10 GB; en 4 bits, unos 5-6 GB. Estas cifras son estimaciones orientativas no confirmadas por el autor.
- GPU recomendadas: no disponibles. Para un 9B en FP16 encajarían A100 40 GB, H100 80 GB o RTX 4090 24 GB; en cuantización 4 bits podría caber en GPUs de consumo con 8 GB o más.
- Cabe en GPU de consumo: probablemente sí en cuantizaciones bajas (GGUF Q4), aunque no está verificado.
- Opciones de despliegue: llama.cpp u Ollama si se confirma el formato GGUF; vLLM o TGI solo si existen pesos en safetensors, extremo no documentado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Licencia | Documentación | Disponibilidad |
|---|---|---|---|---|---|
| Fimno-1 (mibuchik) | no disponible (referencia 9B) | no disponible | Apache 2.0 | mínima | Hugging Face |
| Alternativas de ~9B | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay información suficiente para establecer una comparativa fiable con modelos de la misma categoría: falta el dato de arquitectura, contexto y evaluación del modelo objeto de la ficha.

## Limitaciones y advertencias
- Documentación mínima: la model card no describe arquitectura, datos de entrenamiento, idiomas ni evaluación.
- Riesgo de alucinación: desconocido, al no existir benchmarks ni descripción de ajuste de alineación.
- Sesgos conocidos: no disponibles; la ausencia de información sobre el dataset impide evaluar sesgos.
- Idiomas: no declarados, por lo que el rendimiento en castellano o en otros idiomas no está garantizado.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución y aviso de cambios, pero no aclara la procedencia de los pesos ni posibles restricciones heredadas del modelo base.
- Procedencia externa: los pesos, instrucciones y notas de versión se atribuyen a un tercero (Aperfold), lo que introduce un riesgo de trazabilidad.
- Adopción nula: 0 descargas y 0 likes en el momento de la consulta, sin señales de comunidad ni soporte.
- Para producción se recomienda verificar el tokenizador, el formato real de los pesos y realizar una evaluación propia antes de cualquier despliegue.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/mibuchik/Fimno-1
- Repositorio referenciado (Aperfold): https://huggingface.co/Aperfold/Fimno-1-9B-GGUF
- Perfil del autor referenciado: https://huggingface.co/Aperfold
- Papers, blogs, demos o repositorios adicionales: no disponible.
