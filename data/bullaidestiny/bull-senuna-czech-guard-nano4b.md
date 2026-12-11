# BullAIDestiny/bull-senuna-czech-guard-nano4b

## Resumen

Bull-senuna-czech-guard-nano4b es un modelo de lenguaje afinado para tareas de moderación de contenido y guardrail (barrera de seguridad) en checo y eslovaco. Lo publica el usuario BullAIDestiny en Hugging Face y parte del modelo base NVIDIA Nemotron-3 Nano 4B en precisión BF16, desarrollado por NVIDIA. El objetivo es claro: disponer de un clasificador generativo especializado en filtrar contenido dañino en dos idiomas eslavos occidentales que suelen estar infrarepresentados en los modelos de seguridad genéricos, que dominan sobre todo el inglés.

El modelo tiene 3.973.556.832 parámetros (aproximadamente 4.000 millones) y emplea la arquitectura Nemotron-H, una familia híbrida de NVIDIA que combina capas transformer con mecanismos de estado recurrente (SSM/Mamba) para reducir el coste de atención en contextos largos. Se distribuye en formato safetensors con código propio (`custom_code`), lo que implica que requiere confiar en la implementación incluida en el repositorio para cargarlo con transformers.

Su relevancia radica en dos factores. Primero, cubre un hueco práctico: desplegar guardrails locales en checo y eslovaco sin depender de APIs externas ni de modelos multilingües de gran tamaño. Segundo, el acceso está restringido (gated), de modo que el usuario debe aceptar las condiciones de la licencia NVIDIA Nemotron Open Model License antes de descargarlo, algo relevante para entornos corporativos que necesitan revisar términos de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron-H (híbrida transformer + estado recurrente), según tag `nemotron_h` |
| Parametros totales | 3.973.556.832 (≈4B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors BF16, 8.0 GB) |
| Idiomas soportados | checo (cs), eslovaco (sk) |
| Licencia | NVIDIA Nemotron Open Model License (acceso gated) |
| Formato de pesos | safetensors (transformers, `custom_code`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Nemotron-H del base NVIDIA Nemotron-3 Nano 4B, una familia que NVIDIA diseña para combinar bloques transformer con capas de estado recurrente (estilo Mamba/SSM). Esta mezcla busca reducir el coste computacional de la atención cuadrática en secuencias largas manteniendo la calidad de generación de un transformer convencional. El tag `custom_code` indica que la carga requiere el código de modelado incluido en el repositorio, no una clase estándar de transformers.

No se dispone de información sobre el proceso de afinado: no consta el volumen de datos de entrenamiento, la composición del dataset de moderación, ni si se aplicaron técnicas de RLHF, DPO o ajuste supervisado específico. Tampoco se documentan innovaciones de decodificación (especulativa, atención lineal adicional) más allá de las propias del base. El nombre del modelo sugiere un ajuste orientado a "guard" (guardrail) sobre el base, pero la model card no detalla la metodología, de modo que estos datos deben considerarse no disponibles.

## Capacidades

- Generación de texto conversacional en checo y eslovaco.
- Clasificación y filtrado de contenido dañino (guardrail, content moderation) según los tags del repositorio.
- Tareas de seguridad: detección de contenido inapropiado, tóxico o inseguro en los dos idiomas soportados.
- Soporte de conversación multi-turno (tag `conversational`).
- Compatible con endpoints de Hugging Face (tag `endpoints_compatible`).
- Capacidades de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Moderación de comentarios en foros y redes checas o eslovacas: el modelo puede clasificar mensajes entrantes como seguros o inseguros antes de publicarlos, aprovechando su ajuste específico para estos idiomas en lugar de un modelo multilingüe genérico.
- Filtrado de contenido en plataformas de atención al cliente: integrar el modelo como barrera previa a un chatbot para descartar entradas abusivas o intentos de manipulación en checo y eslovaco.
- Guardrail local en pipelines RAG: colocar el modelo como verificador de las respuestas generadas por otro LLM antes de mostrarlas al usuario, reduciendo el riesgo de salidas dañinas sin enviar datos a terceros.
- Cumplimiento normativo en la UE: desplegar un clasificador de seguridad on-premise que ayude a cumplir requisitos de moderación de contenido (DSA, políticas internas) sin depender de APIs externas.
- Moderación de comunidades de videojuegos o Discord: procesar mensajes de chat en tiempo real en checo y eslovaco con un modelo de 4B que puede ejecutarse en hardware moderado.
- Etiquetado de datasets de seguridad: usar el modelo para preetiquetar grandes corpus checos y eslovacos con categorías de riesgo, acelerando la creación de datasets de entrenamiento para otros clasificadores.
- Filtrado en herramientas de productividad internas: bloquear prompts que intenten extraer información sensible o generar contenido prohibido en asistentes corporativos desplegados en empresas de la República Checa o Eslovaquia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8 GB solo para pesos (3.97B × 2 bytes), más overhead de activaciones y caché KV; en la práctica, entre 9 y 12 GB según longitud de contexto.
- Cuantización a 8 bits: alrededor de 4-5 GB de VRAM; a 4 bits, alrededor de 2,5-3 GB (estimación teórica, no confirmada por el autor).
- GPU recomendadas: A100 40/80 GB, H100 para despliegues de alto throughput; L40S o A10G para producción a escala media.
- GPU de consumo: cabe en RTX 4090 (24 GB) y RTX 3090 (24 GB) en BF16; en RTX 4080 (16 GB) o RTX 4070 Ti (12 GB) es ajustado en BF16 pero viable con cuantización.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requerido por `custom_code`); compatibilidad con vLLM, llama.cpp u Ollama no confirmada en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas foco | Licencia | Acceso |
|---|---|---|---|---|---|
| Bull-senuna-czech-guard-nano4b | ≈4B | no disponible | cs, sk | NVIDIA Nemotron Open Model License | Gated |
| NVIDIA Nemotron-3 Nano 4B (base) | ≈4B | no disponible | multilingüe (no detallado) | NVIDIA Nemotron Open Model License | Público |
| Llama Guard 3 (8B) | 8B | 128k (según ficha oficial) | multilingüe (8 idiomas, sin cs/sk específico) | Llama 3 Community License | Gated |
| ShieldGemma (2B/9B) | 2B / 9B | 8k | inglés principalmente | Gemma Terms | Público |

