# kiel2/Kiel-2-Jotex

## Resumen
Kiel-2-Jotex es un modelo de lenguaje conversacional derivado de Qwen2.5-1.5B-Instruct, publicado por el usuario kiel2 en Hugging Face. Se trata de un ajuste fino (fine-tuning) del modelo base de Qwen de 1.500 millones de parámetros, convertido posteriormente a formato GGUF mediante Unsloth para su ejecución en llama.cpp y Ollama. El repositorio incluye dos cuantizaciones: Q8_0 y Q4_K_M.

El modelo no introduce una arquitectura nueva: hereda la estructura transformer densa de Qwen2.5 y se distribuye empaquetado para despliegue local en entornos con recursos limitados. Su relevancia práctica radica en que permite ejecutar un modelo conversacional de 1.5B parámetros en hardware de consumo, con soporte para plantillas de chat Jinja (`--jinja`) y un Modelfile de Ollama incluido.

La información pública es muy escasa: no se documentan datos de entrenamiento, licencia, idiomas ni benchmarks. El repositorio ocupa 2,7 GB, coherente con los dos archivos GGUF publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer densa (familia Qwen2, segun tags del repo; modelo base Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.500 millones (1.5B, segun nombre de archivos del modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-1.5B-Instruct soporta 32.768 tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | Q8_0 y Q4_K_M (GGUF) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (tambien se menciona safetensors en los tags del repositorio) |

## Arquitectura y entrenamiento
Kiel-2-Jotex parte de Qwen2.5-1.5B-Instruct, un transformer denso de 1.500 millones de parámetros con atención causal estándar y mecanismos de atención con RoPE. El ajuste fino se realizó con Unsloth, una librería de entrenamiento optimizada que reduce el uso de memoria y acelera el fine-tuning de modelos Llama y Qwen. Según la model card, el entrenamiento fue "2x más rápido" gracias a Unsloth.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o SFT. Tampoco se documenta ninguna innovación técnica propia más allá del proceso de conversión a GGUF y la inclusión de un Modelfile de Ollama.

## Capacidades
- Generación de texto conversacional en formato chat, con soporte de plantilla Jinja mediante el flag `--jinja` de llama.cpp.
- Ejecución en llama.cpp (`llama-cli -hf kiel2/Jotex --jinja`) y despliegue sencillo en Ollama mediante el Modelfile incluido.
- Compatibilidad declarada con la API de endpoints (`endpoints_compatible` en los tags del repositorio).
- Hereda las capacidades del modelo base Qwen2.5-1.5B-Instruct, aunque no se detallan en la información proporcionada: generación de código, matemáticas básicas, razonamiento y multilingüismo del modelo original no están confirmados explícitamente para este fine-tuning.
- No se documenta soporte de tool calling, function calling, agentes, modo de razonamiento ni capacidades multimodales (la model card menciona `llama-mtmd-cli` como ejemplo genérico, pero no se confirma que este modelo sea multimodal).

## Casos de uso
- Asistente conversacional local: el modelo puede ejecutarse en un portátil o equipo de escritorio mediante llama.cpp u Ollama, gestionando conversaciones multi-turno en formato chat con la plantilla Jinja. Su tamaño de 1.5B parámetros en Q4_K_M permite inferencia en CPU o GPU de gama media.
- Prototipado rápido de aplicaciones de chat: al incluir un Modelfile de Ollama, se puede desplegar un endpoint conversacional en minutos para validar flujos de producto antes de escalar a modelos mayores.
- Integración en pipelines de CI/CD para pruebas de regresión conversacional: el modelo sirve como baseline ligero para evaluar cambios en prompts o plantillas de chat sin consumir recursos de GPU dedicada.
- Educación y experimentación con fine-tuning: al estar construido con Unsloth y publicado en GGUF, es un punto de partida para que desarrolladores aprendan a ajustar y cuantizar modelos Qwen2.5 sin infraestructura pesada.
- Despliegue en entornos con restricciones de conectividad o privacidad: la ejecución local con llama.cpp evita el envío de datos a servicios externos, útil para prototipos en entornos aislados.
- Generación de texto en aplicaciones embebidas o de bajo consumo: la cuantización Q4_K_M reduce el peso del modelo a aproximadamente 1 GB, adecuado para dispositivos con memoria limitada.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no confirmada en la información proporcionada. Como referencia orientativa basada en el tamaño de los archivos GGUF publicados: Q4_K_M ocupa aproximadamente 1 GB y Q8_0 aproximadamente 1,6 GB, por lo que la VRAM necesaria sería del orden de 1,5-2,5 GB incluyendo overhead de contexto, pero este dato no está verificado en la ficha del autor.
- GPU recomendadas: no disponible. Por tamaño, cabría en GPUs de consumo como RTX 3060, RTX 4060 o superiores, así como en Apple Silicon, pero no hay confirmación oficial.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 4 GB o más de VRAM, aunque no está documentado por el autor.
- Opciones de despliegue: llama.cpp (`llama-cli -hf kiel2/Jotex --jinja`), Ollama (Modelfile incluido), y cualquier runtime compatible con GGUF. No se menciona vLLM ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kiel-2-Jotex | 1.5B | No disponible | No disponible | GGUF en HF (Q8_0, Q4_K_M) |
| Qwen2.5-1.5B-Instruct (base) | 1.5B | 32.768 tokens (segun documentacion del modelo base) | Apache 2.0 (segun documentacion del modelo base) | safetensors y GGUF en HF |
| Llama 3.2 1B Instruct | 1.2B | 128.000 tokens (segun documentacion de Meta) | Llama 3.2 Community License | safetensors y GGUF en HF |

Nota: los datos de Qwen2.5-1.5B-Instruct y Llama 3.2 1B Instruct proceden de la documentación pública de sus respectivos modelos base y no están verificados en la información proporcionada para Kiel-2-Jotex. La licencia de Kiel-2-Jotex no se especifica, lo que impide confirmar si hereda la licencia Apache 2.0 del modelo base.

## Limitaciones y advertencias
- La licencia no está indicada en la información disponible; antes de usar el modelo en producción o con fines comerciales es imprescindible verificar la licencia en el repositorio de Hugging Face y, en su caso, la del modelo base Qwen2.5-1.5B-Instruct.
- No se documentan los datos de entrenamiento del fine-tuning, por lo que no se puede evaluar el riesgo de sesgos introducidos ni la calidad del ajuste.
- Al ser un modelo de 1.5B parámetros, es previsible una mayor tasa de alucinación y menor capacidad de razonamiento complejo que modelos de mayor tamaño; no obstante, no hay benchmarks publicados que lo confirmen.
- No se especifican los idiomas soportados; el comportamiento multilingüe no está garantizado más allá de lo que herede del modelo base.
- La longitud de contexto no está confirmada en la ficha; no asumir 32K tokens sin verificar el modelo base.
- El repositorio tiene pocas descargas (59) y likes (1), lo que sugiere un proyecto personal o experimental sin validación comunitaria extensa.
- La model card menciona `llama-mtmd-cli` para modelos multimodales como ejemplo genérico, pero no hay evidencia de que Kiel-2-Jotex tenga capacidades de visión; no asumir multimodalidad.

## Enlaces
- Hugging Face: https://huggingface.co/kiel2/Kiel-2-Jotex
- Unsloth (herramienta de fine-tuning y conversión): https://github.com/unslothai/unsloth
- llama.cpp (runtime de inferencia GGUF): https://github.com/ggml-org/llama.cpp
- Ollama (despliegue local): https://ollama.com
- Modelo base Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
