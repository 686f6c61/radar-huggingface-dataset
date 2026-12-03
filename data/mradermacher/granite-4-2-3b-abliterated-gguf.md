# mradermacher/granite-4.2-3b-abliterated-GGUF

## Resumen

`mradermacher/granite-4.2-3b-abliterated-GGUF` es una colección de cuantizaciones GGUF del modelo `Lonelyguyse1/granite-4.2-3b-abliterated`, que a su vez deriva del modelo base IBM Granite 4.2 de 3B parámetros. La intervención "abliterated" (también etiquetada como heretic o refusal-removal) elimina las capas de rechazo del modelo original mediante técnicas de edición de pesos, de modo que el modelo responde a peticiones que el modelo alineado rechazaría. El trabajo de cuantización lo firma mradermacher, un conocido publicador de versiones GGUF para llama.cpp.

El modelo cuenta con 3.659.737.600 parámetros (aproximadamente 3,66 mil millones) y se distribuye bajo licencia Apache 2.0. La relevancia de esta ficha radica en que ofrece una vía práctica para ejecutar un modelo Granite de última generación en hardware de consumo, con cuantizaciones que van desde 1,6 GB (Q2_K) hasta 7,4 GB (f16), y con el añadido de haber eliminado los mecanismos de rechazo, algo que interesa a investigadores que estudian el comportamiento de modelos sin alineación o que necesitan respuestas sin filtros para tareas creativas o de análisis de contenido sensible.

No se dispone de información sobre la longitud de contexto, los idiomas soportados más allá del inglés declarado en la model card, ni sobre detalles del entrenamiento del modelo base. Esta ficha se limita a lo que la información proporcionada permite afirmar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base IBM Granite 4.2; detalles de atención y capas no disponibles) |
| Parametros totales | 3.659.737.600 (aproximadamente 3,66 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 (además de cuantizaciones imatrix en el repo i1-GGUF) |
| Idiomas soportados | Inglés (declarado en la model card); resto no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base IBM Granite 4.2 de 3B, más allá de que se trata de un transformer. El proceso de "abliteration" aplicado por Lonelyguyse1 consiste en la eliminación de la dirección de rechazo en el espacio de activaciones, una técnica que modifica los pesos para que el modelo deje de producir respuestas de negativa ante peticiones que el modelo alineado original rechazaría. El dataset empleado en ese proceso es `Sumandora/remove-refusals-with-transformers`, según la model card.

El trabajo de mradermacher se limita a la conversión y cuantización a formato GGUF para su uso con llama.cpp y derivados. No se especifican el número de tokens de entrenamiento del modelo base, la composición del dataset original, ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en inglés, orientada a diálogo multi-turno.
- Respuesta a peticiones que el modelo alineado original rechazaría, gracias a la eliminación de los mecanismos de rechazo (abliteration).
- Ejecución local eficiente mediante llama.cpp y compatible con endpoints (etiqueta `endpoints_compatible`).
- Cuantizaciones de muy bajo peso (desde 1,6 GB) que permiten su despliegue en hardware modesto.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo thinking en la información disponible.
- Capacidades multilingües: solo se declara inglés; el resto no está disponible.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo cambia el comportamiento de un Granite 3B al eliminar la dirección de rechazo, comparando respuestas con el modelo original en experimentos controlados.
- Generación creativa sin restricciones: escritura de ficción, guiones o narrativa que aborde temas sensibles sin las negativas del modelo alineado, ejecutándose localmente en una GPU de consumo.
- Análisis de contenido sensible: clasificación y resumen de textos que contienen lenguaje explícito o temas delicados, donde un modelo con rechazos podría negarse a procesar la entrada.
- Despliegue en hardware limitado: con la cuantización Q4_K_M (2,3 GB) cabe en GPUs con 4 GB de VRAM o incluso en CPU, lo que permite prototipado rápido en portátiles.
- Experimentación con cuantizaciones: el amplio abanico de cuantizaciones (de Q2_K a f16) permite medir el impacto de la compresión en la calidad de las respuestas y en la tasa de rechazo residual.
- Chat local privado: al ejecutarse íntegramente en local mediante llama.cpp u Ollama, no envía datos a servicios externos, lo que resulta adecuado para conversaciones con información confidencial.
- Evaluación de robustez de filtros: útil para probar sistemas de moderación que deban detectar respuestas no filtradas generadas por modelos abliterated.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: Q2_K aproximadamente 1,6 GB; Q4_K_M aproximadamente 2,3 GB; Q8_0 aproximadamente 4,0 GB; f16 aproximadamente 7,4 GB (tamaños de archivo, la VRAM real puede ser algo superior por el contexto y los buffers de llama.cpp).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizaciones Q4; RTX 3060, RTX 4060, RTX 4090, A100 o H100 para las versiones de mayor precisión.
- Cabe en GPU de consumo: sí, en la mayoría de GPUs modernas con 4 GB o más; las cuantizaciones Q2 y Q3 pueden ejecutarse incluso en equipos con 2-3 GB de VRAM o en CPU.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el repo incluye cuantizaciones imatrix en `mradermacher/granite-4.2-3b-abliterated-i1-GGUF` para mayor calidad a igual tamaño.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| granite-4.2-3b-abliterated-GGUF (este) | 3,66 B | No disponible | Apache 2.0 | GGUF | Abliterated, cuantizaciones de 1,6 a 7,4 GB |
| Lonelyguyse1/granite-4.2-3b-abliterated | 3,66 B | No disponible | Apache 2.0 | Safetensors | Modelo base sin cuantizar del que deriva este |
| IBM Granite 4.2 3B (original) | 3,66 B | No disponible | Apache 2.0 | Safetensors | Modelo alineado con rechazos; referencia de comparación |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La eliminación de rechazos puede degradar la coherencia y la calidad general del modelo en tareas que requieren matices de seguridad o prudencia.
- Riesgo elevado de generar contenido dañino, ofensivo o inexacto sin advertencia; no es adecuado para aplicaciones de cara al público sin capas de moderación adicionales.
- Riesgo de alucinación inherente a un modelo de 3,66 B parámetros; la cuantización agresiva (Q2_K, Q3) puede aumentarlo.
- Idiomas: solo se declara inglés; el rendimiento en castellano no está documentado y probablemente sea limitado.
- Longitud de contexto no documentada; no se debe asumir una ventana amplia sin verificarla empíricamente.
- Licencia Apache 2.0 permite uso comercial, pero el usuario es responsable del contenido generado y del cumplimiento normativo (por ejemplo, en la UE, el AI Act).
- Las cuantizaciones de baja precisión (Q2_K, Q3_K_S) pueden reintroducir rechazos o producir salidas incoherentes; se recomienda Q4_K_M o superior para uso serio.
- No se documentan sesgos específicos del modelo base ni del proceso de abliteration.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/granite-4.2-3b-abliterated-GGUF
- Modelo base abliterated: https://huggingface.co/Lonelyguyse1/granite-4.2-3b-abliterated
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/granite-4.2-3b-abliterated-i1-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#granite-4.2-3b-abliterated-GGUF
- Dataset de eliminación de rechazos: https://huggingface.co/datasets/Sumandora/remove-refusals-with-transformers
- FAQ y peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Comparativa de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
