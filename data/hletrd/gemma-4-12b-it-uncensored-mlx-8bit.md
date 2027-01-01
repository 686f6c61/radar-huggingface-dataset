# hletrd/gemma-4-12B-it-Uncensored-MLX-8bit

## Resumen
hletrd/gemma-4-12B-it-Uncensored-MLX-8bit es una versión cuantizada a 8 bits en formato MLX del modelo Google Gemma 4 12B Instruction-Tuned, modificada mediante técnicas de "abliteration" para eliminar restricciones de contenido. Lo publica el usuario hletrd en Hugging Face y está orientado a ejecución local en hardware de Apple Silicon a través del framework MLX y la librería mlx-vlm, que permite flujos multimodales (any-to-any). Se apoya en el modelo base google/gemma-4-12B-it, sobre el que aplica una cuantización a 8 bits y un proceso de abliteration para reducir refusals del modelo instructivo original.

La ficha del repositorio está sujeta a acceso restringido: requiere aceptar condiciones en Hugging Face antes de descargarla. El repo ocupa 12,8 GB y acumula 296 descargas y 0 likes desde su creación el 18 de diciembre de 2026 (última actualización el 29 de diciembre de 2026). Está etiquetado con la arquitectura gemma4_unified y la librería mlx, y se distribuye bajo licencia Apache-2.0. No se proporcionan datos de benchmarks, idiomas soportados ni curvas de rendimiento en la información disponible.

La relevancia de este tipo de publicación radica en que muestra el ecosistema de cuantización y ajuste comunitario sobre modelos de Google: usuarios finales adaptan el modelo a hardware Apple Silicon con MLX, eliminando filtros de contenido para aplicaciones de investigación y desarrollo donde se prefiere un modelo without refusals. No obstante, se debe evaluar con cautela la calidad y los riesgos asociados a la modificación (posible degradación de la seguridad y del rendimiento).

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | transformer (gemma4_unified) |
| Parametros totales | no verificado (el repo indica "recuento de parámetros sin verificar"; no se infiere tamaño) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (MLX) |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento
El modelo base google/gemma-4-12B-it es un transformer de la familia Gemma 4, ajustado para instrucciones (it) y publicado por Google. Sobre esa base, el autor hletrd aplica dos modificaciones: cuantización a 8 bits dentro del formato nativo de MLX y un proceso de abliteration para eliminar (o reducir) el comportamiento de rechazo (refusal) del modelo instructivo. El repositorio se identifica con la librería mlx y la etiqueta mlx-vlm, lo que indica soporte para flujos de visión-lenguaje y multimodalidad (pipeline any-to-any).

No se dispone de detalles sobre el dataset de entrenamiento del modelo base ni sobre el número de tokens, composición del corpus, fases de RLHF/DPO, ni sobre la metodología exacta de abliteration empleada (dirección vectorial, capas afectadas, etc.). La cuantización a 8 bits reduce el peso en disco a 12,8 GB, lo que permite inferencia en equipos Apple Silicon con memoria unificada. El campo de parámetros del repositorio figura como "unverified", por lo que no se puede asumir el número de parámetros ni extrapolar VRAM o latencia a partir de él.

## Capacidades
- Generación de texto y conversación multi-turno en formato instructivo.
- Procesamiento multimodal: el pipeline "any-to-any" y la etiqueta mlx-vlm sugieren soporte de entradas de imagen y texto (no verificable con datos proporcionados).
- Razonamiento conversacional y sígueme instrucciones, heredado de la variante "it" del modelo base.
- Comportamiento sin refusals (abliterated) para peticiones que el modelo instructivo original rechazaría; esto puede afectar a la coherencia y seguridad.
- Soporte de tool calling / function calling: no disponible (no se documenta en la información proporcionada).
- Soporte de agentes y multi-step reasoning: no disponible (no documentado).
- Capacidades multilingües: no disponibles.
- Capacidades de visión o audio: la etiqueta mlx-vlm sugiere visión; audio no disponible.

