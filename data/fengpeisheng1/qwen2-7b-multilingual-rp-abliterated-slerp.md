# fengpeisheng1/Qwen2-7B-Multilingual-RP-abliterated-slerp

## Resumen

Qwen2-7B-Multilingual-RP-abliterated-slerp es un modelo de lenguaje obtenido mediante la fusión de dos modelos derivados de Qwen2-7B: maywell/Qwen2-7B-Multilingual-RP (un ajuste fino orientado a role-play multilingüe) e informatiker/Qwen2-7B-Instruct-abliterated (una variante "abliterated" del instructivo oficial, con las direcciones de rechazo eliminadas). El autor de la ficha es fengpeisheng1 y la fusión se ha realizado con LazyMergekit usando el método SLERP sobre los 28 bloques del transformer.

El propósito declarado de la fusión es combinar el perfil conversacional y multilingüe del modelo de role-play con la ausencia de rechazos del modelo abliterated, de modo que el resultado mantenga fluidez en diálogo creativo sin las negativas típicas del instructivo original. Es, por tanto, un modelo orientado a generación de texto conversacional y narrativa, no a tareas de razonamiento técnico o código.

El modelo tiene 7.615.616.512 parámetros (aproximadamente 7,6 mil millones) en bfloat16, con un tamaño de repositorio de 15,2 GB. No hay información publicada sobre licencia, idiomas soportados ni pipeline en la model card, y el repositorio no registra descargas ni interacciones en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2), fusión por SLERP de dos checkpoints Qwen2-7B |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (el modelo base Qwen2-7B soporta 32.768 tokens, dato no confirmado para esta fusión) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; al ser arquitectura Qwen2 es compatible con GGUF/AWQ/GPTQ vía herramientas externas, no verificado por el autor) |
| Idiomas soportados | no disponible (el componente de role-play se describe como multilingüe, sin lista oficial) |
| Licencia | no disponible |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2-7B: un transformer decoder-only con atención de consultas agrupadas (GQA), RoPE y normalización RMSNorm. El checkpoint publicado no es un entrenamiento nuevo, sino una interpolación de pesos. La configuración SLERP especifica un rango de capas [0, 28] para ambos modelos fuente, con el modelo de role-play como base y un parámetro t variable por tipo de módulo: en los módulos de self-attention el valor t recorre [0, 0.3, 0.5, 0.7, 1] y en los módulos MLP recorre [1, 0.7, 0.5, 0.3, 0], con un valor por defecto de 0.5 para el resto. Esto significa que las capas iniciales están más influidas por el modelo abliterated en atención y por el de role-play en MLP, invirtiéndose la tendencia en las capas finales.

No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF o DPO aplicados a esta fusión concreta, ya que el autor no documenta nada más allá de la configuración de mergekit. Tampoco se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.). El resultado es un modelo bfloat16 de aproximadamente 15 GB, coherente con un Qwen2-7B sin cuantizar.

## Capacidades

- Generación de texto conversacional y narrativo, con énfasis en diálogo multi-turno y role-play.
- Capacidad multilingüe heredada del componente maywell/Qwen2-7B-Multilingual-RP, aunque sin lista oficial de idiomas.
- Ausencia de rechazos por alineación, heredada del componente abliterated, lo que permite abordar temáticas que el instructivo original declinaría.
- Soporte de plantilla de chat de Qwen2 (apply_chat_template con roles user/assistant/system), tal como muestra el ejemplo de uso de la model card.
- No se documenta soporte de tool calling, function calling, agentes, modo thinking, visión ni audio en la información disponible.

## Casos de uso

