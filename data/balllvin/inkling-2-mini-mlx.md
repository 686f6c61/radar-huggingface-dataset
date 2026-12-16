# balllvin/Inkling-2-Mini-MLX

## Resumen

Inkling-2-Mini-MLX es un port y runtime de inferencia local para Apple Silicon del modelo `thinkingmachines/Inkling-2-Mini`, desarrollado por el usuario `balllvin`. No es un modelo entrenado desde cero: redistribuye el checkpoint oficial de Thinking Machines Lab sin modificar y lo acompaña de un motor propio (`inkling-mac`, anteriormente `inkling-mlx`) con kernels Metal 4, Apple Neural Engine (ANE) y MLX, expuesto mediante una API compatible con OpenAI (`/v1/chat/completions`, `/v1/models`, `/health`).

El modelo base emplea una arquitectura MoE con un bucle de tres pasadas (48 visitas de capa por token), expertos cuantizados en NVFP4 y MXFP8, caché KV en BF16 de 256k tokens y un drafter especulativo integrado de tres capas (`mtp.safetensors`). El repositorio es relevante porque los runners estándar de Mac rinden mal sobre esta arquitectura: el proyecto documenta mejoras de hasta 4,6x en generación de un solo agente (120 tok/s), 7,7x en throughput por lotes (hasta 335 tok/s con B=64) y casi 2x en prefill en frío de 16k tokens.

El objetivo declarado es la inferencia local rápida y sin coste de API para flujos multiagente en Mac, con fidelidad numérica verificada frente a PyTorch Transformers (KL = 2,48e-10). El checkpoint pesa aproximadamente 20,2 GB y requiere al menos 25 GB de SSD libre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle de 3 pasadas (48 visitas de capa por token); drafter especulativo MTP de 3 capas |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 256k tokens (caché KV BF16 sin cuantizar) |
| Tipos de cuantizacion | Pesos mixtos NVFP4 / MXFP8 / BF16 en el checkpoint oficial; no se documentan otras cuantizaciones |
| Idiomas soportados | Ingles (`en` en la model card) |
| Licencia | MIT (el repositorio); los pesos base se citan como Apache 2.0 |
| Formato de pesos | Safetensors (`model-00001-of-00001.safetensors`, ~19,53 GB; `mtp.safetensors`, ~0,64 GB) |

## Arquitectura y entrenamiento

El modelo base es un MoE con una innovación estructural poco habitual: un bucle de tres pasadas que reutiliza el mismo bloque de capas, de modo que cada token atraviesa 48 visitas de capa. Los expertos están almacenados en precisión mixta NVFP4 y MXFP8, mientras que la caché KV se mantiene en BF16 sin cuantizar hasta 256k tokens. El checkpoint incluye un drafter especulativo de tres capas (`mtp.safetensors`) que el runtime aprovecha para decodificación especulativa con muestreo de rechazo.

Este repositorio no entrena el modelo: es un finetune/port declarado sobre `thinkingmachines/Inkling-2-Mini` y ejecuta el checkpoint "exactamente sin modificar", con las mismas tres pasadas, la misma precisión y el mismo drafter. El trabajo técnico está en el runtime: unificación de draft, verificación y rejection sampling de GPU en un único command buffer de Metal, kernels propios para Metal 4 y ANE, gestión de buffers de comando sin flush ilimitado, máscaras de atención de prefill compactas y corrección del colapso de throughput en lotes con contexto largo (de 1,87 a 93,12 tok/s en 16k con B=4). No se dispone de datos sobre tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto en inglés con razonamiento y modo de pensamiento (etiquetas think en el modelo base).
- Soporte de tool calling / function calling con API compatible con OpenAI.
- Ejecución multiagente local: el runtime está optimizado para B=1..4 y escala hasta B=64.
- Decodificación especulativa integrada con el drafter MTP, con salida greedy byte-idéntica al baseline.
- Contexto largo: recuperación tipo needle verificada hasta 250k tokens (2/2 aciertos) y prefill en frío de 16k.
- Capacidades matemáticas: 96-98% en GSM8K-50 según las pruebas del autor.
- No se ha integrado el codificador de visión en este servidor MLX; la generación es solo de texto.
- Compatibilidad con adaptador opcional `balllvin/BS-0.5-Mini` para el harness BS / DeepSeek Harness PTC.

## Casos de uso

- Asistente de código local en Mac: el modelo puede atender peticiones de generación y refactorización con tool calling a través de `/v1/chat/completions`, integrándose en editores o CLIs que hablan el protocolo OpenAI sin coste de API.
- Flujos multiagente en estación de trabajo: con 4 agentes concurrentes a ~117,7 tok/s agregados y 27,59 tok/s por stream, es viable orquestar varios agentes (planificador, ejecutor, revisor) en una sola máquina con 64 GB de memoria unificada.
- Procesamiento de documentos largos: la ventana de 256k tokens y la recuperación needle verificada hasta 250k permiten resumir o consultar contratos, informes o bases de código extensas sin trocear en exceso.
- Servicio de inferencia por lotes en local: con B=32 a 277 tok/s y B=64 a 335 tok/s (41,3 GB de pico, sin swap), sirve para generar borradores masivos, clasificación o extracción estructurada en lotes nocturnos.
- Agente con herramientas en tiempo real: la decodificación especulativa con MTP alcanza 120 tok/s en B=1 a temperatura 0, adecuada para bucles de razonamiento con llamadas a herramientas donde la latencia percibida importa.
- Evaluación e investigación de arquitecturas MoE con bucle: al ejecutar el checkpoint sin modificar y con fidelidad logit a logit frente a PyTorch (KL = 2,48e-10), sirve como banco de pruebas reproducible de cuantización NVFP4/MXFP8 en Apple Silicon.
- Integración en pipelines de agentes tipo harness: el adaptador `BS-0.5-Mini` y el modo PTC de DeepSeek Harness permiten desplegar equipos de agentes con `inkling-mac serve --adapter`.

