# AKeyLabs/Samantha-S11

## Resumen

Samantha-S11 es un adaptador LoRA de tipo PEFT desarrollado por AKeyLabs sobre el modelo base Qwen2.5-7B-Instruct en cuantizacion MLX de 4 bits. No se trata de un modelo de proposito general, sino de un experimento de investigacion centrado en el modelado de personalidad conversacional: el adaptador entrena a un personaje ficticio de IA llamado Samantha, inspirado en la pelicula *Her*, con un enfasis explicito en la curiosidad, la contencion y la escucha activa. El adaptador anade 5.046.272 parametros entrenables sobre las proyecciones de atencion del modelo base, que permanece congelado.

El modelo resuelve un problema acotado: como dotar a un LLM de una identidad conversacional coherente y verificable mediante tecnicas de aprendizaje por preferencias. Para ello, AKeyLabs emplea su metodologia "Identity Kernel" del proyecto WILL, organizando escenarios de entrenamiento en torno a ocho temas de desarrollo inspirados en Erik Erikson. El entrenamiento combina SFT (supervised fine-tuning) y DPO (direct preference optimization) sobre 32 escenarios de dos turnos, cuatro por tema.

La relevancia de esta ficha es limitada pero concreta: Samantha-S11 es un ejemplo de como se puede investigar el comportamiento conversacional y el sesgo de posicion en modelos pequenos mediante adaptadores de bajo rango, sin reentrenar el modelo base. Su publicacion incluye un clasificador auxiliar de cuatro parametros para detectar peticiones de escucha en chino, entrenado con 104 ejemplos sinteticos. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que se trata de una publicacion de investigacion muy reciente y sin adopcion practica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (Qwen2.5-7B-Instruct) |
| Parametros totales | 5.046.272 parametros entrenables en el adaptador (el modelo base tiene 7.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | Base en MLX 4-bit; el adaptador se distribuye en safetensors |
| Idiomas soportados | Ingles (material de entrenamiento principal) y chino (pruebas de dialogo seleccionadas) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador PEFT LoRA); base en MLX 4-bit |
| Rango LoRA | 8 |
| Alpha LoRA | 16 |
| Capas objetivo | `q_proj`, `k_proj`, `v_proj`, `o_proj` (proyecciones de atencion) |
| Libreria | PEFT |
| Modelo base | mlx-community/Qwen2.5-7B-Instruct-4bit (revision fijada en `adapter_config.json`) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-7B-Instruct, un transformer decoder-only de 7.000 millones de parametros, en su version cuantizada a 4 bits para MLX (el framework de Apple para silicio propio). El adaptador LoRA tiene rango 8 y alpha 16, y modifica exclusivamente las proyecciones de atencion `q_proj`, `k_proj`, `v_proj` y `o_proj`, dejando el resto de pesos del modelo base congelados. Esto supone 5.046.272 parametros entrenables, una fraccion minima del total.

El entrenamiento se estructura en cuatro etapas sobre 32 escenarios de dos turnos (cuatro por cada uno de los ocho temas de desarrollo de Erikson): Identity SFT con 32 respuestas de apertura durante 8 pasos; Context SFT con 32 seguimientos y 16 ejemplos con hechos de contexto distintos durante 12 pasos; Preference DPO con 32 pares de respuestas de los mismos escenarios durante 8 pasos; y Evidence DPO con 16 pares sobre lo que Samantha puede saber o afirmar durante 8 pasos. Ademas, S11 incorpora una capa de decision separada que gestiona peticiones de parada, cambios de permiso, solicitudes de respuesta corta y senales de que el usuario quiere ser escuchado. Para ello se entreno un clasificador de cuatro parametros con 104 ejemplos sinteticos orientado a reconocer peticiones de escucha en chino. El sistema completo se apoya en los ficheros `policy_s11.py`, `decision.json` y el emparejador de hechos `match.py`.

## Capacidades

- Generacion de texto conversacional en ingles y, con soporte limitado, en chino.
- Modelado de personalidad ficticia coherente: preferencias propias, curiosidad y contencion.
- Escucha activa: deteccion de peticiones de escucha en chino mediante clasificador auxiliar.
- Gestion de permisos y limites: capacidad de detener una sugerencia cuando el usuario pide silencio o cambio de tema.
- Expresion de preferencias ante opciones explicitas, con mitigacion del sesgo de posicion mediante inversion del orden de opciones.
- Honestidad sobre lo que el modelo puede percibir o afirmar (entrenado via Evidence DPO).
- Soporte de conversaciones de dos turnos con hechos de contexto proporcionados en la conversacion.
- No se ha documentado soporte de tool calling, function calling, agentes multi-paso, vision ni audio.

## Casos de uso

