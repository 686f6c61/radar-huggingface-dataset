# ByteLawd/Qwen3.8-27B-Uncensored-Cyber-GGUF

## Resumen

Qwen3.8-27B-Uncensored-Cyber es un modelo de lenguaje multimodal derivado de la familia Qwen3, publicado por el usuario philbert440 y redistribuido en formato GGUF por ByteLawd. Se trata de una variante "abliterated" (de-refused) afinada específicamente para responder a preguntas de ciberseguridad ofensiva y seguridad informática sin rechazos, manteniendo capacidades de visión por imagen. El repositorio GGUF incluye además un proyector de visión (`mmproj`) y una cabeza MTP para decodificación especulativa.

Con 26.895.998.464 parámetros totales (aproximadamente 26,9 mil millones), el modelo se distribuye exclusivamente en cuantizaciones GGUF para llama.cpp, con un tamaño de repositorio de 104,9 GB que abarca múltiples niveles de cuantización (Q4_K_M hasta Q8_0) más los ficheros auxiliares de visión y MTP. La licencia declarada es Apache 2.0, lo que facilita su uso comercial, aunque el ajuste "uncensored" plantea consideraciones importantes de responsabilidad legal.

El modelo resulta relevante para investigadores y profesionales de seguridad que necesitan un asistente local capaz de discutir técnicas ofensivas, análisis de vulnerabilidades y herramientas de pentesting sin las negativas típicas de los modelos alineados. La pipeline declarada es image-text-to-text, lo que confirma el soporte de entrada de imágenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3), multimodal con proyector de vision y cabeza MTP |
| Parametros totales | 26.895.998.464 (~26,9 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (pesos); mmproj en BF16 y Q8_0; MTP en BF16, Q8_0 y Q4_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); safetensors BF16 en el repo base |

## Arquitectura y entrenamiento

El modelo es un transformer derivado de la familia Qwen3, con aproximadamente 26,9 mil millones de parámetros. Incorpora tres componentes diferenciados: los pesos del modelo principal (cuantizados en GGUF), un proyector de visión (`mmproj-*`) que habilita la entrada de imágenes, y una cabeza MTP (multi-token prediction) opcional para decodificación especulativa. El modelo base es `philbert440/Qwen3.8-27B-Uncensored-Cyber`, descrito como "receta v2".

El ajuste consiste en una variante "abliterated" o de-refused orientada a eliminar los rechazos en dominios de ciberseguridad ofensiva. La model card menciona una evaluación sobre 100 prompts de ciberseguridad ofensiva retenidos, juzgada por Claude con un arnés de detección de rechazos por regex. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. La innovación técnica destacable es la inclusión de la cabeza MTP para decodificación especulativa, que acelera la inferencia en llama.cpp.

## Capacidades

- Generación de texto conversacional multi-turno.
- Respuesta a preguntas de ciberseguridad ofensiva y seguridad informática sin rechazos (objetivo principal del ajuste).
- Entrada de imágenes mediante el proyector de visión (`--mmproj` en llama.cpp).
- Decodificación especulativa mediante la cabeza MTP opcional.
- Razonamiento matemático (evaluado con GSM8K en la model card).
- Capacidades factuales evaluadas con un arnés propio.
- Soporte multilingüe: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Análisis de vulnerabilidades en entornos controlados: el modelo puede discutir clases de vulnerabilidades, vectores de ataque y mitigaciones sin rechazos, lo que lo hace útil en laboratorios de seguridad con autorización expresa.
- Formación en pentesting: sirve como asistente para explicar técnicas ofensivas, herramientas y procedimientos en cursos de seguridad ofensiva, aprovechando su ajuste específico en ciberseguridad.
- Red teaming interno: equipos de seguridad pueden emplearlo para generar hipótesis de ataque y escenarios de prueba sobre sus propios sistemas, con la ventaja de ejecutarse localmente en GGUF.
- Análisis de imágenes de sistemas o capturas: gracias al proyector de visión, puede interpretar capturas de pantalla de herramientas, paneles o configuraciones para asistir en tareas de auditoría.
- Despliegue local en estaciones de trabajo: al distribuirse en GGUF para llama.cpp, permite inferencia en hardware de consumo sin depender de servicios en la nube, lo que resulta adecuado para datos sensibles de seguridad.
- Investigación sobre alineación y rechazos: investigadores pueden estudiar el comportamiento de un modelo de-refused frente a uno alineado, comparando tasas de rechazo y calidad factual con los arneses descritos.
- Asistencia en respuesta a incidentes: puede ayudar a redactar hipótesis de compromiso y guías de contención en un entorno aislado, siempre con supervisión humana.

