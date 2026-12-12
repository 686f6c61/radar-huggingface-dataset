# loom-fun-staging/unsloth-gemma-4-E4B-it-loom

## Resumen

`loom-fun-staging/unsloth-gemma-4-E4B-it-loom` es un paquete de despliegue para el ecosistema Loom de AMD, no un modelo entrenado desde cero. Contiene los programas `.loom` y una tarjeta `model.json` que permiten servir el checkpoint GGUF sin modificar `unsloth/gemma-4-E4B-it-GGUF`, concretamente el fichero `gemma-4-E4B-it-Q4_K_M.gguf`, sobre las GPU AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y Radeon AI PRO R9700 (gfx1201, 32 GB). El paquete se genero con el flujo `loom-skills` y se publica bajo licencia MIT.

El modelo subyacente, Gemma 4 E4B IT, es un modelo multimodal de Google con variante "E4B" (efectiva de 4B parametros, segun la nomenclatura de la familia Gemma) en version instruction-tuned, orientado a tareas de imagen-texto a texto y conversacion. El interes de este repositorio no reside en los pesos, sino en la capa de servicio: Loom incluye decodificacion especulativa con un modelo asistente (`gemma-4-E4B-it-assistant.Q8_0.gguf`) y ajustes de memoria (`pool_backing=fixed`, `parameter_mode=preload`) optimizados para el hardware AMD objetivo.

La relevancia es practica: ofrece una alternativa a llama.cpp en GPUs AMD con ROCm, con mediciones comparativas publicadas en la propia model card. En Strix Halo, Loom alcanza 91,8 tok/s de decodificacion en prompt corto frente a 75,4 de llama.cpp ROCm (+20 %) y 220,8 tok/s agregados con 4 flujos frente a 163,8 (+27 %), aunque el prefill se queda en torno al 49-54 % del limite roofline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (imagen-texto a texto); pesos base Gemma 4 E4B IT |
| Parametros totales | no disponible (variante E4B, ~4B efectivos segun nomenclatura Gemma) |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens en la configuracion de servicio de llama.cpp (`-c 65536`); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | Q4_K_M (pesos principales); Q8_0 (modelo asistente de decodificacion especulativa) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo: empaqueta el GGUF Q4_K_M de `unsloth/gemma-4-E4B-it-GGUF` junto con programas Loom y metadatos de despliegue. La arquitectura efectiva es la del checkpoint Gemma 4 E4B IT de Google, un transformer multimodal con entrada de imagen y texto, en variante instruction-tuned. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

La innovacion tecnica esta en la capa de inferencia. Loom incorpora decodificacion especulativa con un modelo asistente separado (profundidad de borrador 3), espera activa de finalizacion en GPU (`completion_spin_ns=4294967295`) y una politica de memoria con pool fijo y precarga de parametros. El paquete esta afinado para gfx1151 y gfx1201, con soporte de vision y pipeline `image-text-to-text`.

## Capacidades

- Generacion de texto conversacional multi-turno en formato chat (endpoint compatible con `/v1/chat/completions`).
- Entrada multimodal imagen-texto: el pipeline declarado es `image-text-to-text`.
- Modo de razonamiento opcional, controlable mediante `chat_template_kwargs` (`enable_thinking`); la model card lo muestra desactivado por defecto.
- Decodificacion especulativa integrada para reducir latencia en generacion token a token.
- Servicio concurrente: soporta multiples flujos en paralelo (medido con 4 streams).
- Contexto largo en servicio: hasta 65.536 tokens en la configuracion de referencia.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponible en la informacion proporcionada.
- Cobertura multilingue: no disponible.

## Casos de uso

- Asistente conversacional local en estacion de trabajo AMD: servir el paquete con `loom-serve` en una Radeon AI PRO R9700 o Strix Halo permite un chatbot con contexto de hasta 65k tokens sin salir del equipo, util para entornos con requisitos de privacidad.
- Analisis de documentos largos con imagenes: el pipeline `image-text-to-text` y la ventana de 65k permiten procesar informes con figuras y tablas, resumirlos o extraer datos estructurados en una sola pasada.
- Procesamiento por lotes de capturas y diagramas: clasificacion o descripcion automatica de imagenes tecnicas en pipelines internos, con el modelo servido por HTTP y consumido desde scripts.
- Prototipado de aplicaciones de vision-lenguaje: al ser un paquete reproducible con comandos fijos, sirve para validar prompts y plantillas de chat antes de escalar a hardware mayor.
- Evaluacion comparativa de motores de inferencia en AMD: el repositorio incluye metodologia y cifras frente a llama.cpp ROCm y Vulkan, lo que lo convierte en banco de pruebas para decidir el stack de servicio en GPUs Radeon.
- Servicio multiusuario ligero: con 4 flujos concurrentes y 220,8 tok/s agregados en Strix Halo, es viable para un equipo pequeno que consulte el modelo de forma simultanea.
- Inferencia con razonamiento controlado: activando o desactivando `enable_thinking` por peticion, se puede usar el modo de razonamiento solo en consultas complejas y ahorrar latencia en el resto.

## Benchmarks y rendimiento

Mediciones publicadas en la model card para Strix Halo (gfx1151), mediana de 3 sesiones (4 flujos: mediana de 2), mismo GGUF y mismos prompts:

