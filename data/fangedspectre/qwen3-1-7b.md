# FangedSpectre/Qwen3-1.7B

## Resumen

Qwen3-1.7B es un modelo de lenguaje causal denso de 1.700 millones de parámetros (1.400 millones sin contar los embeddings) desarrollado por el equipo Qwen de Alibaba. Esta ficha corresponde a la réplica publicada por el usuario FangedSpectre en Hugging Face, que es un fine-tune de Qwen/Qwen3-1.7B-Base con licencia Apache 2.0 y formato safetensors, orientado a generación de texto y conversación.

El modelo destaca por soportar conmutación entre modo de razonamiento (etiquetas think) y modo directo dentro del mismo modelo, además de capacidades de agentes, tool calling y soporte declarado de más de 100 idiomas. Con 32.768 tokens de contexto y 28 capas, está pensado para despliegues ligeros en GPU de consumo o entornos con recursos limitados.

Su relevancia actual radica en que permite obtener razonamiento de tipo cadena de pensamiento y capacidades de agente en un tamaño de 1.7B, lo que lo hace viable para inferencia local y para aplicaciones donde el coste por token y la latencia son críticos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), 28 capas, GQA con 16 cabezas de consulta y 8 de clave/valor |
| Parámetros totales | 2.031.739.904 según metadatos del Hub (1.7B nominales; 1.4B sin embeddings) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantización | No disponible en la información proporcionada (el repo contiene safetensors; las herramientas externas como llama.cpp, Ollama o MLX-LM permiten cuantizaciones estándar) |
| Idiomas soportados | Más de 100 idiomas y dialectos según la model card (no se detalla la lista) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 4.1 GB) |

## Arquitectura y entrenamiento

Se trata de un transformer causal denso de la familia Qwen3, con 28 capas y atención con Grouped Query Attention (16 cabezas de consulta y 8 de clave/valor), lo que reduce el coste de memoria de la caché KV respecto a la atención multi-cabeza completa. El modelo base es Qwen/Qwen3-1.7B-Base, entrenado en dos fases: preentrenamiento y postentrenamiento (la model card indica "Pretraining & Post-training").

La innovación principal de la familia Qwen3 es la conmutación sin fricción entre modo de razonamiento y modo directo mediante el parámetro `enable_thinking` en la plantilla de chat. En modo razonamiento el modelo genera contenido envuelto en etiquetas think antes de la respuesta final; en modo directo responde sin ese bloque. La model card menciona mejoras en razonamiento, alineación con preferencias humanas, capacidades de agente y multilingüismo, pero no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO. Tampoco se especifican innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y conversación multi-turno con plantilla de chat.
- Razonamiento explícito en modo thinking (etiquetas think) y modo directo conmutables por petición.
- Razonamiento matemático y lógico, con mejoras declaradas frente a QwQ en modo thinking y frente a Qwen2.5 instruct en modo directo.
- Generación y comprensión de código.
- Tool calling y function calling, integrable con herramientas externas en ambos modos.
- Capacidades de agente y razonamiento multi-paso.
- Soporte multilingüe declarado de más de 100 idiomas y dialectos, con instrucciones y traducción.
- Alineación orientada a escritura creativa, role-playing e instrucciones complejas.
- Sin capacidades de visión ni audio según la información disponible.

## Casos de uso

- Asistente conversacional local: con 32.768 tokens de contexto y un tamaño de 1.7B, puede gestionar conversaciones multi-turno en portátiles o equipos con GPU de gama media, manteniendo historial largo sin truncar.
- Agente con herramientas en producción: el soporte de tool calling en ambos modos permite integrarlo en pipelines donde el modelo decide cuándo invocar APIs externas y cuándo responder directamente.
- Generación de código asistida: puede usarse como autocompletado o revisión de código en entornos de desarrollo, con modo thinking para tareas de depuración compleja.
- Resolución de problemas matemáticos y lógicos: el modo thinking permite obtener cadenas de razonamiento verificables antes de la respuesta final, útil en tutoría educativa o validación automática.
- Traducción y atención multilingüe: el soporte declarado de más de 100 idiomas lo hace adecuado para sistemas de traducción automática o atención al cliente en varios idiomas.
- Clasificación y extracción de información estructurada: su tamaño reducido permite desplegarlo en batch sobre grandes volúmenes de documentos con coste bajo por token.
- Prototipado de agentes multi-paso: útil en investigación para evaluar estrategias de razonamiento y planificación antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite al blog, GitHub y documentación de Qwen para evaluaciones detalladas, pero no incluye cifras concretas en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): aproximadamente 4 GB de pesos más la caché KV, alrededor de 4,5-5 GB en total.
- VRAM estimada con cuantización de 8 bits: aproximadamente 2,5-3 GB.
- VRAM estimada con cuantización de 4 bits: aproximadamente 1,5-2 GB.
- GPU recomendadas para servidor: A100, H100 o L40S, aunque el modelo es pequeño y no requiere estas GPU para funcionar; son útiles para alto throughput en batch.
- GPU de consumo: cabe holgadamente en RTX 4090, RTX 4080, RTX 3090 y RTX 3080; también en GPUs con 8 GB o menos si se cuantiza a 4 bits.
- Opciones de despliegue: vLLM (>=0.8.5, con `--enable-reasoning --reasoning-parser deepseek_r1`), SGLang (>=0.4.6.post1, con `--reasoning-parser qwen3`), Ollama, LMStudio, llama.cpp, MLX-LM y KTransformers. También es compatible con text-generation-inference y endpoints compatibles.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modo razonamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B (esta ficha) | 1.7B (1.4B sin embeddings) | 32.768 | Sí, conmutable | Apache 2.0 | Hugging Face |
| Qwen3-1.7B-Base (modelo base) | 1.7B | 32.768 | No (base) | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1.5B | 32.768 | No | Apache 2.0 | Hugging Face |
| Llama 3.2 1B Instruct | 1.2B | 128.000 | No | Llama 3.2 Community | Hugging Face |

La comparativa se basa en datos públicos de la familia Qwen y de modelos de tamaño equivalente; los benchmarks concretos de esta réplica no están disponibles.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada; como todo modelo entrenado con datos web, puede reflejar sesgos de género, cultura o idioma.
- Riesgo de alucinación: presente como en cualquier LLM de este tamaño; el modo thinking puede reducir errores en tareas estructuradas, pero no los elimina.
- Limitaciones de contexto: 32.768 tokens; las tareas que requieran ventanas mayores necesitarán truncado o recuperación externa.
- Repeticiones infinitas: la model card advierte explícitamente de este problema y recomienda ajustar los parámetros de muestreo y fijar `presence_penalty` en 1.5.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; conviene revisar el enlace de licencia del modelo base.
- Caveat de producción: es una réplica publicada por un tercero (FangedSpectre) con 52 descargas y 0 likes; para producción se recomienda validar el comportamiento frente al Qwen3-1.7B oficial y comprobar que el fine-tune no haya degradado capacidades.
- Requiere transformers >= 4.51.0; versiones anteriores fallan con `KeyError: 'qwen3'`.
- Idiomas: aunque se declaran más de 100, no se detalla el nivel de calidad por idioma; conviene evaluar el idioma objetivo antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/FangedSpectre/Qwen3-1.7B
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Licencia: https://huggingface.co/Qwen/Qwen3-1.7B/blob/main/LICENSE
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub: https://github.com/QwenLM/Qwen3
- Documentación: https://qwen.readthedocs.io/en/latest/
- Chat: https://chat.qwen.ai/
- Paper (arXiv): https://arxiv.org/abs/2505.09388
