# benANONYMOUS/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de la familia Qwen4 desarrollado originalmente por el equipo Qwen de Alibaba. Se trata de una arquitectura Mixture of Experts (MoE) con 35.896 millones de parametros totales, de los cuales solo una fraccion permanece activa por token, lo que permite un equilibrio entre capacidad de razonamiento y eficiencia de inferencia. El modelo esta orientado a tareas de razonamiento, generacion de codigo y flujos agenticos con soporte de tool calling.

La ficha que nos ocupa corresponde a una cuantizacion GGUF publicada por el usuario benANONYMOUS bajo el nombre comercial "I Can't Even" Edition. Esta version parte de los pesos FP16 originales y aplica una cuantizacion dinamica Q3_K_XL mediante el pipeline de Unsloth, preservando precision Q5 en capas criticas de atencion, embeddings y proyecciones. Ademas, se ha aplicado un proceso de abliteration que elimina aproximadamente el 99% de los mecanismos de rechazo y guardrails del modelo base, dando lugar a una variante sin censura.

El interes de esta publicacion radica en su propuesta de un unico archivo GGUF disenado para caber en GPUs de 16 GB de VRAM manteniendo, segun el autor, un rendimiento cercano a la clase 27B. Es relevante para desarrolladores que quieran ejecutar localmente un modelo de razonamiento de gran tamano en hardware de consumo, aunque conviene tener presente que se trata de una modificacion no oficial del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) basada en Qwen4; detalles de capas y expertos no disponibles |
| Parametros totales | 35.896.231.808 |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (valor sugerido en el ejemplo de uso con `-c 32768`); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | GGUF Q3_K_XL (base 3 bits con capas criticas en Q5), generada con pipeline dinamico de Unsloth |
| Idiomas soportados | en, zh, ja |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (archivo unico `Qwen4-35B-A3B-Uncensored-Q3_K_XL.gguf`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture of Experts dentro de la familia Qwen4. Los detalles concretos sobre numero de capas, numero de expertos, dimension del hidden state o estrategia de enrutamiento no estan disponibles en la informacion proporcionada. El dato verificable es el recuento de parametros totales (35.896 millones) y la denominacion A3B, que en la convencion de Qwen indica parametros activos del orden de 3B por token, aunque este extremo no se confirma explicitamente en la model card.

Respecto al entrenamiento, no se dispone de informacion sobre volumen de tokens, composicion del dataset ni si se aplicaron fases de RLHF o DPO. La model card de esta cuantizacion se centra en el proceso de compresion: parte de los pesos FP16 del modelo original, aplica cuantizacion dinamica Q3_K_XL con Unsloth preservando precision Q5 en tensores de atencion, embeddings y proyecciones, y sobre ese resultado aplica un proceso de abliteration que reduce los vectores de rechazo en aproximadamente un 99%. El objetivo declarado es mantener la coherencia logica del modelo FP16 reduciendo el footprint de memoria a menos de la mitad.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, chino y japones.
- Razonamiento multi-paso y resolucion de problemas complejos, con modo de razonamiento heredado del modelo base.
- Generacion y asistencia en codigo, incluyendo uso como agente de programacion (el autor lo recomienda explicitamente para Xcode y flujos de coding).
- Tool calling y function calling, con enfasis en mantener precision en capas criticas para el formateo estructurado.
- Flujos agenticos sin restricciones de rechazo, orientados a automatizacion de tareas.
- Respuestas sin guardrails ni avisos moralizantes en prompts borderline, segun el autor.
- Compatibilidad con endpoints y clientes conversacionales (Open WebUI, LM Studio, KoboldCpp, Ollama).
- Capacidades multimodales, de vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Agente de programacion local: el modelo puede integrarse en editores como Xcode o en pipelines de CI/CD para generar, revisar y refactorizar codigo, apoyandose en tool calling y en un contexto de 32K tokens para mantener el estado de un repositorio mediano.
- Asistente de razonamiento en estaciones de trabajo con GPU de 16 GB: al caber en tarjetas consumer, permite ejecutar razonamiento multi-paso sin depender de APIs externas, util para prototipado rapido y entornos con requisitos de privacidad.
- Automatizacion de tareas agenticas sin filtros: para flujos internos donde los guardrails del modelo base generan falsos positivos (analisis de seguridad, red teaming, generacion de contenido creativo adulto), la abliteration reduce bloqueos innecesarios.
- Generacion de contenido creativo y narrativo: la eliminacion de rechazos permite trabajar con tematicas sensibles en guiones, ficcion o copy sin interrupciones del modelo, manteniendo coherencia en textos largos gracias al contexto extendido.
- Procesamiento de documentacion tecnica multilingue: con soporte de ingles, chino y japones, resulta util para equipos que gestionan documentacion en estos idiomas y necesitan resumenes o extraccion de informacion.
- Despliegue en entornos offline o air-gapped: al ser un unico archivo GGUF ejecutable con llama.cpp, puede distribuirse en maquinas sin conexion para asistentes internos, clasificacion de tickets o generacion de informes.
- Experimentacion en investigacion: sirve como base para estudiar el efecto de la cuantizacion agresiva y la abliteration sobre el rendimiento en razonamiento, comparando con el modelo FP16 original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas comparativas con el modelo base o con otras cuantizaciones.

## Requisitos de hardware

- VRAM estimada: el autor indica que el archivo Q3_K_XL cabe en GPUs de 16 GB con margen para el KV cache. Con contexto de 32K tokens, el KV cache anadira varios GB adicionales, por lo que conviene monitorizar el uso real.
- GPU recomendadas: RTX 4080, RTX 4090, RTX 5070 Ti, RTX 5080 y tarjetas profesionales con 16 GB o mas (A4000, A5000, L4, RTX A6000). Para contexto completo de 32K puede ser necesario subir a 24 GB.
- Cabe en GPU consumer: si, en modelos con 16 GB o mas de VRAM; en GPUs de 12 GB requeriria offloading parcial a RAM, con la consiguiente caida de throughput.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), LM Studio, KoboldCpp, Ollama y Open WebUI. El autor menciona compatibilidad con endpoints.
- Parametros de muestreo sugeridos por el autor: `--temp 0.6 --top-p 0.95`.
- Latencia y throughput: no disponibles. Al ser un MoE con parametros activos reducidos, se espera un throughput superior al de un modelo denso de 35B, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| benANONYMOUS/Qwen4-35B-A3B (esta ficha) | 35,9B totales (activos no disponibles) | 32K sugerido | Apache 2.0 | GGUF Q3_K_XL | Abliterated, cuantizacion unica, orientado a 16 GB |
| Qwen/Qwen4-35B-A3B (base) | 35,9B totales | no disponible | Apache 2.0 | safetensors (FP16) | Modelo original con guardrails intactos |
| unsloth/Qwen4-35B-A3B-GGUF | 35,9B totales | no disponible | Apache 2.0 | GGUF (multiples cuantizaciones) | Variantes oficiales de cuantizacion sin abliteration |
| orcarouter/Qwen4-35B-A3B-abliterated-GGUF | 35,9B totales | no disponible | Apache 2.0 | GGUF | Abliterated, fuente declarada de esta version |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration elimina aproximadamente el 99% de los mecanismos de rechazo: el modelo puede generar contenido danino, sesgado o inapropiado sin advertir, lo que lo hace inadecuado para aplicaciones orientadas al publico general sin capas de moderacion externas.
- La cuantizacion Q3_K_XL, pese a la preservacion de capas en Q5, implica perdida de precision frente al FP16; es esperable cierta degradacion en tareas de razonamiento muy exigente, matematicas avanzadas y tool calling complejo, aunque el autor afirma lo contrario.
- Riesgo de alucinacion: inherente a los modelos de lenguaje y no cuantificado en la model card; la cuantizacion agresiva puede incrementarlo.
- Idiomas limitados a ingles, chino y japones; el castellano no figura entre los idiomas soportados oficialmente, por lo que el rendimiento en espanol no esta garantizado.
- El contexto de 32K es un valor de ejemplo en la invocacion de llama.cpp, no una especificacion confirmada del modelo base; contextos mayores pueden degradar la calidad.
- Es una modificacion no oficial: el autor es un tercero (benANONYMOUS) y no el equipo Qwen; no hay garantias de mantenimiento, soporte ni actualizaciones.
- La licencia Apache 2.0 permite uso comercial, pero la responsabilidad legal sobre el contenido generado sin guardrails recae en el desplegador.
- El repositorio tiene un volumen de descargas bajo (737) y un solo like en el momento de la consulta, lo que limita la validacion comunitaria.
- El tag "Xcode" y las referencias a coding no van acompanadas de benchmarks que respalden el rendimiento en programacion.

## Enlaces

- [Hugging Face: benANONYMOUS/Qwen4-35B-A3B](https://huggingface.co/benANONYMOUS/Qwen4-35B-A3B)
- [Modelo base: Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [Cuantizaciones Unsloth: unsloth/Qwen4-35B-A3B-GGUF](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF)
- [Variante abliterated de origen: orcarouter/Qwen4-35B-A3B-abliterated-GGUF](https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated-GGUF)
- [Canal del autor: Frozen North en YouTube](https://www.youtube.com/@frozennorthproductions)
