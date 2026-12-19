# furiosa-ai/Qwen3-30B-A3B-FP8

## Resumen

Qwen3-30B-A3B-FP8 es un modelo de lenguaje auto-regresivo de tipo Mixture-of-Experts (MoE) con 30,5 mil millones de parámetros totales, de los cuales se activan aproximadamente 3,3 mil millones por token. Pertenece a la familia Qwen3 y ha sido publicado originalmente por Qwen (Alibaba); esta ficha corresponde a la réplica distribuida por FuriosaAI, que incluye un Furiosa Executable Bundle (FXB) para ejecutar el modelo en hardware FuriosaAI RNGD mediante la librería Furiosa-LLM, además de los pesos estándar en safetensors.

El modelo es un híbrido de razonamiento: soporta modo de pensamiento (thinking) y modo directo dentro del mismo modelo, conmutables por petición mediante el parámetro `enable_thinking`. Está orientado a generación de texto, seguimiento de instrucciones, razonamiento, cobertura multilingüe y uso de herramientas (tool calling). Su relevancia actual radica en que combina una arquitectura MoE eficiente en cómputo (solo 3,3B parámetros activos) con cuantización FP8 estática de pesos y activaciones FP8 dinámicas, lo que reduce los requisitos de memoria y facilita el despliegue en aceleradores especializados como RNGD, así como en vLLM, SGLang y Transformers.

