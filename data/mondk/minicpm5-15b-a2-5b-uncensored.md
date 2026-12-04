# mondk/MiniCPM5-15B-A2.5B-Uncensored

## Resumen

MiniCPM5-15B-A2.5B-Uncensored es una variante del modelo openbmb/MiniCPM5-15B-A2.5B publicada por el usuario mondk en Hugging Face. Se trata de un ajuste fino por "ablación direccional" (directional ablation) de los pesos en BF16, una tecnica que reduce el comportamiento de rechazo del modelo original modificando directamente las direcciones de activacion asociadas a la negativa a responder, sin reentrenar. La arquitectura, el tokenizador, la plantilla de chat y la longitud de contexto se mantienen identicos al modelo base.

El modelo base pertenece a la familia MiniCPM5 de OpenBMB y emplea una arquitectura MoE (mixture of experts) con 15.002.552.320 parametros totales y aproximadamente 2.500 millones de parametros activos por token, segun indica el propio nombre del modelo. Esta orientacion a eficiencia computacional lo hace atractivo para despliegues donde el coste por token importa, manteniendo una capacidad parametrica alta.

La relevancia de esta ficha radica en que el autor solo ha medido dos metricas (rechazos y divergencia KL) y advierte explicitamente de que no ha evaluado benchmarks generales, calidad multilingue, tool calling ni contexto largo. Por tanto, debe tratarse como un experimento de investigacion mas que como un modelo listo para produccion sin validacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (minicpm5_moe) |
| Parametros totales | 15.002.552.320 |
| Parametros activos | ~2.500 millones (segun nombre del modelo; no confirmado en la model card) |
| Longitud de contexto | no disponible (sin cambios respecto al modelo base, valor no indicado) |
| Tipos de cuantizacion | BF16 en el repo; GGUF anunciado como pendiente en un repositorio Sakura separado |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del MiniCPM5-15B-A2.5B de OpenBMB: un transformer con mezcla de expertos (MoE) de 15.000 millones de parametros totales y unos 2.500 millones activos por token. El tokenizador, la plantilla de chat y la longitud de contexto son identicos al original. El autor no detalla la composicion del dataset de entrenamiento del modelo base ni si hubo fases de RLHF o DPO; esa informacion corresponde a la model card de OpenBMB, no incluida en la informacion proporcionada.

La intervencion de mondk consiste en una ablacion direccional sobre los pesos en BF16, que reduce las direcciones de activacion responsables del rechazo. No se reentrena ni se aplica un ajuste supervisado: es una edicion de pesos. El autor reporta una divergencia KL de 0,053 sobre prompts inofensivos respecto al original, lo que indica un desplazamiento moderado pero no nulo de la distribucion de siguiente token. Requiere una version de transformers que incluya el tipo `minicpm5_moe` (probado con 5.25.1).

## Capacidades

- Generacion de texto conversacional, heredada del modelo base MiniCPM5.
- Modo de razonamiento conmutables mediante el parametro `enable_thinking` de la plantilla de chat.
- Reduccion del comportamiento de rechazo: 7 rechazos de 100 prompts daninos en ingles, frente a 100 de 100 del original.
- Capacidades de tool calling, contexto largo y multilingue: no evaluadas por el autor; se asumen las del modelo base pero sin verificacion.
- No se documentan capacidades de vision ni audio en esta variante.

## Casos de uso

- Investigacion sobre alineacion y seguridad: permite estudiar como la ablacion direccional afecta a la distribucion de respuestas y medir el coste en divergencia KL, util para papers sobre refusal y steerability.
- Generacion creativa sin filtros: escritura de ficcion, guiones o narrativa con tematicas adultas donde el modelo base rechazaria peticiones, siempre bajo responsabilidad del operador.
- Evaluacion comparativa de robustez: usar la variante y el original en paralelo para cuantificar diferencias de comportamiento en tareas benignas y detectar regresiones.
- Red teaming interno: generar respuestas a prompts adversarios para probar clasificadores y filtros de seguridad propios antes de desplegarlos.
- Experimentos de destilacion o evaluacion de jueces: emplear el modelo como generador de respuestas diversas en pipelines de evaluacion automatica.
- Prototipado de agentes conversacionales de dominio cerrado donde el operador controla el contenido y asume la responsabilidad legal del filtrado.

## Benchmarks y rendimiento

| Metrica | Original | Esta variante |
|---|---:|---:|
| Rechazos en 100 prompts daninos (ingles) | 100/100 | 7/100 |
| Divergencia KL en prompts inofensivos | 0 | 0,053 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor indica explicitamente que no midio calidad multilingue, tool calling ni contexto largo.

## Requisitos de hardware

- VRAM estimada en BF16: unos 30 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda 40-48 GB para inferencia comoda.
- VRAM en cuantizacion de 8 bits: aproximadamente 15-16 GB; en 4 bits: aproximadamente 8-9 GB (estimaciones por tamano de pesos, sin GGUF publicado aun).
- GPU recomendadas: A100 40/80 GB, H100, L40S o dos RTX 4090 (24 GB cada una) para BF16; una RTX 4090 o 3090 podria servir con cuantizacion de 4-8 bits una vez disponibles los GGUF.
- Despliegue: transformers >= 5.25.1 con soporte `minicpm5_moe`; vLLM y llama.cpp (pendiente de GGUF) como opciones previstas. Ollama y TGI no confirmados para esta arquitectura.
- Latencia y throughput: no disponibles; al ser MoE con ~2,5B activos, se espera un coste por token cercano al de un modelo denso de ese tamano, pero sin datos medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| mondk/MiniCPM5-15B-A2.5B-Uncensored | 15,0B | ~2,5B | no disponible | Apache-2.0 | Ablacion de rechazo, sin benchmarks generales |
| openbmb/MiniCPM5-15B-A2.5B | 15,0B | ~2,5B | no disponible | Apache-2.0 | Modelo base con filtrado de seguridad |
| Alternativas abliterated de la familia MiniCPM | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la informacion proporcionada |

No se dispone de datos suficientes para comparar rendimiento con modelos de otras familias.

## Limitaciones y advertencias

- No hay benchmarks generales: se desconoce si la ablacion degrada razonamiento, codigo o matematicas. La divergencia KL de 0,053 indica cambios reales en la distribucion.
- La reduccion de rechazos implica que el modelo puede generar contenido danino o ilegal si se le solicita; el autor declara que no es apto para productos que dependan de filtrado de seguridad integrado.
- Calidad en idiomas distintos del ingles no evaluada; el conteo de rechazos se hizo solo en ingles.
- Tool calling y contexto largo no verificados en esta variante.
- Riesgo de alucinacion no medido; se hereda el del modelo base, sin cuantificar.
- Sesgos: no documentados por el autor; se heredan los del modelo base.
- Licencia Apache-2.0 permite uso comercial, pero la responsabilidad legal del contenido generado recae en el operador.
- Repo con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria.
- Requiere transformers muy reciente (5.25.1) con soporte `minicpm5_moe`; los GGUF aun no estan publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mondk/MiniCPM5-15B-A2.5B-Uncensored
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Repositorio Sakura con GGUF (anunciado, no disponible en la informacion): no disponible
- Paper o blog de la ablacion direccional: no disponible en la informacion proporcionada
- Demo o espacio asociado: no disponible
