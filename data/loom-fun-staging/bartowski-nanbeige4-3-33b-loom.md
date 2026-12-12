# loom-fun-staging/bartowski-Nanbeige4.3-33B-loom

## Resumen

El repositorio `loom-fun-staging/bartowski-Nanbeige4.3-33B-loom` no es un modelo entrenado desde cero, sino un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) que empaqueta el checkpoint GGUF sin modificar `Nanbeige_Nanbeige4.3-33B-Q4_K_M.gguf`, publicado originalmente por bartowski. El modelo subyacente es Nanbeige 4.3 de 33B de parámetros, del que esta ficha solo puede describir lo que la model card del paquete documenta de forma explícita.

El interés del paquete es de infraestructura, no de modelado: proporciona presets listos para servir el GGUF en las GPU AMD Ryzen AI Max+ 395 «Strix Halo» (gfx1151) y Radeon AI PRO R9700 (gfx1201, 32 GB) mediante el runtime `hrx-loom` 0.3.0, generado con el flujo `loom-skills`. La model card incluye además una comparativa medida frente a llama.cpp ROCm y Vulkan en Strix Halo.

La licencia declarada es MIT. No hay información publicada en este repositorio sobre arquitectura interna, datos de entrenamiento, idiomas o benchmarks de calidad del modelo Nanbeige 4.3; todos esos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Nanbeige 4.3, 33B; el paquete solo distribuye pesos GGUF) |
| Parametros totales | 33B (según el nombre del checkpoint) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (los presets de servicio usan `-c 65536` en llama.cpp ROCm y 36864/147456 en Vulkan, pero no se documenta el contexto nativo del modelo) |
| Tipos de cuantizacion | Q4_K_M (único incluido en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programas `.loom` + `model.json` para el runtime Loom) |
| Modelo base | bartowski/Nanbeige_Nanbeige4.3-33B-GGUF |
| Runtime | hrx-loom 0.3.0 (`pipx install "hrx-loom[hf]==0.3.0"`) |
| Hardware objetivo | AMD Ryzen AI Max+ 395 «Strix Halo» (gfx1151); AMD Radeon AI PRO R9700 (gfx1201, 32 GB) |
| Fecha de publicación | 2026-12-01 |

## Arquitectura y entrenamiento

No disponible. La model card de este repositorio no describe la arquitectura del modelo Nanbeige 4.3 (transformer, MoE, híbrida u otra), ni el número de tokens de entrenamiento, la composición del dataset o si hubo fases de RLHF/DPO. El paquete se limita a reempaquetar el GGUF Q4_K_M publicado por bartowski sin modificarlo.

