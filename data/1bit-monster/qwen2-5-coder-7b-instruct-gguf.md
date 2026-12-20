# 1bit-MONSTER/Qwen2.5-Coder-7B-Instruct-GGUF

## Resumen

Repositorio espejo (mirror) del archivo GGUF Q4_K_M de Qwen2.5-Coder-7B-Instruct, publicado por el usuario 1bit-MONSTER y orientado a la ejecución del modelo en el motor de inferencia propio "1bit engine" sobre hardware Strix Halo (AMD Ryzen AI Max+ 395 con Radeon 8060S). No se trata de una cuantización nueva: el autor indica explícitamente que re-aloja los bytes de Qwen sin modificarlos, en la revisión `13fb94bf` del repositorio oficial `Qwen/Qwen2.5-Coder-7B-Instruct-GGUF`.

El modelo subyacente es Qwen2.5-Coder-7B-Instruct, un transformer denso de 7.615.616.512 parámetros (7,6 mil millones) especializado en generación de código y con capacidad conversacional, publicado por el equipo Qwen de Alibaba con licencia Apache 2.0. El interés de este repositorio concreto reside en que aporta mediciones de rendimiento reales sobre una plataforma de consumo (Strix Halo) y una evaluación de calidad de la cuantización Q4_K_M frente a FP16, con un veredicto explícito del autor: el archivo queda por debajo de su umbral interno de calidad del 95 % de coincidencia top-1.

El tamaño total del repositorio es de 4,7 GB y contiene un único archivo GGUF. Es relevante para desarrolladores que despliegan modelos de código en local sobre iGPU o NPU de AMD y quieren datos reproducibles de throughput y perplejidad antes de adoptar una cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5-Coder); detalles de capas y atención no disponibles en la información proporcionada |
| Parametros totales | 7.615.616.512 (7,6 mil millones) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (único archivo incluido); el autor recomienda usar Q8_0 o superior para priorizar calidad |
| Idiomas soportados | No disponibles (el repositorio no declara lista de idiomas) |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | GGUF |
| Tamaño del repositorio | 4,7 GB |
| Modelo base | Qwen/Qwen2.5-Coder-7B-Instruct |
| Revision de referencia | 13fb94bfda8c8cf22497dc57b78f391a9acb426a |
| Motor objetivo | 1bit engine (ruta llama.cpp GGUF) sobre HRX GPU / Strix Halo |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base ni su proceso de entrenamiento: no se indican número de capas, dimensión oculta, tipo de atención, número de tokens de entrenamiento, composición del dataset ni si se aplicó RLHF o DPO. Lo único confirmado es que Qwen2.5-Coder-7B-Instruct es un transformer denso de 7,6 mil millones de parámetros, con etiqueta `coder` y `conversational`, y que el repositorio es una redistribución sin conversión ni recuantización de los pesos oficiales de Qwen.

La contribución técnica de este repositorio es la evaluación de la cuantización. El autor midió `qwen2.5-coder-7b-instruct-q4_k_m.gguf` frente a `qwen2.5-coder-7b-instruct-fp16.gguf` (referencia sha256 `688cb5d19a53f918…`) usando `llama-perplexity --kl-divergence` sobre 8 ventanas de 512 tokens de wikitext-2 en CPU, con un fork de llama.cpp (commit `345dbad3c`). Resultados: 94,6 % de coincidencia top-1 y KLD media de 0,0127. El autor fija su umbral de calidad para cuantizaciones anunciadas en el 95 %, por lo que marca el archivo como "por debajo de la barra de calidad" y recomienda Q8_0 o superior cuando la calidad sea prioritaria. También se documentan mediciones de rendimiento en Strix Halo con el backend HRX y una medición anterior con backend Vulkan, ya retirado.

## Capacidades

- Generación de texto y código: el modelo base está especializado en tareas de programación (etiqueta `coder`).
- Modo conversacional: etiqueta `conversational` y sufijo `-Instruct`, orientado a instrucciones multi-turno.
- Compatibilidad con endpoints: etiqueta `endpoints_compatible` en el Hub.
- Ejecución en llama.cpp y en el motor 1bit engine mediante el formato GGUF.
- Capacidades de tool calling, function calling, agentes, razonamiento matemático, visión o audio: no disponibles en la información proporcionada.
- Capacidades multilingües: no disponibles; el repositorio no declara idiomas.

## Casos de uso

- Autocompletado y asistencia de código en IDE local: el archivo Q4_K_M de 4,7 GB cabe en equipos con iGPU o GPU de gama media y permite completar funciones y explicar código sin salida a la nube, con la salvedad de la pérdida de calidad medida (94,6 % top-1 frente a FP16).
- Despliegue en Strix Halo y equipos AMD Ryzen AI Max+: el autor publica throughput medido (pp512 de 2.084 tok/s y tg128 de 47 tok/s con backend HRX), lo que permite dimensionar la viabilidad de un asistente de código interactivo en ese hardware.
- Generación de tests unitarios y documentación técnica: el modelo recibe instrucciones en formato conversacional y puede producir docstrings, comentarios y casos de prueba a partir de fragmentos de código.
- Refactorización y migración de código entre lenguajes o versiones de API: el modo instruct permite encadenar peticiones con contexto de código previo, siempre que la ventana de contexto del modelo base lo permita (longitud exacta no disponible).
- Evaluación comparativa de cuantizaciones en pipelines de MLOps: el repositorio incluye la metodología y los números de KLD, útiles como referencia para decidir entre Q4_K_M, Q8_0 y FP16 en un despliegue concreto.
- Integración en servicios compatibles con endpoints del Hub: la etiqueta `endpoints_compatible` facilita servir el modelo detrás de una API compatible con OpenAI en entornos de desarrollo interno.
- Prototipado de agentes de código en local: aunque no se documenta soporte explícito de tool calling, el formato GGUF y el motor llama.cpp permiten integrarlo en bucles de agente propios, con validación adicional por parte del desarrollador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos numéricos son mediciones de inferencia y de fidelidad de la cuantización:

