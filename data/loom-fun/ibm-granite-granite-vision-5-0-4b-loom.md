# loom-fun/ibm-granite-granite-vision-5.0-4b-loom

## Resumen

`ibm-granite-granite-vision-5.0-4b-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) para el checkpoint GGUF `granite-vision-5.0-4b-Q4_K_M.gguf`, publicado por el usuario `loom-fun`. No se trata de un modelo entrenado desde cero, sino de un artefacto de empaquetado que permite servir el modelo base IBM Granite Vision 5.0 de 4B parámetros, cuantizado en Q4_K_M, sobre GPUs AMD concretas: el APU Ryzen AI Max+ 395 ("Strix Halo", gfx1151) y la Radeon AI PRO R9700 (gfx1201, 32 GB).

El interés del paquete es la comparativa de rendimiento frente a llama.cpp que incluye la model card, con métricas medidas en hardware AMD mediante el runner DevLab Dispatch. Según esos datos, Loom alcanza 88,8 tok/s de decodificación en contexto corto y 3.833,8 tok/s de prefill con documentos de 1k tokens en Strix Halo, con márgenes de entre el 6 % y el 85 % sobre la mejor configuración de llama.cpp (ROCm o Vulkan) según la métrica.

El modelo subyacente es un modelo visión-lenguaje (pipeline `image-text-to-text`) de la familia Granite Vision de IBM, con licencia MIT. La información disponible no detalla la arquitectura interna ni los datos de entrenamiento del modelo original, por lo que varios campos de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo vision-lenguaje de la familia IBM Granite Vision) |
| Parametros totales | 4B (según el nombre del checkpoint) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | 64k tokens (configuración de servidor usada en las pruebas de llama.cpp ROCm: `-c 65536`); no confirmado como límite del modelo |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (`granite-vision-5.0-4b-Q4_K_M.gguf`) empaquetado como Loom (`.loom` + `model.json`) |
| Modelo base | loom-fun/granite-vision-5.0-4b-GGUF |
| Hardware objetivo | AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB) |
| Runtime | hrx-loom 0.3.0 (`pipx install "hrx-loom[hf]==0.3.0"`) |
| API | endpoint compatible OpenAI en `http://127.0.0.1:8080/v1/chat/completions` |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo Granite Vision 5.0 de 4B en la documentación proporcionada. El nombre y el pipeline (`image-text-to-text`) indican que se trata de un modelo multimodal que acepta imágenes y texto y genera texto. El checkpoint publicado es una cuantización Q4_K_M del modelo original, sin modificaciones de pesos: la model card indica explícitamente que el GGUF es "unmodified".

El paquete Loom no incluye información sobre el dataset de entrenamiento, el número de tokens, ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones técnicas del modelo base. Lo que sí se detalla es la capa de despliegue: el workflow `loom-skills` genera los programas `.loom` y la tarjeta `model.json`, y `loom-serve` expone el modelo con opciones como `completion_spin_ns=4294967295` (espera activa de las completaciones de GPU) y `--pool_backing=fixed` (reserva del pool de memoria por adelantado). No se menciona decodificación especulativa: la model card indica que no hay cabeza MTP en el GGUF ni drafter disponible para este modelo.

## Capacidades

- Generación de texto e inferencia imagen-texto (pipeline `image-text-to-text`): el modelo acepta entradas multimodales y produce respuestas de texto.
- Conversación multi-turno a través de la API compatible con OpenAI (`/v1/chat/completions`).
- Procesamiento de prompts largos: las pruebas de prefill llegan hasta 32k tokens de documento.
- Servicio concurrente: la comparativa incluye una fila de 4 streams con decodificación agregada de 315,1 tok/s en Strix Halo.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local de visión-lenguaje en hardware AMD: el paquete está pensado para servir el modelo en un Ryzen AI Max+ 395 o una Radeon AI PRO R9700 sin depender de CUDA, usando el runtime Loom sobre ROCm. Es adecuado cuando se quiere un modelo multimodal pequeño (4B en Q4_K_M) en una estación de trabajo AMD.
- Análisis de documentos e imágenes en local: con prefill de 3.198,6 tok/s para documentos de 8k tokens en Strix Halo, el modelo puede procesar capturas, diagramas o páginas escaneadas y responder preguntas sobre ellas en un flujo interactivo.
- Asistentes de escritorio con privacidad de datos: al ejecutarse en el propio equipo con un endpoint local compatible con OpenAI, se puede integrar en herramientas internas sin enviar imágenes ni texto a servicios externos.
- Prototipado de aplicaciones multimodales: el endpoint `/v1/chat/completions` permite apuntar clientes existentes (SDKs de OpenAI, LangChain, etc.) al servidor local y validar flujos imagen-texto antes de escalar a infraestructura mayor.
- Procesamiento por lotes de imágenes con concurrencia moderada: la configuración de 4 streams (315,1 tok/s agregados en Strix Halo) sirve para tareas de clasificación o descripción de imágenes en cola, con latencia aceptable para uso interno.
- Evaluación comparativa de runtimes en AMD: el paquete incluye metodología y enlaces a las ejecuciones de DevLab, por lo que es útil como referencia reproducible para medir Loom frente a llama.cpp ROCm y Vulkan en el mismo GGUF.

## Benchmarks y rendimiento