La licencia es Apache 2.0, lo que permite uso comercial sin restricciones significativas. El repositorio ocupa 56,7 GB e incluye los pesos del modelo base Qwen/Qwen3-30B-A3B-FP8 junto con el bundle ejecutable para RNGD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-MoE (transformer Mixture-of-Experts) |
| Parametros totales | 30.532.122.624 (30,5B) |
| Parametros activos | Aproximadamente 3,3B por token |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | FP8 estatico en pesos; activaciones FP8 dinamico (per-token / per-block); KV cache en 16 bits |
| Idiomas soportados | No disponible en la informacion proporcionada (la model card menciona cobertura multilingue sin detallar idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (mas Furiosa Executable Bundle, FXB) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer de tipo Mixture-of-Experts (MoE) denominada Qwen3-MoE, con 30,5B parámetros totales y aproximadamente 3,3B activados por token. Esta configuración permite mantener una capacidad de representación propia de un modelo de 30B mientras el coste computacional por token se aproxima al de un modelo de 3B, lo que se traduce en mayor throughput y menores requisitos de memoria en inferencia. La cuantización FP8 es estática en los pesos (siguiendo la release FP8 upstream) y dinámica en las activaciones (per-token / per-block), mientras que la KV cache se mantiene en precisión de 16 bits.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card sí confirma que se trata de un modelo híbrido de razonamiento con modos thinking y non-thinking conmutables por petición, y que soporta tool calling mediante el parser `hermes`, el utilizado por la serie Qwen3. En el despliegue sobre FuriosaAI RNGD, el modelo se ejecuta con un tamaño de tensor-parallel de 32 PEs, lo que se corresponde con cuatro tarjetas RNGD (8 PEs por tarjeta).

## Capacidades

- Generación de texto y seguimiento de instrucciones en modo conversacional.
- Razonamiento híbrido: modo thinking activado por defecto y desactivable por petición mediante `enable_thinking`; el chain of thought se devuelve en un campo separado (`reasoning`) cuando se usa el parser `qwen3`.
- Tool calling / function calling mediante el parser `hermes` y la opción `--enable-auto-tool-choice`.
- Razonamiento multi-paso y uso de agentes, facilitado por el modo thinking y el soporte de herramientas.
- Cobertura multilingüe (la model card la menciona, aunque no detalla los idiomas concretos).
- Razonamiento sobre texto y matemáticas (la model card cita "strong reasoning over text").
- API compatible con OpenAI en el servidor Furiosa-LLM, con campos `reasoning` en respuestas streaming y no streaming.
- No se mencionan capacidades de visión, audio ni otras modalidades: la model card indica entrada/salida de tipo Text/Text.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con seguimiento de instrucciones y, si se habilita el modo thinking, razonar sobre consultas complejas antes de responder; la API compatible con OpenAI facilita la integración con clientes existentes.
- Generación de código asistida en producción: el soporte de tool calling y el modo thinking permiten integrar el modelo en pipelines de CI/CD o asistentes de programación que invocan herramientas externas (linters, ejecutores de tests, APIs) de forma automática.
- Agentes autónomos multi-paso: la combinación de razonamiento híbrido y function calling lo hace adecuado para agentes que planifican, llaman a herramientas y sintetizan resultados en varios pasos.
- Razonamiento matemático y analítico: el modo thinking permite resolver problemas que requieren cadena de razonamiento, con la ventaja de poder desactivarlo cuando se prioriza latencia.
- Procesamiento de documentos y resúmenes: modelo de texto con cobertura multilingüe, adecuado para tareas de extracción y síntesis sobre textos largos (siempre que el contexto disponible lo permita; el dato de longitud de contexto no está disponible en esta ficha).
- Despliegue en infraestructura FuriosaAI RNGD: el bundle FXB permite servir el modelo en cuatro tarjetas RNGD con tensor-parallel de 32 PEs, orientado a entornos que ya operan hardware FuriosaAI.
- Evaluación comparativa de cuantización FP8: útil para investigadores que quieran medir el impacto de la cuantización FP8 estática en pesos y dinámica en activaciones frente a la versión en BF16/FP16 del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no se proporciona un dato explícito; el repositorio ocupa 56,7 GB en FP8, por lo que se requiere memoria suficiente para los pesos FP8 más la KV cache en 16 bits y los buffers de activación.
- GPU recomendadas: el modelo está empaquetado para FuriosaAI RNGD, con tensor-parallel de 32 PEs que se mapea a cuatro tarjetas RNGD (8 PEs por tarjeta).
- Compatibilidad con GPU de consumo: no disponible en la información proporcionada; la model card solo menciona RNGD como hardware soportado para el bundle FXB, y remite a la model card upstream para vLLM, SGLang y Transformers.
- Opciones de despliegue: Furiosa-LLM (servidor con API compatible con OpenAI), y según la model card también vLLM, SGLang y Transformers usando el modelo upstream Qwen/Qwen3-30B-A3B-FP8.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| furiosa-ai/Qwen3-30B-A3B-FP8 | 30,5B | ~3,3B | No disponible | Apache 2.0 | Hugging Face (bundle FXB para RNGD) |
| Qwen/Qwen3-30B-A3B-FP8 | 30,5B | ~3,3B | No disponible | Apache 2.0 | Hugging Face (upstream, framework-agnostic) |
| Qwen/Qwen3-30B-A3B (BF16) | 30,5B | ~3,3B | No disponible | Apache 2.0 | Hugging Face (referencia sin cuantizar) |

La diferencia principal entre esta ficha y el modelo upstream Qwen/Qwen3-30B-A3B-FP8 es el empaquetado: FuriosaAI añade el Furiosa Executable Bundle (FXB) y la integración con Furiosa-LLM para RNGD, mientras que el modelo upstream está pensado para vLLM, SGLang y Transformers. Los pesos y la arquitectura son los mismos. No se dispone de datos de benchmarks que permitan comparar el rendimiento numérico entre estas variantes.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información proporcionada; al ser un modelo entrenado con datos web, es esperable que herede sesgos de dichos datos, pero no hay evidencia específica en esta ficha.
- Riesgo de alucinación: no se cuantifica en la información disponible; como todo modelo generativo de texto, puede producir contenido plausible pero incorrecto, especialmente en modo non-thinking.
- Limitaciones de contexto o idioma: la longitud de contexto no está disponible en esta ficha y los idiomas concretos no se detallan; la model card solo afirma cobertura multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se identifican restricciones adicionales en la información proporcionada.
- Caveats para producción: el campo `reasoning` no forma parte de la especificación de la API de OpenAI (es una convención extendida); acceder a él cuando la respuesta no contiene razonamiento lanza `AttributeError`. El bundle FXB está atado a hardware FuriosaAI RNGD; para otros entornos hay que usar el modelo upstream. El modo thinking está activado por defecto, lo que incrementa la latencia y el consumo de tokens si no se desactiva explícitamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/furiosa-ai/Qwen3-30B-A3B-FP8
- Modelo base upstream: https://huggingface.co/Qwen/Qwen3-30B-A3B-FP8
- Licencia: https://huggingface.co/Qwen/Qwen3-30B-A3B-FP8/blob/main/LICENSE
- FuriosaAI: https://furiosa.ai
- Documentación de Furiosa-LLM: https://developer.furiosa.ai/latest/en/furiosa_llm/intro.html
- Guía de instalación de Furiosa-LLM: https://developer.furiosa.ai/latest/en/get_started/furiosa_llm.html#installing-furiosa-llm
- Guía de tool calling: https://developer.furiosa.ai/latest/en/furiosa_llm/toolcalling.html
