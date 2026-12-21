# anik-jha/Nemotron-Labs-Cascade-3-30B-A3B-16GB-GGUF

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-16GB-GGUF es una cuantización GGUF con poda de expertos del modelo NVIDIA Nemotron-Labs-Cascade-3-30B-A3B, publicada por el usuario anik-jha. El modelo original es un mixture-of-experts (MoE) de 31,6 mil millones de parámetros totales y unos 3 mil millones activos por token, con 23 capas de expertos (128 expertos por capa, router que selecciona 6), 23 capas Mamba y 6 capas de atención. Esta build elimina la mitad de los expertos (conserva 1.472 de 2.944) para reducir el archivo de 24,5 GB a 13,1 GB y hacerlo caber en GPUs de 16 GB.

La relevancia de esta release radica en el compromiso entre tamaño y calidad: según las mediciones del autor en una DGX Spark, con contexto de 32K consume 13,4 GB de VRAM, y en una prueba rápida de 25 problemas de programación de LiveCodeBench resuelve 19 frente a 23 del modelo sin podar. El autor indica que se trata de la mejor de cuatro builds a media escala probadas (las otras resolvieron 8, 14 y 16).

La ficha se basa exclusivamente en la información disponible en el repositorio de Hugging Face y la model card; los datos no publicados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) híbrida: 23 capas de expertos, 23 capas Mamba y 6 capas de atención |
| Parametros totales | 31,6 mil millones en el modelo original; 16.886.578.048 parámetros en los pesos de esta build GGUF |
| Parametros activos | Aproximadamente 3 mil millones por token (el "A3B" del nombre) |
| Longitud de contexto | Hasta 128K (medido: 13,4 GB a 32K y 13,8 GB a 128K en GPU) |
| Tipos de cuantizacion | Q4_K_M (GGUF), con caché de contexto opcional en q8_0 (`-ctk q8_0 -ctv q8_0`) |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 (licencia abierta de NVIDIA) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un MoE híbrido de NVIDIA: 23 capas de expertos con 128 subredes por capa y router que selecciona 6 expertos por token, combinadas con 23 capas Mamba (que mantienen un resumen de tamaño fijo de la conversación en lugar de una caché creciente) y 6 capas de atención con caché de contexto. Esta combinación explica que el contexto de 128K cueste solo unos 0,5 GB más que el de 32K. Los expertos representan el 93% del archivo Q4_K_M sin podar.

