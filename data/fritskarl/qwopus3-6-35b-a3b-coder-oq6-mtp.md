# fritskarl/Qwopus3.6-35B-A3B-Coder-oQ6-mtp

## Resumen

Qwopus3.6-35B-A3B-Coder-oQ6-mtp es una cuantización de precisión mixta en formato MLX de un modelo de la familia Qwen 3.5 MoE, publicada por el usuario fritskarl. El identificador indica una arquitectura de mezcla de expertos con aproximadamente 35.000 millones de parámetros totales y unos 3.000 millones activos por token, orientada a tareas de programación. La cuantización se ha realizado con la herramienta oQ (oMLX v0.4.5.dev1) a 6 bits con tamaño de grupo 64, generando pesos en safetensors para el framework MLX de Apple.

El modelo resuelve el problema de ejecutar un LLM de gran tamaño en hardware Apple Silicon (macOS con chip M-series) mediante cuantización de precisión mixta que reduce el espacio en disco y la memoria unificada necesaria, manteniendo una calidad superior a la cuantización uniforme de 4 bits. Su relevancia radica en que permite inferencia local de un modelo MoE de 35B en equipos de consumo con memoria unificada, algo inviable en precisión completa.

No obstante, la información pública disponible es muy limitada: la model card solo documenta los parámetros de cuantización, sin datos sobre entrenamiento, benchmarks, licencia ni idiomas. El repositorio ocupa 30,1 GB y registra 62 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5_moe (transformer con mezcla de expertos) |
| Parametros totales | ~35.000 millones (según el identificador del modelo; no verificado) |
| Parametros activos | ~3.000 millones (según el identificador del modelo; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits, precisión mixta, tamaño de grupo 64 (oQ / oMLX) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | MLX safetensors |
| Libreria | mlx |
| Tamano del repositorio | 30,1 GB |
| Fecha de creacion | 2026-06-29 |
| Fecha de actualizacion | 2026-12-16 |

## Arquitectura y entrenamiento

La arquitectura declarada es qwen3_5_moe, es decir, un transformer con capas de mezcla de expertos (MoE) de la familia Qwen 3.5. El sufijo "A3B" del nombre sugiere aproximadamente 3.000 millones de parámetros activos por token sobre un total de unos 35.000 millones, lo que implicaría un enrutamiento disperso que activa una fracción pequeña de los expertos en cada paso. El sufijo "Coder" indica un ajuste orientado a generación de código, y "mtp" podría referirse a multi-token prediction, aunque no hay documentación que lo confirme.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre innovaciones técnicas específicas del modelo base. La única información técnica concreta es la relativa al proceso de cuantización: se aplicó oQ (oMLX v0.4.5.dev1) con precisión mixta a 6 bits y tamaño de grupo 64, lo que asigna distintos niveles de precisión a distintas capas o tensores según su sensibilidad. Esta técnica busca preservar la calidad del modelo original mejor que una cuantización uniforme de 4 bits, a costa de un mayor tamaño de archivo (30,1 GB).

## Capacidades

- Generación de texto y código: el sufijo "Coder" indica especialización en tareas de programación, aunque no hay evaluación publicada que lo respalde.
- Razonamiento y matemáticas: no disponible (no hay documentación específica).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Inferencia en Apple Silicon mediante el framework MLX: confirmado por la librería declarada.

## Casos de uso

- Asistente de programación local en macOS: el modelo puede ejecutarse en un Mac con chip Apple Silicon y memoria unificada suficiente, ofreciendo autocompletado y generación de código sin enviar datos a la nube, gracias a su formato MLX nativo.
- Refactorización y revisión de código en entornos con requisitos de privacidad: al ejecutarse localmente, permite analizar repositorios propietarios sin exponer el código a servicios externos, siempre que la licencia lo permita (dato no disponible).
- Prototipado de pipelines de generación de código en investigación: investigadores que trabajan con MLX pueden integrar el modelo en cuadernos y scripts para experimentar con prompting y evaluación sin depender de APIs.
- Generación de documentación técnica y comentarios de código: el modelo puede producir explicaciones y docstrings a partir de fragmentos de código, aprovechando su orientación a programación.
- Evaluación comparativa de técnicas de cuantización: dado que es una cuantización oQ de 6 bits, sirve como punto de comparación frente a versiones de 4 bits u 8 bits del mismo modelo base en estudios de calidad frente a tamaño.
- Despliegue en estaciones de trabajo con memoria unificada: en equipos con 64 GB o más de memoria unificada, el modelo puede cargarse completo y servir peticiones concurrentes mediante servidores compatibles con MLX.
- Educación y experimentación con modelos MoE: permite estudiar el comportamiento de un MoE de 35B en hardware de consumo, algo difícil con modelos densos equivalentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 30,1 GB en pesos de 6 bits; la inferencia requiere cargar los pesos más las cachés KV y buffers de activación, por lo que se estima un mínimo práctico de 40-48 GB de memoria unificada, aunque no hay cifras oficiales publicadas.
- GPU recomendadas: hardware Apple Silicon (M-series) con memoria unificada suficiente (por ejemplo, Mac Studio o MacBook Pro con 64 GB o más). No es compatible con CUDA de forma nativa al estar en formato MLX.
- Compatibilidad con GPU de consumo: sí, en el ecosistema Apple Silicon; no aplica a GPUs NVIDIA/AMD convencionales sin conversión previa.
- Opciones de despliegue: framework MLX (mlx-lm) y servidores compatibles con MLX; no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwopus3.6-35B-A3B-Coder-oQ6-mtp | ~35B totales / ~3B activos (según nombre) | no disponible | MLX safetensors 6 bits | no disponible | Hugging Face (62 descargas) |
| Modelo base Qwen 3.5 MoE (sin cuantizar) | ~35B totales / ~3B activos (según nombre) | no disponible | safetensors | no disponible | no disponible en la información |
| Cuantizaciones MLX de 4 bits de modelos MoE similares | ~35B totales | no disponible | MLX safetensors 4 bits | no disponible | no disponible en la información |

No se dispone de datos suficientes para una comparativa rigurosa con alternativas concretas; la información proporcionada no incluye benchmarks ni especificaciones del modelo base.

## Limitaciones y advertencias

- La model card no documenta licencia, idiomas, contexto ni benchmarks; no se puede confirmar el uso comercial sin consultar la licencia del modelo base Qwen 3.5.
- Al ser una cuantización de 6 bits, puede haber degradación de calidad respecto al modelo original, especialmente en tareas de razonamiento complejo o generación de código muy específico.
- El formato MLX limita su uso a hardware Apple Silicon; no es directamente ejecutable en GPUs NVIDIA o AMD.
- El tamaño de 30,1 GB implica requisitos de memoria considerables incluso en equipos Apple de gama alta.
- Riesgo de alucinación inherente a los LLM; no hay evaluación publicada que cuantifique este riesgo en esta versión cuantizada.
- El recuento de parámetros del identificador no está verificado y no debe usarse para inferir tamaño de pesos o VRAM.
- El modelo tiene muy poca tracción (62 descargas, 0 likes) y no hay evidencia de validación por parte de la comunidad.
- La fecha de actualización (2026-12-16) es posterior a la de creación, pero no se documentan cambios.

## Enlaces

- Hugging Face: https://huggingface.co/fritskarl/Qwopus3.6-35B-A3B-Coder-oQ6-mtp
- Repositorio de la herramienta de cuantización oQ (oMLX): https://github.com/jundot/omlx
- Perfil del autor en Hugging Face: https://huggingface.co/fritskarl
- Perfil del autor en X: https://x.com/FritsKarl
- Página de patrocinio del autor: https://fritskarl.com/sponsor/
