# kingjones777/Qwen-AgentWorld-35B-A3B-SuperRoc-GGUF

## Resumen

Qwen-AgentWorld-35B-A3B-SuperRoc-GGUF es una cuantización en formato GGUF del modelo Qwen/Qwen-AgentWorld-35B-A3B, un transformer de tipo mixture-of-experts (MoE) con 34.660.610.688 parámetros totales y aproximadamente 3.000 millones de parámetros activos por token (según la nomenclatura A3B del identificador). El modelo está orientado a generación de texto y a flujos de agentes, e incluye soporte de modo de razonamiento opcional (etiquetas think) y de llamadas a herramientas. La versión publicada por kingjones777 no incluye pesos de visión, por lo que su uso queda restringido a texto.

La relevancia de esta ficha reside en su empaquetado específico: es una build GGUF cuantizada en ROCm-FP4 (Q4_0-ROCmFP4-FAST-imatrix) pensada para ejecutarse en hardware Strix Halo (Ryzen AI Max+ 395, 128 GB, gfx1151) mediante el motor de inferencia Super Roc. El autor reporta métricas concretas en ese dispositivo: 1799,9 tok/s de procesamiento de prompt con 1K de contexto, 71,83 tok/s de generación con 1K y 169,03 tok/s con 8K, y una perplejidad de 7,51 sobre un documento técnico en inglés de 11K tokens evaluado con contexto de 4096.

El repositorio ocupa 18,8 GB y contiene un único archivo GGUF de 18.797.590.976 bytes. La licencia es Apache 2.0, lo que facilita el uso comercial y la redistribución con atribución. El modelo se distribuye bajo la etiqueta conversational y es compatible con endpoints de la API de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de tipo mixture-of-experts (MoE), inferida de la nomenclatura A3B del modelo base |
| Parametros totales | 34.660.610.688 |
| Parametros activos | Aproximadamente 3.000 millones (indicado por el sufijo A3B del identificador; no confirmado en la model card) |
| Longitud de contexto | 131.072 tokens (contexto cargado en la medición del autor) |
| Tipos de cuantizacion | Q4_0-ROCmFP4-FAST-imatrix (formato ROCm-FP4) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (un único archivo: Qwen-AgentWorld-35B-A3B-Q4_0-ROCmFP4-FAST-imatrix.gguf) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna ni los datos de entrenamiento del modelo base Qwen/Qwen-AgentWorld-35B-A3B. Por la nomenclatura del identificador (35B-A3B) y el recuento de parámetros del Hub (34.660.610.688), se trata de un transformer MoE con aproximadamente 35.000 millones de parámetros totales y unos 3.000 millones activos por token. El modelo base está orientado a tareas de agente, con soporte de modo de razonamiento (etiquetas think) activable por petición mediante `chat_template_kwargs.enable_thinking`, y con capacidad de llamadas a herramientas.

La build publicada por kingjones777 aplica una cuantización Q4_0 con formato ROCm-FP4 y calibración imatrix, generada con el motor Super Roc (versión 0.20.0) y basada en los formatos ROCmFPX y en llama.cpp/ggml. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO.

## Capacidades

- Generación de texto conversacional en un solo turno o en conversaciones multi-turno.
- Modo de razonamiento opcional (etiquetas think), desactivable por defecto y activable por petición con `chat_template_kwargs.enable_thinking`.
- Llamadas a herramientas y function calling: el autor reporta 7/8 en tool calls en modo required y 7/8 en modo auto.
- Flujos de agente y razonamiento multi-paso, coherente con la orientación AgentWorld del modelo base.
- Generación de código: se reportan 71,8 tok/s de media en dos prompts de código.
- Caché de prompt: en el segundo turno se reutilizan 6961 de 6986 tokens de prompt.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión y audio: no soportados; la model card indica explícitamente que el checkpoint de origen no incluye pesos de visión y esta build es solo texto.

## Casos de uso

- Agentes locales en hardware Strix Halo: el modelo puede ejecutarse íntegramente en un Ryzen AI Max+ 395 con 128 GB mediante Super Roc, gestionando flujos de agente con contexto de hasta 131.072 tokens sin depender de la nube.
- Atención al cliente automatizada: la ventana de contexto de 131.072 tokens permite mantener conversaciones multi-turno con historial extenso y documentación de soporte adjunta, con caché de prompt que reduce el coste de los turnos sucesivos (6961 de 6986 tokens reutilizados en el segundo turno según la medición del autor).
- Generación de código en pipelines de desarrollo: los 71,8 tok/s de generación de código y el soporte de tool calling permiten integrar el modelo en asistentes de programación locales o en tareas de autocompletado y refactorización.
- Automatización de tareas con llamadas a herramientas: los resultados de 7/8 en tool calls en modos required y auto lo hacen adecuado para orquestadores que invocan APIs o funciones externas.
- Procesamiento de documentos técnicos largos: la perplejidad de 7,51 sobre un documento técnico en inglés de 11K tokens con contexto de 4096 indica un comportamiento razonable en resumen, extracción y preguntas sobre documentación técnica.
- Razonamiento multi-paso con modo think: activando `chat_template_kwargs.enable_thinking` por petición, el modelo puede emplearse en tareas que requieren cadena de razonamiento explícita, como análisis de problemas o planificación de agentes.
- Despliegue en entornos sin GPU de datacenter: al ser una build GGUF para ROCm en gfx1151, permite servir el modelo en estaciones de trabajo con GPU integrada AMD, evitando el coste de GPUs dedicadas.

