# mlboydaisuke/Qwen3-4B-int4-sym-g128-ov

## Resumen

Qwen3-4B-int4-sym-g128-ov es una exportación a formato OpenVINO IR del modelo Qwen/Qwen3-4B, cuantizada a int4 simétrico con tamaño de grupo 128 y ratio 1.0, realizada por el usuario mlboydaisuke. El objetivo concreto de esta exportación es permitir la inferencia del modelo sobre la NPU integrada de los procesadores Intel Core Ultra, un escenario en el que la exportación oficial `OpenVINO/Qwen3-4B-int4-ov` (basada en AWQ) no producía respuestas utilizables en el hardware probado por el autor.

El modelo base, Qwen3-4B, es un transformer denso de 4 mil millones de parámetros desarrollado por el equipo Qwen de Alibaba, con capacidades de razonamiento en modo thinking y soporte multilingüe. Esta versión mantiene la licencia Apache 2.0 del original y se distribuye como un repositorio de 2,3 GB con los pesos en formato OpenVINO IR, pensado para su uso con OpenVINO GenAI.

La relevancia de esta ficha radica en que documenta un caso práctico de despliegue de un LLM de 4B en hardware de consumo sin GPU dedicada, con métricas medidas de velocidad de decodificación, prefill y consumo de memoria en una NPU Intel. Es un ejemplo útil para desarrolladores que quieran ejecutar modelos de razonamiento en portátiles con Intel Core Ultra.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), exportado a OpenVINO IR |
| Parametros totales | 4 mil millones (modelo base Qwen3-4B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen3-4B) |
| Tipos de cuantizacion | int4 simetrico, group size 128, ratio 1.0, backup_mode int8_asym; sin AWQ ni scale estimation |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (.xml + .bin), exportado con optimum-cli |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-4B, un transformer denso de la familia Qwen3. Esta exportación no reentrena ni modifica los pesos más allá de la cuantización: se parte de la revisión `1cfa9a7` del repositorio oficial y se aplica una cuantización de solo pesos a int4 simétrico con tamaño de grupo 128 y ratio 1.0, usando optimum-intel 2.2.0, nncf 3.4.0 y openvino 2026.4.1. La exportación se realizó con la tarea `text-generation-with-past`, de modo que el grafo incluye la caché KV para decodificación incremental.

La innovación técnica principal de esta ficha no está en el entrenamiento, sino en el proceso de cuantización: se eligió int4 simétrico con grupo 128 en lugar de AWQ porque la variante AWQ oficial no generaba respuestas válidas en la NPU probada (producía un token de parada como primer token o repetía una palabra indefinidamente). Los metadatos del IR (`rt_info`) confirman `mode int4_sym`, `group_size 128`, `ratio 1.0`, `awq False`, `scale_estimation False` y `backup_mode int8_asym`. No se dispone de información sobre el dataset de entrenamiento original de Qwen3-4B en la información proporcionada.

## Capacidades

- Generación de texto conversacional en formato chat, con plantilla de chat propia incluida en el repositorio.
- Modo de razonamiento (thinking) activado por defecto: las respuestas comienzan con una línea de etiquetas think y el bloque de razonamiento, tal como se observó en las pruebas del autor.
- Razonamiento multi-paso dentro del bloque de pensamiento, aunque en las pruebas con límite de 128 tokens las respuestas quedaban truncadas dentro de dicho bloque.
- Capacidades heredadas del modelo base Qwen3-4B (código, matemáticas, multilingüismo), si bien no se documentan explícitamente en esta model card.
- Inferencia en NPU Intel mediante OpenVINO GenAI `LLMPipeline` con dispositivo "NPU".
- Soporte de caché de compilación (`CACHE_DIR`) para acelerar cargas posteriores.
- No se documenta soporte de tool calling, function calling ni agentes en la información proporcionada.

## Casos de uso

- Asistentes conversacionales en portátiles con Intel Core Ultra: el modelo puede ejecutarse íntegramente en la NPU integrada, liberando la CPU y la GPU para otras tareas, con una velocidad de decodificación de unos 22 tokens/s medida en el hardware del autor.
- Procesamiento de documentos con contexto medio: las pruebas de "needle in a haystack" con pasajes de hasta 1.000 tokens y una pregunta al final mostraron acierto en 160 de 160 prompts, lo que lo hace adecuado para extracción de datos concretos de textos cortos o medianos.
- Aplicaciones de privacidad por diseño: al ejecutarse en local sobre la NPU, los datos del usuario no salen del dispositivo, lo que encaja en escenarios de salud, legal o recursos humanos con requisitos de confidencialidad.
- Prototipado de agentes de razonamiento en hardware sin GPU: el modo thinking permite experimentar con cadenas de razonamiento en un portátil convencional, aunque con límites de tokens que conviene configurar explícitamente.
- Educación y demostraciones de IA en el dispositivo: útil para talleres y cursos que quieran mostrar inferencia de un LLM de 4B en NPU sin infraestructura cloud.
- Evaluación comparativa de backends: sirve como referencia para comparar el rendimiento de OpenVINO GenAI en NPU frente a CPU o GPU en el mismo equipo, con métricas reproducibles (decode, prefill, latencia al primer token, memoria pico).
- Generación de texto asistida en aplicaciones de escritorio: integrable mediante la API de OpenVINO GenAI en herramientas nativas de Windows, con una carga en caliente de 3,3 a 4,1 segundos.

