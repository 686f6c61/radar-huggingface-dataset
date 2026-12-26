# kommandant/Spark-X2.6-4B-Cerrah-GGUF

## Resumen
Spark-X2.6-4B-Cerrah-GGUF es la conversion a formato GGUF Q8_0 de Spark-X2.6-4B-Cerrah, un modelo de lenguaje de 4,11 mil millones de parametros obtenido mediante edicion de pesos de bajo rango (rank 16) sobre el modelo base XHToken/Spark-X2.6-4B. El responsable de la cuantizacion y del repositorio es el usuario kommandant, mientras que la edicion de pesos procede del pipeline Cerrah AI / WSP, que entrena deltas estaticos de bajo rango (ΔW = U @ Vᵀ) en capas seleccionadas y los fusiona en los pesos BF16 originales.

El modelo esta orientado a inferencia local en dispositivo (on-device) mediante llama.cpp, y declara soporte para ingles, turco y chino. Su relevancia practica radica en que el ajuste de bajo rango mejora tareas de razonamiento matematico y generacion de codigo respecto al modelo base con un coste de adaptacion minimo, y la version Q8_0 (~4,1 GiB) permite ejecutarlo en GPU de consumo.

La ficha se basa exclusivamente en los metadatos del Hub y en la model card del repositorio; los datos no publicados se marcan como "no disponible".

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta de arquitectura nativa `spark2_5` en llama.cpp; el autor no detalla si es transformer denso, MoE o hibrida) |
| Parametros totales | 4.112.079.360 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (unica publicada en este repositorio) |
| Idiomas soportados | ingles (en), turco (tr), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`Spark-X2.6-4B-Cerrah-Q8_0.gguf`, ~4,1 GiB) |
| Modelo base | XHToken/Spark-X2.6-4B (SparkLLM Team) |
| Modelo BF16 de origen | kommandant/Spark-X2.6-4B-Cerrah |
| SHA-256 del fichero | 4f1d5603ae3a17e414bc10776579014dd13e549e394cd1f80c9a76dc79e08097 |
| Tamano del repositorio | 4,4 GB |
| Libreria / runtime | gguf, llama.cpp |
| Fecha de creacion / actualizacion | 2026-12-25 / 2026-12-25 |

## Arquitectura y entrenamiento
El repositorio no describe la arquitectura interna del modelo base (tipos de capa, atencion, atencion lineal o decodificacion especulativa no se detallan). Lo que si se especifica es el mecanismo de adaptacion: Cerrah AI / WSP es un pipeline de cirugia de pesos que entrena deltas estaticos de bajo rango (rank 16, ΔW = U @ Vᵀ) en capas seleccionadas y los fusiona en los pesos BF16 del modelo base, de modo que el modelo resultante conserva el inventario y el coste de inferencia del base. No se indica si el ajuste se realizo con SFT, RLHF o DPO, ni se documenta el volumen o la composicion del dataset de entrenamiento (no disponible).

La cuantizacion Q8_0 se ejecuta sobre ese modelo BF16 fusionado, y requiere una compilacion reciente de llama.cpp con soporte nativo para `spark2_5` (el autor recomienda b10828 o posterior). El modelo expone un modo de razonamiento controlable con las etiquetas think: la peticion del ejemplo incluye `chat_template_kwargs` con `enable_thinking: false`, y la model card recomienda empezar con el razonamiento desactivado en matematicas y respuestas estructuradas cortas, verificando despues la respuesta visible y el campo `finish_reason`.

## Capacidades
- Generacion de texto conversacional (etiqueta `conversational` y pipeline `text-generation`).
- Razonamiento matematico de problemas de tipo GSM8K, con mejora medida del 86,7 % en modo estricto frente al base.
- Generacion y correccion de codigo, con tests unitarios locales que pasan del 53,3 % al 80,0 % en una muestra de 15 tareas.
- Razonamiento logico de varios pasos (conjunto local de 30 preguntas).
- Modo de razonamiento conmutable (etiquetas think activadas o desactivadas mediante `chat_template_kwargs`).
- Conversaciones multi-turno mediante la plantilla de chat Jinja (`--jinja`).
- Capacidad multilingue declarada para en, tr y zh.
- Compatibilidad con endpoints estilo OpenAI en llama.cpp (`llama serve` en modo servidor).
- Tool calling / function calling y comportamiento agentico: no documentados explicitamente (no disponible).

## Casos de uso
- Tutor de matematicas embebido en dispositivo: el modelo puede plantear una explicacion pasito a paso de problemas aritmeticos con razonamiento activado y conmutar a respuesta breve cuando se necesita solo el resultado, lo que encaja con su rendimiento de 26/30 en GSM8K.
- Asistente de codigo en IDE o herramientas de escritorio sin conexion: la mejora del 80 % en pruebas unitarias locales sobre el ajuste Cerrah lo hace util para autocompletado y arreglo de funciones pequenas junto a un runtime llama.cpp.
- Agente conversacional multilingue (ingles, turco, chino) en Atencion al cliente local: se apoya en la plantilla de chat y en la API estilo OpenAI de llama.cpp para gestionar turnos con historias cortas y contexto acotado al hardware.
- Chatbot embebido en aplicaciones de industria o sanidad con restricciones de privacidad: al ejecutarse en GGUF Q8_0 sobre una GPU de consumo, no requiriera salida a la nube ni cesion de datos.
- Generador de respuestas estructuradas breves: con el razonamiento desactivado y temperatura 0 produce salidas deterministas adecuadas para formularios, clasificacion o rellenado de campos.
- Prototipado rapido de agentes de codigo/logica: su reducida huella (~4,1 GiB) permite lanzar servidores llama.cpp multiples en una misma maquina para pruebas A/B frente al base.
- Educacion en programacion en entornos con hardware modesto: los alumnos pueden ejecutar el modelo localmente con GPU integrada tipo Intel Arc B580 utilizada por el autor.

