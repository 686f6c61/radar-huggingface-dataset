# nassimjp/Breshna-ABI-12B

## Resumen

Breshna-ABI-12B (برېښنا ابي) es un modelo de lenguaje de 12.000 millones de parámetros especializado en pastún (ps) y english (en), desarrollado por Nasibullah Nassim (nassimjp) bajo el paraguas de iPashto Lab. Se trata de un fine-tuning por LoRA y SFT del modelo base google/gemma-4-12b-it, con el objetivo de mejorar la fluidez, la ortografía estándar del pastún y el razonamiento bilingüe en un modelo de tamaño medio.

El modelo nace de la necesidad de contar con un asistente conversacional que use pastún idiomático y normativo, evitando calcos del urdu o traducciones literales, y que además conserve las capacidades del modelo base de Google para instrucciones, resúmenes, traducción y escritura creativa. La ficha técnica y la model card destacan el uso de Unsloth y Hugging Face TRL para el entrenamiento, con 61.676 pasos y una tasa de aprendizaje de 3e-5.

Su relevancia radica en que cubre una lengua con recursos limitados dentro de los grandes modelos abiertos, ofreciendo una ventana de contexto amplia heredada de Gemma 4 y una licencia Apache 2.0 sobre el repositorio, aunque los pesos base siguen sujetos a los términos de uso de Google.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Gemma 4 (image-text-to-text) |
| Parametros totales | 12B (según nombre del modelo; no disponible verificación) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF no publicadas) |
| Idiomas soportados | ps (pastún), en (inglés) |
| Licencia | Apache 2.0 (repositorio); pesos base sujetos a Gemma Terms of Use |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo se construye sobre google/gemma-4-12b-it, un transformer multimodal de tipo image-text-to-text con 12.000 millones de parámetros. El ajuste fino se realizó mediante LoRA y SFT supervisado con Unsloth y Hugging Face TRL, alcanzando 61.676 pasos con learning rate de 3e-5. No se especifican en la información disponible detalles sobre la composición del dataset de SFT, la longitud de contexto máxima ni si se aplicaron etapas posteriores de RLHF o DPO.

La innovación principal reside en el corpus de ajuste orientado a ortografía estándar del pastún (por ejemplo, preferencia por ي frente a ئ de influencia urdu) y a la fluidez natural en registro coloquial y culturalmente contextualizado. Al conservar la estructura multimodal del modelo base, el modelo puede procesar entradas de texto e imagen-texto, aunque la model card enfatiza su uso conversacional y de generación de texto.

## Capacidades

- Generación de texto en pastún y en inglés con registro conversacional e idiomático.
- Instrucciones conversacionales multi-turno y roleplay con system prompt.
- Traducción entre pastún e inglés, con atención a ortografía estándar y evita calcos.
- Resumen de textos y问答 (Q&A) general en ambos idiomas.
- Escritura creativa en pastún.
- Capacidades heredadas de Gemma 4: procesamiento image-text-to-text y razonamiento multimodal básico.
- Integración con chat templates de transformers (apply_chat_template).
- No hay evidencia de soporte de tool calling, agentes ni modo de pensamiento explícito en la información disponible.
- Capacidades multilingües limitadas a ps y en; otros idiomas no están garantizados.

## Casos de uso

- Atención al cliente en pastún: el modelo puede gestionar conversaciones multi-turno con un system prompt que fije persona y tono, gracias a su ajuste conversacional y al contexto extendido del modelo base (longitud exacta no disponible).
- Traducción profesional ps↔en: útil para traducir documentos administrativos o periodísticos manteniendo ortografía estándar del pastún, tal como demuestra el ejemplo de la model card con "Cosmic Lightning" → «کايناتي برېښنا».
- Generación de contenido editorial y redes sociales en pastún: redacción de publicaciones y textos breves con registro natural, apoyada en la capacidad de la persona "big sister" definida en el sistema.
- Educación y tutoría bilingüe: resolución de dudas en pastún con explicaciones en inglés cuando el usuario lo solicite, aprovechando el razonamiento bilingüe.
- Prototipado de asistentes locales en entornos con transformers: carga directa con AutoModelForCausalLM y chat template, adecuado para demos y pruebas de concepto.
- Investigación lingüística sobre pastún: generación de textos controlados para estudiar ortografía estándar o variantes dialectales mediante prompts específicos.
- Análisis image-text-to-text: aunque no es el foco de la model card, la arquitectura Gemma 4 permite tareas básicas de comprensión de imagen con texto en inglés o pastún.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo tiene 12B parámetros y un repositorio de 24,0 GB, lo que sugiere pesos en bfloat16 (~24 GB). Para inferencia en bfloat16 se necesitan aproximadamente 24-28 GB de VRAM; con cuantización de 8 bits, alrededor de 14-16 GB; con 4 bits, alrededor de 8-10 GB (estimaciones basadas en tamaño, no en datos publicados).
- GPUs recomendadas: A100 40GB/80GB, H100 80GB o RTX 4090 24GB para bfloat16 con técnicas de offload; RTX 3090/4080 o similares de 16-24 GB con cuantización.
- Cabe en GPU de consumo: sí, con cuantización de 4 u 8 bits en RTX 4090, 3090 o 4080; en tarjetas de 12-16 GB será necesario cuantización más agresiva o offloading a CPU.
- Opciones de despliegue: transformers (soporte oficial en la model card), vLLM y TGI son compatibles con modelos safetensors de arquitectura Gemma; llama.cpp/Ollama requerirían conversión a GGUF no publicada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Breshna-ABI-12B | 12B | no disponible | ps, en | Apache 2.0 (base Gemma Terms) | Hugging Face |
| google/gemma-4-12b-it | 12B | no disponible | multilingüe (nativo) | Gemma Terms of Use | Hugging Face |
| Otros modelos especializados en pastún de ~12B | no disponible | no disponible | ps | no disponible | no disponible |

La comparativa más directa es con el modelo base google/gemma-4-12b-it: Breshna-ABI añade especialización en pastún con ortografía estándar, pero hereda las restricciones de la licencia Gemma. No se dispone de datos de benchmarks comparativos en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinación: como todo modelo de 12B, puede generar inexactitudes fácticas en temas de nicho; la model card recomienda verificar en contextos académicos, médicos o legales.
- Sesgos: no se documentan sesgos específicos, pero el entrenamiento en pastún puede reflejar sesgos culturales o regionales del dataset de ajuste (no disponible su composición).
- Idiomas: soporte garantizado solo para ps y en; el rendimiento en otros idiomas no está evaluado.
- Licencia: el repositorio es Apache 2.0, pero los pesos base de Gemma están sujetos a Google Gemma Terms of Use, lo que impone restricciones adicionales para uso comercial.
- Longitud de contexto y cuantizaciones: no disponibles; debe verificarse antes de producción.
- Compatibilidad de despliegue: sin conversión a GGUF publicada, llama.cpp/Ollama requerirían trabajo adicional.
- Sin benchmarks publicados: la calidad relativa frente a otros modelos no está cuantificada.

## Enlaces

- Hugging Face: https://huggingface.co/nassimjp/Breshna-ABI-12B
- Modelo base: https://huggingface.co/google/gemma-4-12b-it
- Perfil del autor: https://huggingface.co/nassimjp
- Repositorio Unsloth: https://github.com/unslothai/unsloth
- Repositorio de referencia del autor ABI: https://huggingface.co/nassimjp/ABI
