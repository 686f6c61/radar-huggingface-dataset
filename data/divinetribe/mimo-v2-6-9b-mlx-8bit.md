# divinetribe/MiMo-V2.6-9B-MLX-8bit

## Resumen

MiMo-V2.6-Distill-Qwen-9B-MLX-8bit es una cuantización de 8 bits en formato MLX del checkpoint MiMo-V2.6-Distill-Qwen-9B, publicado por el equipo MiMo de Xiaomi. El modelo original se construye mediante ajuste supervisado (SFT) sobre Qwen3.5-9B de Alibaba, empleando datos generados por MiMo que cubren programación, tareas de agente generales, codificación visual y ciberseguridad. Esta conversión concreta la firma el usuario divinetribe y su único trabajo diferencial es la cuantización, manteniendo intacta la torre de visión para que el modelo pueda leer imágenes y escribir código de forma nativa en Apple Silicon.

La relevancia práctica del artefacto reside en su formato: MLX con 8.864 bits por peso, 9,7 GB repartidos en dos shards y grupo de cuantización de 64, lo que permite ejecutar un modelo multimodal de 9.400 millones de parámetros en máquinas Apple con 16 GB de memoria unificada. El autor de la conversión documenta una comprobación cualitativa de visión en la que la versión de 8 bits produce una respuesta idéntica a la de bf16, señal de que la compresión no degradó la lectura de imágenes en ese caso concreto.

