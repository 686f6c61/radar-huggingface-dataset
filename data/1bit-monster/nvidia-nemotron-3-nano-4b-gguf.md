# 1bit-MONSTER/NVIDIA-Nemotron-3-Nano-4B-GGUF

## Resumen

NVIDIA-Nemotron-3-Nano-4B-GGUF es la cuantización oficial en formato GGUF Q4_K_M del modelo NVIDIA-Nemotron-3-Nano-4B de NVIDIA, re-hospedado por el usuario 1bit-MONSTER sin modificar los bytes originales ni recardar el modelo. Se trata de un modelo conversacional de aproximadamente 3,97 mil millones de parámetros (3.973.556.832 según los metadatos del Hub), derivado del checkpoint BF16 `nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16` y distribuido bajo la NVIDIA Nemotron Open Model License.

El valor de esta ficha radica en que el repositorio no solo ofrece el archivo cuantizado, sino que publica métricas de calidad de la cuantización medidas frente al GGUF de precisión completa del vendedor: un 94,2 % de coincidencia top-1 (KLD medio de 0,0122) sobre wikitext-2, por debajo del umbral del 95 % que el propio autor del repositorio considera aceptable. Es, por tanto, un artefacto útil para quienes necesitan ejecutar un modelo Nemotron de 4B en GPUs de consumo mediante llama.cpp u ollama, pero con una advertencia explícita de calidad.

