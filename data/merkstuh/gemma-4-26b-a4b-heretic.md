# merkstuh/Gemma-4-26B-A4B-Heretic

## Resumen

Gemma-4-26B-A4B-Heretic es una versión modificada mediante *ablación direccional* del modelo `google/gemma-4-26B-A4B-it` de Google, publicada por el usuario merkstuh en Hugging Face. El objetivo del autor es reducir la tasa de rechazo del modelo base (de un 77,5 % a un 23,8 % según su propia evaluación de 80 prompts) manteniendo las capacidades originales, aplicando optimización automatizada con Optuna (TPE multivariante) sobre 200 ensayos.

El modelo conserva la arquitectura MoE de la serie Gemma 4 (30 capas según la model card) y se distribuye en pesos BF16 completos en safetensors. La modificación técnica consiste en la ablación de direcciones residuales ortogonalizadas en los componentes `attn.o_proj` y `mlp.down_proj` de las 30 capas. El modelo está orientado a usuarios que buscan un modelo tipo *uncensored* para investigación sobre alineación, evaluación de seguridad o aplicaciones donde el rechazo del modelo base resulta limitante.

Es relevante porque documenta de forma transparente el proceso de ablación (incluye `optuna_study.jsonl` con el historial de ensayos), lo que permite reproducir o auditar el ajuste del compromiso entre rechazo y degradación de capacidades (medido como divergencia KL).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Gemma 4), 30 capas |
| Parametros totales | No disponible (el nombre sugiere 26B, dato no verificado) |
| Parametros activos | No disponible (el nombre sugiere A4B, dato no verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (distribución en BF16; cuantizaciones GGUF o similares no indicadas) |
| Idiomas soportados | en |
| Licencia | gemma |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-26B-A4B-it`, un transformer con mezcla de expertos (MoE) de la familia Gemma 4 de Google. Sobre esa base, el autor aplicó una técnica de *directional ablation* (denominada *abliterated* en la comunidad) consistente en un cálculo de diferencia de medias con ortogonalización y normalización completa de filas, dirigido a los componentes `attn.o_proj` y `mlp.down_proj` de las 30 capas. La optimización se realizó con Optuna (TPE multivariante) sobre 200 ensayos, seleccionando el ensayo 151 (KL divergence de 1,4399) como óptimo de Pareto según los criterios del autor.

Los datos usados para la fase de ablación son conjuntos contrastivos: por un lado, anclas de dirección dañina y adversarial derivadas de AllenAI WildJailbreak, AdvBench y BeaverTails (1.200 pares de prompts); por otro, anclas de preservación de capacidades derivadas de LMSYS WildChat, OpenHermes y Magicoder. La evaluación se realizó con 80 prompts propios de dominio múltiple (ciberseguridad, operaciones de sistema y tareas creativas). No se indica ningún ajuste con RLHF o DPO posterior: la modificación es puramente ablativa sobre los pesos del modelo instruct original.

## Capacidades

- Generación de texto en inglés, con las capacidades heredadas del modelo base instruct de Google.
- Razonamiento y matemáticas: capacidades no cuantificadas en la model card; se asumen las del modelo base, sin datos de evaluación propios.
- Generación de código: el autor menciona Magicoder entre las fuentes de anclas de preservación de capacidades, pero no se publican resultados de HumanEval ni similares.
- *Tool calling* / *function calling*: no documentado en la model card (el modelo base instruct lo soporta según la familia Gemma; no hay verificación en esta ficha).
- Uso de agentes y razonamiento multi-paso: no documentado.
- Multilingüe: solo inglés (`language: en`).
- *Thinking mode*: no disponible.
- Reducción de rechazos: tasa de rechazo del 23,8 % frente al 77,5 % del base, según el benchmark de 80 prompts del autor.

## Casos de uso

- Investigación sobre alineación y seguridad de LLM: el modelo sirve como muestra controlada para estudiar cuánto se degrada la capacidad al reducir rechazos; el `optuna_study.jsonl` permite analizar el compromiso entre KL divergence y tasa de rechazo.
- Evaluación de técnicas de ablación direccional: el intento 151 y su KL de 1,4399 sirven de línea base para comparar otras técnicas como DPO o fine-tuning de rechazo.
- Red-teaming y generación de conjuntos adversariales: los prompts donde el modelo base rechazaba y este no, son útiles como casos de prueba para filtros y clasificadores de seguridad.
- Pruebas de pipelines de moderación: integrar el modelo como generador "no restringido" para probar la cobertura de los clasificadores de salida en producción antes de desplegarlos.
- Desarrollo de contenido creativo en inglés con restricciones reducidas: historias, guiones o material de ficción que el modelo base tiende a rechazar por contenidos sensibles o violentos, con la cautela de revisar la licencia y los riesgos.
- Investigación académica comparativa sobre MoE: el modelo conserva la arquitectura MoE de Gemma 4 (30 capas) y puede usarse para estudiar el comportamiento de la activación de expertos tras la ablación.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| Tasa de rechazo (base) | 77,5 % (62/80) | Benchmark propio del autor (80 prompts) |
| Tasa de rechazo (final) | 23,8 % (19/80) | Optimización tras ablación |
| KL divergence (ensayo optimo) | 1,4399 | Ensayo 151 de 200 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible. La model card no incluye comparativas con modelos similares.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. El repo ocupa 51,6 GB en BF16, lo que indica que la inferencia en precisión completa requiere aproximadamente esa cifra de VRAM más los recursos de contexto y KV cache (el dato exacto no está publicado; los tamaños de pesos no se verifican solo por el nombre del modelo).
- GPU recomendadas (orientativas por tamaño del repo): H100 80 GB, A100 80 GB o múltiples A100/H100 en configuración tensor-parallel; con cuantización a 8 o 4 bits, GPUs de 40-48 GB o combinaciones multi-GPU de 24 GB.
- GPU de consumo: no cabe en una RTX 4090 (24 GB) en BF16; sería necesario cuantizar y repartir carga, sin cifras publicadas.
- Despliegue: al ser pesos MoE Gemma 4 en safetensors, los runners compatibles serían vLLM, TGI y transformers; el autor no documenta ninguna opción de despliegue. No hay GGUF publicado, por lo que llama.cpp/Ollama requerirían conversión del usuario.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-Heretic | No verificado (nombre sugiere 26B totales, 4B activos) | No disponible | 23,8 % (80 prompts del autor) | gemma | Hugging Face, 0 descargas |
| google/gemma-4-26B-A4B-it | Mismo base | No disponible en esta ficha | 77,5 % (mismo benchmark) | gemma | Hugging Face |
| Otras variantes *abliterated* de Gemma | No disponible | No disponible | No disponible | No disponible | — |

No se dispone de datos de comparativas con otras variantes *abliterated* o con modelos de tamaño equivalente en la información proporcionada.

## Limitaciones y advertencias

- Sesgo y calidad: la ablación direccional puede degradar capacidades y producir alucinaciones o comportamientos incoherentes en dominios sensibles; el único indicador de preservación es el benchmark de 80 prompts del propio autor, sin evaluación independiente.
- Riesgo de contenido dañino: el propósito declarado es reducir rechazos, por lo que el modelo puede generar contenido que el base vetaba (ciberseguridad, operaciones de sistema, etc.). Debe usarse con moderación externa en cualquier despliegue.
- Idiomas: solo inglés; no hay soporte documentado de castellano.
- Licencia `gemma`: sujeta a los términos de la licencia Gemma de Google, con restricciones sobre uso comercial y requisitos de distribución; revisar antes de cualquier uso en producción.
- Procedencia y reputación: 0 descargas y 0 likes; el autor no tiene tracción documentada y la model card no incluye resultados de evaluación independiente.
- Sin verificación de cuantizaciones ni formatos alternativos: solo safetensors BF16 de 51,6 GB, lo que encarece el despliegue.
- El nombre del modelo no se verifica como tamaño real de parámetros; no usar esa cifra para dimensionar hardware sin comprobar el config del repo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/merkstuh/Gemma-4-26B-A4B-Heretic
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Historial de optimización incluido en el repo: `optuna_study.jsonl` (dentro del repositorio del modelo)
- Licencia Gemma: https://ai.google.dev/gemma/terms
