# master-is-six/Qwen4-35B-A3B-RP-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-RP-Uncensored-GGUF es la versión cuantizada en formato GGUF del modelo Qwen4-35B-A3B-RP-Uncensored, un modelo de lenguaje de arquitectura MoE (Mixture of Experts) derivado de la familia Qwen4 y ajustado específicamente para roleplay y escritura creativa sin restricciones de contenido. Lo publica el usuario master-is-six en Hugging Face, y esta versión GGUF está pensada para su uso con llama.cpp y entornos de inferencia local.

El modelo parte de una arquitectura MoE con 55.518.065.792 parámetros totales (según los datos reales de safetensors) y aproximadamente 3B parámetros activos por token, lo que da nombre al identificador "35B-A3B". La model card indica que emplea la arquitectura nativa `qwen4exp` y que ha sido sometido a un proceso de "abliteration" (eliminación de rechazos) orientado a usos de roleplay y contenido NSFW.

La relevancia de esta ficha radica en que ofrece una cuantización lista para usar (Q4_K_M y Q8_0) de un modelo MoE de gran tamaño, con instrucciones explícitas de despliegue, requisitos de VRAM y parámetros de muestreo recomendados. El repositorio tiene 94,6 GB de tamaño total y fue creado el 5 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), arquitectura nativa `qwen4exp` |
| Parametros totales | 55.518.065.792 (~55,5B) |
| Parametros activos | ~3B (según identificador "A3B"; no se detalla el número exacto) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q8_0 (GGUF); BF16 en el modelo base |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); BF16 en el modelo base |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de mezcla de expertos (MoE) con 55,5B parámetros totales y aproximadamente 3B activos por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamaño. La model card menciona la arquitectura `qwen4exp`, nativa del runtime llama.cpp empleado, y hace referencia a una "N-gram table" de 20,48B parámetros que puede mantenerse en RAM de CPU mientras el resto del modelo reside en GPU (estrategia "Zero-Hook"). También se menciona decodificación especulativa con MTP (Multi-Token Prediction) y la posibilidad de ajustar el parámetro K.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. El modelo base ha sido sometido a un proceso de "abliteration" (eliminación de mecanismos de rechazo) y ajustado para roleplay y escritura creativa, según las etiquetas de la model card.

## Capacidades

- Generación de texto conversacional y creativo, orientado a roleplay y ficción.
- Escritura creativa sin restricciones de contenido (modelo "uncensored"/"abliterated").
- Modo de razonamiento explícito: la model card muestra una salida de ejemplo con etiquetas think antes de la respuesta.
- Soporte de conversaciones multi-turno (pipeline `text-generation`, tag `conversational`).
- Compatibilidad con endpoints (`endpoints_compatible`).
- Integración con llama.cpp, SillyTavern y flujos de escritura creativa.
- Capacidades multilingües: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Capacidades de visión: la model card menciona un componente `model.visual` en el despliegue BF16, lo que sugiere soporte multimodal, aunque no se detalla.

## Casos de uso

- Roleplay conversacional en local: el modelo está ajustado específicamente para roleplay y puede gestionar conversaciones multi-turno con personajes, integrándose en SillyTavern mediante llama.cpp.
- Escritura creativa de ficción: adecuado para generar narrativa, diálogos y descripciones sin las restricciones de contenido de modelos alineados convencionalmente.
- Generación de narrativa noir/cyberpunk y otros géneros: la model card incluye un ejemplo de prueba con un prompt de apertura noir cyberpunk, mostrando su uso para arranques narrativos de tono oscuro.
- Despliegue local en hardware de consumo: la cuantización Q4_K_M (33,07 GiB) permite ejecución con 24-32 GB de VRAM o descarga parcial, lo que lo hace viable en GPUs de gama alta para consumidores.
- Servicio de generación de texto autoalojado: al ser compatible con endpoints y con runtimes como llama.cpp, puede desplegarse como backend de una API interna de generación de texto.
- Experimentación con modelos MoE sin censura: útil para investigadores que quieran estudiar el comportamiento de modelos abliterated y MoE en tareas creativas.
- Prototipado de asistentes de escritura: para pipelines que requieran texto creativo sin filtros de contenido, con control total sobre el despliegue.

