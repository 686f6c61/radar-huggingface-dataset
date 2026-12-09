# artao/tpn-koth-2d-c-1208-v1-w3

## Resumen

tpn-koth-2d-c-1208-v1-w3 es un modelo de generacion de texto derivado de HuggingFaceTB/SmolLM2-135M-Instruct, publicado por el usuario artao dentro de la plataforma True Performance Network (TPN). No se trata de un modelo entrenado desde cero, sino de una variante de SmolLM2-135M-Instruct en formato GGUF F16 que ha sido evaluada y validada por el sistema de competicion "King of the TPN" (koth-2d-c-1208, version 1). El modelo conserva los 134.515.008 parametros del original y se distribuye como un unico fichero GGUF de aproximadamente 0,3 GB.

El interes de esta ficha no reside en capacidades nuevas respecto al modelo base, sino en el proceso de evaluacion de fidelidad que documenta la model card: la variante F16 mantiene un KL medio de 0,00104 respecto al SmolLM2-135M-Instruct original (99,9 % de retencion de predicciones) y un consumo de memoria GPU medido de 710.656 KB. Es, por tanto, un artefacto de benchmarking mas que un modelo con mejoras propias.

Por su tamano (135M parametros) y su naturaleza de modelo conversacional pequeno, resulta relevante para experimentos de cuantizacion, validacion de pipelines de evaluacion y despliegues en entornos con recursos muy limitados, no para tareas de razonamiento complejo o generacion de codigo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-135M-Instruct) |
| Parametros totales | 134.515.008 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | F16 (fichero GGUF F16); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (fichero `SmolLM2-135M-Instruct-f16.gguf`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de SmolLM2-135M-Instruct, un transformer decoder-only de la familia SmolLM2 de Hugging Face, disenado para generacion de texto conversacional con un presupuesto de parametros muy reducido. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en esta variante concreta; la model card no detalla el proceso de entrenamiento del modelo base ni el de esta publicacion.

La innovacion documentada por el autor no esta en el entrenamiento sino en la validacion: el modelo se presenta como ganador de la competicion koth-2d-c-1208 de True Performance Network, con una comprobacion de fidelidad frente al original que reporta un KL medio de 0,00104, una retencion ("Keeps") del 99,9 % y una variacion de perplexity de -0,1 %. Ademas, se indica un KL de 0 nats en P99 sobre el corpus privado de la competicion (puntuacion KL 1,0000). Estos datos proceden de las ejecuciones `f838c7af` (benchmark) y `e2b1c41a` (model_comparison) registradas en TPN Workbench.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada de SmolLM2-135M-Instruct.
- Razonamiento basico y respuesta a instrucciones de complejidad baja, limitado por el tamano del modelo.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el tamano del modelo hace improbable un rendimiento solido en estas tareas.
- Capacidades multilingues: no disponible; el modelo base esta orientado principalmente al ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponible; no se documentan en la model card.
- Compatibilidad con endpoints (tag `endpoints_compatible` en Hugging Face).

## Casos de uso

- Validacion de pipelines de cuantizacion: sirve como referencia F16 contra la que comparar variantes cuantizadas de SmolLM2-135M-Instruct, usando las metricas de KL y retencion que reporta TPN.
- Pruebas de integracion con llama.cpp y Ollama: al ser un GGUF de 0,3 GB, permite verificar rapidamente el funcionamiento de un stack de inferencia local antes de pasar a modelos mayores.
- Prototipado de chatbots conversacionales muy ligeros: adecuado para demos de interfaz y flujos de conversacion donde la latencia y el consumo de memoria son criticos.
- Educacion y experimentacion: util para estudiar el efecto de la cuantizacion F16 sobre la fidelidad de un modelo pequeno con metricas publicadas.
- Generacion de texto de relleno o clasificacion simple en entornos embebidos: su huella de memoria (unos 710 MB de VRAM medidos en GPU) permite ejecutarlo en dispositivos con recursos muy limitados.
- Benchmarking comparativo dentro de TPN Workbench: el modelo esta disenado como sujeto de evaluacion en la competicion koth-2d-c-1208, por lo que encaja en flujos de comparacion automatizada de modelos.

## Benchmarks y rendimiento

| Benchmark | Puntuacion | ± stderr | Setting | Medido |
|---|---:|---:|---|---|
| Fluid Knowledge · F16 | 1,6 | – | 0-shot | 2026-12-02 |

| Check de fidelidad | Comparado con | Cuantizacion | KL medio | Keeps | Perplexity | Medido |
|---|---|---|---:|---:|---:|---|
| Comparison | SmolLM2-135M-Instruct @ `12fd25f` | F16 | 0,00104 | 99,9 % | -0,1 % | 2026-10-23 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 710.656 KB (unos 694 MB) medidos en GPU para el fichero F16, segun la model card.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM libre; el modelo cabe en tarjetas integradas y en GPUs de gama baja.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer actual (RTX 3050, RTX 4060, GTX 1650, etc.) e incluso en muchos iGPU.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera una latencia muy baja en hardware moderno, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---:|---|---|---|---|
| tpn-koth-2d-c-1208-v1-w3 | 134,5 M | no disponible | no disponible | GGUF F16 | Variante evaluada de SmolLM2-135M-Instruct |
| SmolLM2-135M-Instruct | 135 M | no disponible | no disponible | safetensors, GGUF | Modelo base original de Hugging Face |
| SmolLM2-360M-Instruct | 360 M | no disponible | no disponible | safetensors, GGUF | Version mayor de la misma familia, mas capacidad |
| Qwen2.5-0.5B-Instruct | 0,5 B | no disponible | no disponible | safetensors, GGUF | Alternativa de mayor tamano en la misma categoria de modelos pequenos |

No se dispone de datos de rendimiento comparativos entre estos modelos en la informacion proporcionada; la comparativa se limita a parametros, formato y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al heredar SmolLM2-135M-Instruct, es probable que arrastre los sesgos del modelo base, pero no se aporta informacion concreta.
- Riesgo de alucinacion: alto, dado el reducido tamano del modelo (135M parametros) y su naturaleza conversacional; no debe usarse para tareas que requieran precision factual sin verificacion.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada y los idiomas soportados no se especifican; el modelo base esta orientado principalmente al ingles.
- Restricciones de licencia: la licencia no esta disponible en la informacion proporcionada, por lo que no puede confirmarse el uso comercial; debe consultarse la licencia del modelo base SmolLM2-135M-Instruct antes de cualquier despliegue en produccion.
- Caveat de produccion: se trata de un artefacto de competicion y benchmarking, no de un modelo afinado para tareas especificas; su valor esta en la trazabilidad de las metricas de fidelidad, no en capacidades superiores.
- La fecha de creacion indicada (2026-12-09) y las fechas de medicion son posteriores a la fecha actual de redaccion; conviene verificar la vigencia de los datos en la pagina del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/artao/tpn-koth-2d-c-1208-v1-w3
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Modelo fuente citado en la model card: https://huggingface.co/artao/c48-3bb3-f16
- TPN Workbench: https://bench.trueperformancenetwork.com
- Modelos TPN Workbench en Hugging Face: https://huggingface.co/models?other=tpn-workbench