## Benchmarks y rendimiento

Los datos disponibles son mediciones del autor en un portátil concreto, no benchmarks estándar de la comunidad. Se presentan tal cual, indicando el contexto.

| Metrica | Valor medido |
|---|---|
| Equipo | Intel Core Ultra 9 386H, NPU driver 32.0.100.5540, Windows 11 Home build 26200.9711, 31,5 GB RAM |
| Decodificacion en frio | 22,0 tokens/s (mediana de 2 ejecuciones, dispersion 0,2 %) |
| Decodificacion en caliente | 22,5 tokens/s |
| Prefill en frio | 18,6 tokens/s; 1.022 ms hasta el primer token |
| Memoria pico del proceso | 5.562 MiB |
| Tiempo de carga | 3,6 s (primera), 3,3 s y 4,1 s (posteriores con cache) |
| Primera carga con cache vacia | 38,4 s |
| Verificacion de salida | 6/6 PASS (text check de edge-llm-bench) |
| Acuerdo con el modelo original (20 preguntas, thinking off) | 19 de 20 primeras lineas coincidentes (umbral de aprobado: 18) |
| Hechos en prompts largos | 160 de 160 correctos en NPU y en CPU en f32, con los mismos tokens de respuesta que el modelo original |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/ memoria: el proceso consumió un pico de 5.562 MiB de memoria de trabajo en la NPU; el repositorio ocupa 2,3 GB en disco.
- Hardware validado: NPU integrada de Intel Core Ultra 9 386H con driver 32.0.100.5540. No se documentan pruebas en otras NPU o GPU.
- GPU dedicada: no es necesaria; el modelo está pensado para ejecutarse en la NPU integrada. No se aportan datos de rendimiento en GPU.
- Cabe en hardware de consumo: sí, en portátiles con Intel Core Ultra y al menos 8 GB de RAM; el autor usó 31,5 GB, pero el consumo observado sugiere que 8-16 GB podrían ser suficientes (no verificado).
- Despliegue: OpenVINO GenAI 2026.4.1 con `LLMPipeline(<carpeta>, "NPU", CACHE_DIR=<dir>)`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 22 tokens/s de decodificación y 1.022 ms hasta el primer token en el hardware medido; la primera carga sin caché tarda 38,4 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / backend | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3-4B-int4-sym-g128-ov (este) | 4B | no disponible | OpenVINO IR int4 sim, NPU | Apache 2.0 | Responde correctamente en la NPU probada; 22 tok/s |
| OpenVINO/Qwen3-4B-int4-ov | 4B | no disponible | OpenVINO IR int4 AWQ | Apache 2.0 | En la misma NPU no dio respuestas utilizables segun el autor |
| Qwen/Qwen3-4B (original) | 4B | no disponible | safetensors, transformers | Apache 2.0 | Referencia de calidad; en CPU fp32 sirvio de base para el test de acuerdo (19/20) |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Las mediciones proceden de una única sesión y un único equipo; no son extrapolables a otras NPU, drivers o versiones de OpenVINO.
- El modo thinking está activo por defecto y, con un límite de 128 tokens nuevos, todas las respuestas de las pruebas quedaron truncadas dentro del bloque de razonamiento, sin llegar a la etiqueta de cierre. En producción conviene aumentar `max_new_tokens` o desactivar el modo thinking.
- El test de acuerdo con el modelo original mide coincidencia de la primera línea, no corrección factual.
- No se documentan idiomas soportados ni comportamiento multilingüe específico de esta exportación.
- No se documenta soporte de tool calling, function calling ni uso agéntico.
- La cuantización int4 puede degradar tareas de razonamiento complejo o matemáticas respecto al modelo en fp32/bf16; no se aportan métricas de esta degradación.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones de sesgo en esta exportación.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los términos del modelo base Qwen3-4B y las licencias de las herramientas de exportación (optimum-intel, nncf, OpenVINO).
- El autor advierte de que la variante AWQ oficial falló en su NPU; esto sugiere sensibilidad al driver y a la versión de OpenVINO, por lo que conviene validar en el hardware destino antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlboydaisuke/Qwen3-4B-int4-sym-g128-ov
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Exportación oficial AWQ: https://huggingface.co/OpenVINO/Qwen3-4B-int4-ov
- Guia de OpenVINO GenAI para NPU: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai/inference-with-genai-on-npu.html
- Registros de las ejecuciones: https://huggingface.co/mlboydaisuke/Qwen3-4B-int4-sym-g128-ov/tree/main/records/2026-11-11
- Registro del test needle: https://huggingface.co/mlboydaisuke/Qwen3-4B-int4-sym-g128-ov/blob/main/records/2026-11-13/npu_needle_answers.json
- Script de ejecucion: https://github.com/john-rocky/windows-llm-zoo/blob/894114e9bdc9346ce66927d667a6743a12df190c/pc/run_ovgenai.py
- edge-llm-bench: https://github.com/john-rocky/edge-llm-bench
- windows-llm-zoo: https://github.com/john-rocky/windows-llm-zoo
- Registro del test de acuerdo (QA20): https://github.com/john-rocky/windows-model-zoo/blob/68e4476d02d7d34422284202ff2d7fd008d3a134/models/Qwen3-4B/results/task-openvino-genai_npu_npu-sym-g128.json
