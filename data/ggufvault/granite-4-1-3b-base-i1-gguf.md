# ggufvault/granite-4.1-3b-base-i1-GGUF

## Resumen

`ggufvault/granite-4.1-3b-base-i1-GGUF` es un repositorio de cuantizaciones GGUF del modelo base `ibm-granite/granite-4.1-3b-base` de IBM, publicado por el usuario ggufvault. El modelo original es un transformer causal de 3.402.836.480 parámetros (3,40 B) con una ventana de contexto máxima de 131.072 tokens, orientado a generacion de texto. Esta publicacion distribuye unicamente cuantizaciones no lineales de tipo iMatrix (IQ4_NL, IQ4_XS e IQ3_M) generadas con llama.cpp, con el objetivo de reducir el peso de 5,8 GB del repo a ficheros de entre 1,71 y 2,09 GB.

La relevancia practica del repositorio reside en que permite ejecutar un modelo de 3,4 B con contexto de 128 K en equipos de consumo, tanto por RAM como por VRAM, usando llama.cpp, Ollama, LM Studio, Jan, KoboldCpp u Open WebUI. El autor acompania las cuantizaciones con un corpus de calibracion hibrido (chat, tool calling, codigo y cadena de razonamiento) y proteccion de tensores de salida/embeddings en Q8_0.

Se trata, por tanto, de una ficha tecnica de un paquete de cuantizacion y no de un modelo nuevo: las capacidades, licencia y comportamiento funcional son las del modelo base de IBM, mientras que los datos especificos de este repositorio son los tamanos de fichero, la metodologia de calibracion y el perfil de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GraniteForCausalLM (transformer causal) |
| Parametros totales | 3.402.836.480 (3,40 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | IQ4_NL (~4,50 bpw), IQ4_XS (~4,25 bpw), IQ3_M (~3,66 bpw); proteccion Q8_0 en tensores de salida/embeddings |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

Tabla de ficheros disponibles en el repositorio:

| Cuantizacion | Fichero | Tamano | RAM/VRAM minima indicada | Notas |
|---|---|---|---|---|
| IQ4_NL | `granite-4.1-3b-base.i1-IQ4_NL.gguf` | 2,09 GB | ~2,7 GB | 4 bits no lineal (~4,50 bpw); recomendada por el autor |
| IQ4_XS | `granite-4.1-3b-base.i1-IQ4_XS.gguf` | 1,99 GB | ~2,6 GB | 4 bits compacto (~4,25 bpw); recomendada por el autor |
| IQ3_M | `granite-4.1-3b-base.i1-IQ3_M.gguf` | 1,71 GB | ~2,3 GB | 3 bits (~3,66 bpw); supera a Q3_K_M segun el autor |

## Arquitectura y entrenamiento

El modelo de partida es `ibm-granite/granite-4.1-3b-base`, un transformer causal con clase `GraniteForCausalLM` y 3,40 B de parametros no embeddings. El repositorio no documenta datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO, innovaciones de atencion): toda esa informacion corresponde a la model card de IBM y no esta incluida en la informacion disponible.

