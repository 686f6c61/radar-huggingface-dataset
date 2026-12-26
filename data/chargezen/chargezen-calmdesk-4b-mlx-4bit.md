# Chargezen/Chargezen-CalmDesk-4B-MLX-4bit

## Resumen
Chargezen-CalmDesk-4B-MLX-4bit es un modelo de generacion de texto especializado en atencion al cliente y desescalada de bajas (churn), desarrollado por Chargezen sobre el modelo base Qwen/Qwen3.5-4B. Se ofrece como un checkpoint cuantizado a 4 bits en formato MLX nativo, pensado para ejecutarse en Apple Silicon (Metal) sin necesidad de APIs externas ni de cargar pesos sin cuantizar de 16 GB o mas en memoria unificada. El modelo esta afinado con LoRA (CalmDesk-4B-LoRA) para evaluar hilos de soporte de comercios, aplicar limites de reembolso y devolver respuestas estructuradas en JSON.

La propuesta del autor es que los equipos de soporte puedan ejecutar un copiloto local en MacBooks que mantenga la confidencialidad de las transcripciones de los suscriptores y cumpla politicas estrictas de reembolso. El modelo fue exportado a 4 bits inmediatamente despues de fusionar el adaptador con mlx_lm.fuse --dequantize, preservando la convencion nativa de RMSNorm de MLX (+1.0) para evitar la corrupcion de layer norms que el autor reporta al cuantizar tras los desplazamientos de norma de GGUF (-1.0).

Segun el autor, el modelo alcanza un 90.00% de precision conforme a politica en CalmDeskBench-2027, con un 98.33% de validez de esquema JSON, frente al 23.33% de la base sin adaptar. El repositorio ocupa 2.4 GB y se publica bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-4B); no se detalla mas |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (q_group_size = 64), nativa MLX |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.5-4B, concretamente segun el autor del checkpoint cuantizado mlx-community/Qwen3.5-4B-MLX-8bit como base de entrenamiento. Sobre esa base se entreno un adaptador LoRA (Chargezen-CalmDesk-4B-LoRA) con enfoque en evaluacion de hilos de soporte al cliente, cumplimiento de limites de credito/reembolso y desescalada de churn. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de alineacion como RLHF o DPO. El unico dataset referenciado es Chargezen/CalmDeskBench-2027, usado aparentemente para evaluacion.

La innovacion tecnica destacada por el autor es el orden del proceso de cuantizacion: el checkpoint 4-bit se exporta inmediatamente despues de fusionar el adaptador con mlx_lm.fuse --dequantize, antes de aplicar la "des-sanitizacion" de RMSNorm que introducen los flujos GGUF. De este modo se conserva la convencion +1.0 de RMSNorm nativa de MLX (frente al desplazamiento -1.0 de GGUF), evitando, segun el autor, la corrupcion de las layer norms en MLX. La cuantizacion usa q_group_size = 64.

## Capacidades
- Generacion de texto conversacional orientada a atencion al cliente multi-turno.
- Evaluacion de hilos de soporte y produccion de respuestas en JSON (98.33% de validez de esquema JSON segun el autor).
- Cumplimiento de politicas de credito y reembolso (respeta max_auto_credit_usd cuando se le proporciona el bloque [COMPUTED_FACTS]).
- Deteccion y desescalada de churn, incluida la gestion de amenazas de contracargo (chargeback) frente a retenciones que exceden el limite permitido.
- Razonamiento de varios pasos sobre turnos de conversacion, incluyendo "frustration velocity" (velocidad de frustracion) indicada en la model card.
- Ejecucion local en Apple Silicon mediante la libreria MLX; no se mencionan capacidades de vision, audio ni tool calling nativo.
- Generacion determinista con temperatura 0.0 recomendada por el autor.

## Casos de uso
- Atencion al cliente automatizada en soporte de comercios: el modelo evalua conversaciones multi-turno y redacta borradores de respuesta que respetan el limite max_auto_credit_usd, adecuado por su afinado especifico en politicas de reembolso.
- Desescalada de churn en suscripciones: detecta senales de frustracion creciente y propone respuestas de retencion sin autorizar reembolsos no permitidos, funcionando como copiloto local en MacBooks.
- Copiloto local con privacidad de datos: al ejecutarse en Apple Silicon sin API externa, permite procesar transcripciones de suscriptores sin enviarlas a servicios de terceros.
- Automatizacion de agentes de facturacion: combinado con el bloque [COMPUTED_FACTS] (requested_usd frente a max_auto_credit_usd) y una capa de herramientas que imponga los topes en dolares.
- Entornos de sandbox de concierge: la model card menciona sandboxes locales de concierge para generar borradores de retencion seguros conforme a politica.
- Pruebas y evaluacion de politicas: sirve como base para medir cumplimiento regulatorio o de negocio usando CalmDeskBench-2027 y comparar variantes de prompt o de adaptador.
- Prototipado en navegador: existe un Space WASM (CalmDesk-Churn-Velocity-and-DeEscalator) que permite probar la logica sin infraestructura GPU.