La comparativa se basa en características públicas de los modelos alternativos; no se dispone de datos de rendimiento comparativo del modelo evaluado frente a ellos.

## Limitaciones y advertencias

- Modelo afinado de forma privada: no hay documentación pública sobre el dataset de entrenamiento, lo que impide evaluar sesgos o cobertura de categorías de riesgo.
- Riesgo de alucinación inherente a un modelo generativo de 4B; en tareas de clasificación puede producir etiquetas inconsistentes si no se restringe la salida.
- Cobertura lingüística limitada a checo y eslovaco; su uso en otros idiomas no está garantizado y probablemente degrade.
- Licencia NVIDIA Nemotron Open Model License: revisar condiciones antes de uso comercial; el acceso es gated y requiere aceptar los términos en Hugging Face.
- Requiere `trust_remote_code=True` por el `custom_code`, lo que implica ejecutar código del autor del repositorio; auditar antes de desplegar en producción.
- Sin benchmarks publicados: no se puede verificar su eficacia frente a alternativas establecidas como Llama Guard o ShieldGemma.
- Repositorio con 33 descargas y 0 likes: ecosistema mínimo, sin validación comunitaria ni mantenimiento demostrado.
- Fecha de creación futura en los metadatos (2026-12-08): verificar la integridad y procedencia del repositorio antes de confiar en él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BullAIDestiny/bull-senuna-czech-guard-nano4b
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- Licencia NVIDIA Nemotron Open Model License: no disponible enlace directo en la información proporcionada
- Paper o blog del modelo: no disponible
- Repositorio de código o demo: no disponible
