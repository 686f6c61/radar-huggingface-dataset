# mradermacher/Colossus-2.2-Code-UC-i1-GGUF

## Resumen

Colossus-2.2-Code-UC-i1-GGUF es la versión cuantizada en formato GGUF del modelo Colossus-2.2-Code-UC, un modelo de lenguaje especializado en generación de código desarrollado por KSTRLAI y cuantizado por mradermacher. El modelo original está orientado a tareas de programación en un amplio abanico de lenguajes (Python, JavaScript, TypeScript, Java, C#, C++, Go, Rust, PHP, Kotlin, Swift, SQL, Luau y Roblox), así como a desarrollo web. Esta versión GGUF emplea cuantizaciones con imatrix (etiqueta "i1") para preservar la calidad en tamaños reducidos.

El modelo cuenta con aproximadamente 4.020 millones de parámetros (4B), lo que lo sitúa en la gama compacta de modelos de código, apta para ejecución en hardware de consumo. La cuantización permite reducir el peso desde los 48 GB del repositorio completo hasta ficheros de entre 1,2 GB (IQ1_S) y 3,4 GB (Q6_K), facilitando el despliegue local con llama.cpp u Ollama.

La relevancia actual de esta ficha radica en que ofrece una alternativa ligera y de licencia Apache 2.0 para asistentes de código en entornos con recursos limitados, aunque la información pública sobre arquitectura, entrenamiento y benchmarks es escasa. Los datos disponibles provienen de la model card del cuantizador y de los metadatos del repositorio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer de código, inferido del pipeline transformers) |
| Parámetros totales | 4.022.468.096 (≈4B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, IQ4_NL, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (con imatrix) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base en safetensors |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base KSTRLAI/Colossus-2.2-Code-UC en la documentación proporcionada. Los metadatos indican que se trata de un modelo de la librería transformers con aproximadamente 4.020 millones de parámetros, orientado a generación de código y conversación (etiqueta "conversational"). No se especifica si emplea atención lineal, mezcla de expertos, decodificación especulativa ni otras innovaciones técnicas.

Tampoco se detallan los datos de entrenamiento: número de tokens, composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o ajuste por instrucciones. La model card del cuantizador únicamente documenta el proceso de cuantización con imatrix (etiqueta "i1"), que genera ficheros GGUF de distintos tamaños y calidades, e incluye referencias genéricas a guías de uso de GGUF. Cualquier afirmación sobre el entrenamiento del modelo original sería especulativa.

## Capacidades

- Generación de código en múltiples lenguajes: Python, JavaScript, TypeScript, Java, C#, C++, Go, Rust, PHP, Kotlin, Swift, SQL, Luau y Roblox.
- Desarrollo web (etiqueta "web" en los metadatos).
- Conversación multi-turno (etiqueta "conversational").
- Compatibilidad con endpoints (etiqueta "endpoints_compatible"), lo que sugiere integración con infraestructuras de inferencia estándar.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según los metadatos ("en").
- Capacidades especiales (visión, audio, modo thinking): no disponibles.

## Casos de uso

- Asistente de autocompletado de código en IDE: el modelo, con 4B de parámetros y cuantizaciones de 2,5–3 GB, puede ejecutarse localmente para sugerir fragmentos en Python, JavaScript o TypeScript con baja latencia en GPUs de consumo.
- Generación de scripts en lenguajes de nicho: su soporte explícito de Luau y Roblox lo hace adecuado para desarrollar scripts de Roblox Studio, un nicho poco cubierto por modelos generalistas.
- Traducción entre lenguajes de programación: puede emplearse para convertir fragmentos de Java a Kotlin o de C# a C++ en tareas de migración de código, dado el conjunto de lenguajes etiquetados.
- Revisión y explicación de código: al ser un modelo conversacional, puede responder preguntas sobre fragmentos de código y generar documentación técnica en inglés.
- Generación de consultas SQL: la etiqueta "sql" indica capacidad para redactar consultas a partir de descripciones en lenguaje natural, útil en herramientas de BI o administración de bases de datos.
- Prototipado de APIs web: combinado con su etiqueta "web", puede generar esqueletos de endpoints en JavaScript/TypeScript o PHP para prototipos rápidos.
- Despliegue en entornos con recursos limitados: las cuantizaciones IQ2/IQ3 (1,3–2,1 GB) permiten ejecutar el modelo en portátiles sin GPU dedicada mediante llama.cpp, útil para formación o pruebas offline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización):
  - IQ2_XXS / IQ2_XS / IQ2_S: ~1,3–1,5 GB de pesos; con overhead de contexto, ~2–3 GB de VRAM.
  - Q3_K_M / IQ3_M: ~2,1–2,2 GB de pesos; ~3–4 GB de VRAM.
  - Q4_K_M (recomendado): ~2,6 GB de pesos; ~4–5 GB de VRAM.
  - Q5_K_M / Q6_K: ~3,0–3,4 GB de pesos; ~5–6 GB de VRAM.
- GPU recomendadas: RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4090 (24 GB) para cuantizaciones altas con contexto amplio; A100/H100 no son necesarias para un modelo de 4B.
- Cabe en GPU de consumo: sí, en cualquier GPU con 6 GB o más de VRAM para cuantizaciones Q4/Q5; las cuantizaciones IQ2/IQ3 pueden ejecutarse incluso en CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y otros runners compatibles con GGUF; también es posible usar el modelo base en safetensors con transformers o vLLM.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de información suficiente sobre el modelo base para establecer una comparativa rigurosa con alternativas de la misma categoría. Se indica "no disponible" para evitar especulaciones.

| Modelo | Parámetros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Colossus-2.2-Code-UC (i1-GGUF) | ~4B | no disponible | Apache 2.0 | GGUF |
| Alternativa comparable | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Idiomas: el modelo solo declara soporte de inglés ("en"); su rendimiento en castellano no está garantizado.
- Sesgos conocidos: no disponibles en la información proporcionada; al ser un modelo de código, puede reproducir sesgos presentes en datasets de programación.
- Riesgo de alucinación: no cuantificado; como todo modelo generativo, puede producir APIs, funciones o sintaxis inexistentes, especialmente en lenguajes poco representados.
- Limitaciones de contexto: la longitud de contexto no está documentada, lo que impide planificar su uso en tareas de contexto largo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base KSTRLAI/Colossus-2.2-Code-UC, ya que la ficha solo confirma la licencia de la cuantización.
- Caveat de producción: las cuantizaciones IQ1/IQ2 degradan notablemente la calidad; para uso en producción se recomienda Q4_K_M o superior.
- El repositorio tiene 48 GB de tamaño total, pero cada fichero individual es pequeño; hay que descargar solo el quant deseado.

## Enlaces

- Repositorio Hugging Face (cuantización i1): https://huggingface.co/mradermacher/Colossus-2.2-Code-UC-i1-GGUF
- Modelo base: https://huggingface.co/KSTRLAI/Colossus-2.2-Code-UC
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/Colossus-2.2-Code-UC-GGUF
- Página de descargas del cuantizador: https://hf.tst.eu/model#Colossus-2.2-Code-UC-i1-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