## Casos de uso
- Investigación en seguridad de LLM: evaluar cómo el abliteration afecta a las tasas de refusal, la coherencia y la tasa de alucinación comparando con el modelo base Gemma 4 12B-it; adecuado en un entorno controlado offline sobre Apple Silicon.
- Prototipado en Mac: desarrollar aplicaciones de chat locales con MLX y mlx-vlm para Apple Silicon sin GPU externa, aprovechando la cuantización a 8 bits para reducir el consumo de memoria unificada.
- Experimentación con prompts sin filtros: estudios sobre jailbreaks y robustez donde se necesita un modelo que no aplique rejection policies, siempre dentro de marcos legales y éticos de investigación.
- Evaluación comparativa de cuantizaciones: medir la pérdida de calidad al cuantizar a 8 bits en MLX frente a pesos fp16/bf16, usando pipelines de evaluación reproducibles.
- Punto de partida para fine-tuning comunitario: el modelo puede servir como base para LoRA/adapter tuning en MLX (aunque no se documenta soporte explícito).
- Demostraciones de conocimiento de directrices: comparar respuestas de un modelo alineado con un modelo abliterado para estudiar la alineación de los modelos instructivos.
- Generación de contenido creativo y roleplay: uso local privado para escritura creativa donde el usuario acepta la ausencia de filtros (con las precauciones legales pertinentes).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM / memoria unificada: el repo pesa 12,8 GB en disco, lo que orienta a una inferencia de 8 bits que requiere aproximadamente 12–14 GB de memoria en Apple Silicon (estimación basada en el tamaño del repo; no hay datos oficiales verificados).
- GPU recomendadas: Apple Silicon con memoria unificada (M1/M2/M3/M4 con configuración de 16 GB o superior; se recomienda 24–32 GB para contexto y activaciones).
- ¿Cabe en GPU consumer? No está documentado soporte para GPU NVIDIA/A100/H100 en el repo (la librería es mlx, específica de Apple Silicon); para GPUs convencionales no disponible.
- Opciones de despliegue: MLX (librería declarada), mlx-vlm (etiqueta), y potencialmente convertido a GGUF/llama.cpp/Ollama mediante herramientas externas (no documentado oficialmente en el repo). vLLM y TGI: no disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hletrd/gemma-4-12B-it-Uncensored-MLX-8bit | no verificado (12B nominal por nombre) | no disponible | no disponible | Apache-2.0 | Gated en HF |
| google/gemma-4-12B-it (modelo base) | 12B (según nombre) | no disponible | no disponible | no disponible (no confirmado en esta ficha) | no verificado |
| Otras cuantizaciones MLX de Gemma 4 | no disponible | no disponible | no disponible | Apache-2.0 (presumible por tag) | no disponible |

La comparativa exhaustiva con alternativas concretas (por ejemplo, Llama 3.x 8B/12B, Mistral 7B/12B, Qwen 2.5 14B) no se ha realizado por falta de datos de rendimiento y contexto del modelo. Para elegir entre la variante alineada y la abliterated, se recomienda comparar curvas de refusal, tasas de alucinación y evaluaciones de seguridad en muestras propias.

## Limitaciones y advertencias
- El proceso de abliteration no está documentado; el modelo puede degradar su coherencia, aumentar alucinaciones o producir contenido inseguro que el original evitaba.
- Es un modelo instruido modificado por la comunidad; no hay validación oficial de Google ni de un equipo de eval independiente.
- Licencia Apache-2.0 declarada en el tag del repo; falta constatar las condiciones de la licencia del modelo base google/gemma-4-12B-it, que puede tener términos adicionales de uso y restricciones para usos prohibidos.
- El acceso al repo está restringido (gated), lo que puede limitar la distribución y el uso comercial si no se aceptan las condiciones.
- El campo de parámetros está "sin verificar": no debe asumirse el tamaño 12B para el dimensionado de hardware; usar el tamaño del repo (12,8 GB) como referencia aproximada.
- No hay datos de idiomas soportados, ni de longitud de contexto, ni de benchmarks oficiales; la evaluación previa a producción es imprescindible.
- La librería MLX es específica de Apple Silicon; el despliegue en servidores NVIDIA/Linux no está documentado.
- Ausencia total de control editorial sobre el modelo (0 likes, 296 descargas) no indica calidad; auditar antes de usar en aplicaciones de cara al usuario.

## Enlaces
- Hugging Face: https://huggingface.co/hletrd/gemma-4-12B-it-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Paper de referencia (arXiv:2607.02770): https://arxiv.org/abs/2607.02770
- Librería MLX: https://github.com/ml-explore/mlx
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
