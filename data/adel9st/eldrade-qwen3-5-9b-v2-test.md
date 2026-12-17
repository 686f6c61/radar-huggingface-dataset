# Adel9st/Eldrade-Qwen3.5-9B-v2-test

## Resumen

Eldrade-Qwen3.5-9B-v2-test es un ajuste fino (fine-tune) del modelo Qwen/Qwen3.5-9B, publicado por el usuario Adel9st en Hugging Face bajo el identificador Adel9st/Eldrade-Qwen3.5-9B-v2-test. Se trata de una variante orientada a ciberseguridad ofensiva, pentesting, auditoría de código y razonamiento, según las etiquetas declaradas en la model card. El modelo se distribuye en formatos safetensors y GGUF, lo que facilita tanto la inferencia con la librería transformers como su despliegue en entornos locales mediante Ollama u otras herramientas compatibles con GGUF.

El modelo hereda la arquitectura y el tamaño del Qwen3.5-9B base, aunque la información proporcionada no detalla la arquitectura exacta ni la longitud de contexto. Está etiquetado con capacidades de razonamiento (thinking), tool calling, generación de texto conversacional y procesamiento image-text-to-text, lo que sugiere que el modelo base incorpora capacidades multimodales de visión. Los idiomas declarados son inglés (en) y turco (tr), con un enfoque específico en ciberseguridad turca (turkish-cybersecurity).

La relevancia de esta ficha radica en que el modelo está publicado con acceso restringido (gated), requiere aceptar condiciones en Hugging Face y no presenta descargas ni valoraciones en el momento de la consulta. La licencia es Apache 2.0, lo que permite uso comercial, pero el carácter ofensivo del ajuste (red-team, offensive-security) introduce consideraciones importantes de uso responsable y cumplimiento normativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3.5-9B; arquitectura no detallada en la información) |
| Parametros totales | no disponible (el identificador sugiere 9B, pero el recuento no está verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (disponible en el repositorio); otras cuantizaciones no disponibles |
| Idiomas soportados | en, tr |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo en la información proporcionada. El modelo se basa en Qwen/Qwen3.5-9B, por lo que se infiere que hereda la arquitectura transformer del modelo base, pero no se confirman detalles como el tipo de atención, la presencia de mezcla de expertos (MoE) o innovaciones como decodificación especulativa. El pipeline declarado es text-generation y las etiquetas incluyen image-text-to-text, lo que sugiere capacidades multimodales en el modelo base, aunque no se detalla cómo se preservan tras el ajuste fino.

Tampoco se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO u otras. Las etiquetas indican un enfoque en ciberseguridad ofensiva, pentesting, auditoría de código y razonamiento, lo que sugiere un ajuste fino supervisado sobre datos de dominio específico, pero no se aportan detalles verificables sobre el proceso.

## Capacidades

- Generación de texto conversacional en inglés y turco.
- Razonamiento con modo thinking (etiquetas think), según las etiquetas declaradas.
- Soporte de tool calling / function calling.
- Capacidades de ciberseguridad ofensiva: red-team, pentesting, auditoría de código.
- Procesamiento image-text-to-text (según etiquetas, heredado del modelo base).
- Generación de código y auditoría de código.
- Capacidades multilingües limitadas a inglés y turco.
- Compatible con endpoints (etiqueta endpoints_compatible).
- Compatible con Ollama (etiqueta ollama).

## Casos de uso

- Auditoría de código automatizada: el modelo puede analizar fragmentos de código en busca de vulnerabilidades y patrones inseguros, aprovechando su ajuste específico en code-audit y su soporte de tool calling para integrarse en pipelines de análisis estático.
- Ejercicios de red-team controlados: en entornos de laboratorio y con autorización explícita, el modelo puede asistir en la generación de hipótesis de ataque, enumeración de superficies y planificación de pruebas de penetración.
- Asistencia en pentesting con razonamiento multi-paso: el modo thinking permite descomponer tareas de reconocimiento y explotación en pasos intermedios, útil para documentar cadenas de ataque en informes de seguridad.
- Formación y concienciación en ciberseguridad: el modelo puede generar escenarios simulados y explicaciones en turco e inglés para programas de formación interna, gracias a su soporte bilingüe.
- Análisis de texto e imágenes en contextos de seguridad: la etiqueta image-text-to-text sugiere capacidad para interpretar capturas de pantalla o diagramas de red junto con texto, útil en triaje de incidentes.
- Integración en asistentes conversacionales de operaciones de seguridad (SOC): con tool calling y contexto conversacional, puede ayudar a resumir alertas y sugerir acciones, siempre con supervisión humana.
- Generación de documentación técnica de seguridad en turco: el enfoque en turkish-cybersecurity permite redactar informes y guías en turco para equipos locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El tamaño del repositorio es de 25,3 GB, lo que incluye múltiples formatos (safetensors y GGUF) y no permite inferir directamente la VRAM necesaria.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el identificador sugiere un modelo de aproximadamente 9B parámetros, pero el recuento no está verificado y no se confirma la VRAM necesaria.
- Opciones de despliegue: transformers (librería declarada), Ollama (etiqueta ollama), GGUF (formato disponible), endpoints compatibles (etiqueta endpoints_compatible). vLLM, llama.cpp o TGI no se mencionan explícitamente, aunque GGUF suele ser compatible con llama.cpp.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones verificadas suficientes para establecer una comparativa rigurosa con alternativas. La siguiente tabla recoge únicamente los datos confirmados del modelo frente a su base declarada:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Eldrade-Qwen3.5-9B-v2-test | no disponible (identificador sugiere 9B) | no disponible | apache-2.0 | Gated en Hugging Face |
| Qwen/Qwen3.5-9B (base) | no disponible | no disponible | no disponible | Público en Hugging Face |

No se identifican en la información proporcionada otros modelos comparables de la misma categoría (ajustes finos de ciberseguridad ofensiva sobre Qwen3.5-9B).

## Limitaciones y advertencias

- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de la descarga.
- Riesgo de alucinación: como todo modelo de lenguaje, puede generar información técnica incorrecta o inventada, especialmente en dominios de seguridad donde los detalles precisos son críticos.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Limitaciones de idioma: solo se declaran inglés y turco; el rendimiento en castellano u otros idiomas no está garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el carácter ofensivo del ajuste (red-team, offensive-security) exige cumplimiento de normativas locales y uso ético autorizado.
- Caveat para producción: el modelo está etiquetado como "test" en su nombre y no presenta descargas ni valoraciones; no hay evidencia de validación en producción.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir del identificador.
- La información sobre arquitectura, entrenamiento y benchmarks es escasa; se recomienda validación propia antes de cualquier despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/Adel9st/Eldrade-Qwen3.5-9B-v2-test
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
