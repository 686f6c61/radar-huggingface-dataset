# balllvin/Inkling-2-Mini-MLX

## Resumen

Inkling-2-Mini-MLX es un port y runtime de inferencia local para Apple Silicon del modelo base `thinkingmachines/Inkling-2-Mini`, desarrollado por Thinking Machines Lab y adaptado por el usuario `balllvin`. El repositorio de Hugging Face actúa como espejo de la model card y del proyecto `inkling-mac` (antes `inkling-mlx`), cuyo codigo y motores nativos para Metal 4 y Apple Neural Engine residen en un repositorio de GitHub. El objetivo no es entrenar un modelo nuevo, sino ejecutar el checkpoint original sin modificar en Mac con la maxima velocidad posible.

El modelo base es un transformer MoE con una arquitectura de bucle de tres pasadas (48 visitas de capa por token), pesos mixtos en NVFP4, MXFP8 y BF16, una cache KV en BF16 de hasta 256k tokens y un drafter especulativo integrado de tres capas (`mtp.safetensors`). El runtime anade kernels personalizados de Metal 4 y ANE, decodificacion especulativa unificada en un unico command buffer y un servidor HTTP/SSE compatible con la API de OpenAI (`/v1/chat/completions`, `/v1/models`, `/health`).

Es relevante ahora porque demuestra que modelos MoE de gran tamano y contexto largo pueden servirse localmente en hardware de consumo de Apple con aceleraciones de hasta 4,6x en generacion individual y 7,7x en throughput por lotes, manteniendo salidas bit-exactas respecto a PyTorch Transformers (KL = 2,48e-10). El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 23 de noviembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle de 3 pasadas (48 visitas de capa por token) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 256k tokens (cache KV BF16 sin cuantizar; recuperacion tipo needle verificada hasta 250k) |
| Tipos de cuantizacion | Pesos mixtos NVFP4, MXFP8 y BF16 en el checkpoint original |
| Idiomas soportados | Ingles (`en`); el resto no disponible |
| Licencia | MIT (runtime); pesos base Apache 2.0 |
| Formato de pesos | safetensors (`model-00001-of-00001.safetensors` ~19,53 GB; `mtp.safetensors` ~0,64 GB) |

## Arquitectura y entrenamiento

El checkpoint base `thinkingmachines/Inkling-2-Mini` emplea una arquitectura MoE con un bucle de tres pasadas sobre las mismas capas, lo que resulta en 48 visitas de capa por token generado. Los expertos estan almacenados en precision mixta NVFP4 y MXFP8, mientras que otras partes del modelo permanecen en BF16. La cache KV se mantiene en BF16 sin cuantizar y soporta ventanas de hasta 256k tokens. El checkpoint incluye un drafter especulativo de tres capas (`mtp.safetensors`) entrenado para decodificacion especulativa.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El runtime `inkling-mac` no modifica los pesos: ejecuta el checkpoint exacto con kernels propios para Metal 4 y ANE, unifica las fases de draft, verificacion y rejection sampling en un unico command buffer de Metal, y corrige problemas del runner estandar de Mac como los flushes ilimitados del command buffer de GPU, las mascaras de atencion de prefill de varios GB y el desaprovechamiento del drafter integrado. El resultado declarado es una salida greedy 100% identica byte a byte y una divergencia KL de 2,48e-10 frente a PyTorch Transformers.

## Capacidades