Arquitectónicamente es un `Qwen3_5ForConditionalGeneration`, es decir, una torre `qwen3_5_vision` que alimenta un decodificador `qwen3_5_text`, con licencia MIT heredada del checkpoint original. Su orientación es claramente agéntica y de código, con un resultado declarado de 61,1 en SWE-bench Verified (avg@3) frente a los 60,0 de su base Qwen3.5-9B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (torre de vision qwen3_5_vision + decodificador qwen3_5_text) |
| Parametros totales | 9.409.813.744 (9,4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits MLX, 8.864 bits por peso, group size 64; existe version bf16 del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX, dos shards, 9,7 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal de tipo vision-language: una torre visual `qwen3_5_vision` codifica las imágenes y proyecta sus representaciones hacia un decodificador de texto `qwen3_5_text`, ambos dentro del contenedor `Qwen3_5ForConditionalGeneration` de la familia Qwen3.5. El checkpoint original de Xiaomi se obtiene por ajuste supervisado de Qwen3.5-9B sobre datos generados por MiMo, abarcando programación, tareas de agente generales, codificación visual y ciberseguridad. La model card cita el informe técnico *MiMo-V2.6: Scaling Reinforcement Learning Towards Self-Improvement* (Xiaomi MiMo Team, 2026) como origen del pipeline de datos y del entrenamiento.

La conversión de divinetribe aplica cuantización de 8 bits con MLX sobre los pesos del checkpoint, con grupo de 64 y un promedio de 8.864 bits por peso, preservando la torre de visión sin cuantizar de forma agresiva. No se documentan en la información disponible detalles sobre número de tokens de entrenamiento, composición exacta del dataset, ni si hubo fases de RLHF o DPO en el checkpoint destilado. Tampoco se detallan innovaciones de decodificación especulativa ni mecanismos de atención lineal.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento y resolución de tareas de código, con orientación explícita a flujos agénticos.
- Comprensión de imágenes (image-text-to-text): descripción de escenas, control de calidad visual y lectura de contenido gráfico.
- Escritura de código a partir de capturas de pantalla e imágenes de interfaz (screenshot-to-code).
- Generación de texto alternativo (alt-text) para imágenes de producto e interfaz.
- Tareas de agente con múltiples pasos, según la orientación del checkpoint original.
- Capacidades de ciberseguridad, presentes en la composición de datos de entrenamiento declarada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- **Agente de código en local sobre Apple Silicon**: el modelo puede ejecutarse mediante mlx-vlm dentro de un servidor local compatible con la API de Anthropic, de modo que herramientas tipo Claude Code funcionen íntegramente en el dispositivo. Es adecuado por su tamaño de 9,4B y su cuantización de 8 bits, que lo hacen viable en 16 GB de memoria unificada.
- **Resolución de incidencias reales de repositorio**: con un resultado declarado de 61,1 en SWE-bench Verified, encaja en pipelines que reciben un issue de GitHub, localizan los ficheros relevantes y proponen un parche verificable con tests.
- **Control de calidad visual en aplicaciones de captura de movimiento**: la model card documenta un caso real de verificación de pose sobre un fotograma de un juego de movimiento, comprobando número de extremidades, postura y artefactos. Sirve para validación automática de frames en productos de visión por computador.
- **Generación de alt-text accesible a escala**: integrado en un CMS o pipeline de publicación, el modelo describe imágenes de producto e interfaz para cumplir requisitos de accesibilidad sin depender de servicios en la nube.
- **Conversión de capturas de interfaz a código**: a partir de una imagen de una pantalla o componente UI, el modelo puede generar el marcado o el componente correspondiente, útil en equipos de front-end que prototipan rápido.
- **Asistente de análisis de seguridad en local**: dado que el entrenamiento incluye datos de ciberseguridad, puede emplearse como apoyo en revisión de configuraciones y análisis de fragmentos sospechosos, siempre con supervisión humana y sin enviar código sensible a terceros.
- **Prototipado multimodal sin conexión**: en entornos con requisitos de privacidad, permite describir y razonar sobre imágenes localmente, sin que los datos salgan del portátil.

## Benchmarks y rendimiento

| Benchmark | MiMo-V2.6-Distill-Qwen-9B (SFT) | Qwen3.5-9B (base) |
|---|---|---|
| SWE-bench Verified (avg@3) | 61,1 | 60,0 |

Los datos provienen del informe técnico de MiMo-V2.6 citado en la model card. Otras métricas mencionadas en dicho informe (MiMo Code, MiMo Visual Coding) corresponden a conjuntos de evaluación internos de los autores y no a leaderboards externos, por lo que no se recogen aquí como comparación pública. Las puntuaciones corresponden al modelo original; se espera un efecto pequeño de la cuantización sobre las puntuaciones exactas.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 9,7 GB de pesos en 8 bits MLX, más overhead de activaciones y caché KV; el autor indica que está pensado para máquinas de 16 GB.
- Plataforma objetivo: Apple Silicon con MLX; no es un artefacto para CUDA.
- GPU recomendadas: chips Apple M-series con al menos 16 GB de memoria unificada; no se documentan requisitos para A100, H100 o RTX 4090 porque el formato MLX no está orientado a esas plataformas.
- Cabe en GPU de consumo: sí, en equipos Apple con 16 GB o más de memoria unificada; la versión bf16 del mismo autor requiere más memoria y ofrece calidad completa.
- Opciones de despliegue: `mlx-vlm` (librería declarada), con integración en el servidor local compatible con la API de Anthropic del proyecto Claude Code Local; no se documentan opciones vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SWE-bench Verified | Licencia | Formato / plataforma |
|---|---|---|---|---|---|
| MiMo-V2.6-9B-MLX-8bit (esta ficha) | 9,4B | no disponible | 61,1 (heredado del original) | MIT | MLX 8 bits, Apple Silicon |
| MiMo-V2.6-9B-MLX-bf16 (mismo autor) | 9,4B | no disponible | 61,1 (heredado del original) | MIT | MLX bf16, Apple Silicon |
| XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B (original) | 9,4B | no disponible | 61,1 | MIT | safetensors, multiplataforma |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | 60,0 | no disponible en la información | safetensors, multiplataforma |

La comparación se limita a los modelos citados en la documentación disponible; no se dispone de datos de contexto ni de otros benchmarks para establecer una comparativa más amplia.

## Limitaciones y advertencias

- El artefacto es una cuantización de 8 bits: aunque el autor documenta una respuesta idéntica a bf16 en una comprobación de visión concreta, es esperable una degradación pequeña pero no nula en puntuaciones exactas y en tareas sensibles a la precisión numérica.
- Solo funciona en el ecosistema MLX y, por tanto, en hardware Apple Silicon; no es portable a CUDA sin reconvertir los pesos.
- La información disponible no detalla la longitud de contexto soportada, lo que impide planificar tareas de contexto largo con garantías.
- No se documentan los idiomas soportados; el rendimiento en castellano no está verificado.
- Riesgo de alucinación inherente a los modelos de 9B, especialmente en tareas de código donde puede proponer APIs o ficheros inexistentes; requiere verificación con tests.
- Los datos de entrenamiento incluyen ciberseguridad, lo que puede producir respuestas excesivamente permisivas en ese dominio si no se aplican salvaguardas externas.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia MIT, que permite uso comercial sin restricciones adicionales según el texto de la model card; conviene verificar la licencia del checkpoint original y de la base Qwen3.5-9B antes de un despliegue en producción.
- El autor de la conversión advierte de que la calidad del modelo es enteramente atribuible a Xiaomi y Qwen; su trabajo se limita a la cuantización.
- El modelo se distribuye con fines de evaluación por parte de la comunidad (685 descargas, 0 likes en el momento de la consulta), sin garantías de soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/MiMo-V2.6-9B-MLX-8bit
- Versión bf16 del mismo autor: https://huggingface.co/divinetribe/MiMo-V2.6-9B-MLX-bf16
- Checkpoint original de Xiaomi: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Organización Xiaomi MiMo: https://huggingface.co/XiaomiMiMo
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Librería mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Proyecto Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Leaderboard Agent-12: https://nicedreamzapp.github.io/agent12/
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- SWE-bench: https://www.swebench.com/
