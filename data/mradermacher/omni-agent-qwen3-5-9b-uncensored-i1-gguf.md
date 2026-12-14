# mradermacher/Omni-Agent-Qwen3.5-9B-Uncensored-i1-GGUF

## Resumen

Omni-Agent-Qwen3.5-9B-Uncensored-i1-GGUF es la versión cuantizada con imatrix del modelo Omni-Agent-Qwen3.5-9B-Uncensored, publicada por mradermacher. Se trata de un modelo multimodal de 9.197.093.888 parámetros (aproximadamente 9,2 mil millones) derivado de la familia Qwen3.5, orientado a tareas de agente, uso de herramientas (tool-use) y conversación, y con un ajuste explícito de "uncensored" y "abliterated" que busca reducir los rechazos del modelo (zero-refusal). La licencia declarada es Apache 2.0.

El repositorio contiene exclusivamente pesos en formato GGUF, con una amplia batería de cuantizaciones (desde IQ1_S de 3,3 GB hasta Q6_K y superiores), generadas mediante cuantización ponderada con imatrix. Al ser un modelo de visión, los ficheros mmproj necesarios para el procesamiento de imágenes se encuentran en el repositorio estático del mismo autor, no en este repositorio i1. El tamaño total del repositorio es de 117,7 GB.

La relevancia de esta ficha radica en que permite desplegar un modelo multimodal de ~9B con capacidades de agente en hardware de consumo mediante llama.cpp u Ollama, a costa de asumir los riesgos de un modelo sin alineación de seguridad estándar. La información disponible sobre arquitectura, entrenamiento y benchmarks es muy limitada: la model card del cuantizador no incluye detalles técnicos del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de la familia Qwen3.5; multimodal/VLM segun tags) |
| Parametros totales | 9.197.093.888 (~9,2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K, i1-Q2_K_S, i1-IQ3_XXS, i1-Q3_K_S, i1-IQ3_XS, i1-IQ3_M, i1-IQ3_S, i1-Q3_K_M, i1-Q3_K_L, i1-Q4_K_S, i1-IQ4_XS, i1-Q4_0, i1-IQ4_NL, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (ademas de fichero imatrix) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado con imatrix); pesos originales en el modelo base |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna en la documentación proporcionada. Los tags del repositorio indican que se trata de un modelo multimodal (VLM) de la familia Qwen3.5, post-entrenado para tareas de agente y uso de herramientas. El calificativo "abliterated" sugiere que se ha aplicado una técnica de ablación de direcciones de rechazo en el espacio de activaciones para eliminar la tendencia a negarse a responder, y "dual-mode-uncensored" apunta a un comportamiento de rechazo reducido en distintos modos de operación. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

En cuanto a la cuantización, mradermacher ha generado las versiones i1 mediante cuantización ponderada con un fichero imatrix (importance matrix) propio, lo que típicamente mejora la calidad de las cuantizaciones de baja precisión respecto a las cuantizaciones estáticas. El repositorio incluye un fichero imatrix de 0,1 GB para que terceros puedan generar sus propias cuantizaciones. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y conversación multi-turno (tag "conversational").
- Procesamiento multimodal de imágenes (tags "multimodal", "vlm"); requiere ficheros mmproj del repositorio estático.
- Uso de herramientas y function calling (tags "agent", "tool-use").
- Razonamiento multi-paso orientado a agentes.
- Comportamiento "uncensored" con rechazo reducido ante peticiones que un modelo alineado rechazaría.
- Soporte de inglés y chino (en, zh).
- Compatibilidad con endpoints (tag "endpoints_compatible").
- No se documentan capacidades de audio ni modo de razonamiento extendido (thinking).

## Casos de uso

