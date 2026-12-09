# mradermacher/urdu-english-qwen2.5-0.5b-sft-GGUF

## Resumen

El modelo `mradermacher/urdu-english-qwen2.5-0.5b-sft-GGUF` es una colección de cuantizaciones GGUF estáticas del modelo `arehmanshahliani/urdu-english-qwen2.5-0.5b-sft`, un ajuste fino supervisado (SFT) bilingüe urdu-inglés construido sobre la base de Qwen2.5 de 0,5 mil millones de parámetros. Lo publica mradermacher, un conocido cuantizador de la comunidad de Hugging Face, con el objetivo de facilitar el despliegue local del modelo en hardware modesto mediante formatos de bajo peso como Q4_K_M o IQ4_XS.

El modelo base es un ajuste fino con LoRA fusionado (lora-merged) y formato de chat ChatML, entrenado por arehmanshahliani para tareas conversacionales en urdu e inglés. Con 494 millones de parámetros reales (según los safetensors), se trata de un modelo muy pequeño, pensado para entornos con recursos limitados, inferencia en CPU o GPUs de consumo, y prototipado rápido de asistentes bilingües.

La relevancia de esta ficha radica en que documenta una de las pocas alternativas ligeras y de licencia Apache 2.0 para el procesamiento de urdu junto con inglés, un par de idiomas con escasa cobertura en modelos abiertos de pequeño tamaño. No obstante, la información pública sobre el entrenamiento, los datos y los benchmarks del modelo base es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2) |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | urdu (ur), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura Qwen2, un transformer decoder-only con atención causal estándar, del que no se detallan en la información disponible el número de capas, dimensiones ocultas ni número de cabezas de atención. El ajuste fino se realizó mediante SFT (supervised fine-tuning) con LoRA fusionado posteriormente en los pesos, y emplea la plantilla de chat ChatML para las conversaciones. No se especifican en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La contribución de este repositorio es exclusivamente la cuantización estática a GGUF mediante la herramienta de mradermacher, que genera variantes desde Q2_K (0,4 GB) hasta f16 (1,1 GB). El autor indica que las cuantizaciones ponderadas con imatrix no están disponibles por el momento y que podrían solicitarse mediante una discusión comunitaria. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional bilingüe en urdu e inglés.
- Conversación multi-turno mediante plantilla ChatML.
- Comprensión y generación en urdu, un idioma con poca representación en modelos abiertos pequeños.
- Traducción y alternancia de código (code-switching) entre urdu e inglés, inferida del propósito del ajuste.
- Inferencia local en CPU y GPU de consumo gracias a las cuantizaciones GGUF.
- Compatibilidad con endpoints y librerías que aceptan GGUF (llama.cpp, Ollama, entre otras).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente conversacional en urdu para atención al cliente: el modelo puede gestionar diálogos multi-turno en urdu e inglés con una huella de memoria mínima (0,5 GB en Q4_K_M), adecuado para desplegar en servidores modestos o en el borde.
- Traducción urdu-inglés en pipelines de preprocesamiento: útil para normalizar texto urdu a inglés antes de pasarlo a modelos mayores, reduciendo costes en sistemas de documentación o moderación de contenido.
- Prototipado rápido de chatbots bilingües: al caber en cualquier GPU de consumo e incluso en CPU, permite iterar sobre prompts y plantillas ChatML sin infraestructura dedicada.
- Educación y aprendizaje de idiomas: generación de ejercicios, correcciones o explicaciones sencillas en urdu e inglés para aplicaciones educativas de bajo coste.
- Procesamiento de texto en entornos con restricciones de privacidad: al ejecutarse localmente en GGUF, permite tratar contenido en urdu sin enviar datos a servicios en la nube.
- Investigación sobre modelos multilingües pequeños: sirve como línea base para estudiar el rendimiento de modelos de 0,5B en idiomas de bajos recursos y para comparar técnicas de ajuste fino.
- Generación de respuestas en asistentes de voz para urdu: integrable en pipelines de ASR + LLM + TTS en dispositivos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en Q4_K_M, 0,6 GB en Q8_0 y 1,1 GB en f16 (tamaños de archivo; la VRAM real depende de la longitud de contexto y del backend).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en GTX 1050 Ti, RTX 3050, RTX 4060, e incluso en GPUs integradas modernas.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo de los últimos años y en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, servidores compatibles con GGUF (por ejemplo, llama-cpp-python); el modelo base es compatible con transformers.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño (0,5B) se espera una latencia baja en CPU y muy baja en GPU, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| urdu-english-qwen2.5-0.5b-sft-GGUF (este) | 494 M | no disponible | ur, en | Apache 2.0 | GGUF |
| Qwen2.5-0.5B-Instruct | 494 M | 32 768 tokens (según documentación pública de Qwen) | multilingüe (incluye en, pero no urdu específico) | Apache 2.0 | safetensors, GGUF |
| Qwen2.5-1.5B-Instruct | 1,5 B | 32 768 tokens | multilingüe | Apache 2.0 | safetensors, GGUF |
| SmolLM2-360M-Instruct | 360 M | 8 192 tokens | principalmente inglés | Apache 2.0 | safetensors, GGUF |

La comparativa se basa en características públicas de los modelos alternativos; no se dispone de datos de rendimiento comparativo para el modelo urdu-inglés.

## Limitaciones y advertencias

- El tamaño de 0,5B implica una capacidad de razonamiento y conocimiento limitada; es propenso a errores en tareas complejas y a alucinaciones, especialmente en temas factuales.
- La información sobre el dataset de entrenamiento es inexistente, por lo que no se pueden evaluar sesgos específicos; cabe esperar sesgos presentes en los datos web y en el modelo base Qwen2.5.
- Cobertura limitada a urdu e inglés; no se garantiza un comportamiento correcto en otros idiomas.
- La longitud de contexto no está documentada; no se debe asumir la ventana de 32K de Qwen2.5 sin verificación.
- No se documenta soporte de tool calling ni de agentes, por lo que no es adecuado para flujos que requieran function calling fiable.
- Aunque la licencia es Apache 2.0 (permite uso comercial), el modelo base y los datos de ajuste podrían imponer condiciones adicionales no documentadas; conviene revisar el repositorio original.
- Las cuantizaciones de muy baja precisión (Q2_K, Q3_K_S) degradan la calidad; para producción se recomienda Q4_K_M o superior.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica falta de validación por parte de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/urdu-english-qwen2.5-0.5b-sft-GGUF
- Modelo base: https://huggingface.co/arehmanshahliani/urdu-english-qwen2.5-0.5b-sft
- Página de descargas del cuantizador: https://hf.tst.eu/model#urdu-english-qwen2.5-0.5b-sft-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Guía sobre tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
