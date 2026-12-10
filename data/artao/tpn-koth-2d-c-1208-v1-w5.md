# artao/tpn-koth-2d-c-1208-v1-w5

## Resumen

tpn-koth-2d-c-1208-v1-w5 es un modelo de generacion de texto derivado de HuggingFaceTB/SmolLM2-135M-Instruct, publicado por el usuario artao en el marco de la competicion "King of the TPN" (koth-2d-c-1208, version 1) organizada por True Performance Network. No se trata de un modelo entrenado desde cero, sino de una variante afinada o cuantizada del SmolLM2-135M-Instruct que ha sido evaluada y validada por el banco de pruebas TPN Workbench, con verificacion de fidelidad respecto al modelo original.

El modelo conserva la arquitectura del SmolLM2-135M-Instruct: un transformer decoder-only de aproximadamente 134,5 millones de parametros, disenado para generacion de texto conversacional en entornos con recursos muy limitados. Su relevancia radica en el contexto de la competicion TPN, que mide la fidelidad de modelos derivados (cuantizaciones, destilaciones o ajustes) frente a su modelo base mediante divergencia KL token a token, ademas de benchmarks de conocimiento y consumo de memoria GPU.

El artefacto publicado es un unico fichero `model.gguf` con un consumo medido de 550.912 KB (aproximadamente 538 MB) de memoria GPU, y una fidelidad del 94,4 % respecto al SmolLM2-135M-Instruct original segun la metrica "Keeps" del banco TPN. Es, por tanto, un modelo de nicho orientado a experimentacion con tecnicas de compresion y evaluacion, no un modelo de proposito general para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-135M-Instruct) |
| Parametros totales | 134.515.008 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF (fichero `model.gguf`); nivel de cuantizacion no especificado |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de SmolLM2-135M-Instruct, un transformer decoder-only de 135 millones de parametros desarrollado por Hugging Face. No se dispone en la informacion proporcionada de detalles sobre el proceso de entrenamiento especifico de esta variante: no se indica el numero de tokens de ajuste, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o destilacion. La model card unicamente documenta el modelo base y el commit de origen (`artao/c43-d8be-a` en `323dff271296fff9b7f33ad880b1924e99fde04c`).

La innovacion tecnica documentada no reside en la arquitectura, sino en el proceso de evaluacion: el modelo ha sido validado por TPN Workbench con una comparacion de fidelidad frente al SmolLM2-135M-Instruct en el commit `12fd25f`, obteniendo una divergencia KL media de 0,0573 nats (equivalente a un 94,4 % de retencion de las predicciones del siguiente token del original) y un incremento de perplejidad del 4,6 %. Adicionalmente, se reporta una puntuacion KL de 0,309 nats en el percentil 99 sobre el corpus privado de la competicion, con una puntuacion KL de competicion de 0,7342.

## Capacidades

- Generacion de texto conversacional, heredada de SmolLM2-135M-Instruct.
- Razonamiento basico y respuesta a instrucciones en formato chat, segun el modelo base.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada (el modelo base SmolLM2 esta orientado principalmente a ingles).
- Capacidades especiales (vision, audio, modo thinking): no disponibles; el modelo es exclusivamente de texto.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere despliegue mediante Inference Endpoints de Hugging Face.

## Casos de uso

- Experimentacion con tecnicas de compresion y cuantizacion: el modelo sirve como referencia para estudiar como afecta la cuantizacion GGUF a la fidelidad de un modelo pequeno, gracias a las metricas KL y de perplejidad publicadas frente al original.
- Evaluacion de pipelines de benchmarking: util para validar herramientas como lm-eval o TPN Workbench en entornos controlados con modelos de 135M de parametros y consumo de memoria inferior a 1 GB.
- Prototipado rapido de asistentes conversacionales en local: al caber en cualquier GPU consumer e incluso en CPU, permite iterar sobre prompts y flujos de chat sin infraestructura dedicada.
- Pruebas de integracion en CI/CD: su tamano reducido y formato GGUF facilitan incluirlo en tests automatizados de pipelines de inferencia (llama.cpp, Ollama) sin coste significativo de recursos.
- Educacion y demostraciones: adecuado para explicar conceptos de destilacion, fidelidad de modelos y evaluacion KL en charlas o cursos, dado que su comportamiento esta bien caracterizado frente al modelo base.
- Investigacion sobre el impacto de variantes afinadas en modelos pequenos: permite comparar el rendimiento del derivado frente al SmolLM2 original en tareas de conocimiento fluido (Fluid Knowledge, 8,5 puntos en 0-shot).

