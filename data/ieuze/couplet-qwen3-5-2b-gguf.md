# ieuze/couplet-qwen3.5-2b-gguf

## Resumen

couplet-qwen3.5-2b-gguf es un modelo de generacion de texto especializado en la composicion de pareados chinos (duilian, 对联), desarrollado por el usuario ieuze a partir del modelo base Qwen/Qwen3.5-2B-Base. El modelo parte del tronco puramente textual de Qwen3.5-2B (arquitectura Qwen3_5ForCausalLM, 1.881.825.088 parametros, con el codificador visual eliminado) y se somete a un post-entrenamiento en tres fases sobre el dataset wb14123/couplet. El resultado es un modelo de 1,88 mil millones de parametros que recibe un verso superior (上联) y genera el verso inferior (下联) respetando reglas metricas de tono (pingze, 平仄), numero de caracteres y estructura de pareado.

La relevancia de este modelo es su especializacion extrema en una tarea linguistica muy concreta del chino clasico, con metricas de exito superiores al 90% en regimen estricto para pareados de estilo antiguo. Se distribuye en formato GGUF cuantizado con calibracion imatrix, pensado para ejecutarse en llama.cpp incluso en hardware de muy bajos recursos (2 vCPU), lo que lo hace accesible para integraciones ligeras. La licencia es AGPL-3.0, heredada del corpus de entrenamiento.

