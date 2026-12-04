# moonbox-dev/Ministral-3-3B-Instruct-2512-GGUF

## Resumen

Ministral 3 3B Instruct 2512 GGUF es una compilación en formato GGUF del modelo multimodal Ministral 3 3B Instruct 2512, desarrollado originalmente por Mistral AI y cuantizado por el usuario moonbox-dev para su uso con llama.cpp en hardware de consumo. El modelo base combina un decodificador de lenguaje de aproximadamente 3.430 millones de parámetros con el codificador visual Pixtral, lo que le permite procesar entradas de imagen y texto (pipeline image-text-to-text) y generar respuestas conversacionales.

La relevancia de esta ficha radica en que ofrece una vía práctica para ejecutar un modelo multimodal de Mistral en GPU de gama media y en CPU, con precisiones que van desde F16 hasta Q4_K_M. El repositorio incluye un archivo `mmproj` separado que contiene el codificador de visión, compartido por todas las precisiones, lo que simplifica el despliegue de la capacidad de imagen.

El modelo está pensado para inferencia en dispositivo (on-device) con soporte para Metal, CUDA, Vulkan y CPU, y se distribuye bajo licencia Apache 2.0. No es un modelo de razonamiento con modo thinking: responde directamente como modelo instruct.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (decodificador de lenguaje + codificador visual Pixtral con proyector) |
| Parametros totales | 3.429.006.336 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F16, BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M (esta ultima marcada como experimental) |
| Idiomas soportados | No disponible (los prompts de evaluacion incluyen ingles y chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con archivo `mmproj` separado para el codificador visual) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal que empareja un modelo de lenguaje Ministral 3 3B con un codificador de visión Pixtral y su proyector, lo que habilita la entrada de imágenes junto con texto. La compilación GGUF separa el decodificador de lenguaje (archivo principal) del codificador visual y su proyector (archivo `mmproj-ministral-3-3b-instruct-F16.gguf`, 840,3 MB), que es común a todas las precisiones y solo se necesita para entrada de imagen.

La cuantizacion se realizó a partir del checkpoint BF16 en la revisión `b6d637bef2` con llama.cpp `b12621`. Las precisiones Q6_K, Q5_K_M y Q4_K_M se generaron con importance matrix calculada sobre 200 x 512 tokens de WikiText-2 train con el archivo Q8_0. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada. La model card indica que el modelo responde directamente, sin modo thinking.

## Capacidades

- Generación de texto conversacional en modo instruct, sin modo thinking.
- Comprensión de imágenes (image-text-to-text) mediante el codificador Pixtral y el archivo `mmproj`.
- Conversaciones multi-turno a través de la API compatible con `/v1/chat/completions` de llama.cpp.
- Entrada de imágenes mediante partes `image_url` en la petición de chat.
- Soporte de despliegue en Metal, CUDA, Vulkan y CPU a través de llama.cpp.
- Capacidades multilingües: no disponibles de forma explícita; los prompts de evaluación incluyen inglés y chino.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional en dispositivo: el modelo puede gestionar diálogos multi-turno en local con llama.cpp, lo que es adecuado para aplicaciones de privacidad donde los datos no deben salir del dispositivo.
- Descripción y análisis de imágenes: usando el archivo `mmproj` y partes `image_url`, el modelo puede describir fotos o extraer información de imágenes en flujos de accesibilidad o catalogación.
- Prototipado rápido de aplicaciones multimodales: al ser un GGUF de 2-3 GB en cuantizaciones Q5/Q6, permite iterar en portátiles con GPU de gama media sin infraestructura en la nube.
- Despliegue en CPU o GPU integrada: las cuantizaciones Q4_K_M y Q5_K_M caben en memoria de sistemas sin GPU dedicada, lo que habilita asistentes locales en equipos modestos.
- Evaluación de cuantizaciones en pipelines de investigación: el repositorio incluye métricas de divergencia KL y coincidencia de token top, útil para estudiar el impacto de la cuantización en modelos multimodales.
- Chat con soporte de imagen en servidores locales: mediante `llama-server` se puede exponer un endpoint compatible con la API de OpenAI para integrarlo en aplicaciones existentes.
- Filtrado y moderación de contenido visual en local: el modelo puede procesar imágenes y texto en una sola pasada para tareas de clasificación o descripción en entornos con requisitos de soberanía de datos.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad de cuantización respecto al archivo BF16, no benchmarks de tareas estándar (MMLU, HumanEval, GSM8K, etc.).

