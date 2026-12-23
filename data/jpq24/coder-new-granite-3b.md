# JPQ24/coder-new-granite-3b

## Resumen

`JPQ24/coder-new-granite-3b` es una conversión a formato GGUF de un modelo de la familia Granite orientado a código, publicada por el usuario JPQ24 en Hugging Face. El repositorio contiene un único archivo cuantizado en Q4_K_M, generado con las herramientas de Unsloth, y está pensado para su uso directo con `llama.cpp` y derivados (por ejemplo, Ollama o servidores compatibles con la API de endpoints). Por el nombre del archivo (`granite-3b-code-instruct-2k`) y el recuento de parámetros del Hub (3.482.503.680), se trata de un modelo de aproximadamente 3,5 mil millones de parámetros, ajustado para instrucciones y especializado en generación de código.

La relevancia de esta ficha es limitada: no es un modelo original, sino una republicación de pesos ajenos en GGUF. El autor no aporta model card técnica, licencia explícita ni resultados de evaluación, y el repositorio no registra descargas ni interacciones. Cualquier uso en producción debería remitirse al modelo base original de IBM Granite para conocer licencia, datos de entrenamiento y limitaciones reales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base tipo Granite; no se detalla en la model card) |
| Parámetros totales | 3.482.503.680 (~3,5 B) |
| Parámetros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el nombre del archivo sugiere 2k, sin confirmar) |
| Tipos de cuantización | Q4_K_M (único archivo publicado) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors no incluidos en el repo) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna, el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. El único dato técnico aportado es el proceso de conversión: los pesos se transformaron a GGUF mediante Unsloth, una herramienta que automatiza la cuantización y el empaquetado para `llama.cpp`. El sufijo `instruct` del nombre del archivo indica que el modelo base fue ajustado para seguir instrucciones, y `code` sugiere una especialización en tareas de programación, pero no se documenta el procedimiento de ajuste.

El archivo publicado emplea cuantización Q4_K_M, un esquema de 4 bits con mezcla de precisión que reduce el tamaño del modelo a aproximadamente 2,1 GB de repositorio, manteniendo una calidad razonable para inferencia en CPU o GPU de gama media. No se han publicado detalles sobre decodificación especulativa, atención lineal ni otras innovaciones.

## Capacidades

- Generación de texto conversacional en formato instructivo, según los tags `conversational` y `llama.cpp`.
- Generación y asistencia de código, inferida del nombre `coder` y `granite-3b-code-instruct`, aunque no se documentan capacidades concretas.
- Compatibilidad con `llama-cli --jinja` para aplicar plantillas de chat.
- Compatibilidad con endpoints compatibles con la API de inferencia (tag `endpoints_compatible`).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Asistencia de código en local: el modelo puede ejecutarse con `llama-cli -hf JPQ24/coder-new-granite-3b --jinja` en equipos con poca VRAM gracias a la cuantización Q4_K_M de ~2 GB, adecuado para autocompletado y explicación de fragmentos en entornos de desarrollo sin conexión.
- Prototipado de chatbots conversacionales: al estar empaquetado en GGUF y ser compatible con `llama.cpp`, puede integrarse en servidores ligeros para pruebas de concepto de atención al cliente con contexto corto.
- Inferencia en CPU: el tamaño reducido permite desplegar el modelo en portátiles o servidores sin GPU para tareas de generación de texto de baja latencia.
- Integración en pipelines de CI/CD para revisión automática de código: el modelo puede invocarse desde scripts para generar resúmenes de cambios o sugerencias, siempre que se valide su calidad en el caso concreto.
- Educación y experimentación: útil para investigadores que quieran comparar cuantizaciones GGUF de modelos Granite en entornos de recursos limitados.
- Despliegue en entornos aislados: al no requerir servicios en la nube, encaja en escenarios con requisitos de privacidad donde el código no puede salir de la infraestructura local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB con la cuantización Q4_K_M publicada (el archivo pesa ~2,1 GB y se añade overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM (por ejemplo, RTX 3050, RTX 4060, GTX 1660); también funciona en CPU.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 4 GB o más.
- Opciones de despliegue: `llama.cpp` (`llama-cli`, `llama-server`), Ollama (importando el GGUF), y servidores compatibles con la API de endpoints.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| JPQ24/coder-new-granite-3b | ~3,5 B | no disponible | no disponible | GGUF Q4_K_M | Hugging Face (0 descargas) |
| IBM Granite 3B Code Instruct (base probable) | ~3,5 B | no disponible en esta ficha | licencia Apache 2.0 según el proyecto Granite (verificar en el repo oficial) | safetensors / GGUF | Hugging Face (repositorio oficial) |
| Qwen2.5-Coder-3B-Instruct | ~3 B | 32k (según documentación pública del proyecto) | Apache 2.0 (según documentación pública) | safetensors / GGUF | Hugging Face |
| Llama-3.2-3B-Instruct | ~3,2 B | 128k (según documentación pública) | Llama 3.2 Community License | safetensors / GGUF | Hugging Face |

La comparativa debe tomarse con cautela: los datos de los modelos alternativos provienen de documentación pública general y no de la información proporcionada en esta búsqueda; conviene verificarlos en sus repositorios oficiales antes de decidir.

## Limitaciones y advertencias

- La model card no incluye licencia explícita; el uso comercial depende de la licencia del modelo base original (presumiblemente Granite de IBM), que debe consultarse en el repositorio oficial.
- No se documentan sesgos conocidos, pero al ser una cuantización de un modelo de código, es probable que herede los sesgos del modelo base.
- Riesgo de alucinación no evaluado: no hay benchmarks ni evaluaciones publicadas.
- La longitud de contexto no está confirmada; el sufijo `2k` del archivo sugiere un contexto corto, lo que limita tareas que requieran ventanas largas.
- El repositorio tiene 0 descargas y 0 likes, sin mantenimiento documentado; es una republicación no oficial.
- La cuantización Q4_K_M introduce pérdida de precisión frente a los pesos originales en safetensors.
- No se documentan idiomas soportados; el rendimiento en castellano es incierto.
- Para producción se recomienda usar el repositorio oficial del modelo base y verificar la licencia y las evaluaciones publicadas por el autor original.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/JPQ24/coder-new-granite-3b
- Unsloth (herramienta de conversión): https://github.com/unslothai/unsloth
- `llama.cpp` (motor de inferencia): https://github.com/ggerganov/llama.cpp
