# Clearerandre-13/Qwen2.5-Coder-7B-Uncensored-BlossomsAI-Retrained-GGUF

## Resumen

Qwen2.5-Coder-7B-Uncensored-BlossomsAI-Retrained-GGUF es una conversión a formato GGUF de un fine-tune del modelo Qwen2.5-Coder-7B-Instruct, alineado en la variante conocida como "Uncensored" y reentrenado por un tercero (Clearerandre-13) con la herramienta Unsloth. El modelo base Qwen2.5-Coder-7B fue desarrollado por Alibaba Qwen y está orientado a generación y comprensión de código, con arquitectura transformer densa de 7,6 mil millones de parámetros.

La relevancia de este repositorio es práctica: ofrece el modelo ya cuantizado (Q4_K_M) en GGUF para ejecutarse con llama.cpp y Ollama en hardware de consumo, eliminando las capas de rechazo del modelo instruct original, lo que permite usarlo en tareas de código o conversación sin filtros de seguridad restrictivos. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe evidencia pública de validación comunitaria.

El modelo está pensado para desarrolladores que quieren un LLM de código local, sin dependencia de API y con control total sobre el comportamiento conversacional del modelo. La ventana de contexto heredada del modelo base es de 32.768 tokens, ampliable con técnicas de RoPE scaling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) |
| Parametros totales | 7.615.616.512 (~7,6 B) |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | no disponible (modelo base: 32.768 tokens, extensible) |
| Tipos de cuantizacion | GGUF Q4_K_M (unica variante publicada) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen2.5, un transformer decoder-only de 7,6 mil millones de parámetros con atención por grupos (GQA), normalización RMSNorm y embeddings rotatorios (RoPE). La model card indica que el fine-tune y la conversión a GGUF se realizaron con Unsloth, que permite un entrenamiento aproximadamente 2 veces más rápido y con menor uso de VRAM que las herramientas estándar de Hugging Face. No se especifican datos de entrenamiento (número de tokens, composición del dataset), ni si se emplearon técnicas de RLHF o DPO, más allá de la etiqueta "Uncensored" que sugiere ajustes para reducir rechazos.

El repositorio procede de un fine-tune sobre Qwen2.5-Coder-7B-Instruct, probablemente con un dataset de alineación alternativo (el "BlossomsAI" del nombre sugiere un conjunto de datos o proyecto comunitario). No hay información en la model card sobre el número de pasos de entrenamiento, hiperparámetros o configuración de LoRA/QLoRA. El único archivo publicado es una variante Q4_K_M, sin cuantizaciones adicionales en el repositorio.

## Capacidades

- Generación de texto y conversación multi-turno en formato instruct.
- Generación y comprensión de código en múltiples lenguajes de programación (heredado de Qwen2.5-Coder).
- Razonamiento de complejidad media y resolución de problemas de programación.
- Soporte de plantilla de chat con `--jinja` en llama.cpp.
- Compatible con el modo conversacional y con el sistema de templates de Ollama.
- No se ha documentado tool calling, function calling ni capacidades multimodales en la model card (a pesar de mencionar `llama-mtmd-cli`, no hay indicios de que el modelo sea multimodal).
- No se documenta thinking mode ni etiquetas think.

## Casos de uso