La única información técnica relevante es la del runtime de servicio: Loom ejecuta el GGUF con espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`) y reserva de memoria fija (`--pool_backing=fixed`). La model card indica que no hay cabeza MTP en el GGUF ni drafter publicado para este modelo exacto, por lo que la decodificación especulativa no está disponible en ninguno de los dos motores comparados.

## Capacidades

- Generación de texto conversacional mediante una API compatible con OpenAI (`/v1/chat/completions`).
- Modo de razonamiento opcional controlado por la plantilla de chat (`chat_template_kwargs: {"enable_thinking": false}`); la model card menciona etiquetas think, pero no detalla su comportamiento.
- Servicio multi-stream: la comparativa mide 4 peticiones concurrentes con decodificación agregada, lo que indica soporte de procesamiento concurrente en el runtime.
- Soporte de prompts largos: se miden prefills de documentos de 1k, 2k, 8k, 16k y 32k tokens.
- Tool calling, function calling, agentes, visión, audio y capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Despliegue local en Strix Halo: usar el preset `chat` con `loom-fetch` y `loom-serve` para levantar un endpoint compatible con OpenAI en `127.0.0.1:8080` sobre una APU Ryzen AI Max+ 395, sin depender de CUDA ni de servicios en la nube.
- Inferencia en estación de trabajo con R9700: el preset `chat-r9700` está dimensionado para la Radeon AI PRO R9700 de 32 GB, adecuado para prototipos de asistentes conversacionales en una sola GPU de consumo profesional.
- Procesamiento de documentos largos: con prefills medidos de hasta 32k tokens a 270 tok/s en Strix Halo, el paquete sirve para resumir o extraer información de documentos extensos en local.
- Evaluación comparativa de runtimes AMD: la model card incluye una metodología reproducible (mismos prompts, mismo GGUF, medianas de 3 sesiones) útil para medir Loom frente a llama.cpp ROCm y Vulkan en hardware propio.
- Servicio concurrente de baja escala: con 42,8 tok/s agregados en 4 streams en Strix Halo, es viable para equipos pequeños que necesiten un endpoint interno de chat.
- Base para fine-tuning o cuantizaciones adicionales: al tratarse de un GGUF Q4_K_M del modelo Nanbeige 4.3, puede usarse como referencia de calidad para comparar otras cuantizaciones del mismo checkpoint.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo incluye métricas de rendimiento del runtime en Strix Halo (gfx1151), comparando Loom con llama.cpp ROCm b1374 y llama.cpp Vulkan b12211:

| Métrica | llama.cpp (mejor backend) | Loom | Margen vs mejor llama.cpp | Roofline | Loom % roofline |
|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 10,7 (Vulkan) | 11,2 | +5 % | 10,7 | 105 % |
| Decode tok/s, contexto 2k | 10,4 (Vulkan) | 10,7 | +3 % | 10,5 | 102 % |
| Decode tok/s, contexto 32k | 7,8 (Vulkan) | 8,0 | +3 % | 8,0 | 100 % |
| Prefill tok/s, documento 1k | 322,6 (ROCm) | 431,9 | +34 % | 948,6 | 46 % |
| Prefill tok/s, documento 2k | 323,0 (ROCm) | 430,4 | +33 % | 937,4 | 46 % |
| Prefill tok/s, documento 8k | 287,6 (ROCm) | 413,2 | +44 % | 875,2 | 47 % |
| Prefill tok/s, documento 16k | 244,7 (ROCm) | 359,0 | +47 % | 804,1 | 45 % |
| Prefill tok/s, documento 32k | 186,2 (ROCm) | 270,3 | +45 % | 691,6 | 39 % |
| 4 streams, decode agregado | 38,9 (Vulkan) | 42,8 | +10 % | 41,9 | 102 % |
| Decodificación especulativa | n/a | n/a | n/a | n/a | n/a |

Notas metodológicas de la model card: valores medianos de 3 sesiones (2 en el caso de 4 streams); llama.cpp medido el 2026-11-13 y Loom el 2026-12-01, en runners del mismo tipo pero jobs distintos; sin barrido de tuning en ninguno de los dos motores; el roofline se estima con 216 GB/s de ancho de banda efectivo y los valores marcados con ‡ superan ese techo modelado. No hay mediciones publicadas para la R9700.

## Requisitos de hardware

- VRAM: no disponible de forma explícita; el checkpoint es Q4_K_M de un modelo de 33B, y el preset está dimensionado para la R9700 de 32 GB, lo que sugiere que el paquete completo cabe en 32 GB.
- GPU validadas: AMD Ryzen AI Max+ 395 «Strix Halo» (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB).
- GPU de consumo: no se documenta compatibilidad con GPUs NVIDIA ni con Radeon de gama de consumo distintas de la R9700.
- Despliegue: runtime propietario del ecosistema Loom (`hrx-loom[hf]==0.3.0`, comandos `loom-fetch` y `loom-serve`). El GGUF subyacente puede servirse también con llama.cpp ROCm o Vulkan, según la comparativa.
- Throughput medido en Strix Halo: 11,2 tok/s en decodificación de prompt corto, 8,0 tok/s a 32k de contexto, 431,9 tok/s de prefill en documento de 1k y 42,8 tok/s agregados con 4 streams.
- Latencia y throughput en R9700: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de otros modelos de 33B comparables en arquitectura, contexto o calidad. La única comparación documentada es de motores de inferencia (Loom frente a llama.cpp ROCm y Vulkan) sobre el mismo checkpoint, recogida en la sección de benchmarks.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el autor es `loom-fun-staging`, un espacio de staging; no hay evidencia de validación por terceros.
- No hay información sobre sesgos, calidad multilingüe ni tasa de alucinación del modelo Nanbeige 4.3 en esta model card.
- Solo se distribuye la cuantización Q4_K_M; no hay versiones Q5, Q6, Q8 ni FP16 en este paquete.
- La decodificación especulativa no está disponible (sin cabeza MTP en el GGUF ni drafter publicado para este modelo).
- Las métricas de rendimiento se midieron en runners de AMD DevLab con jobs distintos para cada motor y sin registrar el dispositivo concreto; los valores por encima del roofline modelado indican que la estimación de ancho de banda (216 GB/s) es aproximada.
- El endpoint de ejemplo se sirve en `127.0.0.1:8080` sin autenticación documentada; para producción habría que añadir una capa de seguridad.
- Aunque la licencia declarada es MIT, conviene verificar la licencia del checkpoint original de Nanbeige 4.3 antes de un uso comercial, ya que este paquete solo reempaqueta los pesos.

## Enlaces

- Repositorio del paquete: https://huggingface.co/loom-fun-staging/bartowski-Nanbeige4.3-33B-loom
- Checkpoint GGUF base: https://huggingface.co/bartowski/Nanbeige_Nanbeige4.3-33B-GGUF
- Runtime Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Ejecución de referencia llama.cpp: https://github.com/loom-fun/loom-skills/actions/runs/43376548212/job/131724300420
- Ejecución de referencia Loom: https://github.com/loom-fun/loom-skills/actions/runs/46561387630
