# joaonicolas/qwen3.5-test

## Resumen

qwen3.5-test es una conversión a formato GGUF de un supuesto modelo Qwen3.5 de 9B parámetros, publicada por el usuario joaonicolas en Hugging Face. El repositorio contiene únicamente los pesos cuantizados generados con la herramienta Unsloth, junto con el proyector multimodal (mmproj) necesario para el procesamiento de visión. La model card se limita a indicar los comandos de uso con llama.cpp y los ficheros disponibles, sin aportar información sobre el modelo base, su entrenamiento o sus capacidades.

El interés del repositorio es fundamentalmente práctico: ofrece los pesos en BF16, F16 y Q4_K_M, lo que permite ejecutar el modelo tanto en GPU de gama alta como en hardware de consumo mediante llama.cpp. La etiqueta vision-language-model y la presencia del fichero mmproj confirman que se trata de un modelo multimodal con entrada de imagen. Sin embargo, el autor no documenta el origen de los pesos, la licencia ni los idiomas soportados, lo que limita seriamente su uso en producción sin una verificación previa.

El nombre "qwen3.5" sugiere un modelo de la familia Qwen del laboratorio Alibaba, pero no existe confirmación oficial en la información disponible. Se trata, por tanto, de un artefacto de prueba o redistribución no oficial cuyo contenido debe validarse antes de cualquier despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta qwen3_5; presumiblemente transformer multimodal) |
| Parametros totales | 9.197.093.888 (~9,2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (mmproj), F16, Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del repositorio | 25,2 GB |
| Modalidad | texto e imagen (vision-language-model) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo. La etiqueta qwen3_5 y el nombre de los ficheros (Qwen3.5-9B) apuntan a un transformer de la familia Qwen con aproximadamente 9,2B parámetros, pero el autor no documenta la configuración de capas, el mecanismo de atención ni si emplea atención lineal u otras innovaciones. Tampoco se detalla el proceso de entrenamiento: no hay datos sobre número de tokens, composición del dataset, RLHF, DPO ni fases de alineación.

La única información técnica verificable es el proceso de conversión a GGUF mediante Unsloth y la inclusión de un proyector multimodal (mmproj) en BF16, que permite el procesamiento de imágenes a través de llama-mtmd-cli. No se especifica qué codificador visual se utiliza ni cómo se fusionan las representaciones de imagen y texto. Cualquier afirmación sobre el entrenamiento sería especulativa.

## Capacidades

- Generación de texto conversacional, según la etiqueta "conversational" del repositorio.
- Procesamiento de imágenes: la etiqueta vision-language-model y el fichero mmproj indican soporte de entrada multimodal, ejecutable con llama-mtmd-cli.
- Compatibilidad con llama.cpp y llama-cpp, incluyendo el flag --jinja para el motor de plantillas de chat.
- Compatibilidad declarada con endpoints (etiqueta endpoints_compatible), lo que sugiere integración con servidores compatibles con la API de llama.cpp.
- Capacidades de razonamiento, código, matemáticas, tool calling o agentes: no disponibles en la información proporcionada.

## Casos de uso

- Inferencia local en hardware de consumo: el fichero Q4_K_M permite ejecutar un modelo de ~9,2B en GPU con 8-12 GB de VRAM mediante llama.cpp, útil para prototipos y pruebas offline.
- Análisis de imágenes en local: con el fichero mmproj y llama-mtmd-cli se pueden procesar imágenes junto a texto sin depender de servicios en la nube, por ejemplo para descripción de capturas o extracción de información visual.
- Evaluación comparativa de cuantizaciones: al ofrecer F16 y Q4_K_M del mismo modelo, sirve para medir la pérdida de calidad entre precisión completa y cuantización de 4 bits.
- Integración en pipelines de llama.cpp: el flag --jinja y la compatibilidad con endpoints permiten montar un servidor local compatible con la API de chat para pruebas de integración.
- Investigación sobre modelos multimodales: útil para estudiar el comportamiento de un VLM de ~9B en tareas de visión y lenguaje con recursos limitados.
- Base para fine-tuning o destilación: los pesos F16 pueden servir como punto de partida para experimentos de ajuste, siempre que se aclare la licencia del modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para Q4_K_M: aproximadamente 5,5-6,5 GB para los pesos, más overhead de contexto y del proyector visual; en la práctica, 8-10 GB de VRAM.
- VRAM estimada para F16: aproximadamente 18-19 GB solo para pesos, más KV cache; requiere GPU de 24 GB o más.
- GPU recomendadas: RTX 4090 (24 GB) para F16; RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4070 para Q4_K_M. Para despliegue en servidor, A100 o H100 si se busca alta concurrencia.
- Cabe en GPU de consumo: sí, con la cuantización Q4_K_M en tarjetas de 8-12 GB.
- Opciones de despliegue: llama.cpp (llama-cli, llama-mtmd-cli, llama-server), Ollama si se importa el GGUF, y cualquier frontend compatible con GGUF.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3.5-test (este repo) | ~9,2B | no disponible | texto + imagen | no disponible | GGUF en HF |
| Qwen2.5-VL-7B | ~7-8B | 32k (ampliable) | texto + imagen | Apache 2.0 (según versión) | oficial en HF |
| Llama 3.2 11B Vision | ~11B | 128k | texto + imagen | Llama Community License | oficial en HF |
| Gemma 3 12B | ~12B | 128k | texto + imagen | Gemma Terms | oficial en HF |

La comparativa es orientativa: no se dispone de datos de rendimiento del modelo evaluado, por lo que solo se comparan parámetros, modalidad y licencia. Los modelos oficiales citados cuentan con documentación completa y licencias claras, a diferencia de este repositorio.

## Limitaciones y advertencias

- Origen no verificado: el repositorio no documenta el modelo base ni el proceso de conversión más allá de la mención a Unsloth; no hay garantía de que los pesos correspondan a un Qwen3.5 oficial.
- Licencia no disponible: sin licencia declarada no es posible determinar si el uso comercial está permitido; se debe contactar con el autor o consultar la licencia del modelo original antes de usarlo en producción.
- Idiomas no documentados: no se puede confirmar el soporte multilingüe ni la calidad en castellano.
- Contexto desconocido: no se indica la longitud de ventana, lo que impide planificar casos de uso con documentos largos.
- Riesgo de alucinación: no hay información sobre alineación (RLHF/DPO) que permita estimar la fiabilidad de las respuestas.
- Cero descargas y likes: el repositorio no tiene validación por parte de la comunidad, lo que aumenta el riesgo de artefactos defectuosos o pesos corruptos.
- Fecha de creación futura (2026-12-09): la marca temporal del repositorio es anómala, lo que refuerza la necesidad de tratar el contenido con cautela.
- Sin benchmarks: no hay evidencia publicada de calidad en tareas de texto, código, matemáticas o visión.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/joaonicolas/qwen3.5-test
- Unsloth (herramienta de conversión): https://github.com/unslothai/unsloth
- llama.cpp (runtime GGUF): https://github.com/ggml-org/llama.cpp
