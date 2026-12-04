# gabrielmtzcarrillo/p-e-w-gpt-oss-20b-heretic-gguf

## Resumen

GPT-OSS 20B Heretic GGUF es una conversión a formato GGUF del modelo p-e-w/gpt-oss-20b-heretic, a su vez un derivado modificado mediante la técnica "Heretic" del openai/gpt-oss-20b original. El modelo base es un transformer de 20.914.757.184 parámetros (unos 20,9 mil millones) desarrollado originalmente por OpenAI y redistribuido bajo licencia Apache 2.0. Esta versión GGUF la publica el usuario gabrielmtzcarrillo y su propósito principal es facilitar la inferencia local y el despliegue en entornos con llama.cpp y ecosistemas compatibles.

La modificación "Heretic" del modelo upstream busca reducir los rechazos y el comportamiento excesivamente cauteloso del modelo original, un fenómeno conocido como abliteration o eliminación de la dirección de rechazo en el espacio de activaciones. El resultado es un modelo conversacional que responde a peticiones que el original tendería a declinar, manteniendo la arquitectura y el conocimiento del gpt-oss-20b de OpenAI.

Este repositorio concreto aporta dos cuantizaciones: F16 (pesos en coma flotante de 16 bits) y Q4_K_M (cuantización de 4 bits con mezcla de precisión en capas seleccionadas). La conversión se realizó con llama.cpp en el commit 5f436dd. Es relevante para desarrolladores que quieran ejecutar un modelo de 20B en hardware de consumo o en servidores modestos sin renunciar al soporte de tool calling y conversación multi-turno del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de openai/gpt-oss-20b) |
| Parametros totales | 20.914.757.184 (unos 20,9 B) |
| Parametros activos | no disponible (no se indica que sea MoE en la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16 y Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del openai/gpt-oss-20b, un transformer decoder-only de aproximadamente 20,9 mil millones de parámetros. El repositorio no documenta detalles adicionales sobre la composición del dataset de entrenamiento, el número de tokens utilizados ni las etapas de alineación (RLHF, DPO u otras) del modelo original de OpenAI. Tampoco se especifican innovaciones técnicas concretas como decodificación especulativa o mecanismos de atención lineal en la información disponible.

La modificación Heretic aplicada por p-e-w consiste en una intervención sobre los pesos del modelo orientada a suprimir la dirección de rechazo aprendida durante el alineamiento, de forma análoga a las técnicas de abliteration. No se detalla en la model card el método exacto, el número de capas afectadas ni si hubo reentrenamiento posterior. La conversión a GGUF se realizó con llama.cpp (commit 5f436dd), generando los ficheros F16 y Q4_K_M; el modelo no fue reentrenado en este paso, solo reformateado y, en el caso de Q4_K_M, cuantizado.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del gpt-oss-20b de OpenAI.
- Razonamiento y resolución de problemas de complejidad media, con capacidad de seguir instrucciones detalladas.
- Generación de código y asistencia en tareas de programación, aunque no se documentan benchmarks específicos en este repositorio.
- Soporte de tool calling y function calling, presumiblemente heredado del modelo base (no confirmado explícitamente en la model card).
- Capacidad de agentes y razonamiento multi-paso, sujeta a la ventana de contexto del modelo base (no especificada aquí).
- Comportamiento menos restrictivo que el gpt-oss-20b original gracias a la modificación Heretic, con menor tasa de rechazos ante peticiones legítimas pero sensibles.
- Capacidades multilingües: no documentadas en este repositorio; dependen del modelo base.

## Casos de uso

- Asistente conversacional local: el modelo puede ejecutarse en estaciones de trabajo con GPU de consumo mediante llama.cpp u Ollama, gestionando conversaciones multi-turno sin depender de APIs externas y con la licencia Apache 2.0 permitiendo uso comercial.
- Generación de código en entornos de desarrollo: puede integrarse en editores o pipelines de CI/CD para autocompletado, revisión de parches y generación de tests, aprovechando el conocimiento del gpt-oss-20b y la cuantización Q4_K_M para reducir requisitos de VRAM.
- Prototipado de agentes con tool calling: al heredar las capacidades del modelo base, puede conectarse a herramientas externas (APIs, bases de datos, shell) en flujos de razonamiento multi-paso, con la ventaja de ejecutarse en infraestructura propia.
- Investigación sobre alineación y seguridad: la variante Heretic permite estudiar cómo cambia el comportamiento del modelo al suprimir la dirección de rechazo, comparando respuestas con el gpt-oss-20b original en experimentos controlados.
- Despliegue en entornos con requisitos de soberanía de datos: al ser un modelo local con licencia permisiva, encaja en organizaciones que no pueden enviar datos a APIs de terceros, como sanidad, legal o administración pública.
- Generación de contenido creativo y redacción asistida: la menor tasa de rechazos permite usarlo en tareas de ficción, guiones o divulgación donde el modelo original podría mostrarse excesivamente cauteloso.
- Fine-tuning posterior: los pesos en safetensors del modelo base permiten ajuste fino con LoRA o QLoRA, y la versión GGUF sirve para validación rápida del comportamiento antes de invertir en entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para F16: aproximadamente 42 GB solo para pesos (20,9 B × 2 bytes), más overhead de contexto y caché KV; requiere GPU de 48 GB o más (A6000, A100 80 GB, H100).
- VRAM estimada para Q4_K_M: aproximadamente 12-13 GB para pesos, más overhead; cabe en GPUs de 16 GB como RTX 4080, RTX 4060 Ti 16 GB o RTX 4090 (24 GB) con margen amplio.
- GPU recomendadas: RTX 4090, RTX 3090, A100 40/80 GB, H100 para F16; RTX 4070 Ti Super, RTX 4080, RTX 4090 para Q4_K_M.
- Ejecución en CPU: posible con llama.cpp usando Q4_K_M, aunque el throughput será bajo (del orden de pocos tokens por segundo en CPUs de escritorio modernas); se recomienda al menos 32 GB de RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y servidores compatibles con GGUF; el tag endpoints_compatible sugiere compatibilidad con endpoints de Hugging Face.
- Latencia y throughput: no disponibles en la información proporcionada; dependerán del hardware y de la cuantización elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| gabrielmtzcarrillo/p-e-w-gpt-oss-20b-heretic-gguf | 20,9 B | no disponible | Apache 2.0 | GGUF (F16, Q4_K_M) | Variante sin rechazos, conversión comunitaria |
| openai/gpt-oss-20b | 20,9 B | no disponible | Apache 2.0 | safetensors | Modelo original de OpenAI, con alineamiento estándar |
| p-e-w/gpt-oss-20b-heretic | 20,9 B | no disponible | Apache 2.0 | safetensors | Fuente de esta conversión, modificación Heretic |
| Mistral Small 3 (24B) | 24 B | 32k (según versión) | Apache 2.0 | safetensors, GGUF | Alternativa de tamaño similar con amplio ecosistema GGUF |

La comparativa se limita a los datos disponibles; no se dispone de resultados de benchmarks que permitan comparar rendimiento entre estas variantes.

## Limitaciones y advertencias

- La modificación Heretic elimina parcialmente los mecanismos de rechazo del modelo, lo que puede producir respuestas a peticiones que el modelo original declinaría; es responsabilidad del desplegador aplicar filtros y políticas de uso adecuadas.
- Riesgo de alucinación inherente a los modelos de lenguaje de esta escala; no se documentan evaluaciones específicas de factualidad en este repositorio.
- No se especifican los idiomas soportados ni la longitud de contexto; conviene verificar el comportamiento en castellano antes de usarlo en producción.
- La cuantización Q4_K_M introduce pérdida de precisión respecto a F16; para tareas sensibles a la calidad (código, matemáticas) se recomienda F16 o el modelo base en safetensors.
- Aunque la licencia es Apache 2.0, el repositorio incluye la política de uso del modelo original de OpenAI; es recomendable revisarla antes de un despliegue comercial.
- El modelo base no está documentado en este repositorio en cuanto a sesgos conocidos; se heredan los sesgos del gpt-oss-20b original, no evaluados aquí.
- Al ser una conversión comunitaria con un solo like y menos de mil descargas, no hay validación amplia de la comunidad sobre la calidad de la cuantización.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/gabrielmtzcarrillo/p-e-w-gpt-oss-20b-heretic-gguf
- Modelo base (Heretic): https://huggingface.co/p-e-w/gpt-oss-20b-heretic
- Modelo original de OpenAI: https://huggingface.co/openai/gpt-oss-20b
- llama.cpp (commit de conversión): https://github.com/ggml-org/llama.cpp/commit/5f436dddb440a288ee5611d7d1eca564a6aca9f4
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