El modelo esta disenado exclusivamente para chino (zh) y para la tarea de pareados; no es un modelo de proposito general. Su interes radica en demostrar como un post-entrenamiento por fases (SFT con LoRA, SFT continuado con augmentacion y GRPO con reglas verificables) puede llevar a un modelo pequeno a un rendimiento muy alto en una tarea con restricciones formales estrictas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3_5ForCausalLM), tronco textual sin codificador visual |
| Parametros totales | 1.881.825.088 (1,88B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | imatrix Q4_K_M, Q8_0 (GGUF) |
| Idiomas soportados | chino (zh) |
| Licencia | AGPL-3.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo se construye sobre el tronco de texto puro de Qwen3.5-2B-Base, una arquitectura transformer decoder-only de 1,88B parametros a la que se ha retirado el codificador visual, quedando como modelo causal de lenguaje. Sobre esta base se aplica un post-entrenamiento v2 en tres fases: una primera fase de SFT con LoRA, una fase 1.5 de SFT continuado que incorpora inversion de tonos (pingze flip) y BPE-dropout, y una fase 2 de GRPO (Group Relative Policy Optimization) con reglas de metrica verificables. El BPE-dropout y la augmentacion de tonos buscan robustecer la alineacion de caracteres y la correccion tonal frente a variaciones de tokenizacion.

Los datos de entrenamiento provienen del dataset wb14123/couplet, un corpus de pareados chinos. La innovacion tecnica principal es el uso de GRPO con recompensas basadas en reglas formales verificables (numero de caracteres, estructura tonal, correspondencia semantica), lo que permite optimizar directamente el cumplimiento de la metrica del pareado en lugar de depender solo de la imitacion supervisada. La exportacion a GGUF emplea calibracion imatrix para preservar la calidad en cuantizaciones bajas.

## Capacidades

- Generacion de pareados chinos: dado un verso superior (上联), produce el verso inferior (下联) con correspondencia de caracteres y estructura.
- Cumplimiento de reglas metricas: respeta numero de caracteres, patrones de tono (pingze) y estructura de pareado clasico.
- Estilo antiguo (古风) y estilo moderno (现代): el modelo maneja ambos registros con distinta tasa de exito.
- Manejo de caracteres de alta frecuencia como 「的」 en contextos BPE complejos, con alineacion de numero de caracteres.
- Inferencia determinista: recomendado temperature=0.0 y repeat_penalty=1.0 para evitar penalizar repeticiones y palindromos propios del pareado.
- No soporta tool calling, function calling, agentes, vision ni audio (segun la informacion disponible).
- Capacidad multilingue limitada al chino.

## Casos de uso

- Generacion automatica de pareados para decoracion y eventos: el modelo recibe un verso superior y produce el inferior con metrica correcta, adecuado para bodas, festividades y decoracion de interiores donde se requiere un pareado formal en chino clasico.
- Herramientas educativas de poesia china: integrado en una aplicacion de aprendizaje, permite al estudiante proponer un verso superior y obtener un verso inferior de referencia que respeta las reglas de tono y estructura.
- Generacion de contenido para calendarios y tarjetas de Año Nuevo chino (chunlian, 春联): produccion de pareados festivos de estilo antiguo con alta tasa de exito estricto (97% en la variante Q4_K_M con FastAPI y fallback).
- Juegos y pasatiempos linguisticos: motor de generacion de pareados para juegos de palabras o competiciones de duilian, con inferencia determinista y baja latencia (P50 de 810-916 ms en 2 vCPU).
- Investigacion en post-entrenamiento con recompensas verificables: el modelo sirve como caso de estudio de GRPO aplicado a tareas con reglas formales, replicable en entornos de bajos recursos.
- Despliegue en entornos edge o de bajos recursos: gracias a su tamano (1,19 GiB en Q4_K_M) y a su ejecucion en llama.cpp sobre 2 vCPU, puede integrarse en servicios ligeros o dispositivos con recursos limitados.
- Filtrado y validacion de pareados: puede usarse como generador de candidatos en pipelines de curaduria de corpus de duilian, con verificacion posterior de metrica.

## Benchmarks y rendimiento

Resultados publicados en la model card (v2), con FastAPI y fallback, sobre 2 vCPU:

| Metrica | Q4_K_M | Notas |
|---|---|---|
| Throughput (pp16 / tg12) | 55,9 / 17,0 t/s | 2 vCPU |
| Estilo antiguo strict (FastAPI) | 97,0% | P50 810 ms |
| Estilo moderno strict (FastAPI) | 86,0% | P50 916 ms |
| Con 「的」 BPE留出 strict (FastAPI) | 92,0% | Alineacion de caracteres 100%, P50 662 ms |

Resultados en modo greedy sin fallback (2 vCPU):

| Metrica | Valor |
|---|---|
| Estilo antiguo strict | 94,0% (Meter 0,953) |
| Estilo moderno strict | 66,0% (+20,0% respecto a v1) |
| Con 「的」 BPE留出, alineacion de caracteres | 96,0% (v1: 34,0%) |
| Con 「的」 BPE留出, strict | 82,0% (v1: 14,0%) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,2 GiB para Q4_K_M y 1,9 GiB para Q8_0 (tamanos de archivo; la VRAM real depende del contexto y del backend).
- GPU recomendadas: cualquier GPU consumer con al menos 2-3 GB de VRAM libre; el modelo esta pensado para ejecucion en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (GTX 1050 en adelante) e incluso en CPU con 2 vCPU.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, y cualquier runtime compatible con GGUF; los endpoints son compatibles (tag endpoints_compatible).
- Latencia y throughput: 55,9 t/s de prompt processing y 17,0 t/s de generacion en 2 vCPU con Q4_K_M; latencia P50 de 810-916 ms por pareado en configuracion FastAPI con fallback.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. La comparativa cualitativa con el modelo base es la siguiente:

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| couplet-qwen3.5-2b-gguf | 1,88B | no disponible | Pareados chinos | AGPL-3.0 | GGUF |
| Qwen/Qwen3.5-2B-Base | 2B (aprox.) | no disponible | Proposito general | Apache-2.0 | safetensors |
| Modelos especializados en duilian | no disponible | no disponible | Pareados chinos | no disponible | no disponible |

El modelo base Qwen3.5-2B-Base es de proposito general y no esta especializado en pareados; este modelo lo supera en la tarea concreta gracias al post-entrenamiento, a costa de perder capacidades generales y de adoptar una licencia mas restrictiva (AGPL-3.0).

## Limitaciones y advertencias

- Especializacion estrecha: el modelo solo esta entrenado para generar pareados chinos; no es adecuado para generacion de texto general, codigo, matematicas ni razonamiento.
- Solo chino: no soporta otros idiomas.
- Licencia AGPL-3.0: impone obligaciones de copyleft sobre obras derivadas y su uso en servicios en red; puede ser incompatible con productos comerciales cerrados. La licencia se hereda del corpus wb14123/couplet, mientras que el modelo base es Apache-2.0.
- Riesgo de alucinacion: aunque las metricas formales son altas, el contenido semantico del pareado puede ser incoherente o repetitivo; se recomienda verificacion posterior en produccion.
- Dependencia del fallback: las tasas de exito estricto mas altas (97% en estilo antiguo) se obtienen con un mecanismo de fallback en FastAPI; en modo greedy puro bajan al 94% (antiguo) y 66% (moderno).
- Estilo moderno mas debil: el rendimiento en estilo moderno es notablemente inferior al estilo antiguo (66% strict en greedy).
- Longitud de contexto no documentada: se desconoce la ventana de contexto efectiva del modelo base tras el post-entrenamiento.
- Sin datos de sesgos: no se han publicado evaluaciones de sesgo en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/ieuze/couplet-qwen3.5-2b-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B-Base
- Dataset de entrenamiento: https://huggingface.co/datasets/wb14123/couplet
- llama.cpp: https://github.com/ggml-org/llama.cpp