## Benchmarks y rendimiento

| Benchmark | Puntuacion | ± stderr | Setting | Fecha |
|---|---:|---:|---|---|
| Fluid Knowledge | 8,5 | – | 0-shot | 2026-12-02 |

| Metrica de fidelidad | Comparado con | KL media | Keeps | Perplejidad | Fecha |
|---|---|---:|---:|---:|---|
| Comparison | SmolLM2-135M-Instruct @ `12fd25f` | 0,0573 | 94,4 % | +4,6 % | 2026-10-23 |

Adicionalmente, la model card reporta una puntuacion KL de 0,309 nats en P99 sobre el corpus privado de la competicion (KL score de competicion: 0,7342) y un consumo medido de 550.912 KB de memoria GPU. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 538 MB segun la medicion de TPN Workbench (550.912 KB); el nivel de cuantizacion GGUF concreto no se especifica.
- GPU recomendadas: cualquier GPU consumer con al menos 1 GB de VRAM es suficiente; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (GTX 1050, RTX 3050, RTX 4090, etc.) e incluso en sistemas integrados.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF; la etiqueta `endpoints_compatible` sugiere soporte para Inference Endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---:|---|---|---|---|
| tpn-koth-2d-c-1208-v1-w5 | 134,5 M | no disponible | GGUF | no disponible | Derivado de SmolLM2-135M-Instruct con 94,4 % de fidelidad |
| SmolLM2-135M-Instruct | 135 M | no disponible | safetensors, GGUF | Apache 2.0 (modelo base) | Modelo original de Hugging Face |
| Modelos comparables de ~135M | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de otros derivados en la informacion proporcionada |

La comparacion mas directa es con su modelo base, SmolLM2-135M-Instruct, del que se diferencia por una perdida de fidelidad del 5,6 % (Keeps 94,4 %) y un incremento de perplejidad del 4,6 %. No se dispone de informacion sobre otros modelos de la competicion koth-2d-c-1208 para una comparativa mas amplia.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion proporcionada; al heredar el comportamiento de SmolLM2-135M-Instruct, es previsible que arrastre los sesgos del modelo base.
- Riesgo de alucinacion: alto, inherente a un modelo de 135M de parametros con capacidad limitada de razonamiento y conocimiento factual.
- Limitaciones de contexto e idioma: la longitud de contexto no esta documentada en la ficha; el modelo base esta orientado principalmente al ingles, por lo que el rendimiento en castellano puede ser limitado.
- Restricciones de licencia: la licencia no esta disponible en la informacion proporcionada, por lo que no se puede confirmar el uso comercial; debe verificarse antes de cualquier despliegue en produccion.
- Caveat de produccion: es un artefacto de competicion con cero descargas y cero likes en el momento de la consulta, sin garantias de mantenimiento ni soporte; no se recomienda para cargas de trabajo criticas.
- La fidelidad del 94,4 % implica que aproximadamente 1 de cada 18 predicciones del siguiente token difiere del modelo original, lo que puede acumularse en generaciones largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/artao/tpn-koth-2d-c-1208-v1-w5
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Repositorio de origen: https://huggingface.co/artao/c43-d8be-a
- TPN Workbench: https://bench.trueperformancenetwork.com
- Modelos TPN Workbench en Hugging Face: https://huggingface.co/models?other=tpn-workbench
- Grafico de benchmarks (light): https://bench.trueperformancenetwork.com/api/coordinator/charts/ac4f5e296d3bff184712eb37e4301a38ceef6835ab50d66b9e0a57b750b14507.png
- Grafico de benchmarks (dark): https://bench.trueperformancenetwork.com/api/coordinator/charts/af391ffe6c01daeb6eb26f0135f49044c3400f5251469f66c8dd5191cff7aa17.png