## Benchmarks y rendimiento

La model card incluye una imagen (`bench_poster.png`) titulada "Verified Benchmark Comparison Poster", pero no se proporcionan los valores numéricos de los benchmarks en el texto disponible. Los únicos datos de rendimiento explícitos son de la prueba de humo con `llama-cli` en CUDA sobre Q4_K_M:

| Métrica | Valor |
|---|---|
| Throughput de prompt | 66,6 t/s |
| Throughput de generación | 91,7 t/s |
| Runtime | llama.cpp (CUDA, probado en Blackwell) |
| Cuantización | Q4_K_M |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- **Q4_K_M (33,07 GiB)**: 24-32 GB de VRAM recomendados, o descarga parcial (partial offload). Equilibrio recomendado para consumo.
- **Q8_0 (55,01 GiB)**: 64-96 GB de VRAM recomendados para fidelidad casi sin pérdida.
- **BF16 (modelo base)**: 80-96 GB de VRAM en una sola GPU (RTX PRO 6000, A100, H100). Requiere mantener las 40 capas, `model.visual` y `lm_head` en GPU (~68 GiB) y solo la tabla N-gram de 20,48B en RAM de CPU; según la model card, esto es 24 veces más rápido que `device_map="auto"`.
- **GPU de consumo**: Q4_K_M cabe en GPUs de 24 GB (por ejemplo, RTX 4090) con descarga parcial, y de forma más holgada en 32 GB.
- **Runtimes de despliegue**: llama.cpp (requiere versión master con soporte `qwen4exp`), SGLang, vLLM (con decodificación especulativa), y compatible con endpoints.
- **Muestreo recomendado**: temperature=0.6, top_p=0.95, min_p=0.05.
- **Nota de estabilidad**: en despliegues con decodificación especulativa (SGLang/vLLM), evitar MTP con K>=2 en tareas complejas de código o estructuradas; usar decodificación estándar o K=1 para preservar los resultados de benchmark verificados.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Los datos de benchmarks del modelo base no están publicados en el texto disponible, por lo que no es posible establecer una comparación cuantitativa fiable con alternativas de la misma categoría.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-RP-Uncensored-GGUF | ~55,5B totales / ~3B activos | no disponible | apache-2.0 | Hugging Face (GGUF) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo "uncensored"/"abliterated": no aplica filtros de contenido convencionales, lo que implica riesgo de generar contenido NSFW, ofensivo o inapropiado. La etiqueta `not-for-all-audiences` lo confirma.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual; al ser un modelo orientado a ficción, la precisión factual no es su objetivo principal.
- Idiomas soportados no documentados: no se puede garantizar un rendimiento multilingüe adecuado.
- Longitud de contexto no disponible: no se especifica la ventana de contexto, lo que limita la planificación de casos de uso con documentos largos.
- Restricciones de licencia: aunque la licencia es apache-2.0, el uso comercial de un modelo abliterated puede conllevar riesgos reputacionales y de cumplimiento según la jurisdicción y el contexto de aplicación.
- Dependencia de versión específica de llama.cpp (`qwen4exp`): requiere la versión master; versiones estables pueden no cargar el modelo.
- Estabilidad en decodificación especulativa: el uso de MTP con K>=2 puede degradar la calidad en tareas de código o estructuradas.
- Repositorio con 0 descargas y 1 like en el momento de la ficha: ecosistema de validación muy limitado, sin evidencia comunitaria de robustez.
- El proceso de abliteration puede degradar capacidades de razonamiento o instrucción respecto al modelo base original.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-GGUF
- Modelo base: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored
- llama.cpp: no disponible en la información proporcionada
- Paper, blog o demo: no disponible en la información proporcionada