## Benchmarks y rendimiento
Los unicos resultados publicados son diagnosticos locales del autor, ejecutados en llama.cpp con backend Vulkan sobre una Intel Arc B580, cuantizacion Q8_0, decodificacion greedy y razonamiento desactivado, con muestras pequenas de una sola ejecucion (n=30/30/15). El propio autor indica que son cifras direccionales y no resultados oficiales de leaderboard.

| Benchmark | Base Q8_0 | Cerrah Q8_0 | Diferencia |
|---|---:|---:|---:|
| GSM8K primeras 30, estricto | 23/30 (76,7 %) | 26/30 (86,7 %) | +10,0 pp |
| GSM8K primeras 30, flexible | 25/30 (83,3 %) | 26/30 (86,7 %) | +3,4 pp |
| Logica local, 30 tareas | 24/30 (80,0 %) | 25/30 (83,3 %) | +3,3 pp |
| Codigo local, 15 tareas con tests unitarios | 8/15 (53,3 %) | 12/15 (80,0 %) | +26,7 pp |

No se publican MMLU, HumanEval, MT-Bench ni resultados de leaderboards oficiales (no disponible).

## Requisitos de hardware
- Memoria GPU estimada para Q8_0: ~4,1-4,5 GiB solo de pesos, mas overhead de contexto y buffers KV (sin cifras de contexto publicadas; el total puede superar 5-6 GiB con ventana amplia).
- GPU validada por el autor: Intel Arc B580 con backend Vulkan de llama.cpp.
- GPU de gama alta sin ninguna ventaja teonica particular: el tamano no justifica A100 ni H100; tarjetas como RTX 4090, RTX 4080 o RTX 3090 sobran en capacidad y penalizarian el coste.
- GPU de consumo compatibles: cualquier tarjeta con 6-8 GiB o mas de VRAM (RTX 3060 12 GB, RTX 4060 8 GB, RTX 4060 Ti 16 GB, Arc B580) puede cargar el modelo; tarjetas de 4 GiB quedan al limite o no son suficientes.
- Despliegue: llama.cpp (recomendado b10828 o posterior con `llama serve`, `--jinja` y `--alias cerrah`) como esencia del repositorio. vLLM, TGI, Ollama y Transformers no estan documentados para el formato `spark2_5` en la informacion disponible.
- Latencia y throughput: no disponibles; los benchmarks locales no registran tiempos por token.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|---|
| Spark-X2.6-4B-Cerrah-GGUF (este) | 4,11 B | no disponible | GGUF Q8_0 | Apache-2.0 | GSM8K 26/30, codigo local 12/15 (n=15, diagnostico del autor) | Hugging Face, 0 descargas, 0 likes en la fecha consultada |
| XHToken/Spark-X2.6-4B (base) | no disponible | no disponible | no disponible | Apache-2.0 (heredada) | GSM8K 23/30 estricto, codigo 8/15 | Hugging Face |
| kommandant/Spark-X2.6-4B-Cerrah (BF16) | 4,11 B | no disponible | BF16 (safetensors) | Apache-2.0 | Mismas capacidades con mayor coste de memoria | Hugging Face |
| Otras alternativas de ~4 B (Llama 3.2 3B, Qwen2.5 3B, Phi-3.5 mini) | 3-4 B aprox. | no disponible en esta busqueda | varios | varias | no disponibles | amplia, pero no comparadas en la informacion: se indica como "no disponible" para no introducir datos no verificados |

La comparativa frente a otros modelos de ~4 B no puede cuantificarse con los datos proporcionados y se declara "no disponible".

## Limitaciones y advertencias
- Los benchmarks publicados proceden de una sola ejecucion con n=30/30/15, sin semillas ni repeticiones; son indicativos y no comparables con evaluaciones estandar.
- Riesgo de alucinacion: el autor recomienda verificar `finish_reason` y la respuesta visible en tareas matematicas y estructuradas, lo que indica vulnerabilidad a salidas truncadas o incorrectas, especialmente con razonamiento desactivado.
- Cobertura idiomatica limitada a ingles, turco y chino; no se declara soporte para castellano.
- Longitud de contexto no documentada; no debe asumirse como adecuada para documentos largos sin probarla antes.
- Requiere una build reciente de llama.cpp con soporte nativo para `spark2_5` (b10828 o superior segun el autor); builds antiguas fallaran al cargar el GGUF.
- Solo se ofrece Q8_0, sin cuantizaciones mas agresivas (Q4, Q5) que otros entornos exigen por memoria; la evaluacion del modelo con otras cuantizaciones es no disponible.
- Licencia Apache-2.0 permisiva para uso comercial, heredada del base, pero no se detalla la atribucion que debe aplicarse a la edicion Cerrah AI / WSP.
- El repositorio cuenta con 0 descargas y 0 likes en la fecha de consulta, lo que sugiere un modelo recien publicado y sin validacion externa de la comunidad.
- No se documenta soporte explicito de tool calling ni comportamiento agentico; conviene validarlo antes de usarlo en pipelines con herramientas.

## Enlaces
- Hugging Face (GGUF Q8_0): https://huggingface.co/kommandant/Spark-X2.6-4B-Cerrah-GGUF
- Hugging Face (modelo BF16 de origen): https://huggingface.co/kommandant/Spark-X2.6-4B-Cerrah
- Hugging Face (modelo base): https://huggingface.co/XHToken/Spark-X2.6-4B
