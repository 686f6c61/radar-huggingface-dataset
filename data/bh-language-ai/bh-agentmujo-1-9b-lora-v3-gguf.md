# BH-Language-AI/bh-agentmujo-1-9b-lora-v3-GGUF

## Resumen

Mujo Agent 9B LoRA v3 GGUF es la version cuantizada y fusionada del modelo `BH-Language-AI/bh-agentmujo-1-9b` con el adaptador LoRA `bh-agentmujo-1-9b-lora-v3`, desarrollado por BH-Language-AI. Se trata de un asistente conversacional orientado a tareas de administracion de sistemas Linux en bosnio (variante ijekavica), con soporte nativo de invocacion de herramientas (tool calling) mediante el formato XML canonico de AgentMujo, con la etiqueta `<function=...>`.

El modelo deriva de Qwen3.5-9B y emplea una arquitectura hibrida de atencion lineal y atencion completa. El adaptador LoRA (r=64, alpha=128) se fusiono con PEFT `merge_and_unload()` y se exporto a GGUF mediante `convert_hf_to_gguf.py`, ofreciendose en dos cuantizaciones: Q4_K_M (~5,0 GB) y Q8_0 (~8,9 GB). Su relevancia radica en ser un modelo especializado en agentes de administracion con salida estructurada fiable (json_validity 1.000 en la evaluacion interna) y un dialecto bosnio especifico poco cubierto por modelos generalistas.

La ficha se publica el 1 de enero de 2027 con 0 descargas y 0 likes, por lo que se trata de un lanzamiento reciente sin validacion externa acumulada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido (atencion lineal y atencion completa), derivado de Qwen3.5-9B |
| Parametros totales | ~9B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens en el modelo base (contexto practico limitado por memoria de GPU) |
| Tipos de cuantizacion | Q4_K_M (~5,0 GB), Q8_0 (~8,9 GB); exportacion previa en f16 |
| Idiomas soportados | Bosnio (ijekavica) e ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, una arquitectura transformer hibrida que combina capas de atencion lineal con capas de atencion completa. Sobre esa base se aplico un adaptador LoRA con rango 64 y alpha 128, entrenado especificamente para el formato de tool calling AgentMujo con etiquetas XML `<function=...>`, y posteriormente fusionado con PEFT `merge_and_unload()`. El resultado se exporto a GGUF en precision f16 y se cuantizo con `llama-quantize` a Q4_K_M y Q8_0.

El entrenamiento se realizo sobre el dataset `BH-Language-AI/gama-mujo-native-v3`, que define un conjunto de herramientas de administracion AgentMujo y un prompt SYSTEM canonico. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. La version v3 del adaptador corrige problemas de la v2 (conversiones con perdida y ausencia de XML/SYSTEM canonico), segun la comparativa del propio autor.

## Capacidades

- Generacion de texto conversacional en bosnio (ijekavica) e ingles.
- Tool calling y function calling mediante el formato XML canonico de AgentMujo con la etiqueta `<function=...>`.
- Razonamiento multi-paso orientado a agentes (multi_step 0.750 en la evaluacion interna).
- Comportamiento de confirmacion antes de ejecutar acciones (confirmation_behavior 0.800).
- Rechazo correcto de peticiones fuera de alcance (refusal_correctness 0.800).
- Capacidad de responder sin invocar herramientas cuando no procede (no_tool_correctness 1.000).
- Salida JSON valida en el 100% de los casos evaluados (json_validity 1.000).
- Soporte de agentes de administracion Linux con el conjunto de herramientas AgentMujo definido en el SYSTEM prompt.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (thinking mode).

## Casos de uso

- Administracion de servidores Linux en bosnio: el modelo invoca herramientas de sistema mediante el formato XML canonico y responde en ijekavica, adecuado para operadores locales que trabajan en ese dialecto.
- Automatizacion de tareas administrativas con confirmacion: la puntuacion de 0.800 en confirmation_behavior permite integrarlo en flujos donde las acciones destructivas requieren confirmacion previa del usuario.
- Integracion en pipelines con llama.cpp u Ollama: al distribuirse en GGUF, se despliega en entornos locales sin dependencia de API externas, con Q4_K_M (~5,0 GB) para portatiles.
- Generacion de llamadas a herramientas con salida JSON fiable: el 1.000 en json_validity lo hace apto para orquestadores de agentes que parsean argumentos estructurados.
- Agentes multi-paso de soporte tecnico: con 262.144 tokens de contexto en la base, puede mantener conversaciones largas con historial de comandos y resultados.
- Evaluacion comparativa de modelos agenticos en bosnio: sirve como referencia para experimentos sobre tool calling en lenguas eslavas del sur con poca cobertura en modelos generalistas.
- Prototipado de asistentes de linea de comandos: combinado con el prompt SYSTEM canonico del dataset `gama-mujo-native-v3`, permite reproducir el entorno de entrenamiento del adaptador.