La poda se realizó en tres pasos: (1) ranking de expertos por capa mediante la métrica REAP (peso del router multiplicado por la magnitud de la salida del experto, promediado sobre los tokens que lo seleccionaron), usando 3,09 millones de tokens de 2.047 conversaciones (35% instrucciones de código, 30% chat general, 17,5% function calling, 17,5% logs de sesiones de agentes de código) más 0,87 millones de tokens de razonamiento y respuestas del modelo sin podar a 120 problemas de LiveCodeBench; (2) decisión del número de expertos por capa probando cada capa aislada con 40, 48, ..., 96 expertos y midiendo el error de salida; (3) conservación de 1.472 de 2.944 expertos, con capas que retienen hasta 96 y otras hasta 40. El router sigue seleccionando 6 expertos por token entre los conservados. No se dispone de datos sobre el entrenamiento original del modelo base (tokens, RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto conversacional con modo de razonamiento activado por defecto; el razonamiento se devuelve en el campo `reasoning_content` de la API, separado de la respuesta.
- Programación y resolución de problemas de código (validado en problemas de LiveCodeBench, HumanEval+ y MBPP+ en medición en curso).
- Razonamiento multi-paso mediante las etiquetas think del formato de chat.
- Soporte de tool calling / function calling: el autor verificó que con una herramienta disponible el modelo la invoca correctamente.
- Formato de chat compatible con `--jinja` en llama.cpp, que gestiona las llamadas a herramientas.
- Contexto largo de hasta 128K con coste de memoria reducido gracias a las capas Mamba.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente de programación en local: el modelo resuelve problemas de código de dificultad fácil y media (19/25 en LiveCodeBench en la prueba del autor) y cabe en una GPU de 16 GB, lo que permite integrarlo en entornos de desarrollo sin conexión a la nube.
- Agentes de código con tool calling: el soporte verificado de function calling y el formato de chat con `--jinja` permiten construir agentes que invocan herramientas (ejecución de comandos, lectura de archivos) en pipelines locales.
- Razonamiento con contexto largo: la ventana de 128K con solo ~0,5 GB adicional respecto a 32K lo hace adecuado para analizar repositorios completos o documentos extensos en una sola pasada.
- Atención al cliente automatizada: conversaciones multi-turno con contexto largo y modo de razonamiento separado (`reasoning_content`) para auditar el proceso de decisión del modelo.
- Prototipado e investigación en hardware de consumo: al caber en GPUs de 16 GB (por ejemplo, RTX 4080/4090 o DGX Spark), sirve para experimentar con modelos MoE híbridos sin infraestructura de datacenter.
- Evaluación de técnicas de poda de expertos: el repositorio incluye `selections/cascade3-50-x50r2.json` y `eval/provenance.json` con los expertos conservados, hashes y resultados, útiles para reproducir o comparar métodos de pruning.
- Despliegue en un único servidor llama.cpp: la configuración `--parallel 1` y la caché de contexto en 8 bits permiten servir una conversación a la vez con baja huella de memoria.

## Benchmarks y rendimiento

| Prueba | Q4_K_M sin podar | Esta build |
|---|---|---|
| Problemas resueltos de 25 (LiveCodeBench, fácil/medio) | 23 | 19 |
| Tamaño de archivo | 24,5 GB | 13,1 GB |
| VRAM a 32K de contexto | 24,8 GB | 13,4 GB |
| VRAM a 128K de contexto | 25,2 GB | 13,8 GB |

El autor indica que la prueba de 25 problemas es una comprobación rápida; los benchmarks completos (LiveCodeBench con 130 problemas, HumanEval+ y MBPP+) están en medición y no se han publicado. En una prueba cualitativa (palíndromo más largo en una cadena), la respuesta de esta build falló 1 de 3 tests por un error en cadenas de una letra, mientras que el modelo sin podar pasó los 3.

## Requisitos de hardware

- VRAM estimada: 13,4 GB con contexto de 32K y 13,8 GB con 128K, medidos con nvidia-smi en una NVIDIA DGX Spark.
- GPU recomendadas: cualquier GPU con al menos 16 GB de VRAM (DGX Spark como referencia medida; RTX 4080/4090 de 16/24 GB son candidatas por capacidad, aunque no se han medido en la información disponible).
- Cabe en GPU de consumo de 16 GB, que es precisamente el objetivo de esta build.
- Opciones de despliegue: llama.cpp (`llama-server`) con `-ngl 99`, `-ctk q8_0 -ctv q8_0`, `-fa on`, `--jinja`, `--parallel 1`; verificado con el build 13472 (commit 630552ef9). No se mencionan otras opciones (vLLM, Ollama, TGI) en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B-16GB-GGUF (esta build) | 16,9B en GGUF (31,6B originales, ~3B activos) | 128K | 19/25 en LiveCodeBench (prueba rápida) | OpenMDW-1.1 | Hugging Face |
| Nemotron-Labs-Cascade-3-30B-A3B (Q4_K_M sin podar) | 31,6B (~3B activos) | 128K | 23/25 en LiveCodeBench (prueba rápida) | OpenMDW-1.1 | Hugging Face |
| Otras builds a media escala del autor (tres probadas) | no disponible | no disponible | 8, 14 y 16 de 25 | no disponible | no publicadas |

No se dispone de datos sobre otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La poda de expertos degrada el rendimiento: 19/25 frente a 23/25 en la prueba de código, y el autor señala que, al ser la mejor de cuatro builds probadas, el resultado puede ser algo optimista.
- La prueba de 25 problemas es pequeña; los benchmarks completos están pendientes de publicación.
- En una prueba cualitativa de código falló 1 de 3 tests (error en cadenas de una letra), mientras que el modelo sin podar pasó todos.
- Riesgo de alucinación y sesgos: no se han publicado análisis específicos para esta build; son heredados del modelo base.
- Idiomas soportados: no disponible.
- Licencia OpenMDW-1.1: es una licencia abierta de NVIDIA, pero las restricciones concretas para uso comercial deben consultarse en `LICENSE.md` del repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una publicación reciente (creada el 21 de diciembre de 2026) sin validación comunitaria amplia.
- La configuración recomendada sirve una sola conversación a la vez (`--parallel 1`).
- El modo de razonamiento está activado por defecto, lo que aumenta el consumo de tokens de salida.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/anik-jha/Nemotron-Labs-Cascade-3-30B-A3B-16GB-GGUF
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Archivo de licencia: LICENSE.md en el repositorio
- Selección de expertos: `selections/cascade3-50-x50r2.json` en el repositorio
- Provenance de evaluación: `eval/provenance.json` en el repositorio
