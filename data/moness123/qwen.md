# moness123/qwen

## Resumen

`moness123/qwen` es una conversión a formato GGUF de un modelo de la familia Qwen 3.5, concretamente una variante de aproximadamente 0,8 mil millones de parámetros (772.845.888 según los pesos safetensors). El repositorio lo publica el usuario `moness123` y emplea la herramienta Unsloth para realizar la conversión desde los pesos originales a GGUF, el formato estándar de llama.cpp. Por los tags de la model card (vision-language-model, llama-mtmd-cli) se trata de un modelo multimodal que combina un decodificador de lenguaje con un proyector visual (mmproj).

El interés práctico de esta ficha es limitado: el repositorio tiene cero descargas y cero likes en el momento de la consulta, no declara licencia ni idiomas, y la model card se limita a indicar los ficheros disponibles y los comandos de uso. No se aportan datos sobre arquitectura interna, datos de entrenamiento, benchmarks ni restricciones de uso. Cualquier despliegue en producción debería partir de la ficha oficial del modelo base Qwen 3.5 de 0,8B publicada por su autor original, no de esta conversión.

Aun así, el tamaño (menos de 1 GB en cuantización Q4_K_M) y el soporte de llama.cpp lo convierten en un candidato razonable para pruebas locales en hardware modesto, siempre que se verifiquen por separado la licencia y la procedencia de los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de lenguaje con proyector visual, familia Qwen 3.5; detalles internos no publicados en el repo) |
| Parametros totales | 772.845.888 (según safetensors) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16 (proyector mmproj) y Q4_K_M (pesos del LLM) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp); también safetensors en el repo original referenciado |
| Tamano del repo | 0,8 GB |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna más allá de lo que sugieren los tags: se trata de un modelo de la familia Qwen 3.5 con capacidad de visión, empaquetado con un fichero `mmproj` que contiene el proyector multimodal necesario para `llama-mtmd-cli`. El decodificador de lenguaje tiene aproximadamente 0,77 mil millones de parámetros; el proyector visual añade un pequeño número adicional de parámetros no desglosado en la información disponible.

Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO o ajuste por preferencias. La conversión a GGUF se realizó con Unsloth, que genera los ficheros cuantizados y el proyector en formato compatible con llama.cpp. Cualquier detalle sobre innovaciones técnicas (atención lineal, decodificación especulativa, modo thinking) debe consultarse en la ficha oficial de Qwen 3.5, no en este repositorio.

## Capacidades

- Generación de texto conversacional en formato chat (tag `conversational`).
- Procesamiento de imágenes: el tag `vision-language-model` y el fichero `mmproj` indican soporte multimodal entrada de imagen más texto.
- Compatibilidad con el tokenizador Jinja de llama.cpp (`--jinja`), lo que habilita plantillas de chat y, potencialmente, tool calling si la plantilla del modelo base lo define.
- Ejecución local mediante `llama-cli` (texto) y `llama-mtmd-cli` (multimodal).
- Capacidades multilingües: no disponibles en la información del repositorio.
- Modo thinking, agentes o multi-step reasoning: no documentados en este repositorio.

## Casos de uso

- Prototipado local de asistentes conversacionales: con 0,8B parámetros y Q4_K_M el modelo cabe en menos de 1 GB de disco y puede ejecutarse en CPU, lo que permite iterar plantillas de chat sin infraestructura GPU.
- Pruebas de pipelines multimodales en llama.cpp: el fichero `mmproj` permite validar flujos de imagen más texto con `llama-mtmd-cli` antes de migrar a un modelo mayor.
- Evaluación de la familia Qwen 3.5 a pequeña escala: útil para comparar calidad frente a modelos de 1-3B en tareas de clasificación o extracción de entidades.
- Integración en aplicaciones de escritorio o edge: el tamaño reducido permite embeberlo en herramientas de línea de comandos o plugins sin depender de la nube.
- Generación de respuestas cortas en asistentes de documentación: adecuado para resúmenes de fragmentos y preguntas frecuentes donde la latencia importa más que la profundidad.
- Base para fine-tuning ligero: al ser un modelo pequeño y con pesos safetensors accesibles, sirve como punto de partida para ajustes con LoRA en tareas específicas (siempre que la licencia del modelo base lo permita).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,5-0,6 GB para Q4_K_M y en torno a 1,6 GB para F16 (solo pesos, sin overhead de contexto).
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM; tarjetas consumer como RTX 3050, RTX 4060 o superiores son suficientes. También funciona en CPU.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU moderna e incluso en iGPU con memoria unificada.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-mtmd-cli`), Ollama (importando el GGUF), y servidores compatibles con la API de llama.cpp (`llama-server`). vLLM y TGI no están soportados de forma nativa para GGUF multimodal en este formato.
- Latencia y throughput: no disponibles; con 0,8B parámetros se espera decodificación de decenas de tokens por segundo en CPU moderna y cientos en GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| moness123/qwen (esta ficha) | 0,77B | no disponible | Sí (mmproj) | no disponible | GGUF en HF |
| Qwen 2.5 VL 3B | 3B | 32K (según ficha oficial) | Sí | Apache 2.0 (según versión) | HF oficial |
| SmolVLM-500M | 0,5B | 8K aprox. | Sí | Apache 2.0 | HF oficial |
| Llama 3.2 1B | 1,2B | 128K | No | Llama Community License | HF oficial |

La comparación es orientativa: los datos de los modelos alternativos provienen de sus fichas oficiales y no de este repositorio. La falta de licencia declarada en `moness123/qwen` impide confirmar si su uso comercial es viable, a diferencia de las alternativas con licencia explícita.

## Limitaciones y advertencias

- Licencia no declarada: no es posible determinar si el uso comercial está permitido; hay que consultar la licencia del modelo base Qwen 3.5 original.
- Repositorio sin tracción: cero descargas y cero likes, sin verificación comunitaria de la calidad de la conversión.
- Model card mínima: no se documentan arquitectura, datos de entrenamiento, idiomas ni benchmarks, lo que dificulta evaluar su idoneidad.
- Riesgo de alucinación: esperable en modelos de 0,8B, especialmente en tareas de razonamiento largo o matemáticas.
- Contexto desconocido: no se puede planificar su uso en conversaciones de contexto largo sin verificar la ventana real del modelo base.
- Sesgos: no documentados; los modelos pequeños de la familia Qwen suelen reflejar sesgos de los datasets web de entrenamiento.
- Multimodalidad no verificada: el fichero `mmproj` existe, pero no hay ejemplos de salida ni pruebas de calidad de la comprensión de imágenes.
- Fecha de creación futura (2026-12-08): conviene verificar que el repositorio es auténtico y no una réplica o conversión no oficial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/moness123/qwen
- Unsloth (herramienta de conversión): https://github.com/unslothai/unsloth
- llama.cpp (runtime): https://github.com/ggml-org/llama.cpp
