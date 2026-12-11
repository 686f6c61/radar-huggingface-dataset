# jfrancoboeta/Llama-distilled-Qwen2.5-Coder-1.5B-DPO-current-api-lora

## Resumen

Llama-distilled-Qwen2.5-Coder-1.5B-DPO-current-api-lora es un adaptador LoRA entrenado mediante DPO (Direct Preference Optimization) sobre el modelo base Qwen/Qwen2.5-Coder-1.5B-Instruct. Lo desarrolla el usuario jfrancoboeta en el marco del proyecto academico CS6120 "Outdated AI Code Checker" y su objetivo es concreto: sesgar la generacion de codigo Python hacia APIs de librerias actuales y alejarla de APIs obsoletas o eliminadas (por ejemplo `datetime.utcnow`, `time.clock`, `DataFrame.append`, `np.in1d`, `collections.Container` o `Thread.isDaemon`).

El modelo no es un LLM generalista ni un nuevo modelo preentrenado, sino un ajuste fino de preferencias sobre un transformer decoder-only de 1.5B parametros. El adaptador pesa aproximadamente 0.1 GB y se distribuye como artefacto PEFT en safetensors. La relevancia practica esta en el dominio: los asistentes de codigo tienden a reproducir patrones desactualizados presentes en su corpus de entrenamiento, y este experimento cuantifica cuanto se puede corregir ese sesgo con un conjunto de pares de preferencia pequeno (779 pares) y un entrenamiento corto (unos 15 minutos en una RTX 5090 Laptop GPU).

La ficha se refiere al adaptador LoRA. El autor publica ademas una version fusionada en transformers, una version GGUF q8_0 para Ollama/llama.cpp y el modelo base original. Los datos de preferencia se generaron con Llama 3.1 8B Instruct (AWQ int4), de ahi el prefijo "Llama-distilled" del nombre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder-1.5B-Instruct) con adaptador LoRA (PEFT) |
| Parametros totales | 1.5B en el modelo base; el adaptador LoRA anade un subconjunto no especificado (r=16, alpha=32) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base, no confirmada) |
| Tipos de cuantizacion | El adaptador se distribuye en safetensors (bf16); el autor publica una version GGUF q8_0. Otras cuantizaciones no disponibles |
| Idiomas soportados | no disponibles (el modelo base es multilingue, pero no se documenta para este adaptador) |
| Licencia | apache-2.0 (modelo base Apache 2.0; datos de entrenamiento generados con Llama 3.1, sujetos a Llama 3.1 Community License) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); GGUF q8_0 en repositorio separado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only de 1.5B parametros. El ajuste se realiza con TRL `DPOTrainer` usando LoRA con r=16, alpha=32, aplicado a todas las capas lineales, con beta 0.1, learning rate 5e-5, 2 epocas, batch efectivo 16 y precision bf16. El entrenamiento completo tarda aproximadamente 15 minutos en una unica RTX 5090 Laptop GPU.

Los datos de preferencia se construyeron en tres fases. Primero, Llama 3.1 8B Instruct (AWQ int4) genero 39.000 respuestas a preguntas de AceCode, con prompts planos y prompts "nudged" que dirigen la respuesta hacia una libreria concreta (pandas, datetime, etc.). Despues, cada respuesta se ejecuto contra los tests de la pregunta en un sandbox con Python 3.13, pandas 3.1, numpy 2.5, scikit-learn 1.9 y torch 2.15, y se etiqueto como CURRENT (pasa sin warnings), OUTDATED (warning de deprecacion o error de API eliminada) o BROKEN (descartada). Finalmente se filtraron las etiquetas OUTDATED basadas en errores de APIs inventadas (por ejemplo `Thread.result`) y se limito el par `utcnow` al 25%. El resultado son 779 pares (chosen = CURRENT, rejected = OUTDATED, misma pregunta), divididos por pregunta en 625 de entrenamiento, 90 de validacion y 64 de test.

## Capacidades

- Generacion de codigo Python, con preferencia aprendida por APIs actuales frente a APIs obsoletas o eliminadas.
- Razonamiento sobre codigo y respuesta a preguntas de programacion (heredado del modelo base Qwen2.5-Coder-1.5B-Instruct).
- Correccion de codigo que usa APIs deprecadas cuando el prompt nombra la API de reemplazo (benchmark de "fixer" de 35 casos).
- Soporte de tool calling / function calling: no documentado para este adaptador (el modelo base lo soporta, pero no se valida aqui).
- Soporte de agentes y razonamiento multi-paso: no documentado para este adaptador.
- Capacidades multilingues: no documentadas; el ajuste se centra en Python y en APIs de librerias del ecosistema Python.
- Capacidad especial: preferencia DPO por APIs vigentes en familias concretas (datetime, time, pandas, numpy, collections, threading).

## Casos de uso

