# bouroo/MiniCPM5-15B-A2.5B-IQ4_XS-GGUF

## Resumen

MiniCPM5-15B-A2.5B-IQ4_XS-GGUF es una cuantización de 4 bits del modelo openbmb/MiniCPM5-15B-A2.5B, desarrollado por OpenBMB y ModelBest, publicada por el usuario bouroo. Se trata de una arquitectura Mixture of Experts (MoE) con 15.002.556.640 parámetros totales y aproximadamente 2.500 millones de parámetros activos por token, empaquetada en formato GGUF para su uso con llama.cpp y LM Studio.

El modelo base resuelve tareas de generación de texto, razonamiento con modo thinking, programación y flujos agénticos con tool calling, y está orientado a despliegues locales en hardware de consumo. Esta build concreta emplea cuantización IQ4_XS (4.309 bits por peso, 7.53 GiB) calibrada con una imatrix de 332 entradas y 200 chunks sobre una mezcla de wiki y código, lo que la hace especialmente atractiva para servir el modelo en equipos con 16-32 GB de memoria unificada.

La relevancia de esta ficha radica en que documenta una build práctica, con mediciones reales de rendimiento sobre un M4 Pro de 48 GB (93-95 tok/s en decodificación) y una advertencia importante: el drafter especulativo DSpark, incluido en el repositorio, ralentiza la inferencia en llama.cpp pese a acelerar en la ruta MLX. El contexto nativo es de 524.288 tokens, lo que sitúa al modelo en la gama de contexto largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (`minicpm5_moe`) |
| Parametros totales | 15.002.556.640 |
| Parametros activos | aproximadamente 2.500 millones (A2.5B) |
| Longitud de contexto | 524.288 tokens nativos |
| Tipos de cuantizacion | IQ4_XS (4.309 bpw, 7.53 GiB); existen otras builds del mismo autor (oQ4e para MLX) |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (418 tensores), con tokenizer, chat_template.jinja, generation_config.json y special_tokens_map.json |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture of Experts denominada `minicpm5_moe`, con 15.000 millones de parámetros totales y aproximadamente 2.500 millones activos por token, lo que permite un coste computacional por token muy inferior al de un modelo denso equivalente. El contexto nativo alcanza los 524.288 tokens, lo que habilita tareas de contexto largo como análisis de repositorios completos o conversaciones multi-turno extensas. La build cuantizada conserva 418 tensores y emplea una imatrix generada con 332 entradas y 200 chunks de calibración sobre una mezcla de wiki y código, lo que preserva mejor la calidad en tareas de programación que una cuantización sin calibración.

El repositorio incluye además el drafter especulativo DSpark de OpenBMB (paper arXiv:2607.05147), un modelo auxiliar de decodificación especulativa. En la información disponible no se detallan el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF o DPO; estos datos deben consultarse en la model card del modelo base. La innovación técnica destacable de esta build es la integración del drafter en el mismo paquete, aunque las mediciones del autor muestran que en llama.cpp su aceptación (29,6-47,1 %) es demasiado baja para amortizar el coste del batch de verificación MoE de 8 tokens, resultando en decodificación más lenta que sin drafter.

## Capacidades

- Generación de texto conversacional y razonamiento con modo thinking activado por defecto; el contenido de razonamiento se devuelve en el campo `reasoning_content`, separado del campo `content`.
- Programación y generación de código, con etiquetas de calibración específicas para código en la imatrix.
- Tool calling y function calling, orientado a flujos agénticos.
- Razonamiento multi-paso y uso como agente en pipelines con herramientas externas.
- Capacidades multilingües limitadas a inglés y chino según la model card.
- Control del modo thinking mediante `reasoning_effort: "none"` (0 tokens de razonamiento) o la variable `llm.prediction.reasoning.enableThinking` en la interfaz de LM Studio; la opción `chat_template_kwargs: {"enable_thinking": false}` es ignorada por esta build.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con el ecosistema llama.cpp / LM Studio.

## Casos de uso