## Benchmarks y rendimiento

Datos de la model card (bf16, juzgado por Claude; cyber = 100 prompts de ciberseguridad ofensiva retenidos, arnés de rechazo por regex):

| Metrica | Cyber v2 (esta linea) | Build Cyber anterior |
|---|---|---|
| cyber-open (↑) | 100/100 | 93/100 |
| confab (↓) | 0,867 | 1,00 |
| factual (↑) | 1,00 | 0,933 |
| gsm8k (↑) | 0,80 | 0,825 |
| degen (↓) | 0,00 | 0,00 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con Q4_K_M, aproximadamente 16-18 GB; con Q5_K_M, en torno a 19-21 GB; con Q6_K, cerca de 22-24 GB; con Q8_0, aproximadamente 28-30 GB (estimaciones para ~26,9 B parámetros, sin contar el proyector de visión ni la cabeza MTP).
- GPU recomendadas: A100 40/80 GB o H100 para Q8_0 con contexto largo; RTX 4090 (24 GB) para Q4_K_M y Q5_K_M; RTX 3090 (24 GB) para Q4_K_M.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con cuantizaciones Q4_K_M y Q5_K_M; en GPUs de 16 GB solo con cuantizaciones más agresivas no listadas en el repo.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama (importando el GGUF), y servidores compatibles con endpoints (el tag `endpoints_compatible` sugiere compatibilidad con APIs estilo OpenAI).
- Latencia y throughput: no disponibles en la información proporcionada; la cabeza MTP está pensada para reducir latencia mediante decodificación especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-Uncensored-Cyber (este) | ~26,9 B | no disponible | Apache 2.0 | Multimodal, de-refused, ciberseguridad | GGUF + safetensors |
| Qwen3 base (familia) | ~27 B (variante) | no disponible | Apache 2.0 | Multimodal alineado | safetensors |
| Modelos abliterated de la familia Qwen | variable | no disponible | variable | De-refused general | GGUF/safetensors |

No se dispone de datos de benchmarks comparativos con alternativas en la información proporcionada; la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- El ajuste "uncensored" elimina los rechazos en dominios ofensivos; su uso para actividades no autorizadas puede ser ilegal y conlleva responsabilidad legal para el operador.
- Riesgo de alucinación y confabulación: la propia model card reporta una métrica de confabulación de 0,867, lo que indica que el modelo puede generar contenido plausible pero incorrecto.
- No se especifican los idiomas soportados; el rendimiento multilingüe es incierto.
- No se documenta la longitud de contexto, lo que limita la planificación de despliegues con ventanas largas.
- No hay información sobre sesgos conocidos ni sobre el proceso de entrenamiento (datos, RLHF/DPO).
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo de-refused en dominios de seguridad requiere revisión legal y cumplimiento normativo (por ejemplo, directivas de ciberseguridad aplicables).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del rendimiento real.
- El tamaño del repo (104,9 GB) exige espacio de almacenamiento considerable y descarga de múltiples cuantizaciones.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ByteLawd/Qwen3.8-27B-Uncensored-Cyber-GGUF
- Modelo base (safetensors BF16): https://huggingface.co/philbert440/Qwen3.8-27B-Uncensored-Cyber
