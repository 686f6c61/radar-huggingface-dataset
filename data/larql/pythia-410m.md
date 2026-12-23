# larql/pythia-410m

## Resumen

`larql/pythia-410m` es un contenedor VINDEX3 publicado por el usuario `larql` que empaqueta los pesos originales en precisión F16 del modelo base `EleutherAI/pythia-410m` (checkpoint final) junto con la estructura del modelo codificada como un grafo ejecutable e inspeccionable. No es un modelo nuevo ni un fine-tuning: es una reempaquetado de Pythia-410M para el runtime LARQL, una herramienta de código abierto (repositorio `chrishayuk/larql`) orientada a la inspección e intervención de modelos.

El interés de este contenedor es que expone la arquitectura de Pythia de forma explícita: Pythia ejecuta atención y FFN en paralelo sobre el residual que entra en cada capa y rota un cuarto de cada cabeza de atención, y LARQL reproduce ese bloque tal como está declarado. Esto permite capturas e intervenciones LQL sobre las activaciones, algo útil para investigación en interpretabilidad.

El contenedor requiere una versión de LARQL posterior a v0.6.1, ya que la arquitectura no está soportada en releases publicadas hasta esa versión. El modelo base Pythia-410M es un transformer de 410 millones de parámetros con contexto de 2048 tokens, entrenado por EleutherAI sobre el corpus Pile y publicado bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Pythia-410M), con atención y FFN en paralelo sobre el residual de cada capa y rotación de un cuarto de cada cabeza de atención |
| Parametros totales | 410 millones (heredados de EleutherAI/pythia-410m) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (valor estándar de Pythia-410M; no se indica explícitamente en la model card) |
| Tipos de cuantizacion | no disponible; el contenedor incluye los pesos originales en F16 sin modificar |
| Idiomas soportados | no disponible (Pythia se entrenó principalmente en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor VINDEX3 para LARQL (pesos F16 + grafo de estructura ejecutable); no se ofrece GGUF ni safetensors estándar en este repo |

## Arquitectura y entrenamiento

El contenedor reempaqueta los pesos del checkpoint final de `EleutherAI/pythia-410m` (commit `9879c9b5f8bea9051dcb0e68dff21493d67e9d4f`) sin modificar, en precisión F16, y añade la estructura del modelo como grafo ejecutable e inspeccionable. LARQL ejecuta el bloque de cada capa tal como está declarado en Pythia: atención y FFN en paralelo sobre el residual entrante, con rotación de un cuarto de cada cabeza de atención.

No se proporciona información sobre el entrenamiento en esta model card; los datos de entrenamiento corresponden al modelo base Pythia-410M de EleutherAI (entrenado sobre el corpus Pile). No se indica en la información disponible si hubo RLHF, DPO u otras etapas de alineamiento. La verificación y los digests del proceso de codificación están en el archivo `PROVENANCE.md` del repositorio.

## Capacidades

- Generación de texto autoregresiva (modelo base, sin plantilla de chat).
- Captura e intervenciones LQL sobre las activaciones del modelo, gracias a la representación en grafo de LARQL.
- Ejecución en CPU (soportada explícitamente).
- No soporta Metal ni exportación a GGUF en la versión actual; estas operaciones se rechazan con un motivo.
- No soporta la operación `INSERT` de compose.
- No dispone de plantilla de chat: es un modelo base que completa texto.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling, agentes, visión, audio y modo de razonamiento: no disponibles.

## Casos de uso

- Investigación en interpretabilidad: el contenedor expone la estructura de Pythia como grafo inspeccionable, lo que permite analizar cómo se organizan atención y FFN en cada capa y realizar capturas LQL de activaciones intermedias.
- Intervenciones sobre activaciones: con las operaciones LQL de LARQL se pueden modificar representaciones internas y observar el efecto en la generación, un flujo típico de experimentos de edición de conocimiento o análisis causal.
- Reproducción de experimentos sobre Pythia: al incluir los pesos F16 sin modificar del checkpoint final, sirve como referencia reproducible para comparar resultados con el modelo original de EleutherAI.
- Docencia y formación: un modelo de 410 millones de parámetros ejecutable en CPU y con estructura visible es adecuado para explicar el funcionamiento interno de un transformer en entornos sin GPU.
- Pruebas de pipelines LARQL: útil para validar versiones del runtime posteriores a v0.6.1 y comprobar el soporte de esta arquitectura antes de escalar a modelos mayores.
- Generación de texto de propósito general en inglés: como modelo base, puede usarse para completar texto en tareas simples donde no se requiera instrucción ni chat.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los benchmarks del modelo base Pythia-410M no se incluyen en esta model card; habría que consultar la ficha de `EleutherAI/pythia-410m` para obtenerlos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,8 GB en F16 (el tamaño del repo es de 0,8 GB), más el overhead del grafo de estructura de LARQL.
- GPU recomendadas: no se especifican; el soporte actual es solo CPU.
- Cabe en cualquier GPU consumer, pero la model card indica que Metal no está soportado todavía y que la ejecución soportada es en CPU.
- Opciones de despliegue: LARQL (versión posterior a v0.6.1), mediante `larql pull larql/pythia-410m` y `larql run larql/pythia-410m "..."`. No hay soporte de GGUF, vLLM, llama.cpp, Ollama ni TGI para este contenedor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| larql/pythia-410m | 410 M | 2048 (estándar de Pythia) | Contenedor VINDEX3 (F16 + grafo) | Apache 2.0 | Requiere LARQL > v0.6.1; solo CPU; orientado a inspección e intervención |
| EleutherAI/pythia-410m | 410 M | 2048 | safetensors | Apache 2.0 | Modelo base original; ejecutable con transformers, vLLM, etc. |
| EleutherAI/pythia-160m | 160 M | 2048 | safetensors | Apache 2.0 | Versión más pequeña de la familia Pythia |
| EleutherAI/pythia-1b | 1 B | 2048 | safetensors | Apache 2.0 | Versión mayor de la familia Pythia |

La comparativa se limita a la familia Pythia porque la información disponible no incluye otros contenedores VINDEX3 ni datos de rendimiento que permitan comparar con modelos de otras familias.

## Limitaciones y advertencias

- Es un modelo base sin plantilla de chat: no responde a instrucciones ni mantiene conversaciones estructuradas.
- Riesgo de alucinación inherente a un modelo de 410 millones de parámetros entrenado sobre el Pile; la calidad de generación es limitada.
- Idiomas: no se especifican; Pythia se entrenó principalmente en inglés, por lo que el rendimiento en castellano será previsiblemente pobre.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el contenedor depende de LARQL, cuyo soporte para esta arquitectura no está en ninguna release publicada hasta v0.6.1.
- No hay soporte de Metal ni de exportación a GGUF; las operaciones `INSERT` de compose se rechazan.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un artefacto recién publicado y sin validación comunitaria.
- La ejecución está limitada a CPU en la versión actual, lo que restringe el throughput en producción.
- No se han publicado benchmarks ni datos de evaluación en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/larql/pythia-410m
- Modelo base: https://huggingface.co/EleutherAI/pythia-410m
- Proyecto VINDEX3: https://vindex3.org
- Repositorio LARQL: https://github.com/chrishayuk/larql
- Procedencia y digests: https://huggingface.co/larql/pythia-410m/blob/main/PROVENANCE.md