## Benchmarks y rendimiento

Los únicos datos de rendimiento disponibles son las mediciones del autor en un Ryzen AI Max+ 395 con 128 GB, Super Roc 0.20.0, una petición a la vez, medidas el 2026-11-23:

| Metrica | Valor |
|---|---|
| Tiempo de carga (s) | 20 |
| Prompt tok/s (p1k) | 1799,9 |
| Prompt tok/s (p8k) | 1894,2 |
| Generacion tok/s (p1k) | 71,83 |
| Generacion tok/s (p8k) | 169,03 |
| Generacion de codigo tok/s | 71,8 (media de 2 prompts) |
| Tool calls (required / auto) | 7/8 / 7/8 |
| Cache de prompt turno 2 (cached / prompt tokens) | 6961 / 6986 |
| Contexto cargado | 131.072 tokens |
| Drafter | off |
| Perplejidad (documento tecnico en ingles de 11K tokens, contexto 4096) | 7,51 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF ocupa 18.797.590.976 bytes (aproximadamente 17,5 GiB), por lo que se requiere al menos esa cantidad de memoria unificada o VRAM, más overhead del runtime y de la caché KV para el contexto configurado. Con contexto de 131.072 tokens el consumo de caché KV es adicional y no está cuantificado en la model card.
- GPU recomendadas: el autor valida el modelo en Ryzen AI Max+ 395 (gfx1151, Strix Halo) con 128 GB de memoria unificada. No se reportan mediciones en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, en el sentido de que cabe en la memoria unificada de un Ryzen AI Max+ 395 con 128 GB; no hay datos sobre GPUs de consumo NVIDIA o AMD discretas.
- Opciones de despliegue: Super Roc (motor del autor, con `superroc serve`), Lemonade (configurando `llamacpp.rocm_bin=/opt/superroc/lemonade`), y en general llama.cpp/ggml por ser formato GGUF. No se mencionan vLLM ni TGI para esta build.
- Latencia y throughput: 1799,9 tok/s de prompt con 1K, 1894,2 tok/s con 8K, 71,83 tok/s de generación con 1K y 169,03 tok/s con 8K, en Ryzen AI Max+ 395 con 128 GB, una petición a la vez.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, más allá del propio modelo base Qwen/Qwen-AgentWorld-35B-A3B del que deriva esta cuantización.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen-AgentWorld-35B-A3B-SuperRoc-GGUF | 34.660.610.688 totales (A3B) | 131.072 tokens (cargado en la medición) | apache-2.0 | GGUF Q4_0-ROCmFP4 | Build para Strix Halo / Super Roc |
| Qwen/Qwen-AgentWorld-35B-A3B | No disponible | No disponible | No disponible en esta ficha | Checkpoint original | Modelo base del que deriva esta cuantización |

## Limitaciones y advertencias

- Solo texto: el checkpoint de origen no incluye pesos de visión, por lo que no se pueden procesar imágenes ni otros formatos multimodales.
- Idiomas soportados no disponibles: la model card no documenta la cobertura lingüística; las mediciones de perplejidad se hicieron sobre un documento en inglés.
- Sesgos conocidos: no documentados en la información proporcionada.
- Riesgo de alucinación: no cuantificado; como todo modelo generativo, puede producir contenido incorrecto, especialmente en modo think desactivado.
- Restricciones de licencia: Apache 2.0 permite uso comercial y redistribución con atribución; no obstante, conviene revisar la licencia del modelo base Qwen/Qwen-AgentWorld-35B-A3B, que no está confirmada en esta ficha.
- Caveat de hardware: la build está optimizada para ROCm-FP4 en gfx1151 (Strix Halo) con Super Roc; su rendimiento en otras GPUs o backends no está validado.
- Cuantización Q4_0: implica pérdida de precisión frente al checkpoint original; la perplejidad de 7,51 en un documento técnico de 11K tokens con contexto 4096 es el único indicador de calidad reportado.
- Métricas medidas con una sola petición a la vez: no hay datos de throughput concurrente ni de escalado en producción.
- El modo think está desactivado en el comando de ejemplo; activarlo puede alterar latencia y calidad de forma no documentada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Qwen-AgentWorld-35B-A3B-SuperRoc-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen-AgentWorld-35B-A3B
- Motor Super Roc: https://github.com/kingjones30/superroc
- Documentación de Lemonade para Super Roc: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- ROCmFPX: https://github.com/charlie12345/ROCmFPX