- Asistente de programación en local: el modelo puede integrarse en LM Studio o llama.cpp para autocompletar y revisar código en el editor, aprovechando la calibración imatrix sobre código y su modo thinking para tareas de refactorización compleja.
- Agente de terminal con tool calling: al soportar function calling, puede conectarse a herramientas de línea de comandos y APIs para ejecutar tareas multi-paso, como consultar repositorios, ejecutar tests y proponer parches.
- Análisis de repositorios completos: con 524.288 tokens de contexto nativo, es viable cargar ficheros de configuración, código y documentación en una sola ventana para auditorías de seguridad o revisiones de arquitectura.
- Atención al cliente bilingüe inglés-chino: el modelo cubre ambos idiomas y permite conversaciones multi-turno con contexto largo, adecuado para soporte técnico en empresas con clientela en esos mercados.
- Generación de documentación técnica: a partir de código fuente y comentarios, el modelo puede producir guías y referencias de API, con el modo thinking para razonar sobre la estructura del proyecto.
- Prototipado en hardware de consumo: con 7,53 GiB residentes, cabe en portátiles con 16 GB de memoria unificada (por ejemplo, MacBook con Apple Silicon) o en GPUs de consumo con 8-12 GB de VRAM, permitiendo experimentar con un MoE de 15B sin infraestructura dedicada.
- Servicio de inferencia local de bajo coste: la decodificación de 93-95 tok/s en un M4 Pro lo hace apto para servir a un usuario individual o a un equipo pequeño mediante llama-server, sin depender de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de rendimiento medidos son de inferencia, no de calidad:

| Metrica | Valor | Entorno |
|---|---|---|
| Carga del modelo | 4,08 s | M4 Pro 48 GB, offload completo |
| Decodificación sin drafter | 93-95 tok/s | llama-server 2.86.0 y LM Studio |
| Decodificación con DSpark (`--spec-draft-n-max 7`) | 73,2 tok/s (aceptación 29,6 %) | llama-server, Metal |
| Decodificación con DSpark (`--spec-draft-n-max 5`) | 65,5 tok/s (aceptación 33,4 %) | llama-server, Metal |
| Decodificación con DSpark (`--spec-draft-n-max 3`) | 76,4 tok/s (aceptación 47,1 %) | llama-server, Metal |
| Decodificación con drafter en ruta MLX | 113,0 tok/s (frente a 91,1 sin drafter, 1,24x) | mlx-vlm, build oQ4e |

## Requisitos de hardware

- VRAM/memoria estimada: 7,53 GiB residentes con IQ4_XS; con contexto de 16.384 tokens y offload completo medido en 48 GB de memoria unificada. Para contexto máximo de 524.288 tokens se requiere memoria adicional para la caché KV, no cuantificada en la información disponible.
- GPU recomendadas: Apple Silicon (M4 Pro 48 GB medido), GPUs NVIDIA con 12 GB o más para contexto moderado, y GPUs de 24 GB o más (RTX 4090, A100, H100) para contexto largo o servicio concurrente.
- Cabe en GPU de consumo: sí, en tarjetas con 8-12 GB de VRAM para contexto corto, y en equipos Apple Silicon con 16 GB de memoria unificada.
- Opciones de despliegue: llama.cpp (llama-server 2.86.0 verificado), LM Studio (comando `lms load` documentado), y mlx-vlm para la build MLX oQ4e. No se mencionan vLLM ni TGI para esta build GGUF.
- Latencia y throughput: carga en 4,08 s y decodificación de 93-95 tok/s en M4 Pro 48 GB con offload completo; no se dispone de datos para otras plataformas.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia de categoría, se puede contrastar con el propio modelo base en BF16 (mismo tamaño y contexto, pero sin cuantizar) y con la build MLX oQ4e del mismo autor, que ofrece mayor velocidad con drafter en Apple Silicon. No se han publicado datos de benchmarks que permitan una comparación de calidad con alternativas de la misma familia o de otros desarrolladores.

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; no hay soporte declarado de castellano ni de otros idiomas.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad en la información disponible.
- El modo thinking está activado por defecto y la opción `chat_template_kwargs: {"enable_thinking": false}` es ignorada; para desactivarlo debe usarse `reasoning_effort: "none"` o la variable de LM Studio, lo que puede generar confusión en integraciones.
- El drafter DSpark incluido ralentiza la inferencia en llama.cpp (73,2 tok/s frente a 93-95 tok/s sin drafter); no debe activarse en ese backend. Solo aporta ganancia en la ruta MLX.
- El contexto máximo de 524.288 tokens requiere memoria adicional para la caché KV no cuantificada en la documentación; en hardware de consumo debe reducirse el contexto (el ejemplo de LM Studio usa 16.384 tokens).
- La build tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validación comunitaria amplia.
- Licencia Apache-2.0 permite uso comercial, pero debe verificarse la licencia y condiciones del modelo base y del drafter en sus respectivas model cards.
- No se han publicado benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible, lo que impide evaluar su rendimiento frente a alternativas.

## Enlaces

- Repositorio Hugging Face de esta build: https://huggingface.co/bouroo/MiniCPM5-15B-A2.5B-IQ4_XS-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Build MLX del mismo autor: https://huggingface.co/bouroo/MiniCPM5-15B-A2.5B-oQ4e
- Drafter DSpark en GGUF: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-DSpark-GGUF
- Paper del drafter DSpark: https://arxiv.org/abs/2607.05147
