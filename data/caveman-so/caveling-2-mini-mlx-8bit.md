# caveman-so/caveling-2-mini-MLX-8bit

## Resumen

Caveling-2-mini-MLX-8bit es una cuantización en 8 bits del modelo multimodal Caveling-2-mini, publicada por el usuario caveman-so para su ejecución en Apple Silicon mediante la librería MLX. El modelo base es un transformer de tipo Mixture of Experts (MoE) orientado a eficiencia de razonamiento, con pesos multimodales capaces de procesar imagen y texto de entrada (pipeline image-text-to-text). Esta versión concreta empaqueta los pesos en formato MLX safetensors cuantizados a 8 bits, con un total de 26.388.641.280 parámetros declarados en el repositorio de 18,1 GB.

La relevancia de esta ficha radica en que se trata de una distribución pensada específicamente para hardware Apple (chips de la serie M), donde MLX es el runtime nativo más eficiente. El autor etiqueta el modelo con términos como "reasoning-efficiency", "moe" y "nvfp4", lo que sugiere un diseño orientado a reducir el coste computacional del razonamiento sin sacrificar calidad. La licencia Apache 2.0 facilita su uso comercial y su integración en productos.

No obstante, la información pública disponible es muy limitada: la model card no incluye especificaciones detalladas de arquitectura, datos de entrenamiento ni resultados de benchmarks. Esta ficha recoge lo que puede verificarse a partir de los metadatos del repositorio y advierte explícitamente de los datos no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer multimodal (image-text-to-text) |
| Parametros totales | 26.388.641.280 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (esta version); el autor menciona tambien 4-bit y nvfp4 en las etiquetas |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo se presenta como un MoE multimodal con pipeline image-text-to-text, lo que implica un codificador visual acoplado a un decodificador de lenguaje con capas de expertos dispersos. Las etiquetas del repositorio incluyen "inkling2_loop" e "inkling-2-mini", lo que apunta a una familia de modelos denominada Inkling-2, aunque no se detalla en la información disponible qué innovación concreta introduce ese componente de bucle ("loop"). Tampoco se especifican el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO.

La etiqueta "nvfp4" sugiere que el modelo base o algunas de sus variantes emplean un formato de cuantización de 4 bits en punto flotante (probablemente NVFP4, el formato de NVIDIA para FP4), lo que encaja con un diseño orientado a eficiencia. Esta versión concreta, sin embargo, se distribuye en 8 bits para MLX. No se dispone de información sobre mecanismos de atención lineal, decodificación especulativa ni otras optimizaciones internas.

## Capacidades

- Generación de texto conversacional en inglés.
- Procesamiento multimodal de imagen y texto (image-text-to-text), lo que permite describir imágenes, responder preguntas sobre ellas o extraer información visual.
- Razonamiento de múltiples pasos, según la etiqueta "reasoning-efficiency".
- Arquitectura MoE con activación dispersa, orientada a reducir el coste por token.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según los metadatos.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Asistente multimodal en local para macOS: al estar empaquetado en MLX, puede ejecutarse en un Mac con chip M-series para tareas de descripción de imágenes y conversación, sin depender de la nube.
- Análisis de capturas de pantalla y documentos escaneados: el pipeline image-text-to-text permite extraer y resumir información de imágenes en un flujo de trabajo de escritorio.
- Prototipado de aplicaciones de razonamiento eficiente: la naturaleza MoE y las etiquetas de eficiencia lo hacen adecuado para experimentar con cargas de razonamiento donde el coste por token importa.
- Investigación sobre cuantización en Apple Silicon: sirve como caso de estudio de cómo un modelo MoE multimodal de ~26B parámetros se comporta cuantizado a 8 bits en MLX.
- Generación de descripciones accesibles: integración en herramientas que generan texto alternativo para imágenes en inglés.
- Evaluación comparativa de runtimes: útil para comparar MLX frente a otros backends en tareas multimodales sobre hardware Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: el repositorio ocupa 18,1 GB en 8 bits, por lo que se recomienda un mínimo de 24 GB de memoria unificada para inferencia con margen para el contexto y el codificador visual.
- GPU recomendadas: chips Apple Silicon con memoria unificada amplia (M2 Pro/Max, M3 Pro/Max, M4 Pro/Max). No está pensado para GPU NVIDIA o AMD, ya que el formato es MLX.
- ¿Cabe en GPU de consumo? Sí, en equipos Apple con al menos 24-32 GB de memoria unificada; no es compatible con GPU de consumo NVIDIA en este formato.
- Opciones de despliegue: MLX y mlx-vlm son los runtimes previstos; no se indica soporte para vLLM, llama.cpp, Ollama o TGI en esta versión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato |
|---|---|---|---|---|---|
| Caveling-2-mini-MLX-8bit | 26,4B (MoE) | no disponible | Si | Apache 2.0 | MLX safetensors 8-bit |
| Modelo base Caveling-2-mini | no disponible | no disponible | Si | Apache 2.0 | safetensors |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente sobre modelos de la misma familia o categoría para establecer una comparativa rigurosa.

## Limitaciones y advertencias

- Idiomas: solo inglés declarado; el rendimiento en castellano no está garantizado.
- Sesgos: no documentados en la información disponible; cabe esperar los sesgos propios de los datos de entrenamiento, que no se detallan.
- Alucinación: riesgo inherente a los modelos generativos; no se han publicado evaluaciones específicas.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datos de entrenamiento, no documentadas aquí.
- Contexto: longitud de contexto no disponible, lo que impide planificar cargas de trabajo con ventanas largas.
- Compatibilidad: formato MLX exclusivo para Apple Silicon; no usable directamente en ecosistemas CUDA.
- Madurez: repositorio con pocas descargas (193) y likes (3), lo que sugiere escasa validación comunitaria.
- Fecha de creación: los metadatos indican 2026-12-03, dato que conviene contrastar por posible anomalía en el registro.

## Enlaces

- Hugging Face: https://huggingface.co/caveman-so/caveling-2-mini-MLX-8bit
- Modelo base: https://huggingface.co/caveman-so/caveling-2-mini
- Repositorio MLX: no disponible
- Paper: no disponible
- Blog o demo: no disponible
