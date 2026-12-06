# HilbertRaum/Qwen3.8-27B-UD-GGUF

## Resumen

Qwen3.8-27B-UD-GGUF es una réplica de cuantizaciones GGUF de un modelo de la familia Qwen3.8, concretamente del checkpoint base Qwen/Qwen3.8-27B, con 27.320.697.856 parámetros. El repositorio lo publica HilbertRaum, una aplicación de escritorio de código abierto que ejecuta modelos de IA de forma totalmente offline, y su función es conservar una copia fijada por SHA-256 de los ficheros que la aplicación ha probado. Las cuantizaciones originales las produjo Unsloth y provienen del repositorio unsloth/Qwen3.8-27B-GGUF, revisión 4ca720788d.

El modelo resuelve el problema de disponer de un LLM de 27.000 millones de parámetros ejecutable en hardware de consumo y en estaciones de trabajo con GPU de 20 a 24 GB, mediante cuantizaciones UD (Unsloth Dynamic) en Q4_K_M, Q5_K_M y Q6_K. El repositorio no aporta información sobre la arquitectura interna, la longitud de contexto, los idiomas o los datos de entrenamiento del modelo base; toda la documentación disponible se centra en los ficheros GGUF y en los requisitos de memoria.

Es relevante porque ofrece ficheros reproducibles y verificables (con hash SHA-256) de un modelo de 27B que, según el benchmark propio de HilbertRaum, alcanza una calidad de 89,9 a 90,1 sobre 100 en tareas en alemán e inglés, con un consumo de RAM que arranca en 21 GB para la cuantización Q4_K_M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3.8-27B; sin detalle en la informacion proporcionada) |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de uso emplea -c 8192, pero no se especifica el máximo del modelo) |
| Tipos de cuantizacion | GGUF UD-Q4_K_M (16,5 GB), UD-Q5_K_M (19,8 GB), UD-Q6_K (22,0 GB) |
| Idiomas soportados | no disponible (el benchmark interno evalua aleman e ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base Qwen/Qwen3.8-27B en la documentación proporcionada: no se detalla si es un transformer denso, un modelo MoE, híbrido o SSM, ni el número de tokens de entrenamiento, la composición del dataset o si hubo fases de RLHF o DPO. El repositorio es exclusivamente una réplica de ficheros cuantizados y no incluye la model card técnica del modelo original.

La innovación técnica documentada se limita al proceso de cuantización: Unsloth Dynamic (UD), que ajusta la precisión por capas para preservar la calidad en los tensores más sensibles. HilbertRaum fija los ficheros de la revisión 4ca720788d (20 de agosto de 2026) mediante SHA-256, porque Unsloth sustituyó esos tres ficheros el 10 de noviembre de 2026 manteniendo los mismos nombres. El repositorio incluye la etiqueta imatrix, lo que indica que las cuantizaciones se calibraron con una matriz de importancia.

## Capacidades

- Generación de texto conversacional (pipeline text-generation, etiqueta conversational).
- Compatible con endpoints (etiqueta endpoints_compatible), lo que permite servirlo mediante API compatible con OpenAI a través de llama.cpp.
- Ejecución offline local mediante llama.cpp y la aplicación HilbertRaum.
- Calidad evaluada en tareas en alemán e inglés (siete tareas, 5.700 peticiones por modelo en el benchmark del autor del repositorio).
- Soporte de plantillas de chat vía la opción --jinja de llama-server.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente conversacional offline en estación de trabajo: con la cuantización UD-Q4_K_M (21 GB de RAM mínimos) se puede desplegar un chatbot local sin conexión a Internet, adecuado para entornos con requisitos de privacidad.
- Procesamiento de documentos en local con llama-server: el servidor admite plantillas Jinja y una ventana configurable (-c 8192 en el ejemplo), lo que permite integrarlo en pipelines internos de resumen y extracción de texto.
- Evaluación de modelos en equipos de investigación: los ficheros están fijados por SHA-256, de modo que los resultados experimentales son reproducibles entre ejecuciones y máquinas.
- Despliegue en Apple Silicon de 24 GB o 32 GB: UD-Q4_K_M es la opción indicada para equipos con 24 GB de memoria y UD-Q5_K_M para 32 GB o más, lo que cubre portátiles Mac de gama alta.
- Sustitución de un endpoint en la nube por un endpoint local compatible con OpenAI: la etiqueta endpoints_compatible permite apuntar clientes existentes a llama-server sin reescribir la integración.
- Pruebas de calidad multilingüe alemán-inglés: el benchmark interno del repositorio (5.700 peticiones por modelo) sirve como referencia para validar el comportamiento en ambos idiomas antes de adoptar el modelo.

## Benchmarks y rendimiento

El autor del repositorio publica un benchmark propio de calidad de respuesta (escala 0 a 100) sobre 29 ficheros de modelo, con siete tareas en alemán e inglés y 5.700 peticiones por modelo, ejecutado en local con llama.cpp. Mide calidad, no velocidad, y consta de una sola ejecución por modelo.

| Fichero | Calidad (0-100) | Aleman | Ingles | Puesto de 29 |
|---|---|---|---|---|
| UD-Q4_K_M | 89,9 | 88,8 | 91,2 | 9 |
| UD-Q5_K_M | 90,0 | 88,2 | 92,3 | 7 |
| UD-Q6_K | 90,1 | 88,9 | 91,7 | 6 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- RAM mínima: 21 GB (UD-Q4_K_M), 23 GB (UD-Q5_K_M), 26 GB (UD-Q6_K).
- RAM recomendada: 24 GB (UD-Q4_K_M), 32 GB (UD-Q5_K_M y UD-Q6_K).
- VRAM para ejecución completa en GPU: desde 19 GB (UD-Q4_K_M), 22 GB (UD-Q5_K_M) y 23 GB (UD-Q6_K), según los ajustes de arranque de la aplicación.
- GPU recomendadas: tarjetas de 20 GB en adelante para UD-Q4_K_M; 24 GB para UD-Q6_K (seleccionable pero nunca automática). No se especifican modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU de consumo de gama alta con 24 GB de VRAM (por ejemplo, la clase RTX 4090), aunque el repositorio no nombra modelos concretos.
- Opciones de despliegue: llama.cpp (llama-server), aplicación HilbertRaum. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles (el benchmark mide calidad, no velocidad).

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de otros modelos comparables en parámetros, contexto o rendimiento, más allá de la referencia genérica a los 29 ficheros de modelo del benchmark interno de HilbertRaum.

## Limitaciones y advertencias

- El repositorio es una copia, no el origen: el modelo lo creó Unsloth y el checkpoint base es de Qwen; cualquier incidencia debe contrastarse con esos repositorios.
- Los ficheros corresponden a la revisión 4ca720788d (20 de agosto de 2026); Unsloth sustituyó los originales el 10 de noviembre de 2026, por lo que las versiones actuales del repositorio de Unsloth pueden diferir de las aquí fijadas.
- No hay información sobre sesgos, riesgo de alucinación ni limitaciones idiomáticas del modelo base.
- El benchmark del autor es de una sola ejecución por modelo; diferencias de uno o dos puntos no constituyen un ranking fiable.
- Las cifras de RAM y VRAM son las que usa la aplicación HilbertRaum con sus ajustes de arranque y pueden variar con otra configuración de llama.cpp.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen3.8-27B antes de desplegarlo en producción.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica escasa validación por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/HilbertRaum/Qwen3.8-27B-UD-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Origen de las cuantizaciones: https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
- Aplicación HilbertRaum: https://hilbertraum.ai
- Metodología y resultados del benchmark: https://hilbertraum.ai/en/benchmark/
