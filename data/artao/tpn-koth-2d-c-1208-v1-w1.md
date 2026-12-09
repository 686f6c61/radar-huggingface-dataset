# artao/tpn-koth-2d-c-1208-v1-w1

## Resumen

tpn-koth-2d-c-1208-v1-w1 es un modelo de generacion de texto derivado de HuggingFaceTB/SmolLM2-135M-Instruct, publicado por el usuario artao dentro de la plataforma True Performance Network (TPN). No se trata de un modelo entrenado desde cero, sino de una variante optimizada del SmolLM2-135M-Instruct que ha sido seleccionada como ganadora ("King of the TPN") de la competicion interna koth-2d-c-1208, version 1. El modelo se distribuye en formato GGUF y esta pensado para inferencia ligera y conversacional.

La relevancia de esta ficha es limitada: se trata de un artefacto de competicion con cero descargas y cero likes en el momento de la consulta, sin model card convencional ni documentacion sobre datos de entrenamiento, idiomas o licencia. La informacion disponible se limita a metricas de fidelidad respecto al modelo base y a un unico resultado de benchmark (Fluid Knowledge, 1.9 en 0-shot). Cualquier evaluacion practica debe partir de esas cifras y del linaje declarado.

El modelo hereda por tanto las caracteristicas del SmolLM2-135M-Instruct (arquitectura transformer decoder-only de ~135M parametros, contexto corto y orientacion a instrucciones), aunque el autor no detalla modificaciones de arquitectura ni de contexto. Su interes es principalmente como ejemplo de pipeline de optimizacion medido por TPN Workbench, no como modelo de produccion general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-135M-Instruct; no se detalla en la model card) |
| Parametros totales | 134.515.008 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (fichero `model.gguf`; nivel de cuantizacion no especificado) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna ni el proceso de entrenamiento. El modelo declara como base HuggingFaceTB.SmolLM2-135M-Instruct (commit `12fd25f`), un transformer decoder-only de aproximadamente 135 millones de parametros orientado a instrucciones. El artefacto publicado es una variante GGUF generada a partir de `artao/c43-d8be-b` (commit `99f8aadb...`), presumiblemente mediante tecnicas de cuantizacion y/o ajuste fino, aunque el autor no especifica el metodo.

El unico dato tecnico de entrenamiento disponible es la metrica de fidelidad: frente al modelo base, el modelo presenta un KL medio de 0.061 nats (retiene el 94,1 % de las predicciones del original) y un incremento de perplejidad del +4,9 %. En la competicion se reporta ademas un KL de 0.3022 nats en P99 (score KL 0.7392) medido sobre el corpus privado del certamen. No hay informacion sobre numero de tokens de entrenamiento, composicion del dataset, RLHF, DPO ni innovaciones tecnicas adicionales.

## Capacidades

- Generacion de texto conversacional (pipeline declarado: text-generation).
- Orientacion a instrucciones heredada del modelo base SmolLM2-135M-Instruct.
- Compatibilidad declarada con endpoints (`endpoints_compatible` en los tags).
- Uso de imatrix en el proceso de cuantizacion (tag `imatrix`).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Prototipado rapido de chatbots conversacionales: al ser un modelo de ~135M parametros en GGUF, puede ejecutarse en CPU o GPU de gama baja para validar flujos de dialogo antes de migrar a modelos mayores.
- Pruebas de pipelines de inferencia GGUF: util para verificar integraciones con llama.cpp u Ollama en entornos de desarrollo con recursos limitados.
- Experimentacion con tecnicas de cuantizacion e imatrix: sirve como caso de estudio de como afecta la cuantizacion a la fidelidad respecto al modelo original (KL 0.061, retencion del 94,1 %).
- Educacion y demostraciones: su tamano (0,1 GB de repo) permite distribuirlo y ejecutarlo en dispositivos modestos para talleres o demos.
- Benchmarking de infraestructura: util para medir latencia y throughput de stacks de inferencia ligeros sin consumir recursos de GPU dedicada.
- Generacion de texto auxiliar de baja criticidad: borradores cortos, respuestas plantilla o clasificacion simple, siempre con supervision humana dado el riesgo de alucinacion de un modelo de este tamano.

## Benchmarks y rendimiento

| Benchmark | Score | ± stderr | Setting | Medido |
|---|---:|---:|---|---|
| Fluid Knowledge | 1.9 | – | 0-shot | 2026-12-02 |

Metricas de fidelidad respecto al modelo base:

| Check | Comparado con | KL medio | Keeps | Perplejidad | Medido |
|---|---|---:|---:|---:|---|
| Comparison | SmolLM2-135M-Instruct @ `12fd25f` | 0.061 | 94,1 % | +4,9 % | 2026-10-23 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM medida por el autor: 540.672 KB (aproximadamente 528 MB) durante la evaluacion.
- Al tratarse de un modelo de ~135M parametros en GGUF, cabe holgadamente en cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) e incluso en CPU.
- Despliegue recomendado: llama.cpp, Ollama u otros runtimes compatibles con GGUF; el tag `endpoints_compatible` sugiere uso en endpoints de inferencia.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---:|---|---|---|---|
| tpn-koth-2d-c-1208-v1-w1 | 134,5M | no disponible | no disponible | GGUF | Variante de competicion de SmolLM2-135M-Instruct |
| SmolLM2-135M-Instruct | ~135M | no disponible en esta ficha | no disponible en esta ficha | safetensors, GGUF | Modelo base original de HuggingFaceTB |
| Otros modelos ~100-200M | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- Modelo de artefacto de competicion: cero descargas y cero likes en el momento de la consulta, sin validacion comunitaria.
- Licencia no disponible: no puede confirmarse el uso comercial; debe consultarse al autor antes de cualquier despliegue en produccion.
- Idiomas soportados no documentados: no hay garantia de comportamiento en castellano ni en otros idiomas.
- Contexto no documentado: se desconoce la ventana maxima; el modelo base SmolLM2-135M-Instruct tiene contexto limitado, pero no se confirma en esta ficha.
- Riesgo de alucinacion elevado por el reducido tamano (135M parametros) y por la falta de evaluaciones de calidad mas alla de Fluid Knowledge.
- Perdida de fidelidad respecto al original: KL medio de 0.061 y +4,9 % de perplejidad implican que no reproduce exactamente al modelo base.
- Sin informacion sobre sesgos, datos de entrenamiento ni procesos de alineacion (RLHF/DPO).
- No apto para tareas de razonamiento complejo, codigo en produccion ni agentes multi-paso sin validacion adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/artao/tpn-koth-2d-c-1208-v1-w1
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Modelo fuente declarado: https://huggingface.co/artao/c43-d8be-b
- Plataforma de evaluacion TPN Workbench: https://bench.trueperformancenetwork.com
- Otros modelos TPN Workbench: https://huggingface.co/models?other=tpn-workbench
