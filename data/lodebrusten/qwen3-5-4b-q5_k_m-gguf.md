# lodebrusten/Qwen3.5-4B-Q5_K_M-GGUF

## Resumen

Este repositorio contiene una cuantización en formato GGUF del modelo Qwen3.5-4B, publicada por el usuario lodebrusten mediante el espacio GGUF-my-repo de ggml.ai. No se trata de un modelo entrenado desde cero, sino de una conversión del checkpoint original de Qwen (Qwen/Qwen3.5-4B) al formato GGUF con cuantización Q5_K_M, pensada para su uso con llama.cpp y herramientas compatibles. El pipeline declarado es image-text-to-text, lo que indica que el modelo base es multimodal (acepta imagen y texto como entrada).

El modelo base cuenta con 4.326.350.848 parámetros totales según los safetensors del repositorio original, lo que lo sitúa en la categoría de modelos pequeños (aproximadamente 4B) aptos para hardware de consumo. La cuantización Q5_K_M reduce el peso a un tamaño de repositorio de 3,2 GB, manteniendo una calidad cercana al original a cambio de una ligera pérdida de precisión numérica.

La relevancia de esta ficha radica en que permite ejecutar localmente un modelo multimodal de la familia Qwen 3.5 en equipos con recursos limitados, usando el ecosistema llama.cpp. La licencia Apache 2.0 facilita su uso comercial, aunque la información publicada por el autor de la conversión es mínima y se remite a la model card original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5-4B; pipeline image-text-to-text) |
| Parametros totales | 4.326.350.848 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q5_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base en la documentación proporcionada. El pipeline declarado (image-text-to-text) y la etiqueta base_model apuntan a un transformer multimodal de la familia Qwen3.5, con 4.326.350.848 parámetros totales. La model card de esta conversión no describe la composición del dataset de entrenamiento, el número de tokens, ni si se aplicaron técnicas de RLHF o DPO; toda esa información se remite a la model card original de Qwen/Qwen3.5-4B.

La innovación técnica de este repositorio es la conversión a GGUF mediante llama.cpp y el espacio GGUF-my-repo de ggml.ai, que permite ejecutar el modelo con cuantización Q5_K_M. No se documentan en esta ficha innovaciones adicionales como decodificación especulativa o atención lineal, al no estar disponibles en la información proporcionada.

## Capacidades

- Generación de texto conversacional, según la etiqueta "conversational" del repositorio.
- Procesamiento de entrada imagen-texto (pipeline image-text-to-text), lo que sugiere capacidades de visión y comprensión de imágenes junto con texto.
- Inferencia local mediante llama.cpp (CLI y servidor).
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- No se documentan en la información disponible capacidades específicas de tool calling, function calling, agentes, modo thinking, audio o multilingüismo detallado.

## Casos de uso

- Ejecución local en portátiles: gracias a la cuantización Q5_K_M y sus 3,2 GB de peso, el modelo puede cargarse en equipos con 8 GB de RAM o VRAM, permitiendo prototipado sin conexión a la nube.
- Asistentes conversacionales de escritorio: la etiqueta "conversational" y el pipeline image-text-to-text permiten construir un asistente que responda a preguntas sobre imágenes capturadas localmente, usando llama-server como backend.
- Procesamiento de documentos con imágenes: al aceptar entrada imagen-texto, puede emplearse para extraer y describir contenido de capturas, diagramas o fotografías en flujos de trabajo locales.
- Integración en pipelines de CI/CD para pruebas: el formato GGUF y la compatibilidad con llama.cpp facilitan incluir el modelo en tests automatizados de generación de texto sin depender de APIs externas.
- Despliegue en dispositivos con recursos limitados: la cuantización Q5_K_M reduce el peso frente a los safetensors originales, lo que lo hace adecuado para entornos embebidos o estaciones de trabajo modestas.
- Evaluación y comparación de cuantizaciones: este repositorio sirve para medir la pérdida de calidad de Q5_K_M frente al modelo base en tareas concretas, usando llama-cli como banco de pruebas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el archivo GGUF Q5_K_M ocupa aproximadamente 3,2 GB, por lo que se recomienda un mínimo de 4-6 GB de memoria libre para cargar el modelo con margen para el contexto.
- GPU recomendadas: no se especifican en la información disponible; por tamaño, cabría en GPU de consumo como RTX 3060, RTX 4060, RTX 4070 o superiores, así como en Apple Silicon con memoria unificada.
- Cabe en GPU de consumo: sí, previsiblemente en modelos con 8 GB o más de VRAM, aunque no se confirma oficialmente.
- Opciones de despliegue: llama.cpp (llama-cli y llama-server), según la model card; también podría usarse con herramientas compatibles con GGUF como Ollama o LM Studio, aunque no se documenta explícitamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lodebrusten/Qwen3.5-4B-Q5_K_M-GGUF | 4.326.350.848 | no disponible | GGUF Q5_K_M | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | 4.326.350.848 | no disponible | safetensors | Apache 2.0 | Hugging Face |
| Otras cuantizaciones del mismo base | 4.326.350.848 | no disponible | GGUF (otras Q) | Apache 2.0 | no disponible en la informacion |

No se dispone de datos de rendimiento comparado ni de modelos alternativos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La model card de esta conversión es mínima y remite a la original; no se documentan sesgos, riesgos de alucinación ni limitaciones específicas.
- Al ser una cuantización Q5_K_M, existe una pérdida de precisión respecto al modelo base en safetensors, que puede afectar a tareas sensibles a la exactitud numérica.
- No se especifican los idiomas soportados, por lo que no se puede garantizar un rendimiento multilingüe adecuado sin evaluarlo.
- No se documenta la longitud de contexto, lo que impide planificar casos de uso con ventanas largas.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base original enlazada en la model card.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del funcionamiento de esta conversión concreta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lodebrusten/Qwen3.5-4B-Q5_K_M-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
- Espacio GGUF-my-repo: https://huggingface.co/spaces/ggml-org/gguf-my-repo
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
