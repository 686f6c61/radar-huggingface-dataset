# moonbox-dev/Ministral-3-14B-Instruct-2512-GGUF

## Resumen

Ministral 3 14B Instruct 2512 GGUF es una compilación de cuantizaciones GGUF del modelo multimodal Ministral 3 14B Instruct 2512, desarrollado originalmente por Mistral AI y convertido a formato llama.cpp por el usuario moonbox-dev. El modelo base combina un transformer de lenguaje de aproximadamente 13.500 millones de parámetros con un codificador de visión Pixtral, lo que le permite procesar entradas de imagen y texto (pipeline image-text-to-text). Esta versión GGUF está pensada para inferencia en dispositivo, con soporte para Metal, CUDA, Vulkan y CPU.

La relevancia de esta ficha radica en que ofrece una ruta práctica para ejecutar un modelo multimodal de 14B en hardware de consumo, con cuantizaciones que van desde F16/BF16 (27 GB) hasta Q4_K_M (8,24 GB). El autor documenta métricas de fidelidad de cuantización (error RMS relativo frente a BF16, divergencia KL frente a Q8_0 y coincidencia del token más probable), lo que permite elegir la precisión según la memoria disponible y el margen de degradación aceptable.

El modelo es de tipo instruct, responde directamente sin modo de razonamiento explícito, y se distribuye bajo licencia Apache 2.0. La fecha de creación del repositorio es el 26 de noviembre de 2026, con 1.294 descargas registradas y sin likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (modelo de lenguaje + codificador de visión Pixtral con proyector) |
| Parametros totales | 13.506.073.600 (13,5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M (esta última marcada como experimental) |
| Idiomas soportados | no disponible (el conjunto de evaluación del autor usa 8 prompts en inglés y 4 en chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal compuesto por un modelo de lenguaje Ministral 3 de 14B y un codificador de visión Pixtral con su proyector, empaquetado en dos artefactos GGUF: el archivo del modelo de lenguaje y el archivo `mmproj` que contiene el encoder y el proyector de visión. El archivo `mmproj-ministral-3-14b-instruct-F16.gguf` (878,1 MB) es común a todas las precisiones y solo es necesario para entradas de imagen. La conversión se realizó con llama.cpp `b12621` mediante `convert_hf_to_gguf.py`, y las cuantizaciones con `llama-quantize` usando sus mezclas estándar.

Las cuantizaciones Q6_K, Q5_K_M y Q4_K_M se generaron con una importance matrix calculada con `llama-imatrix` sobre 200 fragmentos de 512 tokens de WikiText-2 train, usando el archivo Q8_0 como referencia. F16 y Q8_0 no emplean importance matrix. El autor verificó que los 585 tensores del checkpoint original aparecen con los mismos valores en el archivo BF16 y en el `mmproj`; además, aplicó una corrección de una línea al conversor de llama.cpp para incluir la fila de embedding del token [IMG_BREAK] en el `mmproj`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional en modo instruct, con respuestas directas sin modo de razonamiento (sin etiquetas think).
- Comprensión de imágenes y texto (image-text-to-text) mediante el codificador de visión Pixtral y el proyector incluidos en el archivo `mmproj`.
- Descripción y análisis de escenas visuales: el smoke test del autor describe correctamente una foto de escritorio con auriculares Sony, ratón Dell, portátil y teclado.
- Respuesta a preguntas factuales en formato chat.
- Soporte multilingüe parcial: el conjunto de evaluación del autor incluye prompts en inglés y chino, aunque no se documenta la lista completa de idiomas.
- Compatibilidad con la API `/v1/chat/completions` de `llama-server`, incluyendo partes `image_url` para imágenes.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Asistente multimodal en dispositivo: ejecutar el modelo con `llama-server` y el archivo `mmproj` para responder preguntas sobre capturas de pantalla o fotos en un portátil con GPU de consumo, usando Q4_K_M (8,24 GB) o Q5_K_M (9,62 GB) según la VRAM disponible.
- Descripción automática de imágenes en catálogos: procesar lotes de fotos de producto y generar descripciones textuales mediante la API de chat con partes `image_url`, aprovechando el codificador Pixtral incluido en el `mmproj`.
- Transcripción y análisis de documentos escaneados: enviar imágenes de páginas y solicitar extracción de texto o resumen, con la ventaja de que el modelo responde directamente sin modo de razonamiento, lo que reduce latencia.
- Chat de atención al cliente con soporte visual: gestionar conversaciones multi-turno donde el usuario adjunta imágenes (por ejemplo, capturas de error) y el modelo responde en el mismo hilo, usando la API compatible con OpenAI de `llama-server`.
- Evaluación de cuantizaciones en pipelines de CI: comparar la fidelidad de Q6_K, Q5_K_M y Q4_K_M frente a Q8_0 con las métricas de KL y coincidencia de token publicadas por el autor, para seleccionar la precisión adecuada antes de desplegar.
- Prototipado local sin conexión: desplegar el modelo en CPU o GPU integrada con llama.cpp para demos de visión y texto en entornos sin acceso a la nube, gracias a los formatos GGUF y al soporte de Metal, Vulkan y CPU.
- Investigación sobre cuantización: usar los archivos y las métricas del repositorio como referencia reproducible para estudiar el impacto de la importance matrix en modelos multimodales de 14B.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de cuantización, no benchmarks de tareas estándar (MMLU, HumanEval, GSM8K). La tabla siguiente recoge los datos disponibles:

| Precision | Tamano | Peso (error RMS rel. vs BF16) | KL vs Q8_0 | Mismo token top vs Q8_0 |
|---|---|---|---|---|
| F16 | 27,02 GB | 0,000 % (igual a BF16) | no aplica | no aplica |
| BF16 | 27,02 GB | referencia (585 tensores) | no aplica | no aplica |
| Q8_0 | 14,36 GB | 0,54 % | referencia | referencia |
| Q6_K | 11,09 GB | 1,81 % | 0,0027 | 98,8 % |
| Q5_K_M | 9,62 GB | 3,29 % | 0,0052 | 97,2 % |
| Q4_K_M | 8,24 GB | 6,26 % | 0,0160 (experimental) | 95,8 % |

El criterio de aprobación del laboratorio es KL <= 0,01 nats y coincidencia del token top >= 90 %. Q6_K y Q5_K_M lo cumplen; Q4_K_M queda marcado como experimental por su KL de 0,016. La prueba de tokens se realizó con 12 prompts cortos (8 en inglés, 4 en chino), generación greedy de hasta 64 tokens (669 en total), evaluados con teacher forcing en `llama-server` sobre CUDA (RTX 3080 Laptop, algunas capas en CPU). Q6_K sin importance matrix obtuvo KL 0,0034 frente a 0,0027 con ella.

No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamaño del archivo más el overhead de contexto y el `mmproj` (878,1 MB). Q4_K_M ronda 8,24 GB, Q5_K_M 9,62 GB, Q6_K 11,09 GB, Q8_0 14,36 GB y F16/BF16 27,02 GB.
- GPU recomendadas: RTX 3080 Laptop (usada por el autor para las pruebas de cuantización), RTX 4090, A100 y H100 para las precisiones más altas. El autor indica que el archivo BF16 no cabe en un portátil de 32 GB.
- Cabe en GPU de consumo: sí, con Q4_K_M y Q5_K_M en tarjetas de 12-16 GB; Q6_K requiere alrededor de 12 GB o más; Q8_0 y F16/BF16 quedan fuera de la mayoría de GPU de consumo.
- Opciones de despliegue: llama.cpp `b12621` o superior (`llama-server`, `llama-cli`), con soporte de Metal, CUDA, Vulkan y CPU. El repositorio incluye la etiqueta `endpoints_compatible`.
- Latencia y throughput estimados: no disponibles. El autor solo documenta que el smoke test de Q4_K_M con 20 capas en GPU respondió correctamente a una pregunta factual y describió una foto de escritorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Formato |
|---|---|---|---|---|---|
| Ministral 3 14B Instruct 2512 GGUF (esta ficha) | 13,5B | no disponible | imagen + texto | Apache 2.0 | GGUF |
| Ministral 3 14B Instruct 2512 (BF16, Mistral AI) | 13,5B | no disponible | imagen + texto | Apache 2.0 | safetensors |
| Otras cuantizaciones GGUF del mismo modelo base | 13,5B | no disponible | imagen + texto | Apache 2.0 | GGUF |

No se dispone de datos de benchmarks de tareas que permitan comparar el rendimiento frente a alternativas de la misma categoría. La comparación se limita a parámetros, modalidad, licencia y formato.

## Limitaciones y advertencias

- Q4_K_M está marcada como experimental por el propio autor: su divergencia KL (0,016) supera el umbral de 0,01 nats, por lo que no se recomienda para producción sin validación adicional.
- El archivo BF16 (27,02 GB) no se pudo ejecutar en el portátil de 32 GB usado para las pruebas, por lo que la validación de esa precisión se limita a la comparación de pesos, no a la generación.
- La prueba de fidelidad de tokens usa solo 12 prompts cortos (8 en inglés, 4 en chino) y 669 tokens, una muestra reducida que no cubre todos los idiomas ni dominios.
- No se documentan sesgos conocidos, tasas de alucinación ni limitaciones de contexto o idioma en la información disponible.
- La lista completa de idiomas soportados no está disponible; el modelo base puede tener capacidades multilingües no reflejadas en la model card de esta cuantización.
- La licencia Apache 2.0 se aplica a estos archivos como derivados del modelo original; conviene verificar los términos del modelo base de Mistral AI para uso comercial.
- El `mmproj` incluye una corrección manual del conversor de llama.cpp para el token [IMG_BREAK]; versiones anteriores a `b12621` pueden no cargar correctamente la entrada de imagen.
- No se documenta soporte de tool calling ni de agentes multi-paso, lo que limita su uso en pipelines que dependan de function calling.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/moonbox-dev/Ministral-3-14B-Instruct-2512-GGUF
- Modelo base (BF16): https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-BF16
- Modelo base (referencia): https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Paper citado en los tags: arxiv:2601.08584 (no verificado en la información disponible)