## Benchmarks y rendimiento

Mediciones del autor en MacBook Pro (Mac17,9), Apple M5 Pro (18 núcleos CPU, 20 núcleos GPU, Metal 4), 64 GB de memoria unificada, macOS 26.5.1, MLX 0.32.4:

| Carga de trabajo | Antes (baseline) | Despues (`inkling-mlx`) | Mejora |
|---|---:|---:|---:|
| Usuario unico (B=1, sin MTP, ctx=512) | 25,98 tok/s (`mlx-vlm` estandar) | 48,97 tok/s | 1,88x |
| Agente unico con herramientas (B=1, MTP, T=0,0) | 25,98 tok/s | 120,19 tok/s | 4,63x |
| 4 agentes concurrentes (B=4, MTP, ctx=512) | 39,31 tok/s agregados | 117,68 tok/s agregados (27,59/stream) | 2,99x |
| 32 streams concurrentes (B=32, ctx=512) | 36,10 tok/s agregados | 277,11 tok/s agregados (8,75/stream) | 7,68x |
| Lote maximo (B=64, ctx=512) | OOM / colapso | 335,48 tok/s agregados (41,3 GB pico, 0 swap) | no disponible |
| TTFT de prompt frio de 16k (B=1) | 20,58-21,4 s | 11,14 s (1.464,3 tok/s) | 1,85x-1,92x |
| Decodificacion fria de 16k con 4 streams (B=4) | 1,87 tok/s agregados | 93,12 tok/s agregados (23,28/stream) | 49,8x |

Calidad: KL = 2,48e-10 frente a PyTorch Transformers, 16/16 en top-1 de chat, 96-98% en GSM8K-50 y 2/2 en recuperación needle hasta 250k tokens. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: checkpoint de ~20,2 GB; se recomiendan al menos 25 GB de SSD libre. El pico medido en B=64 es de 41,3 GB de memoria unificada sin swap.
- Tiers de memoria unificada documentados: 16-24 GB aparece como "no soportado" en la tabla de la model card (el texto disponible se corta en ese punto); 64 GB es la configuración verificada.
- GPU objetivo: Apple M5 (aceleradores neuronales por núcleo de Metal 4 / NAX). En M1-M4 o macOS anterior a 26 hay que usar `--skip-build` para el fallback MLX puro.
- No cabe en GPU consumer NVIDIA: el runtime es exclusivo de Apple Silicon (MLX + Metal 4 + ANE).
- Despliegue: servidor HTTP/SSE compatible con OpenAI mediante `inkling-mac serve`; descarga con `inkling-mac download` o `--model thinkingmachines/Inkling-2-Mini`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento: 120,19 tok/s en B=1 con MTP, 117,68 tok/s agregados en B=4, 335,48 tok/s en B=64; TTFT de 11,14 s para 16k en frío y 1.739 tok/s en proceso a 4k.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-MLX (este) | no disponible (checkpoint ~20,2 GB) | 256k | 120 tok/s B=1 MTP en M5 Pro 64 GB; 335 tok/s B=64 | MIT (repo); pesos base Apache 2.0 | Hugging Face + GitHub |
| thinkingmachines/Inkling-2-Mini | no disponible | 256k | Baseline de referencia del port | Apache 2.0 | Hugging Face |
| balllvin/BS-0.5-Mini (adaptador) | no disponible | no disponible | Adaptador para harness BS / DeepSeek Harness PTC | no disponible | Hugging Face |
| Otros modelos MoE locales en Apple Silicon | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos frente a alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: la model card declara únicamente `en`; no hay soporte multilingüe documentado.
- Solo texto: el codificador de visión existe en el modelo base pero no está conectado en este servidor MLX.
- Hardware muy específico: el rendimiento anunciado se midió en Apple M5 Pro con 64 GB y macOS 26.5.1; en M1-M4 o versiones anteriores de macOS el rendimiento será inferior y requiere el fallback MLX.
- Tiers de 16-24 GB de memoria unificada aparecen como no soportados en la documentación disponible.
- Riesgo de alucinación: no se documentan evaluaciones de factualidad ni de seguridad; las métricas publicadas son de velocidad y de calidad relativa al baseline.
- Licencia: el repositorio es MIT, pero los pesos base se atribuyen a Apache 2.0; conviene verificar las condiciones del checkpoint original antes de uso comercial.
- Dependencia de componentes de terceros: el runtime ANE está adaptado de `paoloanzn/ane-native`, con avisos en `THIRD_PARTY_NOTICES.md`.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: madurez y soporte comunitario limitados.
- El nombre del proyecto cambió de `inkling-mlx` a `inkling-mac`; el entry point antiguo se mantiene como alias de compatibilidad.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/balllvin/Inkling-2-Mini-MLX
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- GitHub del runtime: https://github.com/Balllvin/inkling-mac
- Adaptador BS Code / DeepSeek Harness: https://huggingface.co/balllvin/BS-0.5-Mini
- Repositorio BS: https://github.com/Balllvin/BS
- Runtime ANE de terceros: https://github.com/paoloanzn/ane-native
- Playbook de optimización: `skills/mlx-apple-silicon-inference/SKILL.md` (dentro del repositorio)
- Atribuciones: `THIRD_PARTY_NOTICES.md` (dentro del repositorio)
