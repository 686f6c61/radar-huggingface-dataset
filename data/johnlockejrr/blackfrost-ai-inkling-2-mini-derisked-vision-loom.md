# johnlockejrr/Blackfrost-AI-Inkling-2-Mini-Derisked-vision-loom

## Resumen

Blackfrost-AI-Inkling-2-Mini-Derisked-vision-loom es un paquete de inferencia multimodal publicado por el usuario johnlockejrr en Hugging Face. No se trata de un modelo entrenado desde cero, sino de una redistribución empaquetada del GGUF de texto `Blackfrost-AI-Inkling-2-Mini-Derisked-GGUF` (cuantización UD-Q4_K_XL) junto con el proyector multimodal `mmproj-F16.gguf`, adaptado para el runtime propietario hrx-loom 0.3.0 sobre hardware AMD Strix Halo (APU con GPU integrada Radeon). El paquete habilita entrada de imagen además de texto mediante la ruta de visión inkling2v.

El interés del artefacto es fundamentalmente de infraestructura: demuestra un pipeline de decodificación especulativa (tag `speculative-decoding`, `dflash`) y servicio local (`loom-serve`) con backend `amdgpu://`, pensado para ejecutar un modelo multimodal cuantizado en una APU AMD sin GPU discreta. El repositorio tiene un tamaño declarado de 0.0 GB, lo que sugiere que los pesos reales se resuelven vía `loom-fetch` desde los orígenes del paquete y no se almacenan íntegramente en el repo.

La relevancia es acotada: 631 descargas y 1 like en el momento de la consulta, licencia Apache 2.0 y una model card centrada en instrucciones de despliegue más que en resultados de evaluación. No se publican parámetros totales, longitud de contexto ni benchmarks, por lo que las especificaciones cuantitativas deben tratarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base de texto tipo transformer con proyector multimodal ViT CLS; detalles del backbone no publicados) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | UD-Q4_K_XL (pesos de texto, GGUF); proyector multimodal en F16 (`mmproj-F16.gguf`) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (texto y mmproj), empaquetado para runtime Loom (`model.json`) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura del backbone de texto: se sabe que el paquete se construye sobre un GGUF cuantizado en UD-Q4_K_XL y que la ruta de visión emplea un codificador ViT con agregación CLS, alineamiento por padding y fusión de parches 2×2 en la capa externa, compatible con la permutación `build_patch_merge_permute` de llama.cpp, seguida de un proyector GELU-ERF. El chat utiliza bloques por parte `<|content_image|>` propios de Inkling, con inyección de esfuerzo de razonamiento (*thinking-effort*).

No se publican datos sobre volumen de entrenamiento, composición del dataset, ni si hubo RLHF, DPO u otras fases de alineamiento. Tampoco se detalla el mecanismo de decodificación especulativa más allá de las etiquetas `speculative-decoding` y `dflash`, ni qué drafter se utiliza (la model card indica que el drafter proviene de los orígenes del paquete). El sufijo "Derisked" del modelo base sugiere una variante con ajustes de mitigación de riesgos, pero no se documenta en qué consisten.

## Capacidades

- Generación de texto conversacional vía API compatible con OpenAI (`POST /v1/chat/completions`).
- Entrada multimodal de imagen: acepta partes `image_url` en el formato de chat de OpenAI.
- Razonamiento con esfuerzo configurable mediante `chat_template_kwargs.reasoning_effort` (valor `"none"` para respuestas cortas).
- Decodificación especulativa para acelerar la generación en el runtime Loom.
- Ejecución en GPU AMD vía backend `amdgpu://` con `completion_spin_ns` configurable.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas explícitamente.
- Cobertura multilingüe: no disponible.

## Casos de uso