| Metrica | llama.cpp ROCm | Loom | Margen | Roofline | Loom % roofline | llama.cpp Vulkan |
|---|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 75,4 | 91,8 | +20 % | 75,4 | 122 % | 76,3 |
| Decode tok/s, contexto 2k | 79,7 | 95,5 | +20 % | 73,1 | 131 % | 76,9 |
| Decode tok/s, contexto 32k | 55,6 | 58,9 | +6 % | 57,3 | 103 % | 45,9 |
| Prefill tok/s, documento 1k | 2402,8 | 2601,9 | +8 % | 5305,0 | 49 % | 2200,3 |
| Prefill tok/s, documento 2k | 2547,1 | 2781,8 | +9 % | 5266,2 | 53 % | 2429,6 |
| Prefill tok/s, documento 8k | 2523,2 | 2723,5 | +8 % | 5057,0 | 54 % | 2495,7 |
| Prefill tok/s, documento 16k | 2302,6 | 2442,5 | +6 % | 4802,6 | 51 % | 2286,6 |
| Prefill tok/s, documento 32k | 1912,0 | 2065,9 | +8 % | 4363,6 | 47 % | 1875,1 |
| 4 flujos, decode agregado tok/s | 163,8 | 220,8 | +27 % | 292,7 | 75 % | 173,7 |
| Decodificacion especulativa, tokens aceptados | — | — | — | n/a | n/a | n/a |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las cifras anteriores miden rendimiento de inferencia, no capacidad del modelo. Las filas marcadas con ‡ superan el 100 % del roofline segun la propia model card, lo que sugiere que el calculo de roofline es conservador o que la decodificacion especulativa altera la comparacion.

## Requisitos de hardware

- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB de VRAM).
- VRAM estimada: no disponible de forma explicita; el checkpoint Q4_K_M de un modelo de ~4B parametros mas el asistente Q8_0 y un contexto de 65k requieren varios GB, y la R9700 de 32 GB queda holgada.
- GPU consumer: no se documenta soporte para RTX 4090 ni otras GPU NVIDIA; el paquete esta orientado a ROCm en AMD.
- Despliegue: `hrx-loom[hf]==0.3.0` con los comandos `loom-fetch` y `loom-serve`; no se mencionan vLLM, TGI, Ollama ni llama.cpp como opciones de este paquete (llama.cpp aparece solo como referencia comparativa).
- Ajustes recomendados: `--pool_backing=fixed`, `--parameter_mode=preload` y `completion_spin_ns=4294967295` para espera activa.
- Throughput medido en Strix Halo: 91,8 tok/s en decodificacion corta, 58,9 tok/s a 32k de contexto y 2601,9 tok/s de prefill con documento de 1k.
- Latencia: no se publican cifras de tiempo hasta el primer token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento de inferencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-4-E4B-it Q4_K_M via Loom (este paquete) | ~4B efectivos (E4B) | 65.536 en servicio | 91,8 tok/s decode, 2601,9 tok/s prefill (Strix Halo) | MIT | Hugging Face, paquete `.loom` |
| gemma-4-E4B-it Q4_K_M via llama.cpp ROCm b1374 | ~4B efectivos (E4B) | 65.536 en la comparacion | 75,4 tok/s decode, 2402,8 tok/s prefill (Strix Halo) | MIT (pesos) | llama.cpp |
| gemma-4-E4B-it Q4_K_M via llama.cpp Vulkan b12211 | ~4B efectivos (E4B) | 65.536 en la comparacion | 76,3 tok/s decode, 2200,3 tok/s prefill (Strix Halo) | MIT (pesos) | llama.cpp |
| Modelo asistente gemma-4-E4B-it-assistant Q8_0 | no disponible | n/a | Solo borrador especulativo | no disponible | Hugging Face (AtomicChat) |

La comparativa de calidad frente a otros modelos de tamano similar no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes, y el nombre incluye "staging": es un paquete en fase de pruebas, no una version estable de produccion.
- El tamano del repo aparece como 0.0 GB, lo que sugiere que los pesos no estan materializados en el repositorio y se obtienen al ejecutar `loom-fetch`; conviene verificar la integridad de la descarga.
- Dependencia de hardware muy concreta (gfx1151 y gfx1201); no hay evidencia de funcionamiento en otras GPU AMD ni en NVIDIA.
- El rendimiento medido corresponde a una unica configuracion de runner y a fechas distintas para Loom y llama.cpp (30-11-2026 frente a 13-11-2026), con trabajos separados; la propia model card advierte de que no se re-midio llama.cpp para este paquete.
- Las cifras de decodificacion superan el 100 % del roofline declarado, lo que indica que la comparacion con el limite teorico debe tomarse con cautela.
- No hay datos publicados sobre sesgos, tasa de alucinacion ni calidad multilingue del modelo base en la informacion disponible.
- El modo de razonamiento esta desactivado por defecto en el ejemplo de la model card; activarlo cambia el consumo de tokens y la latencia.
- La licencia MIT del paquete no sustituye a las condiciones de uso de los pesos originales de Gemma; conviene revisar los terminos de Google antes de un uso comercial.
- Los resultados de busqueda web recibidos corresponden a Loom (la herramienta de grabacion de video) y a la marca de ropa Loom, no al ecosistema AMD Loom; no aportan informacion adicional sobre este modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-fun-staging/unsloth-gemma-4-E4B-it-loom
- Modelo base GGUF: https://huggingface.co/unsloth/gemma-4-E4B-it-GGUF
- Repositorio Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Ejecucion de referencia llama.cpp (DevLab Dispatch): https://github.com/loom-fun/loom-skills/actions/runs/43376548212/job/131724300426
- Ejecucion de referencia Loom (DevLab Dispatch): https://github.com/loom-fun/loom-skills/actions/runs/46486503611
- Modelo asistente de decodificacion especulativa: AtomicChat/gemma-4-E4B-it-assistant-GGUF (referenciado en la model card)
