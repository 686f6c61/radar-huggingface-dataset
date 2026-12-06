# loom-fun/unsloth-Qwen3.5-35B-A3B-loom

## Resumen

El paquete `loom-fun/unsloth-Qwen3.5-35B-A3B-loom` es una distribución en formato Loom del checkpoint GGUF `unsloth/Qwen3.5-35B-A3B-GGUF` (concretamente la cuantización Q4_K_M), empaquetada por el autor `loom-fun` para su ejecución en GPUs AMD mediante el runtime `loom-serve` del ecosistema Loom. No se trata de un modelo nuevo ni de un fine-tune: los pesos son los del checkpoint de Unsloth sin modificar, y lo que aporta el paquete es un conjunto de programas `.loom` y una tarjeta `model.json` con presets de memoria y comandos de servicio optimizados para hardware AMD concreto.

El modelo base es Qwen3.5-35B-A3B, un modelo de la familia Qwen con arquitectura de mezcla de expertos (35 000 millones de parámetros totales y aproximadamente 3 000 millones activos por token, según la nomenclatura A3B), con capacidades multimodales de imagen a texto y una ventana de contexto nativa de 262 144 tokens. El paquete Loom está orientado a dos plataformas: el SoC AMD Ryzen AI Max+ 395 «Strix Halo» (gfx1151) y la GPU AMD Radeon AI PRO R9700 (gfx1201, 32 GB).