- Agentes autónomos con uso de herramientas: el modelo está post-entrenado para tool-use y razonamiento multi-paso, por lo que puede integrarse en bucles de agente que invocan APIs y ejecutan acciones encadenadas.
- Procesamiento de documentos con imágenes: al ser un VLM, puede extraer información de capturas, formularios o diagramas y combinarla con texto en un mismo flujo, usando los ficheros mmproj del repositorio estático.
- Despliegue local en hardware de consumo: las cuantizaciones i1-Q4_K_M (6,0 GB) e i1-Q4_K_S (5,6 GB) caben en GPUs de consumo con 8 GB o más de VRAM, lo que permite ejecutar un modelo de ~9B multimodal en estaciones de trabajo locales.
- Investigación sobre alineación y rechazo: al ser un modelo abliterated, sirve para estudiar el comportamiento de modelos sin capas de rechazo, comparando respuestas frente a sus equivalentes alineados.
- Generación de código y automatización de pipelines: con soporte de tool calling, puede integrarse en flujos de CI/CD para tareas de transformación de texto, generación de scripts y asistencia en revisión, siempre con supervisión humana.
- Prototipado rápido con llama.cpp u Ollama: la disponibilidad de cuantizaciones desde 3,3 GB permite iterar en portátiles y equipos sin GPU dedicada, usando las versiones IQ2/IQ3 para pruebas de concepto.
- Asistencia conversacional en inglés y chino: útil para aplicaciones bilingües en esos dos idiomas, con la advertencia de que no hay soporte documentado de castellano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: desde ~3,3 GB (i1-IQ1_S) hasta ~6,0 GB (i1-Q4_K_M) para los pesos; añadir overhead de contexto KV y, en su caso, del proyector multimodal mmproj.
- Cuantizaciones recomendadas: i1-Q4_K_M (6,0 GB, "fast, recommended") e i1-Q4_K_S (5,6 GB, "optimal size/speed/quality").
- GPU de consumo: cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080 y RTX 4090; las cuantizaciones IQ3/IQ4 también caben en GPUs de 8 GB con contexto moderado.
- GPU profesionales: A100 y H100 admiten las cuantizaciones de mayor precisión (Q5_K_M, Q6_K) con contexto amplio.
- Despliegue: llama.cpp, Ollama y otros runners compatibles con GGUF; el tag "endpoints_compatible" sugiere compatibilidad con servidores de endpoints. No se documenta soporte de vLLM o TGI para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato |
|---|---|---|---|---|---|
| Omni-Agent-Qwen3.5-9B-Uncensored (i1-GGUF) | ~9,2B | no disponible | si | apache-2.0 | GGUF |
| Qwen2.5-VL-7B-Instruct | ~7B | no disponible en esta ficha | si | apache-2.0 | safetensors, GGUF (terceros) |
| Llama-3.2-11B-Vision-Instruct | ~11B | no disponible en esta ficha | si | licencia comunitaria Llama | safetensors, GGUF (terceros) |

La comparación cuantitativa de rendimiento no está disponible porque no se han publicado benchmarks del modelo en la información proporcionada. Las alternativas citadas se incluyen por categoría (VLM de tamaño medio con despliegue GGUF), no por resultados medidos.

## Limitaciones y advertencias

- Modelo "uncensored"/abliterated: no incorpora las capas de rechazo habituales, por lo que puede generar contenido dañino, ilegal o sesgado; no es apto para aplicaciones de cara al público sin filtros externos.
- Riesgo elevado de alucinación: no se documentan evaluaciones de fidelidad ni benchmarks que permitan acotar este riesgo.
- Idiomas limitados a inglés y chino; no hay soporte documentado de castellano.
- Longitud de contexto no disponible: no puede planificarse el despliegue en escenarios de contexto largo sin verificar la configuración del modelo base.
- La licencia Apache 2.0 se declara en el repositorio, pero conviene verificar que el modelo base y los datos de entrenamiento permitan uso comercial, dado el origen derivado y el ajuste de ablación.
- Los ficheros mmproj (necesarios para visión) no están en este repositorio sino en el estático; un despliegue multimodal requiere descargarlos aparte.
- El repositorio pesa 117,7 GB y contiene muchas cuantizaciones; descargar solo la variante necesaria.
- Solo 1 like y datos de benchmarks ausentes: la madurez y validación comunitaria del modelo es baja.
- El modelo base es de un autor ("master-is-six") sin documentación técnica publicada en la información disponible; la trazabilidad del entrenamiento es limitada.

## Enlaces

- Repositorio i1-GGUF: https://huggingface.co/mradermacher/Omni-Agent-Qwen3.5-9B-Uncensored-i1-GGUF
- Repositorio estático (incluye mmproj): https://huggingface.co/mradermacher/Omni-Agent-Qwen3.5-9B-Uncensored-GGUF
- Modelo base: https://huggingface.co/master-is-six/Omni-Agent-Qwen3.5-9B-Uncensored
- Página de descargas del cuantizador: https://hf.tst.eu/model#Omni-Agent-Qwen3.5-9B-Uncensored-i1-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
