# lugman/Qwen2.5-1.5B-KK-SGR-Fable-No-Distance-GPT-OSS-Seed42

## Resumen

El modelo `lugman/Qwen2.5-1.5B-KK-SGR-Fable-No-Distance-GPT-OSS-Seed42` es un ajuste fino (fine-tuning) del modelo base `unsloth/Qwen2.5-1.5B-Instruct`, desarrollado por el usuario lugman. Se trata de un modelo de generación de texto de 1.543.714.304 parámetros (aproximadamente 1,5 mil millones) construido sobre la arquitectura Qwen2, una familia de transformers densos desarrollada originalmente por Alibaba. El ajuste se ha realizado empleando Unsloth, una librería de entrenamiento optimizado que acelera el proceso de fine-tuning, junto con la librería TRL de Hugging Face.

El modelo se publica con licencia Apache 2.0 y está orientado a conversación y generación de texto en inglés. El nombre del repositorio sugiere un ajuste específico con algún tipo de dato o configuración particular (los sufijos "KK-SGR-Fable-No-Distance-GPT-OSS-Seed42" apuntan a una semilla y a un dataset o experimento concreto), pero la model card no proporciona detalles sobre el dataset de entrenamiento, el número de tokens utilizados ni la metodología exacta del ajuste.

La relevancia de este modelo es limitada y circunstancial: se trata de un experimento de fine-tuning de autor individual, sin descargas ni interacciones registradas en el momento de redactar esta ficha. Su interés principal radica en servir como ejemplo de ajuste ligero sobre Qwen2.5-1.5B-Instruct y en su reducido tamaño, que permite ejecución en hardware de consumo, pero no cuenta con documentación técnica suficiente para evaluar su calidad o idoneidad en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (repo en safetensors; se puede cuantizar con herramientas estándar) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo se basa en Qwen2.5-1.5B-Instruct, un transformer denso de tipo decoder-only con atención causal estándar. La arquitectura Qwen2 incorpora innovaciones como RMSNorm, activación SwiGLU, atención con QKV bias y RoPE (Rotary Positional Embeddings) para codificar posiciones. El modelo base fue preentrenado por Alibaba con un corpus multilingüe y posteriormente ajustado con instrucciones y preferencias humanas (RLHF/DPO) para alinearlo conversacionalmente.