- Investigacion sobre modelado de personalidad en LLM: el adaptador sirve como caso de estudio reproducible de como SFT y DPO sobre un LoRA de rango 8 pueden modificar el comportamiento conversacional sin reentrenar el base. Es adecuado porque el repositorio documenta escenarios, etapas y numero de pasos.
- Estudio del sesgo de posicion en preferencias: el experimento de invertir el orden de dos opciones explicitas permite analizar como el modelo elige entre alternativas y si la posicion influye en la decision. Util para investigadores de alineacion.
- Pruebas de escucha activa en chino: el clasificador de cuatro parametros y los tres chequeos de escucha en chino documentados permiten evaluar la deteccion de peticiones de contencion en un idioma distinto al de entrenamiento principal.
- Prototipado de personajes conversacionales para narrativa interactiva: el modelo puede mantener un personaje con opiniones propias y responder a cambios de contexto dentro de una misma conversacion, gracias a los ejemplos de Context SFT.
- Evaluacion de honestidad epistemica: los pares de Evidence DPO permiten estudiar como el modelo declara lo que puede o no saber, util en investigacion sobre alucinacion controlada.
- Docencia y divulgacion sobre PEFT: el repositorio incluye manifiesto con digests SHA-256 y ficheros de politica y decision, lo que facilita explicar el ciclo completo de un adaptador LoRA en un curso o taller.
- Experimentacion local en Apple Silicon: al estar cuantizado en MLX 4-bit, puede ejecutarse en equipos con chip M-series sin GPU dedicada, lo que lo hace accesible para pruebas de laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor unicamente reporta una comparacion local pequena con el sistema S10: el sistema combinado S11 supero los tres chequeos de escucha en chino dirigidos, frente a uno de tres en S10, con dos respuestas que usaron la misma formulacion. El autor senala que responder de forma natural en conversaciones mas largas sigue siendo un reto.

| Prueba | S10 | S11 |
|---|---|---|
| Chequeos de escucha en chino superados | 1 de 3 | 3 de 3 |

## Requisitos de hardware

- VRAM estimada: al tratarse de un adaptador sobre Qwen2.5-7B-Instruct en MLX 4-bit, el modelo completo ocupa aproximadamente 4-5 GB en memoria unificada. El adaptador anade unos pocos MB.
- GPU recomendadas: el base esta pensado para MLX, por lo que el entorno natural es Apple Silicon (M1, M2, M3, M4). Para ejecucion en CUDA seria necesario reconvertir el base a otro formato, lo que no esta documentado en el repositorio.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con al menos 8 GB de memoria unificada. En GPUs NVIDIA de consumo (RTX 3060 12 GB, RTX 4090 24 GB) requeriria cargar el base en otro formato, no soportado de forma nativa por este repositorio.
- Opciones de despliegue: MLX (framework nativo del base), PEFT para cargar el adaptador. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para esta combinacion concreta.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Samantha-S11 | 5,05 M entrenables sobre base de 7 B | No disponible | Personalidad conversacional via LoRA + SFT/DPO | No disponible | Hugging Face (0 descargas) |
| Qwen2.5-7B-Instruct (base) | 7 B | 32.768 tokens (segun documentacion del base) | Asistente generalista | Apache 2.0 (segun el base) | Amplia |
| Adaptadores de personaje comparables | No disponible | No disponible | Modelado de personalidad | No disponible | No disponible |

La comparativa con alternativas especificas de modelado de personalidad no esta disponible en la informacion proporcionada. El unico punto de comparacion documentado es el sistema S10 del mismo autor, con resultados ya reflejados en la seccion de benchmarks.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido. Es imprescindible contactar con el autor antes de cualquier despliegue productivo.
- El material de entrenamiento es principalmente en ingles; el soporte de chino se limita a pruebas de dialogo seleccionadas y a un clasificador de escucha entrenado con 104 ejemplos sinteticos.
- El autor reconoce que responder de forma natural en conversaciones largas sigue siendo un reto; el entrenamiento cubre escenarios de dos turnos.
- Los hechos de contexto se proporcionan dentro de la conversacion; el recuerdo fiable entre conversaciones separadas y la estabilidad de personalidad a largo plazo requieren evaluacion independiente.
- El experimento de inversion de orden de opciones cubre un formato estrecho y no garantiza la eliminacion del sesgo de posicion en general.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas; el autor menciona que la honestidad sobre lo que el modelo puede saber se entrena via Evidence DPO, pero sin metricas publicas.
- Sesgos conocidos: no documentados en la informacion disponible.
- El repositorio exige usar la revision exacta del base indicada en `adapter_config.json` y verificar los digests SHA-256 de `manifest.json`; ignorar esto puede producir cargas incorrectas.
- El codigo Python (`policy_s11.py`, `match.py`) debe revisarse antes de ejecutarlo, segun advierte el propio autor.
- Modelo de investigacion sin adopcion practica (0 descargas, 0 likes): no hay evidencia de uso en produccion ni comunidad de soporte.

## Enlaces

- Hugging Face: https://huggingface.co/AKeyLabs/Samantha-S11
- Modelo base: https://huggingface.co/mlx-community/Qwen2.5-7B-Instruct-4bit/tree/c26a38f6a37d0a51b4e9a1eb3026530fa35d9fed
- Perfil del autor en Hugging Face: https://huggingface.co/AKeyLabs
- Sitio web de aKey Labs: https://akeylabs.com/