En lo relativo estrictamente a la cuantizacion, el autor indica que emplea cuantizaciones no lineales compactas `IQ*` con proteccion de tensores de salida y de embeddings en `Q8_0`, bajo un perfil de proteccion de tensores denominado `sota_protect`. La calibracion usa el corpus `bartowski_v6` descrito como "GGUFVault v6 Hybrid (Chat + Tool + Code + CoT)", compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` y `iamtarun/python_code_instructions_18k_alpaca`. El objetivo declarado de esa mezcla es cubrir conversacion multi-turno, function/tool calling, razonamiento matematico y fragmentos de codigo durante la calibracion de importancia. El autor afirma que IQ4_NL supera a Q4_K_S con un tamano similar y que IQ3_M supera a Q3_K_M, pero no aporta cifras de perplejidad ni de benchmarks que respalden esas afirmaciones.

## Capacidades

- Generacion de texto autoregresiva con ventana declarada de 131.072 tokens.
- Es un modelo **base** (sin ajuste de instrucciones), por lo que no incorpora por si mismo formateo de chat ni comportamiento de asistente; el corpus de calibracion incluye datos de chat y tool calling, pero eso solo afecta a la fidelidad de la cuantizacion, no a las capacidades del modelo.
- Razonamiento y matematicas: el modelo base puede resolver tareas de continuacion y completado, pero no hay datos publicados en la informacion disponible sobre rendimiento en GSM8K, MMLU o HumanEval.
- Codigo: capacidad plausible por el modelo base de la familia Granite; sin metricas disponibles en este repositorio.
- Tool calling / function calling: no disponible como capacidad verificada en la informacion proporcionada.
- Agentes y razonamiento multi-paso: no disponible.
- Multilingue: no disponible (el campo de idiomas del Hub aparece vacio).
- Capacidades especiales (vision, audio, modo de razonamiento con etiquetas think): no disponible; el pipeline declarado es unicamente `text-generation`.
- Compatibilidad de despliegue: los ficheros estan preparados para llama.cpp, Ollama, LM Studio, Jan, KoboldCpp y Open WebUI, con ejemplos de `llama serve`, `llama-cli`, `llama-server`, `Modelfile` de Ollama y configuracion de `llama-swap`.

## Casos de uso

- Prototipado local de completado de texto: ejecutar el modelo con `llama-cli` o `llama-server` en un portatil con 8-16 GB de RAM usando IQ4_XS (1,99 GB), para tareas de autocompletado, reescritura o generacion de borradores sin depender de la nube.
- Fine-tuning y adaptacion posterior: al estar en formato GGUF para inferencia no sirve como base de entrenamiento, pero si como punto de partida para evaluar comportamiento del modelo base antes de invertir en un ajuste sobre los safetensors originales.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece tres niveles (IQ3_M, IQ4_XS, IQ4_NL) sobre el mismo modelo, lo que permite medir la degradacion de perplejidad y de calidad en tareas propias segun el presupuesto de memoria.
- Servidor OpenAI-compatible en local: `llama-server` expone una API compatible con OpenAI en el puerto 8080 con `-c 32768`; util para sustituir llamadas a APIs externas en entornos de desarrollo con datos sensibles.
- Integracion en entornos con GPU de gama media o baja: con 2,6 GB de VRAM minima indicada, el modelo cabe completo en GPUs consumer de 4-8 GB usando `-ngl 99` y Flash Attention, lo que permite tener un modelo residente de forma permanente.
- Procesamiento de documentos largos en local: la ventana de 131.072 tokens (recomendandose en los ejemplos `-c 16384` o `-c 32768` por coste de memoria de la KV cache) permite resumir o extraer informacion de contratos, informes o transcripciones sin trocear en exceso.
- Base para experimentos de investigacion sobre cuantizacion: el uso de un corpus de calibracion hibrido documentado (chat, tool, codigo, CoT) permite reproducir comparativas frente a K-quants estandar, que el autor publica en un repositorio separado (`ggufvault/granite-4.1-3b-base-GGUF`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor afirma cualitativamente que IQ4_NL supera a Q4_K_S y que IQ3_M supera a Q3_K_M, pero no proporciona valores de perplejidad, MMLU, HumanEval, GSM8K ni comparativas numericas.

## Requisitos de hardware

- VRAM/RAM minima indicada por el autor: ~2,3 GB para IQ3_M, ~2,6 GB para IQ4_XS y ~2,7 GB para IQ4_NL.
- Cabe en GPU consumer: si, en cualquier GPU con 4 GB o mas de VRAM (GTX 1650 4 GB, RTX 3050 6/8 GB, RTX 3060 12 GB, RTX 4060, RTX 4090) con descarga completa de capas (`-ngl 99`). Tambien es viable en CPU con 8 GB de RAM del sistema.
- GPU de centro de datos: A100, H100, L40S o similares no son necesarias; el modelo queda muy sobredimensionado en esas tarjetas y solo tendria sentido para servir muchas peticiones concurrentes.
- Contexto largo: los 131.072 tokens de ventana implican una KV cache considerable; los ejemplos del autor usan `-c 16384` o `-c 32768` como compromiso practico. No se publica el consumo de memoria de la KV cache.
- Opciones de despliegue documentadas: llama.cpp (`llama serve`, `llama-cli`, `llama-server`), Ollama (`ollama run hf.co/ggufvault/granite-4.1-3b-base-i1-GGUF:IQ4_XS`), LM Studio, Jan, KoboldCpp, Open WebUI y llama-swap. No se mencionan vLLM ni TGI para estos ficheros GGUF.
- Flash Attention: los ejemplos recomiendan `-fa auto`.
- Latencia y throughput: no disponible (no se publican mediciones de tokens por segundo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento publicado |
|---|---|---|---|---|---|
| granite-4.1-3b-base-i1-GGUF (este repo) | 3,40 B | 131.072 | GGUF (IQ4_NL, IQ4_XS, IQ3_M) | Apache 2.0 | no disponible |
| granite-4.1-3b-base-GGUF (mismo autor) | 3,40 B | 131.072 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Apache 2.0 | no disponible |
| ibm-granite/granite-4.1-3b-base (modelo base) | 3,40 B | 131.072 | safetensors | Apache 2.0 | no disponible en la informacion proporcionada |

No hay datos suficientes en la informacion disponible para comparar contra modelos de otras familias del mismo tamano o categoria.

## Limitaciones y advertencias

- Es un modelo base sin ajuste instructivo: no responde de forma fiable a instrucciones ni sigue formatos de chat; para uso conversacional necesitaria un modelo de la variante instruct o un ajuste propio.
- El repositorio de cuantizacion no documenta el comportamiento del modelo base: sesgos, idiomas reales soportados, calidad en codigo y matematicas o tendencia a alucinar son desconocidos a partir de esta fuente.
- Las cuantizaciones de 3 y 4 bits introducen perdida de precision respecto a los safetensors originales; el autor no publica curvas de degradacion. IQ3_M, con 3,66 bpw, es la opcion mas agresiva y presumiblemente la de mayor perdida.
- El campo de idiomas del Hub esta vacio; no se puede asumir cobertura multilingue sin verificar el modelo base.
- El autor declara que las cuantizaciones IQ* superan a las K-quants equivalentes, pero no aporta evidencia numerica verificable en la model card.
- El repositorio no incluye configuracion de chat template; el Modelfile de Ollama de ejemplo solo define `num_ctx`, `temperature` y token de parada `<|end_of_text|>`.
- Para contexto muy largo (128 K), la KV cache y el coste computacional pueden superar con creces el presupuesto de memoria de una GPU consumer, aunque el peso de los pesos quepa.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y aviso de cambios; no hay clausulas adicionales documentadas en esta ficha.
- Repositorio recien creado (29 de diciembre de 2026), con 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion de la comunidad sobre la calidad de las cuantizaciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/granite-4.1-3b-base-i1-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.1-3b-base
- Repositorio de K-quants estandar del mismo autor: https://huggingface.co/ggufvault/granite-4.1-3b-base-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- Fichero IQ4_XS (descarga directa): https://huggingface.co/ggufvault/granite-4.1-3b-base-i1-GGUF/resolve/main/granite-4.1-3b-base.i1-IQ4_XS.gguf
- Fichero IQ4_NL (descarga directa): https://huggingface.co/ggufvault/granite-4.1-3b-base-i1-GGUF/resolve/main/granite-4.1-3b-base.i1-IQ4_NL.gguf
- Fichero IQ3_M (descarga directa): https://huggingface.co/ggufvault/granite-4.1-3b-base-i1-GGUF/resolve/main/granite-4.1-3b-base.i1-IQ3_M.gguf
- llama.cpp: https://github.com/ggml-org/llama.cpp
