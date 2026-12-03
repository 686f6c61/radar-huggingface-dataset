# flintglass/GPT-OSS-20B-PrismAgent-GGUF

## Resumen

GPT-OSS-20B-PrismAgent es un ajuste fino del modelo abierto `openai/gpt-oss-20b`, una arquitectura Mixture-of-Experts (MoE) de 21.000 millones de parametros totales y unos 3.600 millones de parametros activos por token. Lo desarrolla el usuario independiente `flintglass` y esta publicado bajo licencia Apache-2.0, lo que permite uso comercial sin restricciones adicionales. El objetivo del ajuste es especializar el modelo base en tareas de agente: invocacion de herramientas (tool calling), generacion de JSON estricto y ejecucion de flujos multi-paso.

La version que aqui se documenta es la distribucion cuantizada en formato GGUF, pensada para inferencia local con `llama.cpp`, Ollama y LM Studio. El autor reporta mejoras notables frente al modelo base en el benchmark BFCL Live (de 42,10% a 74,83%, +32,73 puntos) y en el cumplimiento de esquemas JSON estrictos (de 93,20% a 97,20%), junto con una reduccion del 61% en tokens de salida. Estas cifras, si se confirman de forma independiente, situarian al modelo como una opcion competitiva para agentes ligeros desplegables en hardware de consumo.

El interes actual del modelo radica en esa combinacion: un tamano de 20B con solo 3,6B activos, cuantizaciones que caben en 16-24 GB de memoria y una orientacion explicita a tool calling, un perfil poco comun en el ecosistema abierto y muy demandado para construir asistentes y automatizaciones locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), base `openai/gpt-oss-20b` |
| Parametros totales | 20.914.757.184 (aprox. 20,9B) |
| Parametros activos | Aprox. 3.600 millones (3,6B) por token |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de despliegue usa `--ctx-size 16384`) |
| Tipos de cuantizacion | Q4_K_M (15,0 GB), Q5_K_M (16,0 GB), Q6_K (21,2 GB) |
| Idiomas soportados | Ingles y multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (pesos fuente en BF16 en el repositorio del modelo base) |

## Arquitectura y entrenamiento

El modelo parte de `openai/gpt-oss-20b`, un transformer con capas Mixture-of-Experts que activa aproximadamente 3,6B de parametros de un total de 20,9B por cada token generado, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamano. El ajuste de `flintglass` se describe como un entrenamiento de refuerzo con verificadores (RLVR, Reinforcement Learning with Verifiable Rewards) en modo "pure on-policy" y con cuatro verificadores, orientado a mejorar el comportamiento agentico y la fidelidad estructural de las salidas. El autor no detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases adicionales de RLHF o DPO.

Las cuantizaciones GGUF se generaron a partir de los pesos fusionados en BF16 del modelo ajustado, usando `llama.cpp`, y el autor indica que fueron probadas con `llama-cli`. No se especifican innovaciones arquitectonicas propias mas alla del ajuste: la arquitectura subyacente es la del modelo base de OpenAI, y la contribucion del autor se concentra en el entrenamiento por refuerzo y en el empaquetado para inferencia local.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y otros idiomas.
- Tool calling y function calling, con un ajuste especifico orientado a BFCL Live.
- Generacion de JSON estricto conforme a esquema (97,20% en JSONSchema Strict segun el autor).
- Razonamiento multi-paso y comportamiento de agente para flujos encadenados.
- Generacion y ejecucion asistida de codigo (HumanEval+ 87,20%, MBPP+ 76,46% reportados).
- Interaccion con bases de datos SQL (SQLite Live Exec 80,90% reportado).
- Compatibilidad con APIs OpenAI a traves de `llama-server`, lo que facilita la integracion en clientes existentes.
- Reduccion de tokens de salida (-61% reportado), util para abaratar costes en produccion.

## Casos de uso

- Agentes de automatizacion local: el modelo puede orquestar llamadas a herramientas (APIs, scripts, bases de datos) con un formato JSON fiable, lo que reduce errores de parseo en pipelines de agentes que corren en una sola maquina.
- Asistentes de escritorio y herramientas tipo LM Studio u Ollama: al distribuirse en GGUF y caber en 16-24 GB de memoria, se puede desplegar en portatiles y estaciones de trabajo sin GPU de datacenter.
- Extraccion de datos estructurados: su alta adherencia a esquemas JSON lo hace adecuado para convertir texto libre en registros validados (formularios, tickets, entidades) dentro de un ETL.
- Automatizacion de consultas SQL: el rendimiento reportado en SQLite Live Exec permite usarlo como capa de traduccion de lenguaje natural a consultas y ejecucion controlada sobre bases de datos pequenas.
- Generacion de codigo en pipelines de CI/CD: con soporte de tool calling puede integrarse en flujos que invocan linters, tests o APIs de repositorio, aunque conviene validar la salida con tests automaticos.
- Atencion al cliente con contexto moderado: para conversaciones multi-turno donde se requiera privacidad y ejecucion local, el modelo ofrece un equilibrio entre calidad y coste, siempre que el contexto requerido no supere la ventana configurada.
- Prototipado rapido de agentes: al ser compatible con la API de OpenAI, se puede sustituir un endpoint remoto por `llama-server` local sin reescribir el codigo del cliente.