| Precision | Tamano | Peso respecto a BF16 | KL chat | Coincidencia token top |
|---|---|---|---|---|
| F16 | 6,87 GB | 0 % (iguales) | 0,00001 | 99,8 % |
| BF16 | 6,87 GB | referencia | — | — |
| Q8_0 | 3,65 GB | 0,54 % | 0,0009 | 98,7 % |
| Q6_K | 2,82 GB | 1,78 % | 0,0036 | 97,5 % |
| Q5_K_M | 2,47 GB | 3,15 % | 0,0099 | 95,8 % |
| Q4_K_M | 2,15 GB | 5,88 % | 0,0332 (experimental) | 94,8 % |

El criterio de aprobación del laboratorio es KL <= 0,01 nats y coincidencia de token top >= 90 %. F16, Q8_0, Q6_K y Q5_K_M lo cumplen; Q4_K_M se marca como experimental por superar el umbral de KL.

No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 7 GB para F16/BF16, 4 GB para Q8_0, 3 GB para Q6_K, 2,5-3 GB para Q5_K_M y 2,2-2,5 GB para Q4_K_M, incluyendo el `mmproj` de 840 MB si se usa entrada de imagen.
- GPU recomendadas: RTX 3080 Laptop fue usada para la evaluación; cualquier GPU con 4-8 GB de VRAM es suficiente según la cuantización.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más de VRAM para cuantizaciones Q4/Q5/Q6; F16 requiere unos 8 GB.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`), con soporte Metal, CUDA, Vulkan y CPU. Requiere llama.cpp `b12621` o superior.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato |
|---|---|---|---|---|---|
| Ministral 3 3B Instruct 2512 GGUF (esta ficha) | 3,43 B | No disponible | Sí (vision) | Apache 2.0 | GGUF |
| Ministral 3 3B Instruct 2512 (BF16 original) | 3,43 B | No disponible | Sí (vision) | Apache 2.0 | safetensors |
| Alternativas de ~3B multimodales | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos con otros modelos en la información proporcionada.

## Limitaciones y advertencias

- Q4_K_M está marcada como experimental: su divergencia KL (0,0332) supera el umbral de 0,01 nats del laboratorio, por lo que puede degradar la calidad en producción.
- El modelo no tiene modo thinking ni razonamiento extendido; responde directamente, lo que limita tareas que requieran cadena de pensamiento explícita.
- La longitud de contexto no está documentada en la información disponible.
- Los idiomas soportados no están documentados; la evaluación solo cubre inglés y chino.
- Riesgo de alucinación inherente a modelos de 3B parámetros; no se han publicado evaluaciones de sesgo o robustez.
- La licencia Apache 2.0 permite uso comercial, pero los archivos son derivados del modelo original y heredan su licencia; conviene revisar la model card original de Mistral AI.
- El archivo `mmproj` es necesario para entrada de imagen y debe descargarse por separado; sin él, el modelo solo procesa texto.
- Requiere llama.cpp `b12621` o superior; versiones anteriores pueden no cargar correctamente el `mmproj` por un problema en el conversor.
- No se han publicado datos de throughput ni latencia, por lo que el rendimiento en producción debe medirse en el hardware objetivo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/moonbox-dev/Ministral-3-3B-Instruct-2512-GGUF
- Modelo base (BF16): https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512-BF16
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Paper referenciado (arXiv:2601.08584): https://arxiv.org/abs/2601.08584