La relevancia de este paquete es de infraestructura: demuestra que un modelo MoE multimodal de 35B puede servirse en hardware AMD de consumo o de estación de trabajo con decodificación especulativa (DFlash) y alcanzar velocidades de decodificación superiores a las de llama.cpp en las mismas condiciones de medición. La licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE); multimodal imagen-texto (pipeline image-text-to-text) |
| Parametros totales | 35 000 millones (según nomenclatura del modelo, 35B) |
| Parametros activos | aproximadamente 3 000 millones (nomenclatura A3B) |
| Longitud de contexto | 262 144 tokens nativos; el preset para R9700 sirve hasta 56 320 tokens por petición |
| Tipos de cuantizacion | Q4_K_M (GGUF); el paquete distribuye esta cuantización |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Qwen3.5-35B-A3B-Q4_K_M.gguf), empaquetado como programa Loom (`.loom` + `model.json`) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-35B-A3B emplea una arquitectura transformer con mezcla de expertos: 35 000 millones de parámetros totales con aproximadamente 3 000 millones activos por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamaño. El pipeline declarado es image-text-to-text, por lo que el modelo procesa entradas de imagen y texto. La ventana de contexto nativa es de 262 144 tokens.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron etapas de RLHF o DPO. Tampoco se documentan innovaciones de atención específicas del modelo base. La innovación técnica documentada en este paquete es de despliegue: integración de decodificación especulativa mediante el draft model DFlash (`Anbeeld/Qwen3.5-35B-A3B-DFlash-GGUF`, cuantización Q4_K_M), con profundidad de borrador 3 en Loom y 7 en llama.cpp, y una tasa de aceptación de tokens redactados del 71 % medida en Strix Halo. El runtime Loom usa espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`) y reserva fija del pool de memoria (`--pool_backing=fixed`).

## Capacidades

- Generación de texto y razonamiento multi-turno con contexto nativo de 262 144 tokens.
- Procesamiento de imagen y texto (pipeline image-text-to-text).
- Modo de pensamiento opcional, controlable mediante el parámetro `enable_thinking` de la plantilla de chat; el ejemplo del autor lo desactiva por defecto.
- Decodificación especulativa con el draft model DFlash, integrada en el preset del paquete.
- Servicio compatible con la API de chat completions de OpenAI (`/v1/chat/completions`).
- Ejecución multistream: el preset admite 4 peticiones en paralelo con decodificación agregada.
- Soporte de tool calling y de agentes multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Servicio local de chat multimodal en estación de trabajo AMD: el paquete permite servir el modelo Q4_K_M en una Radeon AI PRO R9700 de 32 GB con hasta 56 320 tokens por petición, adecuado para asistentes que combinan imagen y texto sin depender de la nube.
- Procesamiento de documentos largos en Strix Halo: con contexto nativo de 262 144 tokens y velocidades de prefill medidas de 2 424 a 3 132 tokens/s para documentos de 1k a 32k tokens, el modelo puede resumir o extraer información de documentos extensos en un SoC integrado.
- Atención al cliente automatizada multi-turno: la ventana de contexto amplia y la API compatible con OpenAI permiten gestionar conversaciones largas con historial acumulado; el modo de pensamiento puede desactivarse para reducir latencia en respuestas simples.
- Procesamiento por lotes con 4 flujos concurrentes: el preset admite 4 peticiones simultáneas con 175,4 tokens/s agregados en Strix Halo, útil para clasificación o generación de contenido en paralelo.
- Evaluación de modelos MoE en hardware AMD: el paquete sirve como referencia reproducible para comparar Loom frente a llama.cpp ROCm y Vulkan con el mismo GGUF y los mismos prompts.
- Prototipado de aplicaciones con entrada de imagen: al ser un modelo image-text-to-text, permite construir demos de descripción de imágenes, extracción de datos de capturas o asistencia visual sin infraestructura GPU dedicada de gran escala.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia MIT del paquete facilita la integración en productos comerciales, sujeta a las condiciones del modelo base.

## Benchmarks y rendimiento

Rendimiento medido en AMD Ryzen AI Max+ 395 «Strix Halo» (gfx1151), Loom frente al mejor de llama.cpp ROCm b1374 y llama.cpp Vulkan b12211, mismo GGUF y mismos prompts:

| Métrica | Loom | Margen vs mejor llama.cpp | % de roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 100,2 | +89 % | 86 % |
| Decode tok/s, contexto 2k | 84,6 | +60 % | 73 % |
| Decode tok/s, contexto 32k | 56,8 | +27 % | 81 % |
| Prefill tok/s, documento 1k | 2 561,4 | +102 % | 29 % |
| Prefill tok/s, documento 2k | 2 759,2 | +103 % | 32 % |
| Prefill tok/s, documento 8k | 3 131,8 | +129 % | 40 % |
| Prefill tok/s, documento 16k | 2 781,9 | +121 % | 39 % |
| Prefill tok/s, documento 32k | 2 424,5 | +126 % | 41 % |
| 4 flujos, decode agregado tok/s | 175,4 | +38 % | 51 % |
| Decodificación especulativa, tokens aceptados | 71 % | n/a | n/a |

Metodología: mediana de 3 sesiones (4 flujos: mediana de 2); llama.cpp medido el 2026-11-13 y Loom el 2026-12-02 en runners DevLab Dispatch del mismo tipo pero en jobs distintos; sin barrido de ajuste en ninguno de los dos motores. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint Q4_K_M de un MoE de 35B ocupa aproximadamente 20-22 GB en pesos; el preset del paquete reserva un pool de memoria fijo que en la R9700 de 32 GB deja espacio para hasta 56 320 tokens de contexto por petición.
- GPU soportadas explícitamente: AMD Ryzen AI Max+ 395 «Strix Halo» (gfx1151, memoria unificada) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB).
- GPU de consumo: no se documenta soporte para GPUs de consumo NVIDIA o AMD distintas de las dos plataformas indicadas; la información disponible no permite confirmarlo.
- Despliegue: `loom-serve` del paquete `hrx-loom[hf]==0.3.0`, o Lemonade mediante `lemonade pull loom-fun/unsloth-Qwen3.5-35B-A3B-loom`. El paquete está pensado para el runtime Loom; no se documenta su uso con vLLM, llama.cpp, Ollama o TGI.
- Throughput medido: 100,2 tokens/s de decodificación en prompt corto y 56,8 tokens/s con 32k de contexto en Strix Halo; 2 424-3 132 tokens/s de prefill según longitud del documento.
- Flags relevantes: `completion_spin_ns=4294967295` (espera activa de GPU, consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva el pool por adelantado).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| Qwen3.5-35B-A3B (este paquete, Loom) | 35B totales, ~3B activos | 262 144 nativos; 56 320 por petición en R9700 | MIT | GGUF Q4_K_M empaquetado para loom-serve | Decodificación especulativa DFlash integrada; objetivo AMD Strix Halo y R9700 |
| unsloth/Qwen3.5-35B-A3B-GGUF | 35B totales, ~3B activos | 262 144 | no disponible | GGUF | Checkpoint base sin modificar; sirve con llama.cpp y otros runtimes GGUF |
| Anbeeld/Qwen3.5-35B-A3B-DFlash-GGUF | modelo borrador para decodificación especulativa | no disponible | no disponible | GGUF Q4_K_M | Draft model usado por ambos motores en las mediciones |

No se dispone en la información proporcionada de comparaciones con modelos de otras familias (por ejemplo, otros MoE de tamaño similar) ni de datos de calidad que permitan una comparación de rendimiento más allá del throughput.

## Limitaciones y advertencias

- El paquete no modifica los pesos: cualquier sesgo, riesgo de alucinación o limitación del modelo base Qwen3.5-35B-A3B se hereda íntegramente. No se documentan en la información disponible sesgos específicos.
- El contexto efectivo en producción depende del preset: en la R9700 el paquete sirve hasta 56 320 tokens por petición aunque el modelo soporte 262 144; solicitudes más largas requieren ajustar el pool de memoria.
- Soporte de hardware restringido a las dos plataformas AMD indicadas (gfx1151 y gfx1201); no se documenta funcionamiento en otras GPUs ni en CPU.
- Las mediciones de rendimiento comparan jobs ejecutados en fechas distintas (llama.cpp el 2026-11-13, Loom el 2026-12-02) en runners del mismo tipo pero no idénticos; el propio autor señala que los runners difieren entre sesiones y que no hubo barrido de ajuste en ninguno de los motores.
- La espera activa (`completion_spin_ns=4294967295`) consume CPU mientras hay trabajo de GPU en vuelo; en despliegues con CPU compartida puede afectar a otros procesos.
- La licencia MIT se declara a nivel de paquete; deben verificarse las condiciones del modelo base y del draft model DFlash antes de uso comercial.
- No se documentan idiomas soportados ni capacidades de tool calling o agentes; conviene validarlas contra la model card del modelo base antes de diseñar pipelines que dependan de ellas.
- El paquete tiene 111 descargas y 1 like en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Hugging Face del paquete: https://huggingface.co/loom-fun/unsloth-Qwen3.5-35B-A3B-loom
- Modelo base GGUF: https://huggingface.co/unsloth/Qwen3.5-35B-A3B-GGUF
- Draft model DFlash: https://huggingface.co/Anbeeld/Qwen3.5-35B-A3B-DFlash-GGUF
- Repositorio del runtime Loom: https://github.com/ROCm/hrx-system
- Workflow loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentación de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de medición de Loom (DevLab Dispatch): https://github.com/loom-fun/loom-skills/actions/runs/46794097072
- Run de medición de llama.cpp (DevLab Dispatch): https://github.com/loom-fun/loom-skills/actions/runs/43376548212/job/131724300587