- **Asistente de programación local**: el modelo puede integrarse en extensiones de VS Code mediante llama.cpp u Ollama para autocompletado, revisión de código y generación de tests sin conexión a servicios en la nube.
- **Generación de scripts en entornos aislados**: su formato GGUF permite ejecutarlo en máquinas sin internet, lo que es útil para generar scripts de administración de sistemas sensibles.
- **Chat técnico sin filtros**: la variante Uncensored permite responder preguntas sobre seguridad, pentesting o análisis de código malicioso que otros modelos rechazarían, útil en auditorías de seguridad autorizadas.
- **Prototipado de herramientas CLI**: con `llama-cli` y `--jinja` se pueden construir utilidades de línea de comandos para explorar código o mantener conversaciones técnicas.
- **Generación de código boilerplate en CI**: el modelo puede procesar fragmentos de código y generar propuestas de parche, con un coste computacional muy bajo en GPU de gama media.
- **Chatbots de documentación técnica**: para proyectos open source que quieran un chatbot entrenado sobre su documentación, ejecutable en un portátil con GPU de 8–16 GB.
- **Fine-tune posterior sobre dominios específicos**: al ser un modelo de 7B denso y disponible en GGUF + pesos Unsloth, puede reentrenarse con LoRA sobre datasets privados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: el archivo Q4_K_M de 7B ocupa aproximadamente 4,4–4,8 GB en disco; en inferencia requiere ~5 GB de VRAM (con overhead de contexto) para Q4_K_M con 4K de contexto, y ~5,5 GB con 8K.
- **GPU recomendadas**: RTX 3060 12 GB, RTX 4070, RTX 4090, A10, L4, A100, H100.
- **Consumer GPU**: cabe en GPUs de 8 GB (RTX 3060 Ti, RTX 4060) con cuantizaciones Q4 o menores y contexto moderado; en 12 GB o más con margen.
- **Despliegue**: llama.cpp (`llama-cli -hf ... --jinja`), Ollama (Modelfile incluido), vLLM con soporte GGUF experimental, TGI (no garantizado), llama-cpp-python.
- **Latencia y throughput**: no disponible en la información proporcionada; para un 7B Q4_K_M en RTX 4090 se estima (fuera de esta ficha, sin validación del autor) un rango de 85–110 tokens/s de generación, y en RTX 3060 12 GB de 30–45 tokens/s.

## Comparativa con modelos similares

| Modelo | Params | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen2.5-Coder-7B-Instruct (base, Alibaba) | 7,6 B | 32.768 | Apache 2.0 | Hugging Face, GGUF, Ollama |
| DeepSeek-Coder-6.7B-Instruct | 6,7 B | 16.384 | Apache 2.0 (código) | Hugging Face, GGUF |
| Llama-3.1-8B-Instruct | 8,0 B | 131.072 | Llama 3.1 Community License | Hugging Face, GGUF, Ollama |
| Este modelo (Uncensored Retrained GGUF) | 7,6 B | no disponible | no disponible | Solo Hugging Face |

La principal diferencia comparativa es la alineación "Uncensored", que no está presente en los modelos oficiales. La licencia del modelo base Apache 2.0 se mantiene en el modelo original, pero la del fine-tune no está declarada.

## Limitaciones y advertencias

- **Licencia no declarada**: la model card no indica licencia; el modelo base era Apache 2.0, pero el fine-tune no explicita su licencia. Para uso comercial conviene verificar con el autor o asumir Apache 2.0 del upstream, lo que puede ser arriesgado.
- **Sesgo de "Uncensored"**: el modelo puede generar contenido sensible, ofensivo o inseguro que los modelos alineados rechazarían; requiere filtros adicionales si se despliega en producción pública.
- **Riesgo de alucinación**: como cualquier transformer de 7B, puede inventar APIs, funciones o resultados de ejecución de código; idealmente debe verificarse con un intérprete o test runner.
- **Cuantización Q4_K_M**: reduce la precisión numérica y puede degradar ligeramente el rendimiento en tareas complejas de razonamiento de código respecto a BF16/FP16.
- **Sin datos de evaluación**: no hay benchmarks publicados del fine-tune; se recomienda validar en el propio corpus antes de adoptarlo.
- **Repositorio sin validación comunitaria**: 0 descargas y 0 likes en la fecha de esta ficha; no hay garantía de mantenimiento ni de corrección de errores.
- **Contexto no explicitado**: aunque el modelo base soporta 32K, la model card no documenta si la ventana se mantiene íntegra tras el fine-tune.
- **No documenta tool calling**: si la aplicación requiere function calling, debe probarse empíricamente; el modelo base Qwen2.5-Coder-Instruct sí lo soporta, pero no hay evidencia del fine-tune.

## Enlaces

- Hugging Face: https://huggingface.co/Clearerandre-13/Qwen2.5-Coder-7B-Uncensored-BlossomsAI-Retrained-GGUF
- Unsloth: https://github.com/unslothai/unsloth
- Modelo base Qwen2.5-Coder-7B (referencia, no listado en la ficha): https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama (Modelfile incluido en el repositorio)
