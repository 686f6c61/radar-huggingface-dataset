# jubair239/Index-Nailong-2B-V15-relora-v1-gguf

## Resumen

Index-Nailong-2B-V15-relora-v1-gguf es una conversión a formato GGUF de un modelo de lenguaje y visión de aproximadamente 1.880 millones de parámetros, publicada por el usuario jubair239 en Hugging Face. El repositorio deriva de un modelo base de la familia Qwen 3.5 (según la etiqueta `qwen3_5`) afinado mediante LoRA y posteriormente convertido con Unsloth para su uso en llama.cpp. La variante "relora" sugiere una fusión de adaptadores LoRA sobre el modelo base, aunque la model card no detalla el procedimiento exacto.

El paquete incluye pesos en cuantizaciones F16, Q8_0 y Q4_K_M, además de un proyector multimodal (`mmproj`) en BF16, lo que confirma su naturaleza vision-language. Su relevancia práctica radica en que ofrece una alternativa compacta (por debajo de 2B parámetros activos) ejecutable en hardware de consumo mediante llama.cpp y con soporte de entrada de imágenes.

La información pública disponible es muy limitada: el repositorio no declara licencia, idiomas, pipeline ni datos de entrenamiento, y se publicó en diciembre de 2026 con cero descargas y cero "likes", lo que indica un modelo experimental o de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de la familia Qwen 3.5 (etiqueta `qwen3_5`); variante vision-language con proyector multimodal |
| Parametros totales | 1.881.825.088 (~1,88 B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (solo proyector `mmproj`), F16, Q8_0, Q4_K_M |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna más allá de las etiquetas `qwen3_5` y `vision-language-model`. Por la nomenclatura y el tamaño de parámetros, se trata de un transformer decoder-only denso de aproximadamente 1,88B parámetros, acompañado de un codificador visual y un proyector multimodal (`mmproj`) que permite alimentar imágenes junto con texto.

El proceso de obtención incluye un ajuste fino mediante LoRA (denominado "relora" en el nombre del repositorio) y una conversión a GGUF realizada con Unsloth. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre posibles innovaciones técnicas como decodificación especulativa o atención lineal. Tampoco se detalla qué modelo base concreto de Qwen 3.5 se utilizó.

## Capacidades

- Generación de texto conversacional en formato chat, con soporte de plantilla Jinja (`--jinja`).
- Comprensión de imágenes (vision-language) mediante el proyector `mmproj`, ejecutable con `llama-mtmd-cli`.
- Conversaciones multi-turno (etiqueta `conversational`).
- Compatible con la API de endpoints (etiqueta `endpoints_compatible`).
- Razonamiento, código y matemáticas: presumibles por su base Qwen, pero no documentados en la información disponible.
- Tool calling / function calling: no documentado.
- Capacidades de agentes y razonamiento multi-paso: no documentadas.
- Capacidades multilingües: no documentadas.

## Casos de uso

- **Asistente visual local en escritorio**: el modelo puede analizar capturas de pantalla o fotografías junto con preguntas en texto usando `llama-mtmd-cli`; su tamaño de ~1,88B permite ejecutarlo en portátiles con GPU de consumo.
- **Chatbot conversacional embebido**: gracias a su formato GGUF y a la compatibilidad con llama.cpp, puede integrarse en aplicaciones de escritorio o móviles como motor de conversación multi-turno sin depender de la nube.
- **Prototipado rápido de pipelines multimodales**: investigadores pueden validar ideas de visión-lenguaje con un modelo ligero antes de escalar a modelos mayores, usando las cuantizaciones Q4_K_M (menor huella) o Q8_0 (mayor fidelidad).
- **Clasificación y descripción de imágenes en lote**: el modelo puede generar descripciones o etiquetas para conjuntos de imágenes en entornos con recursos limitados, aprovechando su reducido tamaño.
- **Asistente de accesibilidad**: descripción de imágenes para usuarios con discapacidad visual en aplicaciones locales, sin enviar datos a servidores externos.
- **Evaluación comparativa de cuantizaciones**: el repositorio ofrece F16, Q8_0 y Q4_K_M del mismo modelo, lo que permite medir el impacto de la cuantización en calidad y latencia en tareas de visión y texto.
- **Integración en entornos de desarrollo con endpoints compatibles**: la etiqueta `endpoints_compatible` sugiere que puede servirse a través de APIs compatibles con OpenAI, útil para pruebas de integración.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**:
  - Q4_K_M: aproximadamente 1,2-1,5 GB para los pesos, más overhead de contexto y del proyector visual (en torno a 2-3 GB en total).
  - Q8_0: aproximadamente 2,0-2,2 GB para los pesos, más overhead (en torno a 2,5-3,5 GB en total).
  - F16: aproximadamente 3,8-4,0 GB para los pesos, más overhead (en torno a 4,5-5,5 GB en total).
  - El proyector `mmproj` en BF16 añade unos cientos de MB adicionales.
- **GPU recomendadas**: cualquier GPU con 4-6 GB de VRAM es suficiente para las cuantizaciones Q4_K_M y Q8_0; para F16 se recomienda al menos 6-8 GB. Modelos como RTX 3060, RTX 4060, RTX 4070 o superiores son adecuados. En GPUs de datacenter (A100, H100) funcionaría sin problema, aunque está claramente orientado a consumo.
- **¿Cabe en consumer GPU?**: sí, en la mayoría de tarjetas con 6 GB o más; en Q4_K_M incluso en GPUs de 4 GB.
- **Opciones de despliegue**: llama.cpp (`llama-cli`, `llama-mtmd-cli`), servidores compatibles con GGUF (llama.cpp server, Ollama si admite el formato multimodal, LM Studio), y frameworks que soporten GGUF con proyector multimodal. vLLM y TGI no soportan GGUF de forma nativa para modelos multimodales, por lo que requerirían conversión a safetensors.
- **Latencia y throughput**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Index-Nailong-2B-V15-relora-v1-gguf | ~1,88 B | No disponible | No disponible | GGUF | Vision-language, base Qwen 3.5, ajuste LoRA |
| Qwen2-VL-2B | ~2,2 B | 32K (según documentación pública de Qwen) | Apache 2.0 (según Qwen) | Safetensors, GGUF | Vision-language oficial de Alibaba |
| SmolVLM-2B | ~2,2 B | 8K-16K (según versión) | Apache 2.0 | Safetensors, GGUF | Vision-language de Hugging Face |
| Gemma 3 4B | ~4 B | 128K | Gemma Terms | Safetensors, GGUF | Vision-language de Google |

Nota: los datos de los modelos comparables provienen de conocimiento general y no de la información proporcionada en esta búsqueda; deben verificarse en sus respectivas model cards. La comparativa directa de rendimiento no es posible porque el modelo evaluado no publica benchmarks.

## Limitaciones y advertencias

- **Licencia no declarada**: el repositorio no especifica licencia, lo que impide determinar si el uso comercial está permitido. Antes de usarlo en producción, es imprescindible contactar con el autor o verificar la licencia del modelo base Qwen 3.5 subyacente.
- **Idiomas desconocidos**: no se documentan los idiomas soportados; el rendimiento en castellano es incierto.
- **Contexto desconocido**: no se indica la longitud máxima de contexto, lo que limita el diseño de aplicaciones que dependan de ventanas largas.
- **Riesgo de alucinación**: como todo modelo generativo de ~2B parámetros, es propenso a inventar información, especialmente en tareas de conocimiento factual y con entradas visuales ambiguas.
- **Sesgos**: al no documentarse el dataset de entrenamiento, no se pueden evaluar sesgos conocidos; los modelos pequeños heredan sesgos del modelo base y del corpus de ajuste.
- **Modelo experimental**: cero descargas y cero "likes" en el momento de la consulta; no hay evidencia de validación por la comunidad ni de mantenimiento continuado.
- **Cuantizaciones**: las versiones Q4_K_M y Q8_0 pueden degradar la calidad respecto a F16, especialmente en tareas de visión donde el proyector multimodal es sensible a la precisión.
- **Soporte limitado en servidores de producción**: al estar en formato GGUF con proyector multimodal, no es directamente compatible con vLLM o TGI; requeriría conversión y pruebas adicionales.
- **Falta de documentación**: no hay información sobre el procedimiento de ajuste LoRA, el dataset utilizado ni la evaluación del modelo, lo que dificulta la reproducibilidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jubair239/Index-Nailong-2B-V15-relora-v1-gguf
- Unsloth (herramienta de conversión): https://github.com/unslothai/unsloth
- llama.cpp (motor de inferencia GGUF): https://github.com/ggml-org/llama.cpp