## Benchmarks y rendimiento
Datos publicados en la model card (evaluacion en Apple M5 Pro):

| Metrica | Valor |
|---|---|
| Arm A (base sin adaptar, 4-bit) | 23.33% |
| Arm B (base + Hook) | 25.00% |
| Arm C (LoRA + Hook, este modelo) | 90.00% |
| Validez de esquema JSON (Arm C) | 98.33% |
| Mejora emparejada (Arm C - Arm A) | +66.67% (IC 95% [+53.33%, +78.33%], McNemar p = 1.819e-12) |
| Memoria unificada Metal pico | 12.29 GiB en evaluacion / 13.20 GB en entrenamiento |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM/unified memory estimada: el autor reporta 12.29 GiB de footprint Metal pico en evaluacion sobre Apple M5 Pro; el repo pesa 2.4 GB en 4 bits.
- GPU recomendadas: Apple Silicon con Metal (M5 Pro medido por el autor); el formato MLX es especifico de Apple Silicon.
- Cabe en GPU de consumo: si, en Mac con memoria unificada suficiente (el autor lo orienta a MacBooks con copilotos locales); no se documenta soporte en GPUs NVIDIA/AMD mediante MLX.
- Opciones de despliegue: mlx_lm (generate) es el flujo documentado; el autor enlaza tambien una variante GGUF para Ollama/llama.cpp (Chargezen-CalmDesk-4B-GGUF) y un Space WASM en navegador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chargezen-CalmDesk-4B-MLX-4bit | No disponible (base Qwen3.5-4B, 4 bits) | No disponible | Desescalada de churn y cumplimiento de reembolsos | Apache 2.0 | Hugging Face, MLX |
| Qwen/Qwen3.5-4B (base) | 4B (segun nombre) | No disponible | Proposito general | No disponible en la informacion | Hugging Face |
| Chargezen-CalmDesk-4B-GGUF | No disponible (4 bits GGUF) | No disponible | Misma especializacion, formato GGUF | Apache 2.0 (segun ficha) | Hugging Face |
| Chargezen-CalmDesk-4B-LoRA | Adaptador sobre Qwen3.5-4B | No disponible | Adapter PEFT/MLX sin fusionar | Apache 2.0 (segun ficha) | Hugging Face |

No se dispone de datos comparativos de rendimiento frente a otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias
- Riesgo de alucinacion: el modelo puede aprobar reembolsos o generar cifras incorrectas si no se le aporta el bloque [COMPUTED_FACTS]; el autor recomienda imponer los topes economicos en la capa de herramientas de facturacion, no solo en el modelo.
- Dependencia de formato: los resultados (90.00%) se obtuvieron con el bloque [COMPUTED_FACTS] y un prompt estructurado; el rendimiento puede degradarse fuera de ese patron.
- Especificidad de plataforma: el formato MLX solo es nativo en Apple Silicon; para otros entornos hay que usar la variante GGUF o reexportar.
- Sesgos conocidos: no documentados en la informacion disponible.
- Idiomas: no se detalla la cobertura linguistica; la model card no indica idiomas soportados.
- Contexto: no se especifica la longitud de ventana; no esta garantizado el manejo de hilos muy largos.
- Licencia: Apache 2.0 permite uso comercial, pero no se documentan los terminos ni las condiciones del dataset CalmDeskBench-2027.
- Uso en produccion: el autor advierte que no debe cuantizarse tras desplazamientos de norma GGUF (-1.0) si se va a usar en MLX, por corrupcion de las layer norms.
- La ficha aparece sin descargas ni likes en el momento de la consulta; el modelo es muy reciente (creado el 2026-12-26).

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Chargezen/Chargezen-CalmDesk-4B-MLX-4bit
- Adaptador LoRA: https://huggingface.co/Chargezen/Chargezen-CalmDesk-4B-LoRA
- Variante GGUF (Ollama/llama.cpp): https://huggingface.co/Chargezen/Chargezen-CalmDesk-4B-GGUF
- Space WASM: https://huggingface.co/spaces/Chargezen/CalmDesk-Churn-Velocity-and-DeEscalator
- Blog del autor: https://chargezen.com/blog/calmdesk-subscriber-churn-deescalator-macbook-mlx
- Suscripciones y concierge de Chargezen: https://chargezen.com/subscriptions
- Dataset: Chargezen/CalmDeskBench-2027 (referenciado en la model card; no se ha encontrado enlace directo)
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