| Metrica | Valor | Condiciones |
|---|---|---|
| Coincidencia top-1 frente a FP16 | 94,6 % | 8 × 512 tokens de wikitext-2, CPU, 2026-12-16 |
| KLD media frente a FP16 | 0,0127 | `llama-perplexity --kl-divergence`, fork `345dbad3c` |
| pp512 (prompt processing) | 2.084 ± 15 tok/s | Strix Halo (Ryzen AI Max+ 395, Radeon 8060S), backend HRX, `-ngl 99`, `llama-bench -p 512 -n 128 -r 3`, 2026-11-27 |
| tg128 (generación) | 47 ± 0,2 tok/s | Mismas condiciones que pp512 |
| pp512 (backend Vulkan, retirado) | 1.224 tok/s | Medición de 2026-09 |
| tg128 (backend Vulkan, retirado) | 41,7 tok/s | Medición de 2026-09 |

## Requisitos de hardware

- VRAM estimada: el archivo Q4_K_M ocupa aproximadamente 4,7 GB en disco; la VRAM necesaria para inferencia completa con offload total (`-ngl 99`) se sitúa en torno a esa cifra más la caché KV, cuyo tamaño exacto no está disponible.
- GPU recomendadas: el autor valida AMD Ryzen AI Max+ 395 con Radeon 8060S (Strix Halo) mediante el backend HRX. No se documentan pruebas en A100, H100 ni RTX 4090.
- GPU de consumo: por tamaño, el archivo Q4_K_M cabe en GPUs de consumo con 8 GB o más de VRAM; no hay mediciones publicadas en esas tarjetas.
- Opciones de despliegue: llama.cpp (ruta GGUF), motor 1bit engine (`1bit serve -m qwen2.5-coder-7b-instruct-q4_k_m.gguf --device hrx`), y cualquier runtime compatible con GGUF. No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput: 2.084 tok/s de procesamiento de prompt y 47 tok/s de generación en Strix Halo con backend HRX; 1.224 tok/s y 41,7 tok/s respectivamente con el backend Vulkan retirado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| 1bit-MONSTER/Qwen2.5-Coder-7B-Instruct-GGUF (este repo) | 7,6 B | No disponible | GGUF Q4_K_M | Apache 2.0 | Mirror con mediciones en Strix Halo; calidad Q4_K_M por debajo del umbral del autor (94,6 % top-1) |
| Qwen/Qwen2.5-Coder-7B-Instruct-GGUF (oficial) | 7,6 B | No disponible | GGUF (varias cuantizaciones, incluida FP16) | Apache 2.0 | Fuente original; incluye referencia FP16 y Q8_0 recomendada por el autor del mirror |
| Qwen/Qwen2.5-Coder-7B-Instruct (pesos originales) | 7,6 B | No disponible | Safetensors | Apache 2.0 | Modelo base sin cuantizar; requiere más VRAM |

No se dispone de datos de benchmarks comparativos con otras familias de modelos de código (DeepSeek-Coder, CodeLlama, etc.) en la información proporcionada.

## Limitaciones y advertencias

- Calidad de cuantización: el propio autor advierte que el archivo Q4_K_M queda por debajo de su umbral del 95 % de coincidencia top-1 (mide 94,6 %) y recomienda Q8_0 o superior para uso donde la calidad sea crítica.
- Es un mirror, no una cuantización propia: cualquier problema de los pesos subyacentes es responsabilidad del modelo base de Qwen; el autor no ha convertido ni recuantizado nada.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no documentado específicamente para este repositorio; aplican las advertencias generales de los modelos de código, que pueden generar APIs o funciones inexistentes.
- Longitud de contexto e idiomas: no disponibles; no se puede asumir soporte multilingüe ni una ventana concreta sin consultar la model card oficial de Qwen.
- Licencia: Apache 2.0, permisiva para uso comercial, heredada del modelo base; conservar la atribución a Qwen.
- Caveat de producción: las mediciones de rendimiento se tomaron en una única ventana sobre una máquina compartida y con un backend específico (HRX); no deben extrapolarse sin validación en el hardware objetivo.
- El backend Vulkan usado en las mediciones de 2026-09 fue retirado del motor, por lo que esos números no son reproducibles con la versión actual.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/1bit-MONSTER/Qwen2.5-Coder-7B-Instruct-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- GGUF oficial de Qwen: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct-GGUF
- Motor 1bit engine: https://github.com/1bit-MONSTER/engine
- Familias del autor: https://huggingface.co/1bit-MONSTER#families
- Punto de inicio del autor: https://huggingface.co/1bit-MONSTER#start-here
