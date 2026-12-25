# Adamyno/Qwen3.5-4B-hu-v0.7

## Resumen
Qwen3.5-4B-hu-v0.7 es un fine-tuning mediante LoRA del modelo base Qwen/Qwen3.5-4B, desarrollado por el usuario Adamyno y publicado como adaptacion experimental de la comunidad para el idioma hungaro (magyar). El objetivo es que el modelo de 4 mil millones de parametros del que parte produzca texto natural y preciso en hungaro (conversacion, cuestiones tecnicas y de administracion de sistemas, resumenes de documentos) sin degradar sus capacidades de programacion (C/C++, Python, Bash/Linux), logica y uso de herramientas (tool-use).

Se publica como adaptador PEFT (formato safetensors) y tambien con pesos en GGUF, bajo licencia Apache 2.0, con soporte declarado para hungaro e ingles. La version `v0.7` (rama `main`) corresponde al ajuste supervisado calibrado (`calib_sft_v7`) orientado a conversacion natural y equilibrio; existe una version hermana `v0.4` en otra rama enfocada en uso de herramientas y preservacion de conocimiento. Su relevancia radica en que ofrece una opcion ligera y local (evaluada sobre 3x RTX 2080 Ti) para interaccion en hungaro con buenas cifras medidas en tool-use y preservacion de razonamiento, aunque sin ganancias significativas en codigo respecto al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen3.5 (hibrida con Gated DeltaNet segun la model card citada; adaptador LoRA sobre Qwen/Qwen3.5-4B) |
| Parametros totales | No disponible (el ID indica 4B; el recuento de parametros del repositorio figura como no verificado y no se debe inferir tamano de pesos a partir de el) |
| Parametros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | Hasta 32768 tokens en los ejemplos de despliegue con llama-server (`--ctx-size 32768`); no se especifica el maximo oficial |
| Tipos de cuantizacion | Se evalua con GGUF `Q8_0`; el repositorio incluye formato GGUF, aunque no se detalla la lista completa de cuantizaciones publicadas |
| Idiomas soportados | Hungaro (hu), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) y GGUF |

## Arquitectura y entrenamiento
El modelo es un adaptador LoRA (libreria PEFT) montado sobre Qwen/Qwen3.5-4B. La model card indica que el modelo base emplea una arquitectura Qwen3.5 hibrida con Gated DeltaNet, y que el despliegue recomendado es una version reciente de `llama.cpp` con soporte para esa arquitectura. El ajuste se presenta como un SFT calibrado (`calib_sft_v7`, version v0.4) orientado a conversacion en hungaro, redaccion tecnica y administrativa, resumenes de documentos, con preservacion de capacidades de codigo y tool-use. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

La model card destaca que el modo de razonamiento (etiquetas think) del modelo base permanece activo tras el SFT: en una muestra de 36 tareas de LiveCodeBench con `max_tokens=32768` y `enable_thinking=True`, el modelo obtiene 58,33% frente al 55,56% del base. La evaluacion se realizo en hardware propio (3x RTX 2080 Ti) con protocolo fijado (temperature=0, top_p=1, top_k=1, modo no-thinking salvo donde se indica), usando GGUF Q8_0 en llama-server.

## Capacidades
- Generacion de texto y conversacion en hungaro con estilo natural, y tambien en ingles segun los idiomas declarados.
- Redaccion tecnica, administrativa y de soporte (preguntas tecnicas, administracion de sistemas, resumenes de documentos).
- Razonamiento logico y matematico en hungaro (medidor interno de logica hungara y medidor tipo GSM).
- Programacion en C/C++, Python y Bash/Linux, con nivel aproximado al modelo base (sin mejora significativa).
- Tool calling / function calling con formato Qwen (`<tool_call>`) y plantilla de chat oficial; en el medidor ToolWorld v3.1 sube del 32,29% (base) al 48,44%, con 100% en el subtest wildcard de Bash.
- Modo de razonamiento (etiquetas think) preservado mediante `enable_thinking=True`.
- Comportamiento de preferencia por admitir incertidumbre antes que inventar respuestas, segun la model card.

## Casos de uso
- Atencion tecnica y soporte en hungaro: respuestas en lenguaje natural sobre cuestiones de administracion de sistemas y diagnostico (por ejemplo, servicios escuchando en 127.0.0.1), aprovechando el buen resultado en el subtest wildcard de Bash (100%).
- Generacion de codigo en produccion en C/C++, Python y Bash: el modelo mantiene el nivel del base (LiveCodeBench v6 51,0% frente a 52,5%, diferencia no significativa), por lo que es adecuado como asistente integrado en pipelines existentes sin esperar mejora de especialista.
- Asistente con uso de herramientas en entornos locales: la mejora en ToolWorld v3.1 (48,44% frente a 32,29%) lo hace util para flujos de function calling simples en agentes domesticos con contexto de hasta 32k tokens.
- Redaccion y resumen de documentos en hungaro: comunicaciones administrativas, informes tecnicos y sintesis de textos largos dentro de la ventana de contexto.
- Apoyo a tareas de razonamiento y matematicas en hungaro: problemas tipo GSM y logica con 83,0% y 92,5% en los medidores internos respectivamente.
- Despliegue local en GPU de consumo o servidores modestos: la model card lo evalua con GGUF Q8_0 sobre RTX 2080 Ti, lo que indica viabilidad en hardware no datacenter.
- Entornos con requisitos de privacidad: ejecucion completamente local via llama.cpp/llama-server sin depender de APIs externas, con licencia Apache 2.0 que permite uso comercial.

