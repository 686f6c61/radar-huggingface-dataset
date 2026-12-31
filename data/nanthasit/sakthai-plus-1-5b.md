# Nanthasit/sakthai-plus-1.5b

## Resumen

SakThai Plus 1.5B es un ajuste fino por instrucciones (SFT) del modelo Qwen2.5-1.5B-Instruct, desarrollado por el usuario Nanthasit y publicado en Hugging Face. Su proposito principal es especializarse en tool calling y function calling, con un formato de salida estructurado orientado a agentes conversacionales, y con enfasis en la inferencia ligera, incluyendo CPU.

El modelo tiene 1.543.714.304 parametros y se distribuye como pesos completos fusionados (merged) en formato safetensors, listo para usarse con transformers y con soporte declarado para llama.cpp. La model card lo marca explicitamente como obsoleto (deprecated) y recomienda modelos mas recientes de la misma familia, como sakthai-context-1.5b-tools-sft-v7 o sakthai-context-3b-merged-v8.1.

Es relevante en el contexto de agentes locales y despliegues en el borde: un modelo de 1.5B con funcion de llamada a herramientas puede ejecutarse en hardware modesto (CPU o GPUs de consumo) y servir como componente de enrutamiento de acciones en sistemas agente. La licencia Apache 2.0 permite uso comercial sin restricciones significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen2 / Qwen2.5) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | No es un modelo MoE |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (safetensors; compatible con llama.cpp segun etiquetas) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (pesos completos fusionados) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-1.5B-Instruct, un transformer decoder-only de la familia Qwen2.5. Sobre esa base se aplico un ajuste fino supervisado (SFT) mediante LoRA con el metodo rsLoRA (etiqueta `rsLoRA` en el repositorio), seguido de una fusion de pesos (merged) para producir un modelo de pesos completos utilizable directamente sin adaptadores. Los conjuntos de datos declarados son `Nanthasit/sakthai-combined-v13` y `Nanthasit/sakthai-irrelevance-supplement`, orientados respectivamente al entrenamiento combinado de tool calling y a la gestion de preguntas irrelevantes en las que el modelo debe abstenerse de emitir una llamada a herramienta. No se indican el numero de tokens de entrenamiento ni la composicion detallada del dataset. No se menciona RLHF ni DPO.

Como innovacion practica destacable, la model card documenta un formato de salida especifico para llamadas a herramienta consistente en un bloque `<tool_call>` con un objeto JSON que contiene `name` y `arguments`, y un parametro de inferencia recomendado (temperature 0.3, top_p 0.9, max_new_tokens 256). La familia incorpora evaluacion con BFCL v3 Non-Live AST y un espacio de seguimiento (leaderboard) de resultados.

## Capacidades

- Generacion de texto conversacional con rol de asistente.
- Tool calling y function calling con formato de salida JSON estructurado (`<tool_call>` con `name` y `arguments`).
- Soporte para agentes y razonamiento multi-paso basado en llamadas a herramientas.
- Gestion de preguntas irrelevantes: el modelo puede abstenerse de llamar a una herramienta cuando no procede (senalado por el dataset de supplemento de irrelevancia).
- Capacidad multilingue limitada al ingles; el autor no declara otros idiomas para este modelo.
- Inferencia en CPU declarada como caso de uso valido (etiqueta `cpu-inference`).
- Compatibilidad con llama.cpp y con text-generation-inference / endpoints (etiquetas del Hub).

## Casos de uso

- Enrutado de intenciones en agentes locales: el modelo examina la peticion del usuario y emite la llamada a herramienta correspondiente en JSON, permitiendo integrarlo como primera etapa de un pipeline agente en hardware sin GPU dedicada.
- Automatizacion de correo y notificaciones: a partir de instrucciones en lenguaje natural, genera llamadas estructuradas a funciones como `send_email` con destinatario, asunto y cuerpo, tal como muestra el ejemplo de la model card.
- Consulta de APIs de terceros: el modelo puede transformar preguntas del usuario (por ejemplo, "que tiempo hace en Bangkok") en invocaciones `get_weather` con los parametros extraidos, sirviendo de capa de traduccion lenguaje natural a API.
- Asistentes por voz o de bajo consumo en el borde: por su tamano de 1.5B y su soporte de inferencia en CPU, es adecuado para dispositivos embebidos o portatiles donde no hay GPU.
- Abstenccion ante peticiones fuera de dominio: gracias al dataset de irrelevancia, puede utilizarse como filtro que decide no invocar ninguna herramienta cuando el usuario hace una pregunta no accionable.
- Evaluacion y prototipado rapido de pipelines de function calling: su formato determinista y su inferencia recomendada (temperature 0.3) facilitan pruebas automatizadas de agentes antes de escalar a modelos mayores de la misma familia.
- Clasificacion y extraccion de campos para formularios o backend: el modelo puede convertir texto libre en objetos JSON usables por servicios internos, aunque con las cautelas de validacion necesarias en produccion.

