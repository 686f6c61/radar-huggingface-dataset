# hletrd/Qwen3.5-4B-Uncensored-MLX-8bit

## Resumen

Qwen3.5-4B-Uncensored-MLX-8bit es un ajuste fino (abliterated/uncensored) del modelo multimodal Qwen/Qwen3.5-4B, publicado por el usuario hletrd y convertido a formato MLX cuantizado en 8 bits para su ejecución en Apple Silicon. Se trata de una variante orientada a eliminar los filtros de rechazo del modelo base, manteniendo la capacidad image-text-to-text (entrada conjunta de imagen y texto) y conversacional del original.

El modelo tiene aproximadamente 4 mil millones de parámetros (según la nomenclatura del modelo base, no verificado por el autor del reupload) y está distribuido en un repositorio de 4,5 GB en safetensors, listo para cargarse con la librería MLX. Al ser un derivado de Qwen3.5-4B, hereda la arquitectura de la familia Qwen3.5 y su ventana de contexto, aunque los detalles técnicos exactos no están declarados en la ficha de Hugging Face consultada.

Su relevancia es doble: por un lado, demuestra el flujo típico de reutilización de modelos abiertos con cuantización para hardware de consumo (Mac con chip Apple); por otro, plantea el caso de uso de modelos sin censura (abliterated) para investigación en alineamiento, red teaming y aplicaciones creativas donde los rechazos de seguridad del baseline resultan indeseados. El acceso es restringido: requiere aceptar condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5; detalles no disponibles) |
| Parametros totales | 4B (según el nombre del modelo base; no verificado en la ficha) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (MLX); otros no disponibles |
| Idiomas soportados | Inglés (en) según la ficha |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

La información proporcionada no detalla la arquitectura interna más allá de que desciende de Qwen/Qwen3.5-4B y que la tarea es image-text-to-text (multimodal de entrada imagen+texto y salida texto). El componente de cuantización es una transformación a 8 bits realizada con la librería MLX, sin que se documenten datos de entrenamiento, número de tokens, composición del dataset ni método de alineamiento empleado en la abliteración (por ejemplo, si fue mediante directional ablation de las capas de safety o por fine-tuning supervisado con datos de rechazo revertidos).

No se indica si hubo RLHF, DPO o algún proceso de post-entrenamiento específico ni innovaciones técnicas (decodificación especulativa, atención lineal, etc.). Toda esa información debe considerarse no disponible en esta ficha.

## Capacidades

- Generación de texto multimodal: entrada de imagen y texto, salida de texto (pipeline image-text-to-text).
- Conversación multi-turno en inglés.
- Modo "uncensored": reciben notoriamente menor probabilidad de respuestas de rechazo que el baseline Qwen3.5-4B, por el proceso de abliteration.
- No se documenta soporte de tool calling, function calling, agentes ni multi-step reasoning en la ficha.
- No se documenta modo "thinking" ni etiquetas think en la información disponible.
- Soporte de audio: no disponible.
- Capacidades multilingües: solo inglés declarado.

## Casos de uso

- Investigación en alineamiento y seguridad: analizar diferencias entre el modelo base Qwen3.5-4B y su variante abliterated permite estudiar qué comportamientos se eliminan por la ablación de direcciones de seguridad.
- Red teaming de productos LLM: usar el modelo para generar prompts adversarios o respuestas sin sesgo de rechazo durante auditorías de seguridad de otros sistemas.
- Generación creativa de ficción sin censura: escritura de relatos, guion o contenido en inglés donde el modelo base Qwen3.5-4B aplicaría filtros; el 8-bit MLX permite ejecutarlo localmente en un Mac.
- Desarrollo de aplicaciones de visión por computador con texto: descripción de imágenes, VQA u OCR conversacional en inglés, aprovechando el pipeline image-text-to-text.
- Experimentación en hardware Apple Silicon: demostración práctica de cuantización MLX 8-bit para equipos con memoria unificada (por ejemplo, MacBook Pro con 16-32 GB), evitando CUDA.
- Prototipado de asistentes domésticos offline: ejecutar el modelo localmente para tareas de conversación simple y análisis de imágenes sin depender de API remota.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: al estar cuantizado en 8 bits y tener un repo de 4,5 GB, se puede ejecutar con aproximadamente 5-6 GB de memoria unificada en Apple Silicon (no confirmado en la ficha).
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 en cualquiera de sus variantes) es el hardware objetivo dado el formato MLX.
- GPU NVIDIA no son compatibles directamente con el formato MLX; se requeriría reconvertir los pesos a GGUF u otro formato.
- Opciones de despliegue: librería MLX (requerida por el formato); llama.cpp y Ollama no están documentados para este artefacto concreto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | Apache 2.0 | safetensors | modelo oficial con filtros de seguridad |
| hletrd/Qwen3.5-4B-Uncensored-MLX-8bit | 4B | no disponible | Apache 2.0 | safetensors MLX 8-bit | abliterated, enfocado a Apple Silicon |
| Otras variantes abliterated de Qwen (no disponible) | no disponible | no disponible | no disponible | no disponible | no se dispone de información |

No se dispone de información sobre alternativas equivalentes en el mismo formato MLX 8-bit within la búsqueda realizada.

## Limitaciones y advertencias

- El proceso de abliteration puede degradar capacidades generales (razonamiento, precisión, adherencia a instrucciones) y aumentar la tasa de alucinaciones, aunque no hay métricas publicadas.
- Ausencia de salvaguardas: el modelo puede generar contenido dañino, ofensivo o ilegal en ciertos contextos; debe usarse con responsabilidad y, en su caso, con filtros externos.
- Sesgos heredados del modelo base Qwen3.5-4B, no cuantificados aquí.
- El idioma declarado es únicamente inglés; el rendimiento en castellano no está garantizado.
- La etiqueta de acceso restringido (gated) implica que el uso en producción debe pasar por la aceptación de condiciones de Hugging Face.
- Licencia Apache 2.0 aparentemente permisiva, pero al ser un derivado conviene revisar si el modelo base o el método de abliteration imponen alguna restricción adicional (no documentado aquí).
- La cuantización 8-bit introduce pérdida de precisión respecto al modelo original; los benchmarks de este artefacto no están publicados.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen3.5-4B-Uncensored-MLX-8bit
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B (referido en las tags)
- Librería MLX: https://github.com/ml-explore/mlx (librería requerida por el formato)
