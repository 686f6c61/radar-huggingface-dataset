# astu-coe-ece-0045-2025/Oro_LLM_90M_LLama

## Resumen

Oro_LLM_90M_LLama es un modelo de lenguaje de 90,2 millones de parámetros publicado por el usuario astu-coe-ece-0045-2025 en Hugging Face. Se distribuye en formato safetensors con arquitectura declarada como Llama y licencia Apache 2.0. El repositorio ocupa 0,4 GB y presenta un pipeline no disponible y descargas muy bajas (2 descargas, 0 likes), lo que indica que se trata de un modelo de reciente publicación y escasa tracción en la comunidad.

El modelo resuelve el problema de disponer de un checkpoint Llama de tamaño muy reducido, apto para experimentación, fine-tuning ligero y despliegue en entornos con recursos limitados. Por su tamaño, encaja en la categoría de modelos pequeños orientados a pruebas de concepto, prototipado de pipelines de inferencia o entrenamiento desde cero por parte de estudiantes e investigadores.

La relevancia actual es limitada fuera de esos contextos: no hay información pública sobre datos de entrenamiento, idiomas, benchmarks ni capacidades específicas, por lo que cualquier uso en producción exigiría una evaluación propia. La única información técnica fiable proviene de los metadatos del Hub (número de parámetros, formato, licencia y fecha de creación).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (según tag del Hub; detalles internos no disponibles) |
| Parametros totales | 90.163.968 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no hay GGUF publicado) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna ni el proceso de entrenamiento. El tag del Hub indica "llama", lo que sugiere una arquitectura transformer tipo decoder-only con las convenciones habituales de la familia Llama (atención causal, RMSNorm, RoPE), pero no se especifican número de capas, dimensión de embeddings, número de cabezas de atención ni tamaño de vocabulario. Tampoco se indica la longitud de contexto máxima.

No hay información sobre el número de tokens de entrenamiento, la composición del dataset, si se aplicaron técnicas de alineación como RLHF o DPO, ni sobre innovaciones técnicas como decodificación especulativa o atención lineal. El tamaño de 90,2 M de parámetros y un repositorio de 0,4 GB son coherentes con un checkpoint en precisión de 16 bits (aproximadamente 180 MB de pesos) más ficheros auxiliares, aunque no se detalla la precisión exacta de los tensores.

## Capacidades

- Generación de texto: no disponible (no hay evaluación ni descripción en la model card).
- Razonamiento, matemáticas y código: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; el campo de idiomas del Hub está vacío.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

No se ha publicado ninguna descripción funcional de las capacidades del modelo más allá de su condición de modelo de lenguaje Llama de 90 M de parámetros.

## Casos de uso

- Prototipado de pipelines de inferencia: al ser un checkpoint Llama de 90 M de parámetros en safetensors, puede cargarse con bibliotecas estándar (transformers, llama.cpp tras conversión) para validar flujos de carga, tokenización y generación antes de escalar a modelos mayores.
- Fine-tuning ligero en hardware modesto: con 90 M de parámetros, el ajuste completo o con LoRA cabe en una GPU de consumo, lo que permite experimentar con datasets propios sin infraestructura de centro de datos.
- Evaluación comparativa de tokenizadores y arquitecturas: útil como línea base pequeña en estudios sobre escalado o sobre el impacto del tokenizador en tareas concretas.
- Educación y docencia: el tamaño reducido facilita inspeccionar pesos, capas y mecanismos de atención en un entorno de aprendizaje.
- Pruebas de cuantización: sirve para validar herramientas de cuantización (a 8 o 4 bits) y medir degradación de perplejidad en un modelo pequeño antes de aplicarlas a modelos grandes.
- Inferencia en CPU o dispositivos embebidos: 90 M de parámetros permiten ejecución en CPU sin GPU, adecuado para demostraciones offline o entornos sin acelerador.

En todos estos casos, la idoneidad se basa en el tamaño y el formato del checkpoint, no en capacidades verificadas del modelo, que no están documentadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 180 MB en FP16 (90,2 M × 2 bytes) y alrededor de 360 MB en FP32; con cuantización a 8 bits bajaría a unos 90 MB y a 4 bits a unos 45 MB, aunque no se han publicado versiones cuantizadas.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; no se requiere A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1050, RTX 3060, RTX 4090, etc.) e incluso en iGPU con memoria compartida.
- Opciones de despliegue: transformers (carga directa en safetensors); llama.cpp u Ollama requerirían convertir los pesos a GGUF, conversión no publicada; vLLM y TGI son compatibles en principio con arquitecturas Llama, pero no hay configuración documentada.
- Latencia y throughput estimados: no disponible; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Oro_LLM_90M_LLama | 90,2 M | no disponible | Apache 2.0 | Hugging Face, safetensors |
| SmolLM-135M (HuggingFaceTB) | 135 M | 2.048 tokens | Apache 2.0 | Hugging Face, safetensors y GGUF |
| Qwen2.5-0.5B | 494 M | 32.768 tokens | Apache 2.0 | Hugging Face, safetensors y GGUF |
| TinyLlama-1.1B | 1,1 B | 2.048 tokens | Apache 2.0 | Hugging Face, safetensors y GGUF |

La comparativa se basa únicamente en tamaño, licencia y disponibilidad; no hay datos de rendimiento de Oro_LLM_90M_LLama que permitan comparar calidad. Los modelos alternativos citados cuentan con model cards detalladas, benchmarks publicados y versiones cuantizadas, ventajas que Oro_LLM_90M_LLama no ofrece actualmente.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no hay documentación sobre datos de entrenamiento ni evaluación de sesgos.
- Riesgo de alucinación: no evaluado; en modelos de 90 M de parámetros el riesgo de generar contenido incoherente o inventado es alto, pero no hay mediciones publicadas.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están documentados; el campo de idiomas del Hub está vacío.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de cambios; no se identifican restricciones adicionales.
- Caveats para producción: ausencia total de model card descriptiva, sin benchmarks, sin versiones cuantizadas y con solo 2 descargas; no se recomienda su uso en producción sin una evaluación exhaustiva propia.
- Fecha de creación en los metadatos del Hub: 2026-12-20, dato que conviene verificar por si se trata de un error de registro.

## Enlaces

- Hugging Face: https://huggingface.co/astu-coe-ece-0045-2025/Oro_LLM_90M_LLama
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
