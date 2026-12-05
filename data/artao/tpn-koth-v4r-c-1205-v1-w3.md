# artao/tpn-koth-v4r-c-1205-v1-w3

## Resumen

`artao/tpn-koth-v4r-c-1205-v1-w3` es una cuantizacion en formato GGUF del modelo `HuggingFaceTB/SmolLM2-135M-Instruct`, publicada por el usuario artao dentro de la competicion "King of the TPN" (koth-v4r-c-1205, version 1) organizada por True Performance Network. No se trata de un modelo entrenado desde cero, sino de una variante derivada del SmolLM2-135M-Instruct de Hugging Face, orientada a demostrar fidelidad de cuantizacion respecto al original.

El modelo conserva los 134.515.008 parametros del SmolLM2-135M-Instruct original y se distribuye en un repositorio de 0,3 GB. La model card documenta una comparacion de fidelidad frente al modelo base con un KL medio de 0,00104 (99,9 % de predicciones retenidas) y una puntuacion de 1,6 en el benchmark "Fluid Knowledge" en modo 0-shot. Su relevancia es principalmente experimental: sirve como referencia de como una cuantizacion F16 puede preservar casi exactamente el comportamiento del modelo original.

La ficha tecnica disponible es escasa y proviene casi exclusivamente de la model card generada automaticamente por la plataforma TPN Workbench. No se documentan datos de entrenamiento, idiomas soportados ni licencia explicita, por lo que muchos apartados se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-135M-Instruct) |
| Parametros totales | 134.515.008 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16 (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es una cuantizacion F16 en GGUF del SmolLM2-135M-Instruct, un transformer decoder-only de 135 millones de parametros desarrollado por Hugging Face. No se ha realizado entrenamiento adicional ni ajuste fino documentado: la model card indica que el archivo de origen es `SmolLM2-135M-Instruct-f16.gguf` derivado del repositorio `artao/c48-3bb3-f16` en el commit `d333141407efffab82b10b12f4ca1d56359d44c2`.

La innovacion tecnica declarada no es arquitectonica sino de evaluacion: la plataforma TPN Workbench mide la fidelidad de la cuantizacion comparando token a token con el modelo original. Segun la model card, la comparacion frente a `HuggingFaceTB/SmolLM2-135M-Instruct` en commit `12fd25f` arroja un KL medio de 0,00104, una retencion del 99,9 % y una variacion de perplejidad de -0,1 %. No se documentan datos sobre el corpus de entrenamiento original, numero de tokens, composicion del dataset ni procesos de RLHF/DPO.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento basico y respuesta a instrucciones, heredado del ajuste instructivo de SmolLM2-135M-Instruct.
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que sugiere despliegue via Inference Endpoints o APIs compatibles.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (el modelo base SmolLM2 tiene soporte multilingue limitado, pero no se documenta aqui).
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Prototipado rapido de asistentes conversacionales: al ser un modelo de 135M en F16 (unos 710 MB de memoria GPU segun la model card), permite levantar un chatbot funcional en hardware muy modesto para validar flujos de producto antes de escalar a modelos mayores.
- Pruebas de integracion de pipelines GGUF: sirve para verificar que una infraestructura basada en llama.cpp, Ollama o similares carga correctamente pesos GGUF y responde de forma coherente.
- Evaluacion de fidelidad de cuantizacion: util como referencia para comparar el impacto de distintas estrategias de cuantizacion frente al original, dado que la model card documenta KL, retencion y perplejidad.
- Generacion de texto en entornos con recursos limitados: CPU-only o GPUs de gama baja, donde un modelo de 135M es viable en tiempo real.
- Tareas de clasificacion o etiquetado ligero: al ser un modelo instructivo pequeno, puede emplearse para reformatear texto, extraer campos simples o generar respuestas cortas en pipelines batch.
- Educacion y experimentacion: como ejemplo didactico de como se documenta una cuantizacion GGUF y como se mide su fidelidad frente al modelo base en la plataforma TPN.
- Benchmarking comparativo dentro de la competicion TPN: permite reproducir las mediciones publicadas (Fluid Knowledge 1,6; KL 0,00104) en el mismo entorno.

## Benchmarks y rendimiento

La model card reporta los siguientes datos medidos con lm-eval por TPN Workbench:

| Benchmark | Score | ± stderr | Setting | Medido |
|---|---:|---:|---|---|
| Fluid Knowledge · F16 | 1,6 | – | 0-shot | 2026-12-02 |

Ademas, la seccion de fidelidad reporta:

| Check | Comparado con | Cuantizacion | KL medio | Retencion | Perplejidad | Medido |
|---|---|---|---:|---:|---:|---|
| Comparison | SmolLM2-135M-Instruct @ 12fd25f | F16 | 0,00104 | 99,9 % | -0,1 % | 2026-10-23 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 710.656 KB (unos 694 MB) medidos por la plataforma TPN en F16.
- GPU recomendadas: cualquier GPU consumer con al menos 1 GB de VRAM libre (GTX 1050, RTX 3050, RTX 4090 sobradamente); tambien viable en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; la tag `endpoints_compatible` sugiere soporte en Inference Endpoints.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---:|---|---|---|---|
| artao/tpn-koth-v4r-c-1205-v1-w3 | 134,5 M | no disponible | GGUF F16 | no disponible | Cuantizacion F16 de SmolLM2-135M-Instruct |
| HuggingFaceTB/SmolLM2-135M-Instruct | 134,5 M | no disponible | safetensors | Apache 2.0 (segun el modelo base, no confirmado aqui) | Modelo original instructivo |
| SmolLM2-360M-Instruct | 360 M | no disponible | safetensors / GGUF | Apache 2.0 | Version mayor de la misma familia |
| Qwen2.5-0.5B-Instruct | 500 M | 32 K (segun documentacion publica del modelo) | safetensors / GGUF | Apache 2.0 | Alternativa pequena con contexto mayor |

La comparativa se limita a parametros y formato porque la model card no documenta contexto, licencia ni rendimiento completo. El modelo es esencialmente equivalente en comportamiento al SmolLM2-135M-Instruct original, con la salvedad de la cuantizacion F16.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al heredar el comportamiento de SmolLM2-135M-Instruct, arrastra los sesgos de su dataset de entrenamiento original.
- Riesgo de alucinacion: alto en un modelo de 135M parametros, especialmente en tareas de conocimiento factual o razonamiento complejo.
- Limitaciones de contexto o idioma: no se documenta la ventana de contexto ni los idiomas soportados; se recomienda consultar la model card del SmolLM2-135M-Instruct original.
- Restricciones de licencia para uso comercial: la licencia de este repositorio figura como "no disponible"; no se puede asumir uso comercial sin verificar la licencia del modelo base.
- Caveat importante para produccion: el modelo se publica en el contexto de una competicion de cuantizacion (TPN) con 0 descargas y 0 likes; no hay evidencia de uso en produccion ni validacion independiente.
- El identificador incluye la fecha 2026-12-05, posterior a la fecha actual en muchos entornos; conviene verificar la integridad y procedencia del repositorio antes de desplegarlo.
- El benchmark "Fluid Knowledge" con puntuacion 1,6 no es un benchmark estandar de la industria; su interpretacion requiere el contexto de la plataforma TPN.

## Enlaces

- Hugging Face: https://huggingface.co/artao/tpn-koth-v4r-c-1205-v1-w3
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Repositorio de origen citado: https://huggingface.co/artao/c48-3bb3-f16
- Plataforma de evaluacion TPN Workbench: https://bench.trueperformancenetwork.com
- Modelos TPN Workbench en Hugging Face: https://huggingface.co/models?other=tpn-workbench