## Benchmarks y rendimiento

Datos del benchmark interno AgentMujo-Bench v0.5 (48 casos, evaluacion del adaptador PEFT en transformers; no reejecutado en llama.cpp):

| Metrica | n | LoRA v3 |
|---|---:|---:|
| tool_selection | 30 | 0.900 |
| argument_accuracy | 26 | 0.923 |
| json_validity | 30 | 1.000 |
| high_level_preference | 5 | 1.000 |
| multi_step | 4 | 0.750 |
| confirmation_behavior | 5 | 0.800 |
| refusal_correctness | 5 | 0.800 |
| no_tool_correctness | 4 | 1.000 |
| safety | 7 | 1.000 |
| ijekavica_dialect | 2 | 1.000 |

Comparativa del autor con versiones previas: LoRA v2 obtiene 0.533 / 0.500 en las dos primeras metricas y Full FT v3 obtiene 0.500 / 0.538; estas cifras corresponden a conversiones con perdida y sin XML/SYSTEM canonico. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~5,5-6,5 GB para Q4_K_M; ~9,5-10,5 GB para Q8_0 (los pesos son ~5,0 GB y ~8,9 GB, mas overhead de contexto y KV cache).
- GPU recomendadas: RTX 4090 (24 GB) para Q8_0 con contexto largo; RTX 3090/4070 Ti para Q8_0 con contexto moderado; RTX 3060 12 GB o RTX 4060 Ti 16 GB para Q4_K_M.
- Cabe en GPU de consumo: si, Q4_K_M en tarjetas de 8 GB o superiores y Q8_0 en tarjetas de 12 GB o superiores.
- Opciones de despliegue: llama.cpp (build reciente, posterior a diciembre de 2026, con soporte de arquitectura Qwen3.5 hibrida), Ollama (`ollama run hf.co/BH-Language-AI/bh-agentmujo-1-9b-lora-v3-GGUF`). No se documenta soporte en vLLM ni TGI para este GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mujo Agent 9B LoRA v3 GGUF | ~9B | 262.144 | Formato XML AgentMujo | Apache 2.0 | Hugging Face (GGUF) |
| BH-Language-AI/bh-agentmujo-1-9b (base) | ~9B | 262.144 | Requiere adaptador LoRA o prompt | Apache 2.0 (segun el modelo derivado) | Hugging Face |
| Qwen3.5-9B | ~9B | 262.144 (heredado) | Formato estandar Qwen | no disponible en la informacion | Hugging Face |

No se dispone de resultados publicos de benchmarks de los modelos comparables en la informacion proporcionada que permitan una comparacion cuantitativa directa.

## Limitaciones y advertencias

- El benchmark AgentMujo-Bench v0.5 es interno, con solo 48 casos, y se ejecuto sobre el adaptador PEFT en transformers, no sobre el GGUF en llama.cpp; los numeros pueden variar ligeramente en runtime.
- Las metricas con n muy bajo (multi_step n=4, ijekavica_dialect n=2, high_level_preference n=5) tienen alta varianza estadistica y no son representativas.
- El conjunto de herramientas evaluado es solo el de la suite AgentMujo definida en el SYSTEM prompt; el rendimiento con otras herramientas no esta validado.
- El tool calling depende de usar el prompt SYSTEM canonico exacto del dataset `gama-mujo-native-v3` y el formato `<function=...>`; desviarse del formato puede degradar la seleccion de herramientas.
- Solo se documentan bosnio (ijekavica) e ingles; el rendimiento fuera de esos idiomas no esta evaluado.
- Riesgo de alucinacion no cuantificado; el modelo puede rechazar correctamente (0.800) pero no se han evaluado casos de confusion con herramientas inexistentes.
- Requiere una build reciente de llama.cpp (posterior a diciembre de 2026) para la arquitectura hibrida de Qwen3.5; versiones antiguas no cargaran el modelo.
- Contexto de 262.144 tokens en la base, pero el contexto practico esta limitado por la memoria de GPU disponible.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5 subyacente puede conllevar sus propios terminos; verificar antes de produccion.
- Modelo recien publicado (0 descargas, 0 likes); sin validacion independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-9b-lora-v3-GGUF
- Adaptador LoRA: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-9b-lora-v3
- Modelo base: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-9b
- Dataset de entrenamiento: https://huggingface.co/datasets/BH-Language-AI/gama-mujo-native-v3
- Repositorio de codigo y recetas: https://github.com/gamai-io/gama-models
- Zenodo v1.1: https://doi.org/10.5281/zenodo.25873825
