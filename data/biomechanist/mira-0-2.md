# Biomechanist/Mira-0.2

## Resumen
Mira-0.2 es una cuantización en formato GGUF de un modelo derivado de la familia Qwen3 MoE, concretamente el checkpoint Qwen3-30B-A3B-Thinking-2507 sometido a un proceso de poda uniforme del 25 % ("REAP-25-uniform") y convertido a GGUF con Unsloth. Lo publica el usuario Biomechanist del Hub de Hugging Face el 25 de diciembre de 2026, con el identificador Biomechanist/Mira-0.2. Su propósito es ofrecer una versión reducida y ejecutable localmente con llama.cpp, manteniendo el comportamiento conversacional y de razonamiento del modelo base.

El modelo pesa 23.281.219.584 parámetros según los metadatos del Hub y el repositorio ocupa 14,2 GB, lo que encaja con una cuantización Q4_K_M del archivo publicado (`Qwen3-30B-A3B-Thinking-2507-REAP-25-uniform.Q4_K_M.gguf`). La arquitectura subyacente es `qwen3_moe`, aunque la información disponible no detalla el número de parámetros activos tras la poda ni la longitud de contexto efectiva.

Su relevancia práctica radica en que permite desplegar un modelo MoE del orden de 30 000 millones de parámetros en hardware de consumo mediante cuantización de 4 bits y llama.cpp/llama-cli, sin necesidad de infraestructura de servidor. No obstante, la ficha del repositorio carece de licencia declarada, idiomas y datos de evaluación, por lo que su uso en producción exige verificar primero la licencia del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`qwen3_moe`), derivada de Qwen3-30B-A3B-Thinking-2507 con poda uniforme del 25 % |
| Parámetros totales | 23.281.219.584 (metadatos del Hub) |
| Parámetros activos | no disponible (el modelo base Qwen3-30B-A3B es MoE, pero no se especifica el recuento tras la poda) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_M (único archivo publicado) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors de origen no incluidos en el repo) |

## Arquitectura y entrenamiento
El modelo se construye sobre `qwen3_moe`, un transformer con mezcla de expertos, y corresponde a un checkpoint de la serie Qwen3-30B-A3B-Thinking-2507 (variante de 2507). Sobre ese checkpoint se aplica una técnica de poda uniforme del 25 % denominada REAP, que elimina expertos o componentes de forma homogénea para reducir el tamaño del modelo. Posteriormente, la comunidad Unsloth lo convierte a GGUF para su ejecución con llama.cpp.

No se dispone de información sobre los datos de entrenamiento del modelo base ni sobre procesos de ajuste como RLHF o DPO aplicados específicamente a Mira-0.2. Tampoco se documenta ninguna innovación técnica adicional (decodificación especulativa, attention lineal, etc.) en la información proporcionada. La variante "Thinking" del nombre indica heredar el modo de razonamiento extendido del Qwen3 base, pero la model card no lo describe en detalle.

## Capacidades
- Generación de texto conversacional (el repositorio está etiquetado como `conversational`).
- Razonamiento en modo "thinking" heredado del Qwen3-30B-A3B-Thinking-2507.
- Ejecución local con llama.cpp mediante `llama-cli -hf Biomechanist/Mira-0.2 --jinja`.
- Compatible con endpoints (etiqueta `endpoints_compatible`), lo que permite servir el modelo tal como exige la API de llama.cpp.
- Compatibilidad con el formato de plantilla Jinja de llama.cpp (`--jinja`).
- No se documentan capacidades de visión, audio, tool calling ni multilingüismo específicas más allá de lo heredado del base.

## Casos de uso
- Experimentación local con modelos MoE de gran tamaño: el archivo Q4_K_M de 14,2 GB permite probar un modelo de ~23 000 millones de parámetros en una máquina con GPU de 24 GB o con descarga a disco y ejecución híbrida CPU/GPU en llama.cpp.
- Evaluación de técnicas de poda: investigadores pueden comparar el comportamiento de Mira-0.2 (poda uniforme del 25 %) frente al Qwen3-30B-A3B-Thinking-2507 original usando el mismo pipeline llama.cpp y la misma cuantización.
- Prototipado de asistentes conversacionales de razonamiento: el formato Thinking permitiría generar cadenas de razonamiento paso a paso en tareas de análisis o planificación, siempre que se verifique su calidad frente al base.
- Benchmarks comparativos de cuantización: sirve como referencia para medir la pérdida de calidad de Q4_K_M con respecto a cuantizaciones de mayor precisión del mismo artefacto.
- Despliegue en estaciones de trabajo sin infraestructura en la nube: su formato GGUF y la compatibilidad con `endpoints_compatible` facilitan el arranque de un servidor llama.cpp local para pruebas de integración.
- Educación y auditoría de modelos podados: útil para estudiar cómo la eliminación de expertos afecta a la perplejidad y a la generación de texto, dado que el autor no publió métricas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: al menos ~14,2 GB para cargar completamente el archivo Q4_K_M de 23 281 219 584 parámetros; con overhead de contexto y KV cache, se recomienda reservar entre 16 y 20 GB según la longitud de contexto elegida (no especificada por el autor).
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB), A6000 (48 GB), A100/H100 para mayor holgura y throughput.
- Caben en GPU de consumo como RTX 3090/4090; en tarjetas de 12–16 GB se requeriría ejecución parcial en CPU (llama.cpp soporta offload híbrido).
- Opciones de despliegue: llama.cpp, llama-cli y llama-server (`llama-cli -hf Biomechanist/Mira-0.2 --jinja`), Ollama (si se importa el GGUF), LM Studio; vLLM y TGI no se documentan como compatibles con este archivo GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Mira-0.2 (Biomechanist) | 23.281.219.584 | no disponible | no disponible | GGUF Q4_K_M | Poda uniforme 25 % sobre Qwen3-30B-A3B-Thinking-2507 |
| Qwen3-30B-A3B-Thinking-2507 | ~30 000 M | no disponible | no disponible en esta fuente | safetensors / GGUF | Modelo base sin poda |
| Qwen3-30B-A3B (sin Thinking) | ~30 000 M | no disponible | no disponible en esta fuente | safetensors / GGUF | Variante sin modo razonamiento |

No se dispone de datos oficiales de contexto, licencia ni benchmarks en la información proporcionada para establecer comparativas más precisas.

## Limitaciones y advertencias
- Licencia no declarada en el repositorio: no puede asumirse uso comercial sin verificar la licencia del modelo Qwen3 de origen.
- El modelo está podado un 25 % con técnica uniforme; no se ofrecen métricas de la pérdida de calidad frente al base, por lo que la fiabilidad de las respuestas está sin cuantificar.
- Riesgo de alucinación esperable en modelos de este tipo, especialmente al no haber benchmarks publicados que lo acoten.
- Idiomas soportados y longitud de contexto no disponibles: no debe presumirse cobertura multilingüe ni ventanas largas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: se trata de una publicación muy reciente y sin validación comunitaria.
- Solo se ofrece una cuantización (Q4_K_M); no hay alternativas de mayor precisión ni de menor tamaño.
- No se documentan capacidades de tool calling ni de visión; la línea de ejemplo `llama-mtmd-cli` de la model card es genérica de plantillas GGUF y no confirma soporte multimodal.

## Enlaces
- Hugging Face: https://huggingface.co/Biomechanist/Mira-0.2
- Unsloth (conversión GGUF): https://github.com/unslothai/unsloth
