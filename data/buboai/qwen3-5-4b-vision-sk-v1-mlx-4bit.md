# BuboAI/qwen3.5-4b-vision-sk-v1-mlx-4bit

## Resumen

BuboAI/qwen3.5-4b-vision-sk-v1-mlx-4bit es una conversión cuantizada a 4 bits del modelo multimodal qwen3.5-4b-vision-sk-v1 de BuboAI, empaquetada en formato MLX para su ejecución nativa en Apple Silicon, tanto en macOS como en iOS. El modelo original combina un backbone de lenguaje de aproximadamente 4.500 millones de parámetros con capacidades de visión, dando lugar a un VLM (vision-language model) orientado a tareas de image-text-to-text. La cuantización affine de 4 bits con group_size=64 reduce el peso del repositorio hasta unos 3,05 GB, lo que lo hace viable en dispositivos con memoria unificada limitada.

La relevancia de esta ficha radica en que permite desplegar un modelo multimodal de tamaño medio directamente en hardware de consumo de Apple (Mac con chip M-series, iPhone o iPad compatibles) sin necesidad de GPUs dedicadas ni de servicios en la nube. Al estar construido sobre la familia Qwen 3.5, hereda el pipeline image-text-to-text y la arquitectura transformer multimodal de dicha familia, aunque la model card no detalla la composición exacta del dataset ni el proceso de alineación.

La licencia Apache 2.0 del modelo base facilita su uso comercial y su integración en productos, siempre que se respeten las condiciones de atribución. El contexto es dinámico en tiempo de ejecución mediante KV cache, con configuraciones de 2K, 4K, 8K y 16K+ tokens, lo que permite adaptar el consumo de memoria a la tarea concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-language) de la familia Qwen 3.5; detalles internos no disponibles |
| Parametros totales | 4.539.265.536 (4,54 B) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | Dinamica en runtime via KV cache: 2K / 4K / 8K / 16K+ |
| Tipos de cuantizacion | 4-bit affine, group_size=64 (formato MLX) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (repo de 6,1 GB; pesos cuantizados ~3,05 GB) |

## Arquitectura y entrenamiento

El modelo es una conversión MLX del VLM qwen3.5-4b-vision-sk-v1, que a su vez se apoya en la arquitectura Qwen 3.5 con un componente de visión acoplado a un decoder de lenguaje de 4,54 mil millones de parámetros. La cuantización aplicada es affine de 4 bits con group_size=64, un esquema habitual en MLX que agrupa los pesos en bloques de 64 elementos y almacena una escala y un sesgo por grupo. El resultado son pesos de aproximadamente 3,05 GB, frente a los ~9 GB que ocuparía el modelo en precisión completa (fp16).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras alineaciones. Tampoco se detalla la innovación técnica del modelo base más allá de su naturaleza multimodal y su pipeline image-text-to-text. La model card únicamente documenta el proceso de conversión a MLX y los parámetros de cuantización, por lo que cualquier afirmación sobre el entrenamiento del modelo original queda fuera del alcance de esta ficha.

## Capacidades

- Generación de texto conversacional multi-turno a partir de entradas de imagen y texto (pipeline image-text-to-text).
- Comprensión de imágenes: el modelo acepta pares imagen-texto y produce respuestas textuales, lo que habilita tareas de descripción, respuesta a preguntas visuales y extracción de información de imágenes.
- Razonamiento y generación de lenguaje natural, heredados del backbone Qwen 3.5.
- Ejecución nativa en Apple Silicon mediante MLX, con soporte para macOS e iOS.
- Gestión dinámica de contexto mediante KV cache configurable (2K a 16K+ tokens), lo que permite ajustar el consumo de memoria.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; la model card no declara idiomas.
- Modo thinking, audio u otras modalidades: no disponible.

## Casos de uso