- Generacion de texto en ingles con ventanas de contexto de hasta 256k tokens.
- Decodificacion especulativa mediante el drafter MTP integrado, con ganancias de hasta 4,6x en generacion individual.
- Tool calling y function calling compatibles con la API de OpenAI (`/v1/chat/completions`).
- Soporte para agentes locales concurrentes (disenado para B=1..4, escalable hasta B=64).
- Razonamiento matemático verificable: 96-98% en GSM8K-50 segun la model card.
- Recuperacion de informacion en contexto largo: 2/2 aciertos en needle retrieval hasta 250k tokens.
- Servidor HTTP/SSE compatible con OpenAI con endpoints `/v1/chat/completions`, `/v1/models` y `/health`.
- Adaptador opcional `balllvin/BS-0.5-Mini` para el harness `bscode` y el modo PTC de DeepSeek Harness.
- No incluye vision: el encoder visual del modelo base no esta conectado en este servidor MLX.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada en local: el modelo puede gestionar conversaciones multi-turno con hasta 256k tokens de contexto y soporte de tool calling para consultar sistemas internos, sin coste de API en la nube ni salida de datos del Mac.
- Generacion de codigo asistida en flujos de agentes: el soporte de function calling y el formato OpenAI permiten integrarlo en pipelines de CI/CD o en harnesses de agentes como `bscode` para tareas de edicion y revision de codigo.
- Procesamiento de documentos largos y recuperacion en contexto: con 256k tokens de ventana y verificacion de needle retrieval hasta 250k, es adecuado para resumir y consultar contratos,informes tecnicos o bases de conocimiento extensas en una sola pasada.
- Despliegue multi-agente en estaciones de trabajo Apple: el runtime escala a 4 agentes concurrentes a 117,7 tok/s agregados y hasta 64 streams a 335,5 tok/s, lo que permite ejecutar flotas locales de agentes sin swap dentro de 64 GB de memoria unificada.
- Razonamiento matematico y analisis cuantitativo: los resultados declarados en GSM8K-50 (96-98%) lo hacen util para asistencia en calculo de costes, validacion de formulas o generacion de informes con derivaciones aritmeticas.
- Investigacion sobre arquitecturas MoE y decodificacion especulativa: el proyecto incluye un playbook de optimizacion (`skills/mlx-apple-silicon-inference/SKILL.md`) y codigo de kernels Metal 4 y ANE, lo que lo convierte en una plataforma de experimentacion reproducible para estudiar inferencia local de MoEs.
- Servicio de inferencia interna con API compatible OpenAI: gracias a los endpoints `/v1/chat/completions`, `/v1/models` y `/health` se puede sustituir un cliente en la nube por un backend local sin reescribir la integracion.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks academicos estandar (MMLU, HumanEval, etc.) comparados con otros modelos. Los datos disponibles son mediciones de rendimiento del runtime y metricas de calidad declaradas:

| Metrica | Resultado declarado |
|---|---|
| Calidad frente a PyTorch Transformers | KL = 2,48e-10; 16/16 top-1 en chat |
| GSM8K-50 | 96-98% |
| Needle retrieval hasta 250k tokens | 2/2 aciertos |
| Salida greedy | 100% identica byte a byte |

Rendimiento medido en MacBook Pro (Mac17,9) con Apple M5 Pro, 18 nucleos de CPU, 20 nucleos de GPU, Metal 4, 64 GB de memoria unificada, macOS 26.5.1 y MLX 0.32.4:

| Carga de trabajo | Antes (baseline) | Despues (`inkling-mlx`) | Mejora |
|---|---:|---:|---:|
| Usuario unico (B=1, ctx=512) | 25,98 tok/s | 48,97 tok/s | 1,88x |
| Agente unico con herramientas (MTP, T=0,0) | 25,98 tok/s | 120,19 tok/s | 4,63x |
| 4 agentes concurrentes (B=4, ctx=512) | 39,31 tok/s agg | 117,68 tok/s agg | 2,99x |
| 32 streams concurrentes (B=32, ctx=512) | 36,10 tok/s agg | 277,11 tok/s agg | 7,68x |
| Lote maximo limpio (B=64, ctx=512) | OOM / colapso | 335,48 tok/s agg (41,3 GB pico, 0 swap) | no disponible |
| TTFT de prompt frio de 16k (B=1) | 20,58-21,4 s | 11,14 s (1.464,3 tok/s) | 1,85x-1,92x |
| Decode de 4 streams con 16k frio (B=4) | 1,87 tok/s agg | 93,12 tok/s agg | 49,8x |

## Requisitos de hardware