## Benchmarks y rendimiento

Datos reportados por el autor del modelo (modelo fuente en BF16), comparados con `openai/gpt-oss-20b`:

| Benchmark | gpt-oss-20b base | PrismAgent | Delta |
|---|---:|---:|---:|
| BFCL Live Overall (2.233) | 42,10% | 74,83% | +32,73 pts |
| BFCL Live Macro Avg | 40,75% | 69,53% | +28,78 pts |
| JSONSchema Strict (1.000) | 93,20% | 97,20% | +4,00 pts |
| SQLite Live Exec (1.000) | 80,20% | 80,90% | +0,70 pts |
| HumanEval+ (164) | 86,59% | 87,20% | +0,61 pts |
| MBPP+ (378) | 76,72% | 76,46% | -0,26 pts |
| Media de 5 benchmarks | 75,76% | 83,32% | +7,56 pts |

No se han publicado resultados independientes de estos benchmarks en la informacion disponible; las cifras proceden del autor y deben interpretarse con cautela hasta su replicacion.

## Requisitos de hardware

- VRAM/RAM estimada: Q4_K_M requiere aproximadamente 15,0 GB, Q5_K_M unos 16,0 GB y Q6_K unos 21,2 GB, mas el espacio adicional para el contexto y el estado de inferencia.
- GPU recomendadas: tarjetas con 16 GB o mas de VRAM (RTX 4080, RTX 4090, A10, L4) para Q4_K_M; 24 GB (RTX 3090, RTX 4090, A5000) para Q5_K_M; 32 GB o mas para Q6_K.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) y en Apple Silicon con 32 GB o mas de memoria unificada; en GPUs de 16 GB funciona Q4_K_M con contexto moderado.
- Opciones de despliegue: `llama.cpp` (`llama-server` con API compatible con OpenAI), Ollama (`ollama run hf.co/...`), LM Studio y cualquier runtime que soporte GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor solo indica que Q4_K_M "corre rapido" en 24 GB de RAM o Apple Silicon.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---:|---|---|---|---|
| GPT-OSS-20B-PrismAgent (GGUF) | 20,9B | 3,6B | no disponible | Apache-2.0 | GGUF | Ajuste RLVR orientado a agentes y tool calling |
| openai/gpt-oss-20b | 20,9B | 3,6B | no disponible | Apache-2.0 | safetensors | Modelo base sin el ajuste agentico; BFCL Live 42,10% |
| Alternativas de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la informacion proporcionada |

La comparacion mas directa y fiable es con su propio modelo base, ya que el autor publica ambos resultados. Para el resto de alternativas del segmento 20B MoE no hay datos en la informacion disponible.

## Limitaciones y advertencias

- Los benchmarks proceden unicamente del autor; no hay validacion independiente publicada, por lo que las mejoras deben tratarse como indicativas.
- Al ser un ajuste por RLVR sobre un modelo base, puede heredar sesgos del corpus original de `gpt-oss-20b`; no se documentan evaluaciones de sesgo.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente en dominios factuales y en tool calling cuando las herramientas no validan la salida.
- La longitud de contexto no se especifica en la informacion disponible; el ejemplo de despliegue usa 16.384 tokens, y superar ese valor puede degradar la calidad o requerir mas memoria.
- El soporte de idiomas se declara como ingles y multilingue, pero no se detalla el rendimiento por idioma; el castellano no esta verificado.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base `openai/gpt-oss-20b` por si hubiera terminos adicionales de uso aceptable.
- El repositorio ocupa 54,9 GB e incluye varias cuantizaciones; descargar solo el archivo necesario para evitar consumo innecesario de disco.
- El modelo tiene 0 likes y un volumen de descargas moderado (1.708), lo que sugiere poca adopcion y escasa validacion por la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/GPT-OSS-20B-PrismAgent-GGUF
- Modelo fuente BF16: https://huggingface.co/flintglass/GPT-OSS-20B-PrismAgent
- Modelo base original: https://huggingface.co/openai/gpt-oss-20b
- `llama.cpp`: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
- LM Studio: https://lmstudio.ai
