# DUNZPRIME/ai-pertama-5b-flutter-GGUF

## Resumen

ai-pertama 5B Flutter es un modelo de lenguaje especializado en programación con Flutter y Dart, desarrollado por DUNZPRIME. Se trata de un ajuste fino (fine-tuning) mediante LoRA sobre Qwen3-4B-Instruct-2507, una arquitectura transformer densa de la familia Qwen3. Aunque el nombre comercial indica "5B", los metadatos del Hub registran 4.022.468.096 parámetros totales, coherentes con la base Qwen3-4B más el adaptador LoRA fusionado.

El modelo se distribuye en formato GGUF con cuantización Q4_K_M (2,5 GB), pensado para ejecutarse en dispositivos de consumo como móviles, portátiles o servidores locales mediante llama.cpp, Ollama o LM Studio. Su propósito es asistir en el desarrollo de aplicaciones Flutter/Dart en indonesio e inglés, con un system prompt específico de "asistente senior de coding especialista en Flutter, Dart y arquitectura de apps móviles".

Es relevante ahora porque demuestra el patrón de especialización vertical sobre modelos pequeños abiertos: partir de un modelo base compacto y aplicar LoRA con datasets propios para obtener un asistente de dominio acotado que cabe en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 (~4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | indonesio (id), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo Qwen3-4B-Instruct-2507.Q4_K_M.gguf, 2,5 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer denso de la familia Qwen3 con 4.022.468.096 parámetros. Sobre esa base se aplicó un adaptador LoRA de aproximadamente 1B de parámetros (según la model card), entrenado específicamente para coding de Flutter y Dart. El adaptador se fusionó con el modelo base para producir la versión "merged" en 16 bits, de la que deriva esta cuantización GGUF Q4_K_M.

Los datasets de entrenamiento publicados por el autor son `DUNZPRIME/ai-pertama-flutter-v2` y `DUNZPRIME/ai-pertama-flutter-1m`. La model card indica que el entrenamiento utilizó un system prompt concreto ("Kamu adalah asisten coding senior spesialis Flutter, Dart, dan arsitektur aplikasi mobile...") y que el modelo está orientado a programación de apps Flutter/Dart en indonesio e inglés. No se detallan en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de código Flutter y Dart, con foco en widgets, arquitectura de apps móviles y patrones de desarrollo.
- Conversación multi-turno en indonesio e inglés.
- Compatibilidad con plantilla de chat Qwen3 (`--jinja` en llama.cpp) y con el formato de chat de Ollama mediante Modelfile.
- Servido mediante API compatible con OpenAI a través de `llama-server`, lo que permite integrarlo en aplicaciones existentes.
- Capacidad de razonamiento y generación de texto general heredada del modelo base Qwen3-4B-Instruct-2507.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Asistente de coding Flutter en el editor: el modelo puede generar widgets, resolver dudas sobre el árbol de widgets y proponer estructuras de proyecto Dart, ejecutándose localmente con `llama-server` como backend compatible con OpenAI.
- Generación de componentes UI a partir de descripciones en indonesio: útil para equipos que documentan requisitos en indonesio y necesitan código Flutter como salida.
- Tutoría de desarrollo móvil en dispositivos sin GPU dedicada: al caber en 2,5 GB en Q4_K_M, puede ejecutarse en portátiles o móviles con llama.cpp u Ollama.
- Prototipado rápido de pantallas y flujos: el modelo puede producir borradores de widgets y layouts que el desarrollador refina después.
- Automatización de tareas repetitivas de Dart: generación de modelos de datos, serializadores o boilerplate de estado con prompts recurrentes.
- Integración en pipelines internos de documentación técnica: traducir o explicar fragmentos de código Flutter entre indonesio e inglés usando la ventana de contexto del modelo base.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse en local con llama.cpp, el código del proyecto no sale de la máquina.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona un archivo `test_results.json` con 3 prompts de ejemplo en el repositorio `ai-pertama-5b-flutter-merged`, pero no se incluyen métricas numéricas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB en cuantización Q4_K_M (el archivo pesa 2,5 GB), más overhead de contexto y KV cache.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; funciona también en CPU.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3050 8 GB, RTX 4060, RTX 4090, y en Apple Silicon con memoria unificada.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama (mediante Modelfile), LM Studio, y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ai-pertama 5B Flutter (GGUF Q4_K_M) | ~4B | no disponible | Apache 2.0 | Hugging Face | Especializado en Flutter/Dart, id/en |
| Qwen3-4B-Instruct-2507 | ~4B | no disponible | Apache 2.0 | Hugging Face | Modelo base generalista; contexto y benchmarks no disponibles aquí |
| Modelos de coding generalistas de ~4B | no disponible | no disponible | variable | Hugging Face | No se dispone de datos concretos en la información proporcionada |

La comparativa se limita al modelo base conocido (Qwen3-4B-Instruct-2507) porque no se han proporcionado datos de otros modelos comparables en la información disponible.

## Limitaciones y advertencias

- Especialización estrecha: el ajuste LoRA está orientado a Flutter/Dart; su rendimiento fuera de ese dominio puede degradarse respecto al modelo base.
- Idiomas limitados a indonesio e inglés; no se garantiza calidad en castellano u otros idiomas.
- Riesgo de alucinación de APIs, paquetes o versiones de Flutter/Dart, habitual en modelos de coding de tamaño reducido; conviene verificar el código generado.
- La model card recomienda usar el system prompt de entrenamiento para obtener resultados consistentes; sin él, la calidad puede variar.
- No se documentan benchmarks públicos ni evaluaciones independientes; el autor solo referencia 3 prompts de ejemplo.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-4B-Instruct-2507 tiene sus propios términos que conviene revisar.
- Longitud de contexto no documentada en la información disponible; no asumir ventanas largas sin verificar.
- El nombre "5B" no coincide con los parámetros reales (~4B); tenerlo en cuenta al planificar recursos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/DUNZPRIME/ai-pertama-5b-flutter-GGUF
- Modelo merged 16-bit: https://huggingface.co/DUNZPRIME/ai-pertama-5b-flutter-merged
- Adaptador LoRA: https://huggingface.co/DUNZPRIME/ai-pertama-5b-flutter
- Dataset v2: https://huggingface.co/datasets/DUNZPRIME/ai-pertama-flutter-v2
- Dataset 1m: https://huggingface.co/datasets/DUNZPRIME/ai-pertama-flutter-1m
