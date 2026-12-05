# artao/tpn-koth-v4r-e-1205-v1-w1

## Resumen

tpn-koth-v4r-e-1205-v1-w1 es un modelo de generacion de texto derivado de SmolLM2-135M-Instruct, publicado por el usuario artao dentro de la competicion King of the TPN (koth-v4r-e-1205) organizada por True Performance Network. No se trata de un modelo entrenado desde cero, sino de una variante optimizada del modelo base de Hugging Face, distribuida en formato GGUF y evaluada mediante la herramienta TPN Workbench.

El modelo conserva la arquitectura del transformer decoder-only de SmolLM2, con 134.515.008 parametros totales y un peso de repositorio de aproximadamente 0,1 GB. Su proposito principal es servir como participante en una competicion de eficiencia y fidelidad: el objetivo es mantener el comportamiento del modelo original minimizando el coste computacional y la memoria en GPU (540.672 KB medidos).

La relevancia de esta ficha es limitada desde el punto de vista practico: se trata de un artefacto de competicion con cero descargas y cero likes en el momento de la consulta, sin licencia declarada ni idiomas especificados. Resulta util, eso si, como ejemplo de metodologia de evaluacion de fidelidad (KL divergence frente al modelo base) y como caso de estudio de modelos ultra pequenos para despliegue en entornos con recursos muy restringidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-135M-Instruct) |
| Parametros totales | 134.515.008 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base SmolLM2-135M-Instruct soporta 8.192 tokens, dato no confirmado para esta variante) |
| Tipos de cuantizacion | GGUF (el repositorio contiene `model.gguf`); nivel de cuantizacion concreto no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de SmolLM2-135M-Instruct: un transformer decoder-only de 135 millones de parametros con atencion causal estandar, disenado por Hugging Face para generacion de texto y conversacion en entornos de bajos recursos. Esta variante concreta no documenta cambios estructurales en la model card; se presenta como un derivado del checkpoint `artao/c43-d8be-b` en el commit `99f8aadb73388a14df0d819b14c7a503cc2ef97e`.

El proceso de generacion de esta variante se enmarca en la competicion koth-v4r-e-1205 de True Performance Network. La model card reporta una evaluacion de fidelidad frente al modelo base: una divergencia KL media de 0,061 nats, lo que equivale a retener el 94,1 % de las predicciones del siguiente token del original, con un incremento de perplejidad del 4,9 %. Ademas, se reporta una puntuacion KL de 0,3022 nats en el percentil 99 sobre el corpus privado de la competicion (KL score 0,7392). No se detalla la composicion del dataset de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO especificas para esta variante.

## Capacidades

- Generacion de texto conversacional, heredada de SmolLM2-135M-Instruct (etiqueta `conversational` en el repositorio).
- Razonamiento basico y respuesta a instrucciones propias de un modelo de 135M de parametros.
- Compatibilidad con endpoints de inferencia (etiqueta `endpoints_compatible`).
- Optimizacion mediante imatrix (etiqueta `imatrix`), orientada a mejorar la calidad de la cuantizacion GGUF.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita; las capacidades del modelo base a este respecto son muy limitadas por su tamano.
- Capacidades multilingues: no disponibles (no se declaran idiomas).
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Despliegue en dispositivos de borde con memoria muy limitada: con 540.672 KB de memoria GPU medida, el modelo puede ejecutarse en GPUs integradas o en sistemas embebidos con menos de 1 GB de VRAM, lo que lo hace adecuado para tareas de generacion de texto de baja latencia en local.
- Prototipado rapido de pipelines de generacion de texto: su reducido tamano permite iterar sobre plantillas de prompt y flujos conversacionales sin coste de infraestructura significativo.
- Evaluacion comparativa de tecnicas de cuantizacion: al incluir metricas de fidelidad KL frente al modelo base, sirve como referencia para estudiar el impacto de la cuantizacion GGUF en modelos pequenos.
- Filtrado y clasificacion de texto simple: tareas de etiquetado, resumen corto o reescritura en entornos donde no se dispone de GPU dedicada.
- Educacion e investigacion: ejemplo practico de como se evalua la fidelidad de un derivado cuantizado frente a su modelo original mediante divergencia KL y perplejidad.
- Pruebas de integracion con endpoints compatibles: la etiqueta `endpoints_compatible` sugiere su uso en pruebas de humo de infraestructura de inferencia antes de desplegar modelos mayores.
- Generacion de respuestas en asistentes conversacionales de bajo coste: adecuado para chatbots simples con requisitos de privacidad que exijan ejecucion local.

## Benchmarks y rendimiento

La model card reporta los siguientes resultados:

| Benchmark | Puntuacion | ± stderr | Setting | Medido |
|---|---:|---|---|---|
| Fluid Knowledge | 1,9 | – | 0-shot | 2026-12-02 |

| Comprobacion de fidelidad | Comparado con | KL media | Retencion | Perplejidad | Medido |
|---|---|---:|---:|---:|---|
| Comparison | SmolLM2-135M-Instruct @ `12fd25f` | 0,061 | 94,1 % | +4,9 % | 2026-10-23 |

Adicionalmente, la model card indica una puntuacion KL de 0,3022 nats en P99 sobre el corpus privado de la competicion. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 540.672 KB (unos 528 MB) segun la medicion reportada en la model card.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el modelo cabe en GPUs integradas, en una RTX 4090, A100 o H100 con enorme holgura.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo moderna e incluso en iGPUs.
- Opciones de despliegue: llama.cpp y Ollama por el formato GGUF; vLLM y TGI no estan confirmados para esta variante concreta.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---:|---|---|---|---|
| tpn-koth-v4r-e-1205-v1-w1 | 134,5 M | no disponible | no disponible | GGUF | Hugging Face (0 descargas) |
| SmolLM2-135M-Instruct | 135 M | 8.192 tokens | Apache 2.0 (modelo base) | safetensors, GGUF | Hugging Face |
| SmolLM2-360M-Instruct | 360 M | 8.192 tokens | Apache 2.0 | safetensors, GGUF | Hugging Face |

La comparativa se limita al linaje directo del modelo, ya que no se dispone de datos de rendimiento estandar para esta variante que permitan contrastarla con alternativas de la misma categoria.

## Limitaciones y advertencias

- Modelo de competicion con cero descargas y cero likes: no hay evidencia de uso en produccion ni validacion independiente.
- Licencia no declarada: no se puede garantizar el uso comercial sin consultar al autor.
- Idiomas no especificados: no se recomienda su uso en produccion multilingue sin validacion previa.
- Riesgo elevado de alucinacion y errores factuales, inherente a un modelo de 135M de parametros.
- La fidelidad del 94,1 % frente al modelo base implica que aproximadamente un 6 % de las predicciones se desvian, lo que puede acumularse en generaciones largas.
- Capacidades de razonamiento, codigo y matematicas muy limitadas por el tamano del modelo.
- Sin soporte documentado de tool calling ni de agentes.
- El benchmark Fluid Knowledge con puntuacion 1,9 es un resultado muy bajo en terminos absolutos y no debe interpretarse como indicador de calidad general.
- No se detalla la composicion del corpus de evaluacion privado de la competicion, lo que limita la reproducibilidad de las metricas KL reportadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/artao/tpn-koth-v4r-e-1205-v1-w1
- Modelo fuente: https://huggingface.co/artao/c43-d8be-b
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- TPN Workbench: https://bench.trueperformancenetwork.com
- Modelos TPN Workbench en Hugging Face: https://huggingface.co/models?other=tpn-workbench
