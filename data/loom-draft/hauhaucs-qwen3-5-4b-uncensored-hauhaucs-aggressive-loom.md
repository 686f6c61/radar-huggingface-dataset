# loom-draft/HauhauCS-Qwen3.5-4B-Uncensored-HauhauCS-Aggressive-loom

## Resumen

Este repositorio no contiene un modelo entrenado nuevo, sino un paquete de despliegue en formato Loom (`.loom` y `model.json`) generado por `loom-port` a partir del checkpoint GGUF `Qwen3.5-4B-Uncensored-HauhauCS-Aggressive-Q4_K_M.gguf`, que a su vez deriva del modelo base `HauhauCS/Qwen3.5-4B-Uncensored-HauhauCS-Aggressive`. El objetivo es servir ese GGUF cuantizado en Q4_K_M sobre GPU AMD con el runtime Loom (ROCm/hrx-system), ofreciendo una API compatible con OpenAI (`/v1/chat/completions`).

El paquete esta orientado a hardware AMD Strix Halo y se publica como borrador ("draft runtime"): los programas generados dependen de una revision concreta de `loom-port` (`85a695125d`) y de `hrx-system` (`cffb8e5e85`) que todavia no esta incluida en la version publicada `hrx-loom 0.3.0` ni en Lemonade, por lo que es necesario compilar `loom-serve` desde ese commit. Su relevancia radica en que documenta y mide el rendimiento de Loom frente a llama.cpp ROCm sobre el mismo GGUF y el mismo hardware, con mejoras de hasta el 57 % en prefill y ligeras ventajas en decodificacion.

El modelo subyacente es un Qwen3.5 de 4B parametros en una variante "uncensored" afinada por el autor HauhauCS. La informacion disponible sobre arquitectura, datos de entrenamiento y capacidades del modelo base es muy limitada en este repositorio, que se centra en el empaquetado y la inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5; familia transformer, detalle no especificado) |
| Parametros totales | 4B (segun el nombre del modelo base) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion (limite configurado en el preset de Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programas `.loom` y `model.json`) |

## Arquitectura y entrenamiento

No se proporciona informacion detallada sobre la arquitectura interna del modelo base Qwen3.5-4B ni sobre el proceso de entrenamiento o afinado realizado por HauhauCS. El nombre del checkpoint indica un ajuste "uncensored" y "aggressive" sobre Qwen3.5-4B, pero no se documentan en esta ficha el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas como RLHF o DPO.

La innovacion tecnica destacable de este repositorio no esta en el modelo, sino en el runtime: Loom compila y ejecuta el GGUF sobre GPU AMD (ROCm/hrx-system) con un preset propio, soporte de API OpenAI, pooling de memoria fijo (`--pool_backing=fixed`) y espera activa de finalizacion en GPU (`completion_spin_ns=4294967295`). El paquete se genera con `loom-port` sin intervencion de un LLM en el bucle. No se incluye cabeza MTP ni drafter especulativo para este modelo, por lo que la decodificacion especulativa no esta disponible.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion.
- Limite de salida de 4.096 tokens (preset `max_tokens`).
- Concurrencia de 1 peticion simultanea.
- Tool calling: no determinado en la model card.
- Razonamiento / thinking: no determinado en la model card.
- Entrada de imagen: no soportada por Loom (el modelo upstream si la soporta).
- Entrada/salida de audio: no determinado.
- Muestreo: no determinado.
- Decodificacion especulativa: no aplicable (sin MTP head ni drafter publicado para este modelo).

## Casos de uso

- Asistente conversacional local en equipos con GPU AMD Strix Halo: el paquete expone una API OpenAI y un preset listo para servir el GGUF Q4_K_M, lo que permite integrar un chatbot en aplicaciones locales sin depender de la nube.
- Procesamiento de documentos largos: con 40.960 tokens de contexto por peticion, el modelo puede resumir o responder preguntas sobre documentos extensos en una sola pasada, con un prefill medido de 2.766 tok/s en documentos de 1k y 1.376 tok/s en documentos de 32k.
- Prototipado de aplicaciones de IA en Linux con ROCm: el runtime Loom y la API compatible con OpenAI facilitan conectar clientes existentes (por ejemplo, librerias que hablan con `/v1/chat/completions`) sin reescribir el codigo.
- Evaluacion comparativa de motores de inferencia: el repositorio incluye metodologia y resultados de Loom frente a llama.cpp ROCm, util para decidir que motor desplegar en hardware AMD concreto.
- Generacion de texto creativo sin filtros: al tratarse de una variante "uncensored", puede emplearse en tareas donde se requiere menor rechazo de contenido, siempre que se cumplan las politicas de uso aplicables.
- Inferencia de baja latencia en un solo flujo: la decodificacion medida de 70,0 tok/s en prompt corto y 67,1 tok/s en contexto de 2k permite respuestas interactivas en tiempo real para un usuario.
- Integracion en pipelines internos de desarrollo: al soportar tool calling de forma no determinada, no se recomienda como base para agentes hasta validar esa capacidad.

