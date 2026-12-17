# fengraoyaoshi/HMH-1.0-Cyber-4B-GGUF

## Resumen

HMH-1.0-Cyber-4B (GGUF) es una conversión a formato GGUF del modelo Qwen/Qwen3.5-4B-Instruct, orientada a estudio e investigación en ciberseguridad, publicada por el usuario fengraoyaoshi. No se trata de un modelo afinado: el autor declara explícitamente que no se aplicó SFT y que los pesos corresponden a la rama de texto del modelo base, por lo que el comportamiento en ciberseguridad proviene de los prompts y de una posible capa de RAG, no del entrenamiento.

El paquete incluye dos cuantizaciones (Q4_K_M de aproximadamente 2,5 GB y Q8_0 de aproximadamente 4,5 GB) pensadas para ejecutarse localmente con llama.cpp en CPU o GPU, con plantilla de chat ChatML y servidor compatible con la API de OpenAI. El modelo tiene 4.205.751.296 parámetros y está etiquetado para los idiomas chino e inglés.

Su relevancia es limitada y de carácter didáctico: el propio autor (un estudiante de secundaria) advierte de que la capacidad es "muy promedio", no sustituye a productos de seguridad maduros y no dispone de capacidades ofensivas reales. Se publica bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (rama de texto de Qwen3.5-4B-Instruct, según model card) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (aprox. 2,5 GB), Q8_0 (aprox. 4,5 GB) |
| Idiomas soportados | Chino (zh), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura corresponde a la rama de texto de Qwen/Qwen3.5-4B-Instruct, un modelo transformer de 4,2 mil millones de parámetros. No se dispone de información detallada sobre el número de capas, cabezas de atención, dimensión de embeddings ni longitud de contexto nativa en la información proporcionada.

No se realizó ningún ajuste fino (SFT) sobre el modelo base. El autor indica que el comportamiento en ciberseguridad se obtiene mediante un prompt de sistema específico y, opcionalmente, mediante recuperación externa (RAG). No se documenta el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO, ya que el modelo no fue entrenado por el autor de este repositorio. Tampoco se documentan innovaciones técnicas propias como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en chino e inglés.
- Explicación de conceptos básicos de ciberseguridad: categorías de vulnerabilidades, causas, ideas de detección y mitigación.
- Elaboración de listas de comprobación para pruebas autorizadas.
- Respuesta a preguntas conceptuales sobre marcos como ATT&CK y uso de herramientas de seguridad.
- Integración con plantilla de chat ChatML y servidor HTTP compatible con OpenAI (`/v1/chat/completions`).
- Soporte de cuantización 4-bit y 8-bit para ejecución local con llama.cpp.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Estudio de conceptos de seguridad: el modelo responde a preguntas como qué es un IDOR o cómo se clasifica un fallo, usando el prompt de sistema sugerido; es adecuado porque el autor lo orienta explícitamente a aprendizaje y no a explotación.
- Generación de listas de comprobación para auditorías autorizadas: con un prompt que fije el alcance y la autorización, el modelo puede enumerar pasos de revisión de configuración o de exposición de servicios.
- Asistente de documentación interna: para redactar resúmenes de políticas, glosarios o notas de formación en chino e inglés, aprovechando la ventana de chat y la plantilla ChatML.
- Prototipos de RAG sobre bases de conocimiento de seguridad: el autor indica que la precisión sobre CVE depende de la recuperación externa, por lo que el modelo encaja como generador final en un pipeline de búsqueda documental.
- Despliegue local en entornos con recursos limitados: la versión Q4_K_M (aprox. 2,5 GB) permite ejecutar el modelo en equipos sin GPU dedicada mediante llama.cpp, útil para laboratorios de formación.
- Servidor de pruebas compatible con OpenAI: mediante `llama-server` se puede exponer el modelo en `127.0.0.1:8080` para integrarlo en herramientas de desarrollo que ya consumen la API de OpenAI.
- Apoyo en tareas de concienciación: generar explicaciones divulgativas sobre riesgos comunes para materiales de formación, siempre con revisión humana.

## Benchmarks y rendimiento

El autor reporta un resultado no oficial en CS-Eval (conjunto completo de 4.369 preguntas de opción múltiple) de 84,25 puntos cuando se utiliza un prompt de respuesta. El propio autor advierte de que se trata de una prueba tipo examen y que no representa capacidad operativa real.

| Benchmark | Resultado | Notas |
|---|---|---|
| CS-Eval (4.369 preguntas) | 84,25 | No oficial, con prompt de respuesta; solo opción múltiple |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5 GB para Q4_K_M y 4,5 GB para Q8_0, más el espacio de la ventana de contexto y de la caché KV.
- GPU recomendadas: no disponible; el autor indica ejecución en CPU o GPU mediante llama.cpp.
- Compatibilidad con GPU de consumo: la cuantización Q4_K_M (aprox. 2,5 GB) cabe en tarjetas de consumo con 4 GB o más de VRAM; Q8_0 requiere aproximadamente 6 GB o más.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), con API compatible con OpenAI; no se documenta soporte de vLLM, TGI ni Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| HMH-1.0-Cyber-4B (GGUF) | 4,2 B | no disponible | Apache-2.0 | GGUF | Conversión sin SFT de Qwen3.5-4B-Instruct; enfoque didáctico en ciberseguridad |
| Qwen/Qwen3.5-4B-Instruct | 4,2 B | no disponible | Apache-2.0 | safetensors (según el modelo base) | Modelo base original; capacidades generales |
| Alternativas de ciberseguridad de 4B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- El autor declara que la capacidad es "muy promedio" y que el modelo no debe usarse como fuente autorizada ni como sustituto de productos de seguridad maduros.
- No se aplicó SFT: el comportamiento en ciberseguridad depende del prompt y de RAG, no de los pesos.
- Memoria de CVE poco fiable: el autor indica que la memoria parametrizada no es fiable y recomienda usar recuperación externa.
- No es adecuado para cadenas de penetración autónomas, auditoría y parcheo de código a nivel de repositorio ni razonamiento de contexto largo.
- No proporciona código de explotación listo para usar; el propio autor advierte de que no tiene capacidad ofensiva real.
- Uso restringido a investigación y aprendizaje; no debe emplearse contra objetivos sin autorización.
- Idiomas limitados a chino e inglés; no se documenta soporte de español.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base pertenece a Qwen Team / Alibaba y se recomienda revisar sus términos.
- Riesgo de alucinación en datos técnicos concretos (CVE, versiones, comandos), dado que no hay ajuste fino ni verificación integrada.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni de mantenimiento continuado.
- El repositorio no incluye datos de entrenamiento, índices RAG ni código de explotación.

## Enlaces

- Hugging Face: https://huggingface.co/fengraoyaoshi/HMH-1.0-Cyber-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Instruct
- llama.cpp (repositorio del runtime): https://github.com/ggml-org/llama.cpp
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
