# iare-10044-maryswarna-gade/medical-slm-lora

## Resumen

medical-slm-lora es un ajuste fino (fine-tuning) del modelo Qwen2.5-1.5B-Instruct, desarrollado por el usuario iare-10044-maryswarna-gade y publicado en Hugging Face bajo licencia Apache 2.0. El modelo parte de la versión cuantizada a 4 bits del Qwen2.5-1.5B-Instruct de Alibaba (unsloth/Qwen2.5-1.5B-Instruct-bnb-4bit) y ha sido entrenado con la librería Unsloth, que según el autor permite un entrenamiento "2x más rápido". El nombre sugiere un ajuste orientado al dominio médico, aunque la model card no documenta el dataset ni el objetivo concreto del entrenamiento.

Se trata de un transformer decoder-only de la familia Qwen2, con 1.500 millones de parámetros, diseñado para generación de texto. El repositorio ocupa 0,1 GB y contiene pesos en formato safetensors, lo que es coherente con un adaptador LoRA o con pesos fusionados de pequeño tamaño. El modelo declara únicamente el idioma inglés y no cuenta con descargas ni valoraciones en el momento de redactar esta ficha.

Su relevancia es limitada: se trata de un experimento de ajuste fino de un modelo base pequeño y ampliamente conocido, sin benchmarks publicados ni documentación técnica detallada. Resulta útil como referencia para quienes quieran reproducir un pipeline de fine-tuning con Unsloth sobre Qwen2.5-1.5B, pero no como modelo listo para producción sin una evaluación adicional.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parámetros totales | 1.500 millones (modelo base) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base Qwen2.5-1.5B soporta 32.768 tokens, pero la model card no lo confirma) |
| Tipos de cuantización | no disponible (el modelo base de partida está en bnb-4bit; el repo publica safetensors) |
| Idiomas soportados | inglés (declarado) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en Qwen2, la arquitectura transformer decoder-only de Alibaba, con atención multi-cabeza estándar y normalización RMSNorm. El punto de partida es la variante Instruct de 1.500 millones de parámetros cuantizada a 4 bits con bitsandbytes (bnb-4bit), sobre la que se aplicó un ajuste fino supervisado (SFT) mediante la librería Unsloth y el framework TRL. No se especifica si se empleó LoRA, QLoRA u otra técnica de parametrización eficiente, ni el número de tokens de entrenamiento, la composición del dataset o si hubo fases de RLHF o DPO adicionales.

La única innovación documentada es el uso de Unsloth, que según el autor acelera el entrenamiento aproximadamente 2 veces respecto a un pipeline convencional. No hay información sobre la composición del corpus médico, la longitud de las secuencias de entrenamiento ni los hiperparámetros utilizados. Tampoco se documenta si los pesos publicados son un adaptador LoRA o una fusión completa con el modelo base.

## Capacidades

- Generación de texto en inglés, heredada del Qwen2.5-1.5B-Instruct base.
- Razonamiento básico y respuesta a instrucciones, presumiblemente orientado al dominio médico por el nombre del modelo, aunque no hay evidencia documentada.
- Soporte de tool calling y function calling: no disponible en la documentación, aunque el modelo base Qwen2.5-Instruct lo soporta de forma nativa.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingües: limitadas al inglés según la model card, aunque el modelo base Qwen2.5 es multilingüe.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Prototipado de asistentes clínicos: el modelo puede usarse como base para experimentar con respuestas a preguntas médicas en inglés, siempre con supervisión humana y sin uso clínico real.
- Investigación en fine-tuning eficiente: sirve como ejemplo reproducible de un pipeline Unsloth + TRL sobre Qwen2.5-1.5B, útil para equipos que quieran replicar la metodología.
- Clasificación y extracción de información en textos médicos: con un ajuste adicional, podría adaptarse a tareas de etiquetado de entidades o resumen de informes.
- Generación de documentación sanitaria: borradores de notas o resúmenes en inglés, sujetos a revisión por personal cualificado.
- Educación y simulación: generación de preguntas y respuestas para materiales formativos en inglés.
- Evaluación comparativa de modelos pequeños: como referencia en estudios sobre el impacto del fine-tuning en dominios especializados con modelos de 1,5B parámetros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 3 GB para los pesos del modelo base de 1,5B parámetros.
- VRAM estimada en cuantización 4 bits: aproximadamente 1 GB para los pesos, más overhead de activaciones y contexto.
- GPU recomendadas: cualquier GPU consumer con al menos 4-6 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente para inferencia en cuantización; A100 o H100 no son necesarias.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas modernas con 6 GB o más.
- Opciones de despliegue: transformers, vLLM, llama.cpp (previa conversión a GGUF), Ollama (previa conversión), TGI (el tag text-generation-inference está presente).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| medical-slm-lora | 1,5B | no disponible | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens | Apache 2.0 | Hugging Face, ampliamente usado |
| Llama 3.2 1B Instruct | 1,2B | 128.000 tokens | Llama 3.2 Community License | Hugging Face, Meta |
| Gemma 2 2B Instruct | 2,6B | 8.192 tokens | Gemma Terms of Use | Hugging Face, Google |

El modelo se diferencia del Qwen2.5-1.5B-Instruct original únicamente por el ajuste fino, sin que se hayan publicado métricas que demuestren una mejora. Frente a Llama 3.2 1B y Gemma 2 2B, ofrece menor contexto documentado y menor ecosistema de validación.

## Limitaciones y advertencias

- No hay benchmarks ni evaluación publicada: se desconoce si el ajuste fino mejora o degrada el rendimiento respecto al modelo base.
- Riesgo elevado de alucinación en contenido médico, especialmente peligroso si se usa sin supervisión profesional.
- La model card no documenta el dataset de entrenamiento, lo que impide evaluar sesgos y cobertura.
- Idioma limitado al inglés según la documentación; el uso en castellano no está garantizado.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de validación clínica hace desaconsejable su uso en producción sanitaria.
- El modelo base está cuantizado a 4 bits en el punto de partida, lo que puede introducir pérdida de precisión adicional.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso ni validación por parte de la comunidad.
- No se especifica si los pesos son un adaptador LoRA o una fusión completa, lo que complica su integración directa con transformers.

## Enlaces

- Hugging Face: https://huggingface.co/iare-10044-maryswarna-gade/medical-slm-lora
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-1.5B-Instruct-bnb-4bit
- Unsloth: https://github.com/unslothai/unsloth
- Qwen2.5 (Alibaba): https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
