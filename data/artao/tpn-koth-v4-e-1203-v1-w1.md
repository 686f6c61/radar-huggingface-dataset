# artao/tpn-koth-v4-e-1203-v1-w1

## Resumen

tpn-koth-v4-e-1203-v1-w1 es un modelo de generacion de texto derivado de HuggingFaceTB/SmolLM2-135M-Instruct, publicado por el usuario artao en Hugging Face. Se trata de la version ganadora ("King of the Hill") del concurso koth-v4-e-1203 (version 1) organizado por True Performance Network, una plataforma de evaluacion comparativa de modelos. El modelo se distribuye unicamente en formato GGUF y esta pensado para inferencia local ligera.

El modelo conserva la arquitectura original de SmolLM2-135M-Instruct, un transformer decoder-only de 134.515.008 parametros totales (segun los safetensors del modelo base), con una ventana de contexto de 8.192 tokens en su version original. El repositorio ocupa aproximadamente 0,1 GB, lo que lo situa en la categoria de modelos ultraligeros aptos para CPU y GPUs de gama baja.

La relevancia de esta ficha es limitada: se trata de un artefacto de competicion con cero descargas y cero likes en el momento de la consulta, sin licencia declarada ni idiomas especificados, y con un unico resultado de benchmark publicado (Fluid Knowledge, 1,9 en 0-shot). Su interes radica en el proceso de cuantizacion con imatrix y en las metricas de fidelidad respecto al modelo base, no en capacidades de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-135M-Instruct) |
| Parametros totales | 134.515.008 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base SmolLM2-135M-Instruct soporta 8.192 tokens) |
| Tipos de cuantizacion | GGUF con cuantizacion asistida por imatrix (nivel de bits no especificado) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (`model.gguf`) |

## Arquitectura y entrenamiento

La arquitectura es la de SmolLM2-135M-Instruct: un transformer decoder-only con atencion causal, disenado por Hugging Face para entornos con recursos limitados. No se dispone de informacion sobre el proceso de entrenamiento original dentro de la informacion proporcionada (numero de tokens, composicion del dataset, uso de RLHF o DPO). El modelo base SmolLM2 se entreno sobre un corpus multimillonario de tokens segun la documentacion publica de Hugging Face, pero esos detalles no se reproducen aqui al no estar en la fuente consultada.

La innovacion tecnica de esta variante concreta es el proceso de cuantizacion: se ha generado un archivo GGUF empleando imatrix (matriz de importancia), una tecnica que pondera los pesos segun su relevancia para reducir la perdida de calidad en cuantizaciones de baja precision. El resultado se evaluo con una comprobacion de fidelidad frente al modelo base: un KL medio de 0,061 nats (94,1 % de retencion de predicciones, "Keeps"), con un incremento de perplejidad del 4,9 % respecto a SmolLM2-135M-Instruct. Ademas, el modelo obtuvo un KL de 0,3022 nats en el percentil 99 sobre el corpus privado de la competicion (puntuacion KL de 0,7392). El consumo de memoria GPU medido durante la evaluacion fue de 540.672 KB (aproximadamente 528 MB).

## Capacidades

- Generacion de texto conversacional: hereda la capacidad de instruccion y dialogo de SmolLM2-135M-Instruct.
- Razonamiento basico y respuesta a instrucciones de complejidad baja, limitado por su tamano de 135M parametros.
- Generacion de codigo y matematicas elementales: capacidad muy limitada por el reducido numero de parametros.
- Tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado; improbable a este tamano.
- Capacidades multilingues: no disponibles; el modelo base esta predominantemente en ingles.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.
- Etiquetas think: no mencionadas en la model card.

## Casos de uso

