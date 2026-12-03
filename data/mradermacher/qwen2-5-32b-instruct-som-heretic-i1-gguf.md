# mradermacher/Qwen2.5-32B-Instruct-SOM-heretic-i1-GGUF

## Resumen

Qwen2.5-32B-Instruct-SOM-heretic-i1-GGUF es una cuantización en formato GGUF del modelo richardyoung/Qwen2.5-32B-Instruct-SOM-heretic, un derivado "abliterated" (con los mecanismos de rechazo eliminados) del Qwen2.5-32B-Instruct de Alibaba. El trabajo de cuantización lo firma mradermacher, especialista habitual en publicar versiones GGUF de modelos de la comunidad, usando cuantización con matriz de importancia (imatrix) para preservar la calidad en tamaños reducidos.

El modelo base parte de la arquitectura transformer densa de Qwen2.5 con 32.763.876.352 parámetros (aproximadamente 32,8 mil millones), orientada a conversación e instrucciones. El proceso "heretic" del autor original elimina las respuestas de rechazo, lo que convierte al modelo en un sistema sin censura alineada, pensado explícitamente para investigación en seguridad de IA, red-teaming y evaluación.

Su relevancia práctica radica en que permite ejecutar un modelo de 32B en hardware de consumo mediante cuantizaciones que van desde aproximadamente 7,4 GB (IQ1_S) hasta el rango de 20 GB en Q4_K_M, manteniendo el contexto nativo de Qwen2.5 de 128.000 tokens. La licencia declarada es Apache 2.0, aunque el modelo base incluye un gating de acceso con compromiso de uso lícito.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5), derivado abliterated del Qwen2.5-32B-Instruct |
| Parámetros totales | 32.763.876.352 (32,8B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada (el Qwen2.5-32B-Instruct base soporta 128.000 tokens) |
| Tipos de cuantización | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0 (y siguientes en el listado) |
| Idiomas soportados | Inglés (declarado en la model card) |
| Licencia | Apache 2.0 (con gating de acceso en el modelo base) |
| Formato de pesos | GGUF (con fichero imatrix incluido) |

## Arquitectura y entrenamiento

El modelo es una cuantización GGUF del checkpoint richardyoung/Qwen2.5-32B-Instruct-SOM-heretic, que a su vez deriva del Qwen2.5-32B-Instruct. La arquitectura subyacente es un transformer denso decoder-only de Qwen2.5, con 32,8B parámetros. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento del modelo original ni sobre la composición del dataset.

La innovación principal del derivado es el proceso "heretic" (abliteration), que modifica los pesos para eliminar la tendencia a rechazar peticiones, dando lugar a un modelo "uncensored/decensored". mradermacher aplica cuantización con matriz de importancia (imatrix) generada específicamente para este modelo, lo que mejora la fidelidad de las cuantizaciones de baja precisión respecto a cuantizaciones estáticas. El repositorio incluye el fichero imatrix para que terceros puedan generar sus propias cuantizaciones. No se documentan en la información disponible detalles sobre RLHF, DPO u otras etapas de alineación posteriores al modelo base.

## Capacidades

- Generación de texto conversacional multi-turno en inglés.
- Respuestas sin rechazo ante peticiones que un modelo alineado estándar declinaría (comportamiento "abliterated").
- Razonamiento general y matemáticas heredadas del Qwen2.5-32B-Instruct base.
- Generación de código (capacidad del modelo base Qwen2.5-Instruct).
- Formato chat mediante plantilla conversacional de Qwen.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidades multilingües del modelo base no confirmadas en esta ficha; la model card solo declara inglés.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión ni thinking mode para este derivado concreto.

## Casos de uso

- Investigación en seguridad de IA: el modelo sirve para estudiar cómo se comporta un sistema sin mecanismos de rechazo, comparando sus respuestas con las del Qwen2.5-32B-Instruct original en baterías de evaluación de seguridad.
- Red-teaming y evaluación de salvaguardas: útil para generar intentos adversariales y probar clasificadores de contenido o filtros de moderación antes de desplegarlos en producción.
- Experimentación personal en hardware de consumo: las cuantizaciones IQ2/IQ3 (9-15 GB) permiten ejecutar un modelo de 32B en GPUs de 12-16 GB de VRAM con llama.cpp u Ollama.
- Docencia y cursos sobre alineación: permite ilustrar de forma práctica qué es el abliteration y cómo cambia el comportamiento de un modelo al eliminar la capa de rechazo.
- Generación creativa sin restricciones de tono: escritura de ficción o guiones donde el modelo alineado estándar introduce rechazos no deseados, siempre con revisión humana del contenido.
- Evaluación comparativa de cuantizaciones: el fichero imatrix y el amplio conjunto de quants permiten medir la degradación de calidad de IQ1 a Q4 en un mismo modelo de referencia.
- Despliegue local de chat en inglés: con la cuantización Q4_K_M en una GPU de 24 GB (RTX 3090/4090) se obtiene un asistente conversacional de 32B con latencia aceptable para uso individual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada según cuantización: IQ1_S ~7,4 GB; IQ2_M ~11,4 GB; IQ3_M ~14,9 GB; IQ4_XS ~17,8 GB; Q4_0 ~18,8 GB (tamaños de fichero del repositorio; la VRAM necesaria añade overhead de contexto KV).
- GPU de consumo: las cuantizaciones IQ2 e IQ3 caben en GPUs de 12-16 GB (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080); las Q4 requieren 24 GB (RTX 3090, RTX 4090).
- GPU profesionales: A100 40/80 GB y H100 permiten ejecutar el modelo en FP16 o con contexto largo sin cuantización agresiva.
- Despliegue: llama.cpp y Ollama para GGUF; vLLM y TGI no consumen GGUF de forma nativa y requerirían el checkpoint original en safetensors.
- Latencia y throughput: no disponibles en la información proporcionada.
- El repositorio ocupa 351,5 GB en total por incluir todas las cuantizaciones; conviene descargar solo el fichero GGUF deseado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen2.5-32B-Instruct-SOM-heretic-i1-GGUF (este) | 32,8B | No disponible (base: 128K) | Apache 2.0 con gating | GGUF | Sin rechazo, cuantizado con imatrix |
| Qwen2.5-32B-Instruct (original) | 32,8B | 128K | Apache 2.0 | safetensors, GGUF | Alineado, con rechazos |
| richardyoung/Qwen2.5-32B-Instruct-SOM-heretic | 32,8B | No disponible | Apache 2.0 con gating | safetensors | Modelo fuente sin cuantizar |
| Versiones GGUF estáticas del mismo heretic | 32,8B | No disponible | Apache 2.0 | GGUF | Sin imatrix; calidad inferior a igual tamaño según el autor |

## Limitaciones y advertencias

- Modelo sin censura: puede generar contenido dañino, ofensivo o ilegal; no es apto para exposición directa a usuarios finales sin moderación adicional.
- Riesgo elevado de alucinación, agravado por las cuantizaciones de baja precisión (IQ1/IQ2), que el propio autor etiqueta como "for the desperate".
- El gating del modelo base exige declarar el uso previsto y aceptar no dañar a terceros; conviene revisar los términos antes de uso comercial.
- La model card solo declara inglés; el rendimiento multilingüe no está garantizado en este derivado.
- La licencia Apache 2.0 se hereda del Qwen2.5-32B-Instruct, pero el gating del autor original puede condicionar la redistribución.
- Las cuantizaciones por debajo de Q3 degradan de forma notable la coherencia y el razonamiento; para producción se recomienda Q4 o superior.
- No hay benchmarks publicados para este derivado; el rendimiento real debe validarse en el caso de uso concreto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mradermacher/Qwen2.5-32B-Instruct-SOM-heretic-i1-GGUF
- Modelo base sin cuantizar: https://huggingface.co/richardyoung/Qwen2.5-32B-Instruct-SOM-heretic
- Cuantizaciones estáticas del mismo modelo: https://huggingface.co/mradermacher/Qwen2.5-32B-Instruct-SOM-heretic-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#Qwen2.5-32B-Instruct-SOM-heretic-i1-GGUF
- Modelo original Qwen2.5-32B-Instruct: https://huggingface.co/Qwen/Qwen2.5-32B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-32B-Instruct/blob/main/LICENSE
- CV del autor del modelo base: https://cv.deepneuro.ai
- Perfil del autor del modelo base: https://huggingface.co/richardyoung
