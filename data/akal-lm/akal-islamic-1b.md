# akal-lm/Akal-Islamic-1B

## Resumen

Akal-Islamic-1B (también denominado Akal-1B-Santri) es un modelo de lenguaje de aproximadamente 1.000 millones de parámetros especializado en fiqh, muamalah y literacidad islámica indonesia, desarrollado por Muhammad Luqni Baehaqi bajo la iniciativa de investigación Akal LM (`akal-lm`). Se construye mediante ajuste supervisado (SFT) sobre la arquitectura Gemma 3 1B, partiendo de un conjunto de datos propio (`akal-lm/akal-islamic-sft`) curado en torno a seis pilares de la tradición islámica del archipiélago (Nusantara).

El modelo está diseñado para ejecutarse de forma autónoma en CPU convencionales con un consumo de memoria inferior a 1 GB en su variante cuantizada Q4_K_M (~762 MB), lo que lo sitúa en la categoría de modelos de borde (edge) para dispositivos modestos: portátiles, mini-PC, Raspberry Pi o Android vía Termux. Su propuesta diferencial no es tanto el rendimiento bruto como la orientación doctrinal: incorpora instrucciones para citar fuentes (Corán, hadices y kitab turats), respetar el adab al-ikhtilaf entre escuelas y adoptar una postura de tawaqquf ("La Adri") ante cuestiones controvertidas, derivando al usuario a autoridades religiosas competentes.

Es relevante ahora porque combina tres tendencias: la especialización vertical de modelos pequeños, la integración de recuperación externa mediante el protocolo MCP contra la base de datos Maktabah Syamilah (`https://mcp.shamela.ws`) y el despliegue en hardware de bajo consumo. El modelo declara soporte para indonesio y árabe, licencia Apache-2.0 y distribución en formato GGUF, lo que facilita su uso local sin dependencia de infraestructura en la nube.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Gemma 3 1B, ajuste SFT) |
| Parámetros totales | 999.885.952 (~1B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el ejemplo de llama.cpp usa `n_ctx=2048`) |
| Tipos de cuantización | GGUF Q4_K_M (~762 MB) y GGUF BF16 (~1,9 GB); calibración con importance matrix `imatrix_steered_v2_id.dat` |
| Idiomas soportados | indonesio (id), árabe (ar) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); no se indica disponibilidad de safetensors en el repo, aunque el dato de parámetros procede de safetensors |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Gemma 3 1B, un transformer decoder-only de aproximadamente 1.000 millones de parámetros, y se especializa mediante Supervised Fine-Tuning (SFT) sobre el conjunto de datos `akal-lm/akal-islamic-sft`. La model card describe la curación del dataset en torno a seis pilares de literacidad islámica de Nusantara, aunque no detalla el número de tokens de entrenamiento, la composición exacta del corpus ni si se aplicaron fases de RLHF o DPO. Tampoco se especifican innovaciones arquitectónicas propias: el modelo hereda las características de Gemma 3 y añade únicamente el ajuste de comportamiento y estilo.

La contribución técnica más destacable es la integración de *grounding* dinámico con el repositorio Maktabah Syamilah a través del protocolo Model Context Protocol (MCP), que permite al modelo consultar en tiempo real textos árabes y números de página de obras clásicas para la takhrij de citas. Además, la cuantización Q4_K_M se ha calibrado con una importance matrix específica para indonesio, con el objetivo declarado de preservar la estructura gramatical y la terminología fiqh sin degradación apreciable. La plantilla de chat es la nativa de Gemma 3, con turnos `user` y `model` delimitados por etiquetas `start_of_turn` y `end_of_turn`.

## Capacidades

- Generación de texto conversacional en indonesio y árabe, con registro formal y religioso.
- Respuestas de fiqh y muamalah fundamentadas en Corán, hadices y kitab turats, con orientación a citar fuentes.
- Integración con el endpoint MCP de Maktabah Syamilah (`https://mcp.shamela.ws`) para recuperación de textos clásicos y referencias de página.
- Comportamiento de abstención ("La Adri"): el modelo está instruido para no emitir fatwa ante cuestiones complejas y remitir a ulemas o a la Comisión de Fatwa de la MUI.
- Adopción del principio de wasathiyyah y respeto al adab al-ikhtilaf entre escuelas jurídicas.
- Soporte de conversación multi-turno mediante la plantilla nativa de Gemma 3.
- Compatibilidad con endpoints y con `llama-cpp-python` para `create_chat_completion`.
- No se documentan capacidades de tool calling genérico, agentes multi-paso, visión, audio ni modo de razonamiento explícito (thinking mode) en la información disponible.

## Casos de uso