- Asistente conversacional local con imágenes en estaciones de trabajo AMD Strix Halo: el paquete permite servir un endpoint compatible con OpenAI que acepta texto e imágenes, adecuado para prototipos de asistencia técnica donde el usuario adjunta capturas de pantalla.
- Análisis de documentación técnica escaneada: gracias a la ruta de visión (ViT con fusión de parches 2×2) se pueden enviar diagramas o esquemas y solicitar explicaciones, siempre que la resolución de entrada sea compatible con el preprocesado pad-align.
- Despliegue en hardware sin GPU discreta: al ejecutarse sobre `amdgpu://` en una APU, permite montar un servicio de inferencia multimodal en equipos compactos o de bajo consumo, con un único servidor ligado a GPU por máquina.
- Evaluación de pipelines de decodificación especulativa: el paquete sirve como banco de pruebas para medir el impacto de `dflash` y del drafter asociado en latencia y throughput sobre Strix Halo.
- Integración en herramientas de desarrollo con API OpenAI: al exponer `/v1/chat/completions`, puede conectarse a clientes existentes (SDKs de OpenAI, interfaces de chat) sin adaptadores adicionales, útil para entornos de test internos.
- Respuestas rápidas de bajo coste computacional: con `reasoning_effort: "none"` se obtienen contestaciones breves, apropiadas para clasificación o extracción de información simple sobre texto e imágenes.
- Experimentación con cuantización UD-Q4_K_XL: permite comparar calidad frente a otras cuantizaciones del mismo modelo base en tareas multimodales, dentro de un entorno controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repo es de 0.0 GB y los pesos se resuelven vía `loom-fetch`, por lo que no puede calcularse a partir de los metadatos. Al ser una cuantización Q4_K_XL, el consumo será proporcional al número de parámetros del modelo base, que no se declara.
- GPU objetivo: AMD Strix Halo (APU con GPU Radeon integrada), mediante backend `amdgpu://`. No se documenta compatibilidad con NVIDIA, ROCm en GPU discretas ni CPU.
- GPU de consumo: no se confirma compatibilidad con RTX 4090, A100 ni H100; el paquete está diseñado específicamente para el runtime Loom sobre AMD.
- Despliegue: `pipx install "hrx-loom[hf]>=0.3.0"`, `loom-fetch huggingface:johnlockejrr/Blackfrost-AI-Inkling-2-Mini-Derisked-vision-loom` y `loom-serve --model=./model.json --device=amdgpu://?completion_spin_ns=4294967295 --pool_backing=fixed`. No se mencionan vLLM, llama.cpp, Ollama ni TGI como alternativas soportadas para este paquete concreto.
- Restricción operativa: ejecutar un único servidor ligado a GPU en Strix Halo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (multimodal cuantizado para APU AMD) ni datos de rendimiento que permitan una comparación rigurosa. El propio modelo base (`Blackfrost-AI-Inkling-2-Mini-Derisked-GGUF`) sería el referente inmediato, pero no se aportan sus especificaciones.

## Limitaciones y advertencias

- Ausencia total de datos de evaluación: sin benchmarks, sin parámetros declarados y sin longitud de contexto, no es posible estimar la calidad del modelo frente a alternativas.
- Idiomas no declarados: no puede confirmarse el soporte de castellano ni de otros idiomas distintos del que use el modelo base.
- Dependencia de un runtime propietario: requiere hrx-loom 0.3.0 o superior y el backend `amdgpu://`; no es portable a ecosistemas estándar como vLLM u Ollama sin trabajo adicional.
- Hardware muy específico: orientado a Strix Halo; no hay garantías de funcionamiento en otras GPU AMD, NVIDIA o CPU.
- Riesgo de alucinación: inherente a los modelos generativos; no se documentan mitigaciones específicas más allá del sufijo "Derisked" del modelo base, cuyo alcance se desconoce.
- Sesgos: no documentados.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe verificar las obligaciones de atribución y las licencias del modelo base y del proyector multimodal originales.
- Repositorio de bajo mantenimiento: 1 like y 631 descargas; la card incluye una solicitud de donaciones, lo que sugiere un proyecto personal sin garantías de soporte continuado.
- El tamaño del repo (0.0 GB) implica que la descarga real de pesos ocurre en tiempo de despliegue; conviene validar la disponibilidad de los orígenes del paquete antes de integrarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/johnlockejrr/Blackfrost-AI-Inkling-2-Mini-Derisked-vision-loom
- Modelo base GGUF: https://huggingface.co/johnlockejrr/Blackfrost-AI-Inkling-2-Mini-Derisked-GGUF
- Ko-fi del autor: https://ko-fi.com/johnlockejrr
