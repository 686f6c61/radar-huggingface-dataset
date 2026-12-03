# bartowski/occ-ai_OCC-4B-GGUF

## Resumen

OCC-4B es un modelo de chat de aproximadamente 4.300 millones de parámetros (el checkpoint fuente declara 5B) desarrollado por occ-ai, obtenido mediante ajuste fino a partir de Qwen3.5-4B. Está diseñado específicamente para tareas de asistente agéntico de larga duración, combinando interacción con el usuario, uso de herramientas, flujos multi-turno y búsqueda iterativa en múltiples fuentes. La ficha que nos ocupa documenta la versión cuantizada en formato GGUF publicada por bartowski, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp.

El modelo soporta dos modos de operación: un modo instruct y un modo de razonamiento (thinking), lo que lo hace versátil tanto para respuestas directas como para tareas que requieren planificación. Además, admite entrada de imágenes cuando se acompaña del fichero mmproj correspondiente, y ofrece decodificación especulativa mediante MTP (multi-token prediction), una innovación orientada a reducir la latencia en inferencia.

Su relevancia actual radica en que ocupa un nicho poco poblado: modelos pequeños, con licencia Apache 2.0 y capacidades agénticas reales (tool calling estructurado, razonamiento iterativo, multimodalidad opcional) que caben en GPUs de consumo. El repositorio GGUF acumula más de 7.400 descargas, lo que indica una adopción temprana significativa para un modelo recién publicado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B), con soporte de decodificación especulativa MTP |
| Parámetros totales | 4.326.350.848 (4,33B); el checkpoint fuente declara 5B |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | bf16, Q8_0, Q6_K_L, Q6_K, Q6_K_S, Q5_K_M, Q5_K_S, Q4_K_L, Q4_1, Q4_K_M, IQ4_NL, Q4_0, Q4_K_S, IQ4_XS, IQ3_M (y posteriores de menor precisión) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado con llama.cpp b12843, con imatrix) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer denso, y ha sido ajustado finamente por occ-ai para tareas de asistente agéntico. La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; únicamente indica que el ajuste está orientado a interacción con usuario, uso de herramientas, flujos multi-turno y búsqueda iterativa entre fuentes.

La innovación técnica más destacable es el soporte de decodificación especulativa mediante MTP (multi-token prediction), que permite generar varios tokens por paso y reducir la latencia. Las cuantizaciones publicadas por bartowski emplean matrices de importancia (imatrix) para preservar la calidad de los pesos más sensibles, y se generaron con la release b12843 de llama.cpp. El modelo admite además entrada multimodal de texto e imagen cuando se carga junto al fichero mmproj, aunque la model card no detalla la arquitectura del proyector visual.

## Capacidades

- Generación de texto conversacional multi-turno con formato de chat basado en etiquetas im_start/im_end.
- Modo de razonamiento (thinking), activable mediante etiquetas think en el prompt del asistente.
- Modo instruct para respuestas directas sin cadena de razonamiento.
- Tool calling / function calling con un formato XML estructurado (bloques tool_call y function con parámetros tipados).
- Razonamiento agéntico multi-paso: planificación, llamadas a herramientas y búsqueda iterativa en varias fuentes.
- Entrada de imágenes (image-text-to-text) cuando se acompaña del fichero mmproj.
- Decodificación especulativa MTP para acelerar la inferencia.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistentes agénticos de larga duración: el modelo está ajustado específicamente para sesiones prolongadas que alternan conversación y uso de herramientas, por lo que encaja en agentes que deben mantener estado a lo largo de muchos turnos.
- Automatización de búsqueda iterativa: puede encadenar varias consultas a fuentes distintas (por ejemplo, APIs de documentación o motores de búsqueda) y sintetizar los resultados, gracias a su soporte nativo de tool calling estructurado.
- Integración en pipelines de CI/CD como revisor de código: su modo instruct y su capacidad de llamar funciones permiten conectarlo a herramientas de análisis estático o de ejecución de tests y devolver informes estructurados.
- Atención al cliente con escalado a herramientas: el modelo puede decidir cuándo consultar un sistema externo (estado de pedido, precios, disponibilidad) mediante function calling y responder al usuario en lenguaje natural.
- Extracción de información de documentos con imágenes: gracias al soporte image-text-to-text con mmproj, puede procesar capturas o formularios escaneados y extraer campos estructurados.
- Prototipado local en estaciones de trabajo: al caber en cuantizaciones de 2,5-3 GB, permite desplegar un asistente agéntico completo en un portátil o en una GPU de consumo para desarrollo y pruebas.
- Orquestación de tareas con razonamiento explícito: el modo thinking resulta útil en escenarios donde se requiere auditar la cadena de razonamiento antes de ejecutar una acción, como en automatización de back-office.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB con cuantizaciones IQ4_XS o Q4_K_M; en torno a 4,6 GB con Q8_0; unos 8,7 GB con bf16.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizaciones Q4; RTX 3060, RTX 4060, RTX 4090, A100 o H100 para despliegues de mayor precisión o mayor concurrencia.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas modernas con 4 GB o más; también puede ejecutarse en CPU con llama.cpp, aunque con mayor latencia.
- Opciones de despliegue: llama.cpp (versión b12843 o superior), Ollama, y cualquier runtime compatible con GGUF; el tag endpoints_compatible sugiere compatibilidad con endpoints tipo OpenAI.
- Latencia y throughput estimados: no disponible; la decodificación especulativa MTP debería reducir la latencia respecto a un transformer equivalente sin MTP, pero no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| OCC-4B (esta ficha) | 4,33B | no disponible | Apache 2.0 | GGUF | Ajustado para agentes, tool calling, modo thinking, multimodal opcional, MTP |
| Qwen3.5-4B (modelo base) | ~4B | no disponible | no disponible | safetensors, GGUF | Modelo generalista del que deriva OCC-4B |
| Alternativas de ~4B con tool calling | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la información proporcionada |

No se dispone de información suficiente para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, composición del dataset de ajuste ni evaluación de seguridad; se recomienda auditar el comportamiento antes de un despliegue en producción.
- Riesgo de alucinación inherente a modelos de este tamaño; el modo thinking no garantiza corrección factual.
- No se especifican los idiomas soportados; el rendimiento en castellano no está verificado.
- La longitud de contexto no está documentada, lo que impide planificar con precisión cargas de trabajo con documentos largos.
- El uso de tool calling requiere respetar estrictamente el formato XML documentado; desviaciones pueden provocar llamadas malformadas.
- La multimodalidad depende de cargar el fichero mmproj junto con el modelo; sin él, la entrada de imagen no funciona.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen3.5-4B, que no se detalla en la información disponible.
- El modelo procede de un ajuste fino sobre un checkpoint de 5B declarado, mientras que los safetensors reportan 4,33B; esta discrepancia debe tenerse en cuenta al estimar requisitos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/bartowski/occ-ai_OCC-4B-GGUF
- Modelo base: https://huggingface.co/occ-ai/OCC-4B
- Licencia del modelo base: https://huggingface.co/occ-ai/OCC-4B/blob/main/LICENSE
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Release de llama.cpp usada para cuantizar: https://github.com/ggml-org/llama.cpp/releases/tag/b12843