- Asistencia religiosa en dispositivos de bajo consumo: un centro islámico puede desplegar el GGUF Q4_K_M en un mini-PC o Raspberry Pi con menos de 1 GB de RAM para ofrecer respuestas de fiqh básico sin conexión a internet, manteniendo la privacidad de las consultas.
- Aplicación móvil de consulta islámica: integración vía `llama-cpp-python` en una app Android (Termux o binario nativo) para responder dudas sobre ibadah y muamalah con citas del Corán y hadices, usando temperatura baja (0,2) para reducir variabilidad.
- Primer nivel de atención en mezquitas y madrasas: el modelo filtra consultas frecuentes (hukm del ayuno, el préstamo con interés, el paylater) y deriva los casos complejos a un ulema o a la Comisión de Fatwa, gracias a su regla de tawaqquf.
- Herramienta de estudio para estudiantes de turats: con el *grounding* MCP contra Maktabah Syamilah, el alumno puede pedir la takhrij de un nash árabe y obtener la referencia de página y obra, lo que acelera la localización de pasajes en la biblioteca clásica.
- Generación de material divulgativo en indonesio: redacción de artículos, guiones de jutbah o fichas didácticas sobre fiqh con un estilo moderado y respetuoso con las diferencias entre escuelas, revisables posteriormente por un editor humano.
- Despliegue en entornos con recursos limitados o air-gapped: servidores modestos, ordenadores de oficina o portátiles sin GPU pueden servir el modelo con llama.cpp u Ollama (si se convierte el GGUF) para uso interno de una organización islámica.
- Evaluación comparativa de modelos pequeños especializados: investigadores pueden usar la variante BF16 como referencia de precisión y la Q4_K_M para medir la degradación por cuantización en una tarea de dominio (fiqh en indonesio).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente menciona `perplexity` como métrica declarada en los metadatos, pero no aporta valores numéricos ni comparaciones con otros modelos. Tampoco se ofrecen cifras de latencia o throughput.

## Requisitos de hardware

- VRAM/RAM para inferencia: la variante Q4_K_M (~762 MB) requiere menos de 1 GB de RAM según el autor; la variante BF16 (~1,9 GB) necesita aproximadamente 2,5 GB de RAM.
- GPU recomendadas: no se especifican; el modelo está optimizado para CPU. Cualquier GPU con al menos 2-4 GB de VRAM podría ejecutar la variante BF16 mediante llama.cpp con offload parcial, pero no hay datos publicados.
- Compatibilidad con GPU de consumo: sí, previsiblemente en cualquier GPU de consumo moderna con suficiente VRAM para la variante elegida, aunque no se documenta oficialmente.
- Opciones de despliegue: llama.cpp (CLI `llama-completion`), `llama-cpp-python`, LM Studio y, por compatibilidad con GGUF, potencialmente Ollama u otros frontends basados en llama.cpp. El autor no menciona vLLM ni TGI.
- Latencia y throughput: no disponibles. El ejemplo de la model card usa 4 hilos (`-t 4`) y `n_ctx=2048`, lo que sugiere una orientación a CPU de 4 núcleos, pero sin cifras de tokens por segundo.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones oficiales en la información proporcionada. A continuación se ofrece una comparación estructural con alternativas de tamaño y propósito similares, marcando como "no disponible" los datos que no se han podido verificar.

| Modelo | Parámetros | Contexto | Licencia | Especialización | Formato |
|---|---|---|---|---|---|
| Akal-Islamic-1B | ~1B | no disponible | Apache-2.0 | Fiqh e islam indonesio | GGUF |
| Gemma 3 1B (base) | ~1B | no disponible en esta ficha | Términos de Gemma | Generalista | Safetensors, GGUF |
| Qwen2.5-1.5B | ~1,5B | no disponible en esta ficha | Apache-2.0 | Generalista multilingüe | Safetensors, GGUF |
| Llama 3.2 1B | ~1,2B | no disponible en esta ficha | Llama Community License | Generalista multilingüe | Safetensors, GGUF |

La comparación de rendimiento no está disponible: no se han publicado métricas que permitan situar a Akal-Islamic-1B frente a estos modelos en tareas de fiqh, indonesio o árabe.

## Limitaciones y advertencias

- Especialización estrecha: el ajuste SFT sobre fiqh y literacidad islámica puede degradar el rendimiento en tareas generales de código, matemáticas o razonamiento abstracto respecto al Gemma 3 1B base.
- Riesgo de alucinación en citas religiosas: a pesar del *grounding* MCP y de la regla "La Adri", un modelo de 1B puede generar referencias inexactas a versículos, hadices o páginas de kitab; toda cita debe verificarse contra la fuente original.
- Cobertura lingüística limitada a indonesio y árabe; no se declara soporte fiable de castellano, inglés u otros idiomas.
- Sesgos doctrinales: el modelo incorpora explícitamente una orientación de wasathiyyah y respeto al ikhtilaf, pero puede reflejar sesgos del corpus de entrenamiento hacia determinadas escuelas o tradiciones del archipiélago.
- Longitud de contexto no documentada; el ejemplo oficial usa 2048 tokens, insuficiente para análisis de textos largos o conversaciones muy extensas.
- Dependencia de un servicio externo (Maktabah Syamilah MCP) para el *grounding*: sin conexión, la capacidad de citar fuentes se reduce a lo memorizado en los pesos.
- Licencia Apache-2.0 permite uso comercial, pero el modelo se distribuye como obra derivada de Gemma 3; conviene revisar los términos de Gemma aplicables a los pesos base.
- No se documentan evaluaciones de seguridad, red-teaming ni filtros de contenido; en producción conviene añadir moderación y una política clara de derivación a autoridades religiosas.
- El repositorio tiene un volumen de descargas bajo (294) y cero likes en el momento de la consulta, lo que sugiere poca validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/akal-lm/Akal-Islamic-1B
- Dataset de SFT: https://huggingface.co/datasets/akal-lm/akal-islamic-sft
- Endpoint MCP de Maktabah Syamilah: https://mcp.shamela.ws
- Resultados de búsqueda web: no se han encontrado enlaces relevantes al modelo; los resultados devueltos corresponden a entidades homónimas sin relación (Akal Spiruline, Akal España editorial, Akal Restaurant), por lo que se descartan.