## Benchmarks y rendimiento

Los datos disponibles comparan el runtime Loom frente a llama.cpp ROCm (`llamacpp-rocm/b1412`) sobre el mismo GGUF Q4_K_M en runners AMD DevLab Dispatch Strix Halo a 85 W. Valores medianos de 3 sesiones.

| Metrica | Loom (tok/s) | Margen vs mejor llama.cpp |
|---|---|---|
| Decodificacion, prompt corto | 70,0 | +3 % |
| Decodificacion, contexto 2k | 67,1 | +2 % |
| Decodificacion, contexto 32k | 50,4 | +1 % |
| Prefill, documento 1k | 2.766,5 | +57 % |
| Prefill, documento 2k | 2.801,6 | +51 % |
| Prefill, documento 8k | 2.577,2 | +36 % |
| Prefill, documento 16k | 2.012,4 | +16 % |
| Prefill, documento 32k | 1.376,5 | -9 % |
| 4 flujos, decodificacion agregada | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las puertas de correccion (`kernel_tests`, `golden`, `compare`) aparecen como "no evidence" o sin resultado en la model card.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; un GGUF Q4_K_M de 4B suele situarse en torno a 2,5-3 GB de pesos, pero no se documenta en el repositorio.
- GPU objetivo: AMD Strix Halo (medido en runners AMD DevLab Dispatch, modelo X2-LA03-S01-D01) con ROCm/hrx-system.
- Compatibilidad con GPU consumer: no confirmada fuera de Strix Halo; el paquete esta pensado para el stack ROCm de AMD.
- Despliegue: `lemonade pull` (segun la model card, aunque la propia card advierte de que Lemonade aun no puede servir estos programas) o `loom-serve` compilado desde el commit `85a695125d` de `loom-port`; `loom-fetch` para descargar el paquete desde Hugging Face.
- Latencia y throughput: decodificacion de 70,0 tok/s en prompt corto, 67,1 tok/s en 2k y 50,4 tok/s en 32k; prefill entre 1.376 y 2.801 tok/s segun longitud, medidos a 85 W.
- Concurrencia: 1 peticion simultanea en el preset publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| loom-draft/HauhauCS-Qwen3.5-4B-Uncensored-HauhauCS-Aggressive-loom | 4B (Q4_K_M) | 40.960 tokens (preset Loom) | MIT | Paquete Loom en Hugging Face, runtime en borrador |
| HauhauCS/Qwen3.5-4B-Uncensored-HauhauCS-Aggressive | 4B | no disponible | MIT (segun este repo) | Checkpoint GGUF upstream en Hugging Face |
| Qwen3.5-4B (modelo original) | 4B | no disponible | no disponible | no disponible en la informacion proporcionada |

No se dispone de datos de rendimiento de calidad para comparar con alternativas de la misma categoria; la unica comparativa cuantitativa disponible es de motor de inferencia (Loom frente a llama.cpp) sobre el mismo modelo y hardware.

## Limitaciones y advertencias

- Runtime en borrador: los programas `.loom` requieren una revision concreta de `loom-port` y `hrx-system`; `hrx-loom 0.3.0` publicado y Lemonade no pueden servirlos todavia.
- Estado de correccion sin evidencia: las puertas `kernel_tests`, `golden` y `compare` no muestran resultados, por lo que no hay garantia documentada de que la salida coincida token a token con la referencia de llama.cpp.
- Capacidades sin determinar: tool calling, razonamiento/thinking, audio y muestreo aparecen como "not determined"; no deben asumirse en produccion.
- Sin soporte de imagen en Loom, aunque el modelo upstream si lo tenga.
- Concurrencia limitada a 1 peticion simultanea en el preset publicado.
- Modelo "uncensored": el afinado reduce los rechazos de contenido, lo que implica mayor riesgo de generar respuestas inapropiadas o alucinaciones; requiere filtros y politicas de uso en produccion.
- Idiomas soportados no documentados en este repositorio.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia MIT declarada en el paquete; conviene verificar la licencia del modelo base Qwen3.5 y del checkpoint de HauhauCS antes de uso comercial.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/HauhauCS-Qwen3.5-4B-Uncensored-HauhauCS-Aggressive-loom
- Modelo base (checkpoint GGUF): https://huggingface.co/HauhauCS/Qwen3.5-4B-Uncensored-HauhauCS-Aggressive
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmarks (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50562005592