- Role-play y narrativa interactiva: el modelo está pensado para mantener personajes y tonos consistentes en conversaciones largas, gracias a la fusión con un ajuste específico de role-play multilingüe.
- Generación creativa de ficción: útil para redactar relatos, diálogos y escenas donde el modelo abliterated evita negativas que romperían la continuidad narrativa.
- Prototipado de asistentes conversacionales sin restricciones de contenido: adecuado en entornos de investigación donde se quiere estudiar el comportamiento del modelo ante peticiones sensibles sin la capa de rechazo del instructivo.
- Traducción y conversación multilingüe informal: el componente de role-play está orientado a varios idiomas, por lo que puede emplearse en diálogos coloquiales entre lenguas, siempre validando la calidad por idioma.
- Simulación de personajes para videojuegos o experiencias interactivas: la plantilla de chat de Qwen2 permite integrarlo en motores de diálogo con historial de conversación.
- Investigación sobre fusión de modelos: sirve como caso de estudio de SLERP con parámetros t por módulo, útil para reproducir y comparar estrategias de merge.
- Generación de contenido para pruebas de robustez y seguridad: al carecer de rechazos, es útil como modelo "sin alineación" en evaluaciones de red teaming.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada en bfloat16: en torno a 15-16 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda un mínimo de 20-24 GB para inferencia cómoda.
- VRAM estimada en cuantización de 8 bits: aproximadamente 8-9 GB; en 4 bits, en torno a 4,5-5 GB (estimaciones basadas en el tamaño de parámetros, no verificadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para bfloat16 sin compromisos; RTX 4090 (24 GB) para bfloat16 ajustado o fp16.
- GPU de consumo: cabe en RTX 4090 en bfloat16 con margen limitado; en RTX 3090 (24 GB) también; en GPUs de 16 GB (RTX 4080, 4060 Ti 16 GB) solo con cuantización de 8 bits; en 12 GB o menos, requiere 4 bits.
- Opciones de despliegue: transformers (ejemplo oficial de la model card), vLLM y TGI para servir en producción (compatibles con arquitectura Qwen2, no verificados por el autor), llama.cpp/Ollama mediante conversión a GGUF (no publicada en el repositorio).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2-7B-Multilingual-RP-abliterated-slerp | 7,6 B | no disponible | Role-play multilingüe sin rechazos (fusión) | no disponible | Hugging Face |
| maywell/Qwen2-7B-Multilingual-RP | 7,6 B | no disponible | Role-play multilingüe | no disponible | Hugging Face |
| informatiker/Qwen2-7B-Instruct-abliterated | 7,6 B | no disponible | Instructivo sin rechazos | no disponible | Hugging Face |
| Qwen2-7B-Instruct (oficial) | 7,6 B | 32.768 tokens | Instructivo generalista | Apache 2.0 | Hugging Face |

La comparativa se limita a los modelos fuente y al instructivo oficial, ya que no hay datos de rendimiento publicados para esta fusión. La diferencia principal frente al instructivo oficial es la ausencia de capa de rechazo y el sesgo hacia diálogo creativo; frente a los modelos fuente, la fusión mezcla ambos perfiles mediante SLERP.

## Limitaciones y advertencias

- Ausencia de rechazos: el componente abliterated elimina las direcciones de rechazo, por lo que el modelo puede generar contenido dañino, ofensivo o inseguro sin filtros. No es apto para producción orientada al público sin moderación externa.
- Riesgo de alucinación: al ser una fusión de modelos de 7B sin benchmarks publicados, la fiabilidad factual no está verificada y es previsible que sea limitada en tareas de conocimiento.
- Idiomas no documentados: aunque el componente de role-play se describe como multilingüe, no hay lista oficial de idiomas ni evaluación de calidad por lengua.
- Licencia no disponible: no se puede confirmar el uso comercial. Al derivar de Qwen2 (Apache 2.0) y de dos ajustes finos cuyas licencias no se detallan en esta ficha, conviene verificar las licencias de los modelos fuente antes de cualquier uso comercial.
- Contexto no confirmado: la model card no especifica la longitud de contexto efectiva de la fusión; el valor de 32.768 tokens del Qwen2-7B base no está garantizado tras el merge.
- Sin cuantizaciones publicadas: no hay GGUF, AWQ ni GPTQ en el repositorio, lo que obliga a convertirlas manualmente para despliegue en GPUs de consumo.
- Sin tracción ni validación comunitaria: cero descargas y cero likes en el momento de la ficha, sin evaluaciones independientes.
- Fecha de creación anómala (2026-12-11) en los metadatos de Hugging Face, lo que sugiere que el repositorio puede ser reciente o tener metadatos inconsistentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fengpeisheng1/Qwen2-7B-Multilingual-RP-abliterated-slerp
- Modelo fuente 1: https://huggingface.co/maywell/Qwen2-7B-Multilingual-RP
- Modelo fuente 2: https://huggingface.co/informatiker/Qwen2-7B-Instruct-abliterated
- LazyMergekit (Colab): https://colab.research.google.com/drive/1obulZ1ROXHjYLn6PPZJwRR6GzgQogxxb?usp=sharing
