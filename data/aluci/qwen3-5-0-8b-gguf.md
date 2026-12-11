# Aluci/Qwen3.5-0.8B-GGUF

## Resumen
Qwen3.5-0.8B-GGUF es la distribución en formato GGUF del modelo Qwen3.5-0.8B desarrollado por el equipo Qwen (Alibaba). Este repositorio concreto, publicado por el usuario Aluci, no contiene una nueva versión del modelo: es una copia sin modificar del archivo Q4_0 generado por Unsloth (revisión `6ab4614`) a partir del modelo base original. Su función es servir como modelo de chat por defecto del proyecto Arkhive, una aplicación de código abierto alojada en Codeberg.

Se trata de un modelo de 752 millones de parámetros (aproximadamente 0,8B) orientado a generación de texto conversacional, empaquetado para su uso con llama.cpp y runtimes compatibles. La relevancia de esta ficha radica en que documenta una pieza de infraestructura práctica: una cuantización de bajo peso (repo de 0,5 GB) que permite ejecutar un modelo de la familia Qwen3.5 en hardware modesto, incluido CPU o GPUs de consumo.

El modelo se distribuye bajo licencia Apache 2.0, lo que facilita su integración en productos comerciales sin restricciones adicionales. No obstante, el autor advierte explícitamente de que se trata de un archivo base sin los system prompts ni los controles que Arkhive añade en sus aplicaciones, por lo que el comportamiento en bruto puede diferir del que se observa en producción dentro de ese proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5; detalles no disponibles en la informacion proporcionada) |
| Parametros totales | 752.393.024 (dato real de safetensors del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 (unico archivo distribuido en este repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo `Qwen3.5-0.8B-Q4_0.gguf`) |

## Arquitectura y entrenamiento
La informacion proporcionada no detalla la arquitectura interna del modelo base Qwen3.5-0.8B más allá de su pertenencia a la familia Qwen3.5 y su uso para generación de texto. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal.

Lo que sí está documentado es el proceso de cuantización: el archivo GGUF fue generado por Unsloth mediante cuantización Q4_0, y el repositorio de Aluci es una copia idéntica de ese archivo (revisión `6ab4614`), sin modificaciones. La etiqueta `imatrix` en los tags sugiere el uso de matrices de importancia durante la cuantización, aunque no se aportan detalles adicionales sobre el procedimiento.

## Capacidades
- Generación de texto conversacional multi-turno, orientada a chat.
- Uso previsto como modelo de chat dentro de la aplicación Arkhive.
- Compatible con llama.cpp y runtimes que consumen GGUF (Ollama, entre otros).
- Soporte de parámetros de muestreo recomendados por Qwen (temperature, top_p, top_k, presence_penalty).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking en la información disponible.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso
- Chat local en hardware modesto: con 752M parámetros en Q4_0 (repo de 0,5 GB), el modelo puede ejecutarse en CPU o en GPUs de consumo para asistentes conversacionales sin conexión, lo que lo hace adecuado para prototipos y demos.
- Integración en Arkhive: el caso de uso documentado por el autor es servir como modelo de chat por defecto del proyecto Arkhive, configurándolo en la sección `[chat]` del archivo de configuración TOML.
- Asistente embebido en aplicaciones de escritorio: al caber en menos de 1 GB, puede distribuirse junto con una aplicación de escritorio para ofrecer respuestas conversacionales sin depender de APIs externas.
- Experimentación educativa: su tamaño reducido permite estudiar el comportamiento de un modelo de la familia Qwen3.5 y el efecto de los parámetros de muestreo en un entorno controlado.
- Generación de texto en pipelines de bajo coste: para tareas de resumen breve, reformulación o respuestas cortas donde no se requiere razonamiento complejo ni contexto largo.
- Base para fine-tuning ligero: al estar bajo Apache 2.0 y ser un modelo pequeño, puede servir como punto de partida para ajustes específicos de dominio, aunque el formato GGUF no es el ideal para entrenamiento (convendría partir del modelo base en safetensors).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: el archivo Q4_0 ocupa aproximadamente 0,5 GB, por lo que la inferencia requiere del orden de 1 GB o menos de memoria, dependiendo del contexto y del runtime.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; también es viable en CPU.
- Cabe en GPU de consumo: sí, en modelos como GTX 1050 Ti, RTX 3050, RTX 4060 y superiores, así como en iGPUs y en CPU.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; la model card menciona endpoints compatibles.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares
No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. Como referencia cualitativa, se puede comparar con otras distribuciones GGUF del mismo modelo base:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Aluci/Qwen3.5-0.8B-GGUF (Q4_0) | 752M | no disponible | Apache 2.0 | Hugging Face |
| unsloth/Qwen3.5-0.8B-GGUF | 752M | no disponible | Apache 2.0 | Hugging Face (origen de la cuantización) |
| Qwen/Qwen3.5-0.8B | 752M | no disponible | Apache 2.0 | Hugging Face (modelo base) |

## Limitaciones y advertencias
- El autor advierte de que el modelo puede generar salidas incorrectas, ofensivas, dañinas o engañosas; no hay monitorización ni control por parte del distribuidor.
- Es un archivo base sin system prompts ni controles adicionales; el comportamiento en bruto puede diferir del que se observa en las aplicaciones de Arkhive.
- Modelo pequeño (752M): mayor propensión a errores factuales y a cambiar de idioma en la respuesta si no se aplican los parámetros de muestreo recomendados.
- La model card insiste en no eliminar `top_k` ni `top_p`; sin ellos, el modelo puede escribir detalles incorrectos o cambiar el idioma de la respuesta.
- No se documentan sesgos conocidos, limitaciones de contexto ni idiomas soportados en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero el archivo se suministra "tal cual", sin garantía de exactitud, fiabilidad, seguridad ni disponibilidad.
- El usuario es responsable del uso y de los daños derivados; se recomienda examinar todas las salidas antes de utilizarlas.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Aluci/Qwen3.5-0.8B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Cuantización original de Unsloth: https://huggingface.co/unsloth/Qwen3.5-0.8B-GGUF
- Proyecto Arkhive: https://codeberg.org/Aluci/Arkhive