## Benchmarks y rendimiento

La model card no publica resultados especificos de benchmarks para este modelo concreto (sakthai-plus-1.5b), pero si tabula resultados de la familia SakThai en BFCL v3 Non-Live AST y en dos selectores de "bench-v2". Los datos de la familia informados incluyen, entre otros: `3b-merged-v8.1` con 86.5% BFCL AST, `1.5b-tools-sft-v7` con 65.6% BFCL AST, y `0.5b-merged-v8` con 47.6% BFCL AST. Para este modelo en particular, la fila correspondiente no aparece en la tabla de la model card; por tanto:

No se han publicado resultados de benchmarks especificos para sakthai-plus-1.5b en la informacion disponible.

Otras metricas galardonadas por la model card (bench-v2 selection y strict) se informan para versiones de la familia, no para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos FP16 de ~3.1 GB (1.54B parametros), se puede ejecutar con unos 4 GB de VRAM o incluso en CPU; en cuantizaciones de 8 bits (no archivadas en el repo) rondaria 1.5–2 GB.
- GPU recomendadas: cualquier GPU con 4–6 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4090, A100, H100); el modelo aprovecha mejor memoria con GPU de gama media.
- Cabe en GPU de consumo: si, con holgura en RTX 3060 y superiores; el autor declara soporte para CPU inference.
- Opciones de despliegue: transformers (formato nativo safetensors), llama.cpp (etiqueta `llama-cpp`), y text-generation-inference / endpoints compatibles (etiquetas `text-generation-inference` y `endpoints_compatible`). Ollama y vLLM no se mencionan explicitamente.
- Latencia y throughput estimados: no disponible. El tamano del repo (18.5 GB) y las etiquetas indican que existe material adicional (adaptadores, datasets, etc.) ademas de los pesos, pero no se reportan cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto | BFCL v3 AST | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SakThai Plus 1.5B (este) | 1.54B | Pesos completos (merged) | No disponible | No publicado para esta variante | Apache 2.0 | Repo Hugging Face (deprecated) |
| SakThai 1.5B tools-sft v7 | 1.5B | Adaptador LoRA | No disponible | 65.6% | Apache 2.0 (familia) | Repo Hugging Face |
| SakThai 3B merged v8.1 | 3B | Pesos completos | No disponible | 86.5% | Apache 2.0 (familia) | Repo Hugging Face |
| Qwen2.5-1.5B-Instruct (base) | 1.54B | Pesos completos | Publicado por el base (no disponible aqui) | No disponible | Apache 2.0 | Repo Hugging Face |

La comparativa con el Qwen2.5-1.5B-Instruct original no aporta resultados de BFCL en la informacion proporcionada; la diferencia esperada es la especializacion en formato de tool calling y gestion de irrelevancia. La familia SakThai ofrece versiones de 0.5B y 3B que permiten escalar o reducir segun los requisitos de despliegue.

## Limitaciones y advertencias

- Modelo marcado como obsoleto (DEPRECATED) por el propio autor; se recomienda utilizar variantes mas recientes de la familia SakThai.
- Soporte linguistico limitado al ingles; no hay evaluacion declarada para castellano u otros idiomas.
- No hay datos publicados de contexto maximo para esta variante; conviene verificar la configuracion del base Qwen2.5-1.5B-Instruct antes de asumir ventanas largas.
- Riesgo de alucinacion en generacion de nombres de funciones y argumentos JSON; es imprescindible validar esquemas y parametros en el lado servidor.
- El formato de salida (`<tool_call>` con JSON) no es un estandar universal; requiere adaptacion del parser y del cliente.
- El repo pesa 18.5 GB por artefactos adicionales; al descargar conviene filtrar los archivos necesarios para evitar transferencias innecesarias.
- Licencia Apache 2.0 permite uso comercial, pero no se documentan condiciones adicionales del autor; revisar si el proyecto SakThai anade terminos propios.
- No se reportan tasas de abstenccion ni falsos positivos en llamadas a herramienta para esta variante concreta, lo que afecta a la fiabilidad en produccion sin pruebas propias.
- Benchmarks de familia no son directamente extrapolables a esta variante; realizar evaluacion con el propio conjunto de tareas antes de adoptarla.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-plus-1.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset combinado: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v13
- Dataset de supplemento de irrelevancia: https://huggingface.co/datasets/Nanthasit/sakthai-irrelevance-supplement
- Leaderboard de la familia SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Variante recomendada 3B: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1
- Variante recomendada 1.5B: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v7
- Variante 0.5B: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
