# artao/tpn-koth-day-c-1207-v1-w1

## Resumen

`artao/tpn-koth-day-c-1207-v1-w1` es un modelo de generacion de texto derivado de `HuggingFaceTB/SmolLM2-135M-Instruct`, publicado por el usuario artao dentro de la competicion "King of the TPN" (koth-day-c-1207, version 1) organizada por True Performance Network. No se trata de un modelo entrenado desde cero, sino de un artefacto derivado del SmolLM2-135M-Instruct original, empaquetado en formato GGUF y evaluado por el pipeline de TPN Workbench.

El modelo hereda la arquitectura transformer decoder-only de SmolLM2-135M-Instruct, con 134.515.008 parametros totales y un peso en repositorio de aproximadamente 0,1 GB. Su proposito declarado es participar en una competicion de fidelidad y rendimiento: la model card reporta metricas de KL divergence frente al modelo base (KL medio de 0,061 nats, reteniendo el 94,1 % de las predicciones del original) y un resultado de 1,9 en el benchmark "Fluid Knowledge" a 0-shot.

Es relevante ahora como ejemplo de modelo derivado de bajo coste computacional (540.672 KB de memoria GPU medida, unos 528 MB) orientado a entornos con recursos muy limitados. Sin embargo, la informacion publica es escasa: no se declara licencia, idiomas ni detalles de entrenamiento, y las descargas y likes son cero en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-135M-Instruct) |
| Parametros totales | 134.515.008 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (un unico archivo `model.gguf`; niveles concretos no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de SmolLM2-135M-Instruct, un transformer decoder-only de 135 millones de parametros. El modelo publicado es un derivado cuantizado en GGUF, generado por el pipeline de True Performance Network a partir de `artao/c43-d8be-b` en el commit `99f8aadb73388a14df0d819b14c7a503cc2ef97e`. La model card no detalla el proceso de entrenamiento, el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO.

La informacion tecnica disponible se centra en la evaluacion de fidelidad: frente al modelo base SmolLM2-135M-Instruct (commit `12fd25f`), el modelo presenta una KL divergence media de 0,061 nats, lo que equivale a retener el 94,1 % de las predicciones del original, con un incremento de perplexity del 4,9 %. En la competicion se reporta ademas un KL de 0,3022 nats en P99 sobre el corpus privado de la competicion. Se incluyen graficos de divergencia por capa, aunque sus valores numericos no se transcriben en el texto.

## Capacidades

- Generacion de texto conversacional, heredada de SmolLM2-135M-Instruct (tag `conversational`).
- Compatibilidad con endpoints (`endpoints_compatible`), lo que sugiere despliegue via Inference Endpoints.
- Cuantizacion GGUF con soporte de imatrix (tag `imatrix`), orientada a inferencia eficiente en CPU y GPU de gama baja.
- Capacidades multilingues: no disponibles.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Prototipado rapido en local: al ocupar unos 528 MB de memoria GPU medida y distribuirse como GGUF, puede ejecutarse en portatiles y equipos sin GPU dedicada para validar pipelines de generacion de texto antes de escalar a modelos mayores.
- Educacion e investigacion: util como ejemplo de modelo derivado de SmolLM2 para estudiar tecnicas de cuantizacion y evaluacion de fidelidad (KL divergence, retencion de predicciones) sin coste computacional elevado.
- Generacion de texto conversacional ligera: adecuado para chatbots de bajo trafico o asistentes embebidos donde la latencia y el consumo de memoria son criticos.
- Pruebas de integracion con llama.cpp u Ollama: sirve para validar cadenas de despliegue GGUF y compatibilidad con endpoints antes de mover a modelos de mayor tamano.
- Benchmarking comparativo: como sujeto de comparacion en experimentos de fidelidad frente a SmolLM2-135M-Instruct, dado que la model card publica metricas de KL y perplexity.
- Filtrado o clasificacion de texto simple: para tareas de etiquetado o resumen muy acotado en entornos con restricciones severas de recursos.

## Benchmarks y rendimiento

| Benchmark | Score | ± stderr | Setting | Medido |
|---|---:|---|---|---|
| Fluid Knowledge | 1,9 | – | 0-shot | 2026-12-02 |

| Check de fidelidad | Comparado con | KL media | Retiene | Perplexity | Medido |
|---|---|---:|---:|---:|---|
| Comparison | SmolLM2-135M-Instruct @ `12fd25f` | 0,061 | 94,1 % | +4,9 % | 2026-10-23 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 528 MB medidos (540.672 KB) para el archivo GGUF evaluado.
- GPU recomendadas: cualquier GPU consumer con al menos 1 GB de VRAM libre; tambien ejecutable en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (GTX 1050, RTX 2060, RTX 4090, etc.) e incluso en sistemas integrados.
- Opciones de despliegue: llama.cpp, Ollama, y endpoints compatibles (tag `endpoints_compatible`); vLLM y TGI no estan confirmados para este artefacto GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---:|---|---|---|---|
| tpn-koth-day-c-1207-v1-w1 | 134,5 M | no disponible | no disponible | GGUF | Derivado de SmolLM2-135M-Instruct; evaluado en TPN Workbench |
| SmolLM2-135M-Instruct | 135 M | no disponible en esta ficha | Apache 2.0 (modelo base) | safetensors, GGUF | Modelo original de HuggingFaceTB; referencia de fidelidad |
| SmolLM2-360M-Instruct | 360 M | no disponible en esta ficha | Apache 2.0 (modelo base) | safetensors, GGUF | Alternativa de mayor capacidad de la misma familia |

La comparativa se limita a la familia SmolLM2 porque no se dispone de datos de benchmarks estandar del modelo evaluado que permitan contrastarlo con otras alternativas.

## Limitaciones y advertencias

- Licencia no declarada: no se puede confirmar el uso comercial; debe contactarse con el autor antes de utilizarlo en produccion.
- Idiomas no declarados: se desconoce la cobertura multilingue real.
- Contexto no documentado: no se especifica la longitud de ventana, lo que impide planificar conversaciones de contexto largo.
- Modelo de 135 M de parametros: capacidad limitada para razonamiento complejo, codigo y matematicas; riesgo elevado de alucinacion en tareas abiertas.
- Derivado de un modelo base con posibles sesgos heredados de SmolLM2; no se documentan evaluaciones de sesgo o seguridad.
- Sin descargas ni likes en el momento de la consulta: ecosistema de validacion practicamente inexistente.
- Metricas de competicion (KL P99 de 0,3022 nats) medidas sobre un corpus privado no reproducible publicamente.
- El benchmark "Fluid Knowledge" no es un estandar ampliamente reconocido; su comparabilidad con otros modelos es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/artao/tpn-koth-day-c-1207-v1-w1
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Modelo fuente declarado: https://huggingface.co/artao/c43-d8be-b
- TPN Workbench: https://bench.trueperformancenetwork.com
- Modelos TPN Workbench en Hugging Face: https://huggingface.co/models?other=tpn-workbench