La relevancia actual es práctica: el autor acompaña el archivo con mediciones de rendimiento en AMD Strix Halo (Vulkan) y con soporte declarado en su motor 1bit, lo que facilita la evaluación del modelo en hardware integrado sin GPU dedicada. La información arquitectónica fina, datos de entrenamiento y benchmarks del modelo base no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (familia NVIDIA Nemotron 3; el repositorio solo distribuye el artefacto cuantizado) |
| Parametros totales | 3.973.556.832 (~4B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (unico archivo incluido) |
| Idiomas soportados | No disponibles |
| Licencia | NVIDIA Nemotron Open Model License (`license: other`) |
| Formato de pesos | GGUF (safetensors BF16 como modelo base: `nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16`) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo: el repositorio es un espejo de cuantización y no recalca detalles de diseño, número de capas, tipos de atención ni mecanismos MoE. Se sabe únicamente que procede de un checkpoint BF16 de NVIDIA (~4B parámetros) y que la familia Nemotron-3 se orienta a uso conversacional, como indica el tag `conversational` y la compatibilidad declarada con `endpoints_compatible`.

Respecto al entrenamiento, no hay datos sobre corpus, número de tokens, composición del dataset ni etapas de ajuste (RLHF, DPO o similares). Tampoco se detallan innovaciones técnicas como decodificación especulativa o atención lineal. El único dato metodológico relevante es la medición de calidad de la cuantización: 94,2 % de coincidencia top-1 y KLD medio de 0,0122 frente al GGUF BF16 del vendedor, evaluado sobre 16 ventanas de 512 tokens de wikitext-2 en CPU el 29 de noviembre de 2026.

## Capacidades

- Generación de texto conversacional (tag `conversational` y pipeline conversacional declarado por el formato GGUF).
- Compatibilidad con endpoints de inferencia estándar (`endpoints_compatible`).
- Ejecución con llama.cpp y con el motor 1bit (`1bit serve --device hrx`).
- Razonamiento, código, matemáticas y funciones avanzadas: no disponibles en la información proporcionada.
- Soporte de tool calling o function calling: no disponible.
- Capacidades de agente o razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Modo de pensamiento, visión o audio: no disponibles.

## Casos de uso

- Chat conversacional local en PC: el archivo Q4_K_M ocupa 2,8 GB, lo que permite mantener una sesión de chat multiusuario en una GPU de consumo o en un iGPU Strix Halo con memoria unificada, sin servicio en nube.
- Prototipado de asistentes sobre AMD Strix Halo: el repositorio incluye una ruta de ejecución verificada con el motor 1bit y mediciones de rendimiento (1638 tok/s en pp512 y 57,6 tok/s en tg128 con Vulkan), lo que permite estimar latencias antes de desplegar.
- Sustitución temporal de un modelo 4B en pipelines de CI: al ser un GGUF estándar compatible con llama.cpp, puede integrarse en pruebas automatizadas de generación de texto y validar respuestas sin depender de pesos BF16 de mayor tamaño.
- Inferencia en entornos sin GPU dedicada: la cuantización 4-bit permite cargar el modelo en CPU con llama.cpp para tareas de moderación, reescritura o resumen de baja exigencia, siempre asumiendo la pérdida de calidad medida.
- Evaluación comparativa de cuantizaciones: el dato de coincidencia top-1 (94,2 %) permite decidir entre esta Q4_K_M y una Q8_0 si el presupuesto de memoria lo permite, tal como recomienda el propio autor.
- Servir el modelo tras un gateway compatible con OpenAI: la etiqueta `endpoints_compatible` sugiere que puede exponerse en un endpoint chat completions para aplicaciones que ya consumen APIs de IA, siempre que la licencia lo permita.
- Fine-tuning ligero experimental: al ser un GGUF re-hospedado desde el BF16 público, sirve como referencia de uso conversacional, aunque el fine-tuning debería partir del checkpoint BF16 original, no del cuantizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos numéricos disponibles son de calidad de cuantización y de rendimiento en inferencia:

| Metrica | Valor | Contexto |
|---|---|---|
| Coincidencia top-1 | 94,2 % | Frente al GGUF BF16 del vendedor, 16x512 wikitext-2, CPU, 29-11-2026 |
| KLD medio | 0,0122 | Misma prueba |
| Umbral del autor para una cuantización "aceptable" | 95 % | El autor declara que esta Q4_K_M está por debajo |
| pp512 | 1638 tok/s | Strix Halo, Vulkan, medido en 2026-09 (backend retirado) |
| tg128 | 57,6 tok/s | Misma configuración |

Las cifras de rendimiento corresponden al backend Vulkan, ya retirado del motor 1bit, y están pendientes de re-medición en la ruta HRX; deben tomarse como referencia orientativa de plataforma, no como rendimiento portátil.

## Requisitos de hardware

- VRAM estimada: ~2,8 GB para el archivo Q4_K_M según el tamaño del repositorio; a esta cifra hay que añadir el overhead de contexto KV, que no está cuantificado en la información disponible.
- GPU de consumo: cabe holgadamente en RTX 3060, RTX 4060, RTX 4090 y similares con 8 GB o menos; también en iGPUs con memoria unificada como Radeon 8060S de Strix Halo.
- GPU de datacenter: A100, H100 y L40S pueden ejecutarlo sobredimensionadas, sin que se haya reportado throughput en esas plataformas.
- CPU: viable por tamaño, aunque el autor solo reporta mediciones en CPU para la evaluación de calidad, no de velocidad.
- Opciones de despliegue: llama.cpp (formato nativo), motor 1bit (`1bit serve -m ... --device hrx`), ollama y cualquier runtime compatible con GGUF; la compatibilidad con vLLM o TGI no está confirmada en la información.
- Latencia y throughput: 57,6 tok/s de generación y 1638 tok/s de procesamiento de prompt en Strix Halo con el backend Vulkan anterior; no se han medido aún en la ruta HRX actual.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-3-Nano-4B-GGUF (1bit-MONSTER) | ~4B | No disponible | Calidad cuantización Q4_K_M: 94,2 % top-1 vs BF16; 57,6 tok/s en Strix Halo | NVIDIA Nemotron Open Model License | Hugging Face, GGUF Q4_K_M |
| nvidia/NVIDIA-Nemotron-3-Nano-4B-GGUF | No disponible | No disponible | Referencia BF16 usada en la evaluación | NVIDIA Nemotron Open Model License | Hugging Face, oficial de NVIDIA |
| unsloth/NVIDIA-Nemotron-3-Nano-4B-GGUF | No disponible | No disponible | BF16 de referencia del comparativo | NVIDIA Nemotron Open Model License | Hugging Face, con múltiples cuantizaciones |
| nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16 | ~3,97B | No disponible | Checkpoint de precisión completa | NVIDIA Nemotron Open Model License | Hugging Face, pesos BF16 |

Los tres repositorios comparables comparten el mismo modelo base y licencia; la diferencia principal entre ellos es la variedad de cuantizaciones ofrecidas (unsloth) frente al espejo único Q4_K_M de 1bit-MONSTER, que además añade métricas de calidad y de rendimiento específicas de su motor.

## Limitaciones y advertencias

- Calidad de cuantización por debajo del umbral del propio autor: 94,2 % top-1 frente al 95 % exigido, con KLD medio de 0,0122; para uso sensible a la fidelidad se recomienda una Q8_0 o superior.
- Restricción de licencia: NVIDIA Nemotron Open Model License, con `license: other`; hay que revisar los términos antes de uso comercial. El repositorio no incluye archivo LICENSE porque el upstream tampoco lo aporta (archivo de 0 bytes), solo el enlace al texto.
- Sesgos: no se dispone de análisis de sesgos en la información proporcionada.
- Riesgo de alucinación: no cuantificado; aplican las precauciones habituales de un modelo 4B cuantizado a 4 bits.
- Contexto e idiomas: no disponibles; no se puede confirmar la longitud de ventana ni la cobertura idiomática.
- Datos de rendimiento obsoletos: las cifras de Strix Halo proceden de un backend Vulkan ya retirado; la re-medición en HRX está pendiente.
- Arquitectura y entrenamiento sin documentar en este repositorio: para decisiones técnicas sobre el modelo base conviene consultar la ficha oficial de NVIDIA.
- Repositorio con escasa adopción: 917 descargas y 0 likes, lo que limita la validación comunitaria del artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/1bit-MONSTER/NVIDIA-Nemotron-3-Nano-4B-GGUF
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- GGUF oficial de NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-GGUF
- GGUF de unsloth (referencia del comparativo): https://huggingface.co/unsloth/NVIDIA-Nemotron-3-Nano-4B-GGUF
- Licencia NVIDIA Nemotron Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
- Repositorio del motor 1bit en GitHub: https://github.com/1bit-MONSTER/engine
- Guía de Strix Halo: https://1bit.gg/strix-halo.html
- Modelos medidos: https://1bit.gg/models.html
- Metodología de medición: https://1bit.gg/bench.html
- Notas semanales del laboratorio: https://huggingface.co/spaces/1bit-MONSTER/weekly-milestones