- Revision de codigo generado por asistentes: el modelo puede usarse como segundo paso de un pipeline que detecta y reescribe llamadas a APIs obsoletas, ya que fue entrenado para preferir variantes CURRENT sobre OUTDATED en familias concretas de APIs.
- Migracion de codigo legacy en Python: util como generador de reemplazos cuando el prompt indica la API antigua y la nueva (por ejemplo `datetime.utcnow` a `datetime.now(timezone.utc)`), con la salvedad de que el benchmark de fixer no mejoro respecto al modelo base fusionado.
- Generacion de snippets en notebooks y scripts de analisis de datos: al preferir `pandas` y `numpy` actuales, reduce la probabilidad de introducir `DataFrame.append` o `np.in1d` en codigo nuevo.
- Integracion en un linter o CI/CD como capa de sugerencias: el adaptador es pequeno (0.1 GB) y puede desplegarse junto al modelo base para proponer parches sobre warnings de deprecacion detectados por herramientas estaticas.
- Experimentacion academica y docencia: sirve como caso reproducible de DPO con LoRA sobre un modelo de 1.5B, con datos, etiquetado por sandbox y particiones documentadas.
- Despliegue local en hardware de consumo: la version GGUF q8_0 permite ejecutarlo en Ollama o llama.cpp en equipos sin GPU dedicada de gama alta, para tareas de asistencia de codigo acotadas.
- Evaluacion de tecnicas de alineacion: util para estudiar cuanto puede corregir el DPO un sesgo de deprecacion con solo 779 pares y 2 epocas.

## Benchmarks y rendimiento

Evaluacion del autor sobre 56 preguntas del split de test no vistas en entrenamiento (prompts planos + 11 nudges, 2 muestras cada una, mismas semillas para ambos modelos), etiquetadas por el sandbox:

| Metrica | Modelo base | Este modelo |
|---|---|---|
| Respuestas OUTDATED | 93 (7,2%) | 0 |
| Respuestas CURRENT (pasan tests) | 476 (37,0%) | 635 (52,3%) |
| Respuestas BROKEN | 719 | 578 |
| Prompts planos, CURRENT | 62 | 63 |

Benchmark de "fixer" separado, 35 casos en los que el prompt nombra la API de reemplazo:

| Modelo | Resultado limpio |
|---|---|
| Qwen2.5-Coder-1.5B stock via Ollama q4 | 74,3% |
| Este modelo como GGUF q8_0 via Ollama | 80,0% |
| Modelo fusionado (referencia del autor) | 80,0% |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1.5B en bf16 requiere aproximadamente 3 GB de pesos; en cuantizacion q8_0, alrededor de 1,6 GB; en q4, en torno a 1 GB. El adaptador LoRA anade un consumo marginal.
- GPU recomendadas: cualquier GPU con 4-6 GB de VRAM para bf16; una RTX 3060, RTX 4060 o superior es suficiente. El entrenamiento del adaptador se hizo en una RTX 5090 Laptop GPU en unos 15 minutos.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna, y tambien en CPU via llama.cpp/Ollama con la version GGUF.
- Opciones de despliegue: transformers con PEFT (`AutoPeftModelForCausalLM`), llama.cpp, Ollama (version GGUF q8_0 publicada), vLLM y TGI no estan documentados para este adaptador.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (LoRA sobre Qwen2.5-Coder-1.5B-Instruct) | 1.5B + LoRA | no disponible | Preferencia por APIs Python actuales | apache-2.0 (datos con Llama 3.1 Community License) | Hugging Face (adaptador, fusionado y GGUF) |
| Qwen2.5-Coder-1.5B-Instruct (base) | 1.5B | no disponible | Codigo general | apache-2.0 | Hugging Face |
| Qwen2.5-Coder-1.5B-DPO-current-api (fusionado) | 1.5B | no disponible | Mismo objetivo, pesos fusionados | apache-2.0 | Hugging Face |
| Qwen2.5-Coder-1.5B-DPO-current-api-GGUF | 1.5B | no disponible | Mismo objetivo, formato GGUF q8_0 | apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- El benchmark de evaluacion usa familias de APIs deprecadas y prompts nudge vistos en entrenamiento: demuestra que el modelo "desaprende" deprecaciones conocidas, no que detecte deprecaciones nuevas.
- En el benchmark de fixer (35 casos) el resultado es identico al del modelo fusionado (80% limpio) y solo 5,7 puntos superior al Qwen2.5-Coder-1.5B stock en q4; la mejora es modesta y el tamano de muestra es pequeno.
- Riesgo de alucinacion: el modelo base puede inventar APIs; el filtrado de etiquetas OUTDATED por errores de APIs inventadas reduce ese ruido en los datos, pero no elimina el riesgo en produccion.
- Sesgos conocidos: no documentados por el autor.
- Limitaciones de contexto e idioma: no documentadas; el ajuste se centra en Python y en APIs de librerias Python, no en otros lenguajes.
- Restricciones de licencia: el modelo base es Apache 2.0, pero los datos de preferencia se generaron con Llama 3.1 8B Instruct y estan sujetos a la Llama 3.1 Community License; conviene revisar esa licencia antes de uso comercial.
- El repositorio es un adaptador PEFT: requiere cargar el modelo base Qwen2.5-Coder-1.5B-Instruct por separado; no es un modelo autonomo.
- Popularidad muy baja (26 descargas, 0 likes) y sin validacion externa; tratar los resultados como reproducibles pero no auditados de forma independiente.
- El autor no documenta tool calling, agentes ni capacidades multilingues para este adaptador concreto.

## Enlaces

- Adaptador LoRA: https://huggingface.co/jfrancoboeta/Llama-distilled-Qwen2.5-Coder-1.5B-DPO-current-api-lora
- Modelo fusionado: https://huggingface.co/jfrancoboeta/Llama-distilled-Qwen2.5-Coder-1.5B-DPO-current-api
- Version GGUF q8_0: https://huggingface.co/jfrancoboeta/Llama-distilled-Qwen2.5-Coder-1.5B-DPO-current-api-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Proyecto CS6120 "Outdated AI Code Checker": https://github.com/ScottBiggs2/NLP-Class-Project