- Prototipado rapido de pipelines de generacion de texto: por su tamano de 0,1 GB y ~528 MB de VRAM medida, permite validar integraciones (APIs, formato de salida, streaming) en segundos sin consumir recursos de GPU dedicada.
- Inferencia en dispositivos de borde y CPU: el formato GGUF y el bajo consumo permiten ejecutarlo en Raspberry Pi, portatiles sin GPU o contenedores con limites estrictos de memoria.
- Pruebas de regresion de cuantizacion: util como caso de estudio para evaluar el impacto de imatrix comparando su KL de 0,061 y su retencion del 94,1 % frente al modelo base en pipelines de compresion de modelos.
- Generacion de texto auxiliar de baja criticidad: autocompletado, etiquetado simple o respuestas plantilla donde la latencia y el coste importan mas que la calidad absoluta.
- Educacion y demostraciones: modelo adecuado para ensenar conceptos de cuantizacion, fidelidad KL y evaluacion de modelos en cursos o talleres, dado su tamano manejable.
- Baseline en experimentos de destilacion o fine-tuning: punto de partida ligero para comparar tecnicas de ajuste sin necesidad de infraestructura grande.
- Filtrado o clasificacion de texto simple en entornos con restricciones de memoria, siempre que se valide la calidad con datos propios.

## Benchmarks y rendimiento

| Benchmark | Puntuacion | ± stderr | Setting | Fecha |
|---|---:|---:|---|---|
| Fluid Knowledge | 1,9 | – | 0-shot | 2026-12-02 |

| Comprobacion de fidelidad | Comparado con | KL medio | Keeps | Perplejidad | Fecha |
|---|---|---:|---:|---:|---|
| Comparison | SmolLM2-135M-Instruct @ 12fd25f | 0,061 | 94,1 % | +4,9 % | 2026-10-23 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 528 MB medidos durante la evaluacion (540.672 KB), segun la model card.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM libre; tambien funciona en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer (GTX 1050, RTX 3050, RTX 4090, etc.) e incluso en iGPU con memoria unificada suficiente.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; los tags indican compatibilidad con endpoints (`endpoints_compatible`).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; a 135M parametros se espera un throughput alto en CPU moderna, pero no hay cifras medidas publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---:|---|---|---|---|
| tpn-koth-v4-e-1203-v1-w1 | 134,5M | no disponible | no disponible | GGUF | Variante cuantizada con imatrix de SmolLM2-135M-Instruct |
| SmolLM2-135M-Instruct | 135M | 8.192 tokens | Apache 2.0 (modelo base) | safetensors, GGUF | Modelo original de Hugging Face; referencia de fidelidad |
| SmolLM2-360M-Instruct | 360M | 8.192 tokens | Apache 2.0 | safetensors, GGUF | Alternativa mayor de la misma familia, mas capaz |
| Qwen2.5-0.5B-Instruct | 494M | 32.768 tokens | Apache 2.0 | safetensors, GGUF | Alternativa de mayor tamano y contexto, mas calidad |

La licencia del modelo derivado no esta declarada, aunque el modelo base SmolLM2-135M-Instruct se distribuye bajo Apache 2.0. Se recomienda verificar los terminos antes de un uso comercial.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al heredar de SmolLM2-135M-Instruct, es probable que arrastre sesgos del corpus de entrenamiento original (no verificados en la informacion disponible).
- Riesgo de alucinacion: alto en tareas de conocimiento factual, dado el reducido numero de parametros (135M) y la cuantizacion aplicada.
- Limitaciones de contexto e idioma: la longitud de contexto no se especifica en la ficha; los idiomas soportados no estan declarados. El modelo base esta orientado principalmente al ingles.
- Restricciones de licencia: la licencia no esta disponible, lo que impide confirmar si el uso comercial esta permitido. El modelo base es Apache 2.0, pero la variante derivada no declara terminos propios.
- Caveat de produccion: es un artefacto de competicion con cero descargas y cero likes; no hay evidencia de uso en produccion ni de mantenimiento. La perdida de fidelidad del 5,9 % (Keeps 94,1 %) y el aumento de perplejidad del 4,9 % implican degradacion respecto al modelo original.
- El unico benchmark publicado (Fluid Knowledge, 1,9) es insuficiente para evaluar capacidades generales; se recomienda validacion propia antes de cualquier despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/artao/tpn-koth-v4-e-1203-v1-w1
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Modelo fuente declarado: https://huggingface.co/artao/c43-d8be-b
- True Performance Network (evaluacion): https://bench.trueperformancenetwork.com
- Listado de modelos TPN Workbench: https://huggingface.co/models?other=tpn-workbench