- VRAM/unified memory: no disponible el minimo exacto; la tabla de la model card solo indica que los niveles de 16-24 GB no estan soportados y que se recomiendan al menos 25 GB de SSD libre para la descarga de ~20,2 GB. El lote B=64 alcanza un pico de 41,3 GB dentro de 64 GB de memoria unificada.
- Hardware de referencia: Apple M5 Pro (18 nucleos de CPU, 20 de GPU, Metal 4) con 64 GB de memoria unificada; el proyecto esta ajustado especificamente para los Neural Accelerators por nucleo de Metal 4 en M5.
- Compatibilidad en otros chips: en Mac M1-M4 o en macOS inferior a 26 se debe usar `--skip-build` para el fallback puro de MLX.
- Despliegue: runtime `inkling-mac` (antes `inkling-mlx`) con servidor compatible OpenAI; el codigo y los motores nativos estan en GitHub. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 48,97 tok/s en generacion simple a ctx=512; 120,19 tok/s con MTP en T=0; 11,14 s de TTFT para un prompt frio de 16k; 335,48 tok/s agregados en B=64.
- Requisitos de software: Xcode 26.5 SDK, MLX 0.32.4, macOS 26.5.1 en el entorno medido.

## Comparativa con modelos similares

No se dispone de datos de modelos alternativos de la misma categoria en la informacion proporcionada; la model card solo compara el runtime `inkling-mac` con el runner estandar `mlx-vlm` (hasta 4,6x en generacion individual y 7,7x en throughput por lotes). Alternativas como otras implementaciones de Inkling-2-Mini en MLX o modelos MoE locales comparables no estan documentadas y se marcan como no disponibles.

| Criterio | `inkling-mac` sobre Inkling-2-Mini | `mlx-vlm` sobre Inkling-2-Mini |
|---|---|---|
| Generacion individual (B=1, ctx=512) | 48,97 tok/s | 25,98 tok/s |
| Generacion con MTP (T=0) | 120,19 tok/s | 25,98 tok/s |
| Agentes concurrentes (B=4) | 117,68 tok/s agg | 39,31 tok/s agg |
| TTFT prompt frio 16k | 11,14 s | 20,58-21,4 s |
| Licencia del runtime | MIT | no disponible |

## Limitaciones y advertencias

- Idiomas: el modelo solo declara soporte de ingles; su uso en castellano u otros idiomas no esta verificado.
- Vision: el encoder visual del modelo base no esta conectado en el servidor MLX, por lo que no hay capacidades multimodales.
- Hardware restrictivo: el proyecto esta optimizado para Apple M5 con Metal 4; en M1-M4 o macOS anterior a 26 se necesita `--skip-build` para el fallback de MLX, con posibles perdidas de rendimiento no cuantificadas.
- Memoria: los niveles de 16-24 GB de memoria unificada no estan soportados segun la model card; con 64 GB el lote B=64 llega a 41,3 GB de pico, por lo que conviene reservar margen para el sistema operativo y otras aplicaciones.
- Licencias: el runtime es MIT, pero los pesos base se publican bajo Apache 2.0; es necesario verificar las condiciones de la licencia de los pesos para usos comerciales o redistribuciones.
- Madurez: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica un proyecto muy reciente o poco adoptado; conviene validar en produccion antes de depender de el.
- Calidad: no hay benchmarks academicos publicados del modelo base, solo metricas de paridad numerica con PyTorch y resultados de GSM8K-50 y needle retrieval; el riesgo de alucinacion no esta cuantificado.
- Compatibilidad de API: el servidor expone endpoints compatibles OpenAI, pero no se documenta la cobertura completa de parametros (streaming, tool choice, etc.) ni comportamientos de fallo.
- Integraciones de terceros: el motor ANE se adapta de `paoloanzn/ane-native`; los avisos de atribucion y los terminos aplicables estan en `THIRD_PARTY_NOTICES.md`.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/balllvin/Inkling-2-Mini-MLX
- Modelo base (pesos Apache 2.0): https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio GitHub del runtime: https://github.com/Balllvin/inkling-mac
- Adaptador BS Code / DeepSeek Harness: https://huggingface.co/balllvin/BS-0.5-Mini
- Repositorio Balllvin/BS: https://github.com/Balllvin/BS
- Playbook de optimizacion MLX: `skills/mlx-apple-silicon-inference/SKILL.md` (en el repositorio GitHub)
- Avisos de terceros: `THIRD_PARTY_NOTICES.md` (en el repositorio GitHub)
- Motor ANE de referencia: https://github.com/paoloanzn/ane-native