- Asistente visual en dispositivos iOS: el modelo puede integrarse en una app de iPhone o iPad para describir imágenes capturadas por la cámara y responder preguntas sobre ellas, aprovechando el formato MLX y los ~3 GB de pesos cuantizados para caber en la memoria unificada del dispositivo.
- Análisis de documentos escaneados en macOS: se puede usar para extraer texto y estructura de facturas, recibos o formularios a partir de imágenes, con un contexto de 8K o 16K tokens que permite procesar documentos de varias páginas en una sola pasada.
- Accesibilidad para personas con discapacidad visual: el modelo puede narrar el contenido de imágenes en tiempo real desde una app nativa de Apple, generando descripciones textuales que se reproducen por voz.
- Moderación de contenido visual en pipelines locales: permite clasificar y describir imágenes antes de subirlas a un servidor, manteniendo la privacidad al ejecutarse íntegramente en el dispositivo.
- Prototipado rápido de aplicaciones multimodales: investigadores y desarrolladores pueden validar ideas de VLM en un Mac sin necesidad de GPUs dedicadas, usando MLX y el ecosistema mlx-vlm.
- Etiquetado semiautomático de datasets de imágenes: el modelo puede generar descripciones y respuestas preliminares para imágenes de un corpus, que luego se revisan manualmente, acelerando la anotación en proyectos de visión por computador.
- Soporte en entornos sin conectividad: al ejecutarse localmente, es adecuado para escenarios de campo o industriales donde no hay acceso a la nube y se requiere procesar imágenes in situ.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: los pesos cuantizados ocupan aproximadamente 3,05 GB; con la KV cache y los buffers de activación, se recomienda disponer de al menos 4-6 GB de memoria unificada para contextos de 2K-4K, y de 8 GB o más para contextos de 8K-16K.
- GPU recomendadas: no aplica en el sentido tradicional, ya que el modelo está diseñado para Apple Silicon. En Mac, se recomienda un chip M1 o superior con al menos 8 GB de memoria unificada; para contextos largos, M2 Pro/Max o M3/M4 con 16 GB o más.
- ¿Cabe en GPU de consumo? No está pensado para GPUs NVIDIA/AMD; el formato MLX es específico de Apple Silicon. En un Mac con 8 GB de memoria unificada cabe, aunque con margen ajustado para contextos largos.
- Opciones de despliegue: MLX (mlx-vlm) en macOS e iOS; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BuboAI/qwen3.5-4b-vision-sk-v1-mlx-4bit | 4,54 B | 2K-16K+ dinamico | MLX 4-bit | Apache 2.0 | Hugging Face |
| BuboAI/qwen3.5-4b-vision-sk-v1 (base) | 4,54 B | No disponible | Safetensors | Apache 2.0 | Hugging Face |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información suficiente para comparar con modelos alternativos de la misma categoría (VLM de ~4B en formato MLX) en términos de rendimiento o benchmarks.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información proporcionada; al heredar el comportamiento del modelo base, es probable que arrastre sesgos de sus datos de entrenamiento, pero no se especifican.
- Riesgo de alucinación: inherente a los modelos generativos; no se han publicado evaluaciones específicas para este checkpoint.
- Limitaciones de contexto o idioma: el contexto es dinámico pero limitado a 16K+ tokens según la configuración de KV cache; los idiomas soportados no están declarados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe conservar la atribución y cumplir las condiciones de la licencia; conviene verificar la licencia del modelo base por si hubiera condiciones adicionales no reflejadas en la model card.
- Caveat para producción: el modelo está cuantizado a 4 bits, lo que puede degradar la calidad respecto al modelo en precisión completa; se recomienda validar en el dominio de uso antes de desplegar.
- Dependencia de Apple Silicon: el formato MLX no es portable a otras plataformas sin reconversión.
- El repositorio tiene pocas descargas (60) y ningún like, lo que sugiere poca validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BuboAI/qwen3.5-4b-vision-sk-v1-mlx-4bit
- Modelo base: https://huggingface.co/BuboAI/qwen3.5-4b-vision-sk-v1
- Repositorio MLX: no disponible en la información proporcionada
- Paper o blog del modelo: no disponible en la información proporcionada
- Demo: no disponible en la información proporcionada
