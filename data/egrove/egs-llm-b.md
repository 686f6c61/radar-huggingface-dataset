# Egrove/EGS-llm-b

## Resumen

EGS-LLM-1B es un modelo de lenguaje de 1.543.714.304 parámetros (aproximadamente 1,54 mil millones) desarrollado por Egrove bajo la marca Elite Site Optimizer. Está especializado en tareas de SEO técnico, accesibilidad web, datos estructurados y auditorías de sitios web. El modelo se distribuye con licencia Apache 2.0 y está construido sobre la arquitectura Qwen2, según indican las etiquetas del repositorio.

El modelo resuelve un problema concreto: convertir los hallazgos de una auditoría web en explicaciones claras, correcciones priorizadas y comprobaciones de verificación posteriores. Está pensado para especialistas en SEO, desarrolladores y equipos de contenido que necesitan interpretar problemas técnicos (indexación, canonicalización, texto alternativo, JSON-LD) y traducirlos en acciones concretas.

Es relevante por su enfoque vertical: en lugar de competir como modelo generalista, se posiciona como un asistente especializado de pequeño tamaño que puede ejecutarse localmente en CPU o GPU de consumo. Su ventana de contexto y sus datos de entrenamiento no están documentados en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only, según etiquetas del repositorio) |
| Parámetros totales | 1.543.714.304 (~1,54 B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; el ejemplo usa float16 en GPU y float32 en CPU) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer decoder-only basada en Qwen2, según las etiquetas del repositorio de Hugging Face. El tamaño del repositorio es de 3,1 GB, coherente con pesos en precisión de 16 bits para ~1,54 mil millones de parámetros. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o ajuste supervisado.

La model card no documenta innovaciones técnicas específicas como decodificación especulativa, atención lineal o modos de razonamiento extendido. El modelo se presenta como un asistente conversacional con plantilla de chat (apply_chat_template) y generación determinista en el ejemplo oficial (do_sample=False).

## Capacidades

- Generación de texto conversacional en inglés con plantilla de chat.
- Explicación de problemas técnicos de SEO: rastreo, indexación, etiquetas canonical, sitemaps.
- Revisión de accesibilidad web: sugerencias de texto alternativo y cambios de marcado para revisión humana.
- Redacción de datos estructurados JSON-LD a partir de hechos verificados, señalando campos pendientes de confirmación.
- Conversión de hallazgos de auditoría en tickets para desarrolladores con prioridades y criterios de aceptación.
- Generación de listas de verificación posteriores a la implementación de correcciones.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad declarada.
- Capacidades multilingües: limitadas al inglés.
- Capacidades especiales (visión, audio, modo thinking): no disponibles.

## Casos de uso

- **Auditoría de indexación SEO**: el modelo explica el impacto de un canonical mal configurado y propone una corrección con tres comprobaciones posteriores al despliegue, usando el contexto de la URL y el hallazgo de auditoría proporcionados.
- **Revisión de texto alternativo**: dado un fragmento HTML con una imagen dentro de un enlace, el modelo sugiere texto alternativo que aclara el propósito del enlace, adecuado para revisión humana posterior.
- **Redacción de JSON-LD**: a partir de hechos verificados (nombre de producto, precio, disponibilidad), el modelo genera el marcado estructurado y enumera los campos que requieren confirmación antes de publicar.
- **Handoff de auditoría a desarrollo**: transforma varios hallazgos en tickets con prioridad y criterios de aceptación, reduciendo la fricción entre equipos de SEO y desarrollo.
- **Soporte a equipos de contenido**: explica por qué prácticas como el texto alternativo descriptivo importan para la accesibilidad, útil para formación interna y documentación.
- **Asistente local de bajo coste**: al ser un modelo de ~1,54 B parámetros, puede ejecutarse en CPU o en GPU de consumo para consultas internas sin enviar datos de auditoría a servicios externos.
- **Verificación post-cambio**: genera listas de comprobaciones que el equipo puede ejecutar tras aplicar una corrección, integrables en flujos de control de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en float16: aproximadamente 3,1 GB de pesos, más overhead de activaciones y caché KV; en la práctica, unos 4-5 GB en GPU.
- En CPU con float32: aproximadamente 6,2 GB de pesos, más memoria para activaciones.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para float16 (RTX 3060, RTX 4060, RTX 4090, A100, H100). El modelo cabe holgadamente en GPU de consumo.
- Despliegue: transformers (ejemplo oficial con `AutoModelForCausalLM`), text-generation-inference (etiqueta `text-generation-inference` presente), endpoints compatibles. No se documentan opciones con vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| EGS-LLM-1B | ~1,54 B | no disponible | Apache 2.0 | SEO, accesibilidad, datos estructurados |
| Qwen2-1.5B | ~1,54 B | 32.768 tokens (según la familia Qwen2) | Apache 2.0 | Generalista multilingüe |
| SmolLM2-1.7B | ~1,7 B | 8.192 tokens | Apache 2.0 | Generalista en inglés |
| TinyLlama-1.1B | ~1,1 B | 2.048 tokens | Apache 2.0 | Generalista en inglés |

La comparación con la familia Qwen2 es la más directa por base arquitectónica, pero los datos de contexto y benchmarks de EGS-LLM-1B no están publicados, por lo que no es posible establecer una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- Solo soporta inglés; no se declaran capacidades en castellano ni otros idiomas.
- La longitud de contexto no está documentada, lo que impide planificar el tamaño de los fragmentos HTML o de los informes de auditoría que se le pueden pasar.
- Riesgo de alucinación en la generación de JSON-LD y en la interpretación de hallazgos: la model card recomienda explícitamente validar con rastreadores actuales, herramientas de accesibilidad y validadores de datos estructurados antes de publicar.
- No se documentan datos de entrenamiento, sesgos conocidos ni evaluaciones de seguridad.
- No se declaran capacidades de tool calling ni de razonamiento multi-paso, lo que limita su uso en pipelines agénticos.
- Aunque la licencia es Apache 2.0 y permite uso comercial, la ausencia de benchmarks y de documentación de entrenamiento dificulta evaluar su calidad frente a alternativas generalistas del mismo tamaño.
- El repositorio tiene 90 descargas y 0 likes en el momento de la consulta, lo que indica una adopción muy limitada y escasa validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Egrove/EGS-llm-b
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Repositorio de Qwen2 (arquitectura base): https://huggingface.co/Qwen/Qwen2-1.5B
- Documentación de transformers: https://huggingface.co/docs/transformers