## Benchmarks y rendimiento

| Medida | Qwen3.5-4B (base) | v0.7 (este modelo) | Nota |
|---|---:|---:|---|
| LiveCodeBench v6 (200) non-thinking pass@1 | 52,5% | 51,0% | McNemar p=0,70 (no significativo) |
| IFEval prompt-level strict (541) | 82,44% | 80,96% | McNemar p=0,40 (no significativo) |
| MMLU-Pro (560), max_tokens=1024 | 48,93% | 51,96% | Muchas cadenas se truncan a 1024 tokens |
| MMLU-Pro (560), max_tokens=4096 | 67,32% | 66,61% | Con margen completo el conocimiento se mantiene |
| Logica hungara (200, Q8) | 91,5% | 92,5% | Medidor interno |
| Matematicas tipo GSM en hungaro (200, Q8) | 82,0% | 83,0% | Medidor interno |
| C++ `g++` compilacion y ejecucion (24, Q8) | 6/24 (25,0%) | 7/24 (29,2%) | Verificado con compilador real |
| Bash sandbox (40, Q8) | 30/40 (75,0%) | 27/40 (67,5%) | El base es mejor en esta muestra pequena |
| ToolWorld v3.1 agregado (Q8) | 32,29% | 48,44% | Medidor de decision de herramienta |
| ToolWorld v3.1 wildcard bash | 41,7% | 100,0% | `0.0.0.0` vs loopback |
| Medidor privado agregado | 50,00% | 53,33% | Sin inyeccion en el punto principal |
| Terminal-Bench 2.1 piloto (15 tareas) | 2/15 | 2/15 | Contenedores Docker reales, agente Terminus-2 |
| Thinking-mode, LiveCodeBench (36), max_tokens=32768 | 55,56% | 58,33% | `enable_thinking=True` |

Protocolo: 3x RTX 2080 Ti, temperatura 0, top_p 1, top_k 1, modo no-thinking salvo indicacion; servidor GGUF Q8_0 en llama-server. La model card aclara que estos datos no deben confundirse con las cifras oficiales de la model card de Qwen.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita. El repositorio ocupa 7,5 GB y la evaluacion se hizo con GGUF Q8_0 sobre 3x RTX 2080 Ti (cada una con 11 GB), lo que sugiere que Q8_0 cabe en una GPU de 11 GB con contexto moderado, aunque no se publica el reparto de VRAM ni el grafo paralelo.
- GPU recomendadas: no consta lista oficial; por el hardware usado, RTX 2080 Ti es suficiente. Otras GPUs con al menos 11-16 GB serian candidatas, pero no esta especificado.
- Cabe en GPU de consumo: los resultados con 3x RTX 2080 Ti indican que si, al menos en Q8_0; no se detalla comportamiento en 8 GB o menos.
- Opciones de despliegue: `llama.cpp` (`llama-server` con `--jinja`, recomendando una version reciente por la arquitectura Gated DeltaNet de Qwen3.5); no se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles (no se publican cifras de tokens por segundo).
- Contexto de servicio: los ejemplos usan `--ctx-size 32768` y `-ngl 99`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento comparable | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | LiveCodeBench 52,5%, IFEval 82,44%, ToolWorld 32,29% | Apache 2.0 | Referencia directa; mejor en Bash sandbox y LiveCodeBench, peor en ToolWorld y logica/GSM hungaro |
| Adamyno/Qwen3.5-4B-hu-v0.4 (rama alternativa) | 4B (adaptador) | No disponible | ToolWorld 52,08% (segun la model card) | Apache 2.0 | Version hermana enfocada en tool-use y preservacion de conocimiento |
| Otros modelos de 4B de la familia Qwen o Llama | no disponible | no disponible | no disponible | no disponible | No hay datos en la informacion proporcionada para una comparacion rigurosa |

## Limitaciones y advertencias
- Es una version experimental de comunidad (research), sin SLA de produccion.
- La capacidad de codigo no mejora respecto al base; LiveCodeBench v6 51,0% frente a 52,5% (no significativo). No es un especialista en programacion.
- Conocimiento factual limitado por el tamano de 4B: puede alucinar en hechos raros, legales o historicos, numeros de parrafo (§) y valores numericos especificos; en gestion documental oficial hay que verificar datos criticos con fuentes.
- Errores especificos del simulador de herramientas: con reglas estrictas de 5 turnos puede detenerse antes de tiempo o dar una respuesta final vacia, lo que reduce la tasa `ambiguous_clarify` en ese simulador; en conversacion real sin herramientas formula preguntas aclaratorias.
- No es 100% inmune a inyeccion de prompts ocultos en resultados web o RAG; la medicion propia de inyeccion es solo informativa.
- El idioma principal es hungaro, con soporte declarado de ingles; el rendimiento en castellano no esta evaluado.
- El modelo base usa arquitectura hibrida Gated DeltaNet: requiere una version de llama.cpp que la soporte; versiones antiguas pueden no cargar correctamente.
- No se detallan los sesgos del entrenamiento ni el dataset; al ser un SFT en hungaro, se esperan sesgos propios del modelo base Qwen3.5-4B.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y del adaptador en cada distribucion.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Adamyno/Qwen3.5-4B-hu-v0.7
- Rama v0.4: https://huggingface.co/Adamyno/Qwen3.5-4B-hu-v0.7/tree/v0.4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la informacion proporcionada.