Rendimiento medido en AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), según la model card:

| Métrica | Loom | Margen vs mejor llama.cpp | % de roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 88,8 | +8 % | 82 % |
| Decode tok/s, contexto 2k | 76,8 | +0 % | 76 % |
| Decode tok/s, contexto 32k | 40,0 | +6 % | 83 % |
| Prefill tok/s, documento 1k | 3.833,8 | +76 % | 57 % |
| Prefill tok/s, documento 2k | 3.632,4 | +72 % | 56 % |
| Prefill tok/s, documento 8k | 3.198,6 | +83 % | 58 % |
| Prefill tok/s, documento 16k | 2.457,0 | +78 % | 54 % |
| Prefill tok/s, documento 32k | 1.730,8 | +85 % | 51 % |
| 4 streams, decode agregado | 315,1 | +25 % | 75 % |
| Decodificación especulativa, tokens aceptados | n/a | n/a | n/a |

En Radeon AI PRO R9700 (gfx1201, 32 GB) la model card solo muestra la primera fila completa: 203,3 tok/s de decode con prompt corto; el resto de la tabla aparece truncada en la información disponible.

Metodología declarada: comparación contra llama.cpp ROCm `llamacpp-rocm/b1393` y llama.cpp Vulkan `llamacpp-vulkan/b12211`, con el mismo GGUF y los mismos prompts; mediana de 3 sesiones (2 en el caso de 4 streams); Loom medido el 2026-12-02 y llama.cpp el 2026-12-01 en runners DevLab del mismo tipo pero jobs distintos. Los márgenes dentro de ±3 % se consideran empate. El roofline se calcula para Strix Halo a 228 GB/s y 44 TFLOP/s sostenidos a 85 W.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el checkpoint es Q4_K_M de un modelo de 4B, y la Radeon AI PRO R9700 objetivo tiene 32 GB. En Strix Halo se usa memoria unificada del APU.
- GPUs soportadas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB). No se menciona soporte para GPUs NVIDIA ni para otras Radeon.
- GPU de consumo: no se indica compatibilidad con GPUs de consumo convencionales; el paquete está orientado a las dos plataformas AMD citadas.
- Despliegue: `hrx-loom[hf]==0.3.0` con `loom-fetch` para descargar el paquete y `loom-serve` para servirlo; opciones `--device=amdgpu://?completion_spin_ns=4294967295` y `--pool_backing=fixed`.
- Throughput medido: 88,8 tok/s de decode en contexto corto y 3.833,8 tok/s de prefill a 1k en Strix Halo; 203,3 tok/s de decode en contexto corto en R9700.
- Latencia: no se publican cifras de latencia por petición (time to first token); solo tok/s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| granite-vision-5.0-4b (este paquete Loom) | 4B | 64k en la config de prueba | MIT | Hugging Face, formato Loom/GGUF | Optimizado para Strix Halo y R9700 con runtime Loom |
| granite-vision-5.0-4b-GGUF (modelo base del paquete) | 4B | no disponible | MIT | Hugging Face, GGUF | Mismo checkpoint sin empaquetar; ejecutable con llama.cpp y otros runtimes GGUF |
| llama.cpp ROCm / Vulkan sobre el mismo GGUF | 4B | 64k (ROCm) / 36.864 (Vulkan) en las pruebas | MIT (runtime) | Código abierto | Referencia de rendimiento: Loom le supera entre 6 % y 85 % según la métrica en Strix Halo |

No se dispone de datos de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) ni de comparaciones con otros modelos visión-lenguaje de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- La información disponible no incluye datos de benchmarks de calidad del modelo, solo métricas de throughput. No hay evidencia publicada aquí sobre su precisión en tareas concretas.
- El paquete está atado a hardware AMD específico (gfx1151 y gfx1201) y al runtime hrx-loom 0.3.0; no es un artefacto portable a otras plataformas sin adaptación.
- Las comparativas de rendimiento se midieron en jobs distintos para Loom y llama.cpp (fechas y ejecuciones diferentes), con la advertencia de la propia model card de que los runners varían entre sesiones.
- No se documentan sesgos, comportamiento multilingüe ni tasas de alucinación del modelo base.
- La licencia es MIT, lo que permite uso comercial, pero conviene verificar las condiciones del modelo Granite Vision original de IBM por si el empaquetado añade restricciones adicionales.
- El número de descargas (75) y de likes (0) es muy bajo, lo que sugiere poca validación por parte de la comunidad.
- Los resultados de búsqueda web obtenidos no están relacionados con este modelo (corresponden a la herramienta de grabación de vídeo Loom y a una marca de ropa), por lo que no aportan información adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loom-fun/ibm-granite-granite-vision-5.0-4b-loom
- Modelo base GGUF: https://huggingface.co/loom-fun/granite-vision-5.0-4b-GGUF
- Repositorio del runtime Loom: https://github.com/ROCm/hrx-system
- Workflow loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Ejecución de medición de Loom (DevLab Dispatch): https://github.com/loom-fun/loom-skills/actions/runs/46807247177
- Ejecución de medición de llama.cpp ROCm: https://github.com/loom-fun/loom-skills/actions/runs/46641923985/job/142623115769
- Ejecución de medición de llama.cpp Vulkan: https://github.com/loom-fun/loom-skills/actions/runs/46641923985/job/142623115846