Sobre este modelo base, el autor lugman ha aplicado un fine-tuning adicional utilizando Unsloth y TRL, según indica la model card. No se especifica el dataset utilizado, el número de tokens de entrenamiento, la composición de los datos ni si se emplearon técnicas como LoRA, QLoRA o ajuste completo. El nombre del repositorio incluye "Seed42", lo que sugiere una semilla fija para reproducibilidad, y "No-Distance" y "GPT-OSS" apuntan a configuraciones experimentales no documentadas. No hay información sobre si se aplicaron etapas de RLHF o DPO adicionales en este ajuste.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Qwen2.5-1.5B-Instruct.
- Razonamiento básico y respuesta a instrucciones, limitado por el tamaño de 1,5B parámetros.
- Generación de código y matemáticas a nivel básico-intermedio, según las capacidades del modelo base.
- Soporte de tool calling y function calling: no confirmado en la documentación de este ajuste; el modelo base Qwen2.5-Instruct sí lo soporta, pero no hay evidencia de que se haya preservado tras el fine-tuning.
- Capacidades de agente y razonamiento multi-paso: no documentadas para este ajuste.
- Capacidades multilingües: limitadas al inglés según la model card, aunque el modelo base Qwen2.5 soporta múltiples idiomas.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Experimentación académica con fine-tuning ligero: el modelo sirve como ejemplo de ajuste sobre Qwen2.5-1.5B-Instruct con Unsloth, útil para reproducir pipelines de entrenamiento en entornos con recursos limitados.
- Prototipado rápido de chatbots en inglés: gracias a su tamaño de 1,5B parámetros, puede desplegarse en una GPU de consumo para pruebas de concepto conversacionales sin infraestructura dedicada.
- Generación de texto asistida en local: adecuado para tareas de redacción o resumen en inglés en entornos sin conexión, siempre que se validen las salidas.
- Evaluación comparativa de ajustes: útil como punto de comparación frente al modelo base para estudiar el efecto de fine-tunings específicos en tareas concretas.
- Docencia y formación: sirve para ilustrar el ciclo completo de ajuste fino con TRL y Unsloth en cursos de IA.
- Pruebas de integración con transformers y TGI: el modelo es compatible con text-generation-inference, lo que permite probar pipelines de despliegue estándar.
- Investigación sobre sesgos y alucinación en modelos pequeños: su tamaño reducido facilita el análisis de comportamientos no deseados en modelos ajustados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 3,1 GB solo para pesos (1,54B parámetros × 2 bytes), más overhead de activaciones y KV cache, lo que sitúa el total en torno a 4-5 GB.
- VRAM estimada en cuantización de 8 bits: aproximadamente 1,6 GB para pesos, con un total estimado de 2,5-3,5 GB.
- VRAM estimada en cuantización de 4 bits (GGUF Q4_K_M): aproximadamente 1 GB para pesos, con un total estimado de 1,5-2,5 GB.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para FP16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes. Cabe en GPUs de consumo como RTX 3050 (8 GB) en cuantización 4 bits.
- Opciones de despliegue: transformers, text-generation-inference (TGI), llama.cpp (previa conversión a GGUF), Ollama (previa conversión), vLLM.
- Latencia y throughput estimados: no disponibles en la documentación; en una RTX 4090 se espera un throughput alto (decenas de tokens por segundo) dado el reducido tamaño, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| lugman/Qwen2.5-1.5B-KK-SGR-Fable-No-Distance-GPT-OSS-Seed42 | 1,54B | No disponible | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen2.5-1.5B-Instruct (base) | 1,54B | 32.768 tokens (según documentación de Qwen) | Apache 2.0 | Hugging Face, ampliamente utilizado |
| Llama-3.2-1B-Instruct | 1,24B | 128.000 tokens | Llama 3.2 Community License | Hugging Face, muy utilizado |
| Gemma-2-2B-it | 2,6B | 8.192 tokens | Gemma Terms of Use | Hugging Face, ampliamente utilizado |

El modelo ajustado no presenta benchmarks públicos que permitan comparar su rendimiento con estas alternativas. Su principal diferencia frente al modelo base es el fine-tuning adicional, cuyos efectos no están documentados. Frente a Llama-3.2-1B-Instruct y Gemma-2-2B-it, el modelo de lugman carece de la validación y el soporte de comunidades amplias.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al derivar de Qwen2.5, puede heredar sesgos presentes en los datos de preentrenamiento del modelo base.
- Riesgo de alucinación: elevado en modelos de 1,5B parámetros, especialmente en tareas de razonamiento complejo o conocimiento factual.
- Limitaciones de contexto e idioma: la model card solo declara inglés; la longitud de contexto no está especificada y podría haberse visto alterada por el fine-tuning.
- Restricciones de licencia: licencia Apache 2.0, que permite uso comercial, pero el autor no ofrece garantías sobre el modelo ni sobre los datos de ajuste.
- Caveat para producción: el modelo tiene 0 descargas y 0 interacciones, no cuenta con evaluación independiente ni documentación del dataset de entrenamiento; no se recomienda su uso en producción sin una validación exhaustiva.
- El nombre del repositorio sugiere un experimento con configuración específica ("No-Distance", "GPT-OSS", "Seed42") cuyos detalles no se explican, lo que dificulta la reproducibilidad.
- No hay información sobre si el fine-tuning preservó las capacidades de tool calling o multilingües del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/lugman/Qwen2.5-1.5B-KK-SGR-Fable-No-Distance-GPT-OSS-Seed42
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-1.5B-Instruct
- Unsloth (GitHub): https://github.com/unslothai/unsloth
- TRL (Hugging Face): https://github.com/huggingface/trl
- Documentación de Qwen2.5: no disponible en la información proporcionada.
