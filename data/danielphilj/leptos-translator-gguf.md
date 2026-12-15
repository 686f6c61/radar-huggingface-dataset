# danielphilj/leptos-translator-gguf

## Resumen

`leptos-translator-gguf` es un modelo de lenguaje de 7.615.616.512 parámetros (aproximadamente 7,6 mil millones) publicado por el usuario danielphilj en Hugging Face, distribuido exclusivamente en formato GGUF para su uso con llama.cpp y Ollama. Según la model card, se trata de un ajuste fino (finetuning) del modelo base Qwen2.5-Coder-7B-Instruct, convertido a GGUF mediante Unsloth. El nombre sugiere un propósito de traducción orientado al framework Leptos, aunque la model card no documenta explícitamente la tarea de entrenamiento.

El modelo está etiquetado con `qwen2`, `llama.cpp`, `unsloth`, `endpoints_compatible` y `conversational`, lo que indica que conserva la interfaz conversacional del Qwen2.5-Coder-7B-Instruct original. El repositorio ocupa 4,7 GB y contiene un único archivo de pesos cuantizado en Q4_K_M, además de un Modelfile para Ollama. Es relevante para desarrolladores que quieran desplegar localmente un asistente de código/traducción especializado sin depender de infraestructura en la nube, aunque la ausencia de licencia explícita y de documentación técnica limita su uso en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen2.5-Coder-7B-Instruct) |
| Parámetros totales | 7.615.616.512 (~7,6 mil millones) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q4_K_M (único archivo publicado) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5-Coder-7B-Instruct, con atención causal estándar y mecanismos de RoPE propios de la familia Qwen2. La model card únicamente indica que fue ajustado mediante Unsloth y posteriormente convertido a GGUF; no se detallan el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO o SFT. Tampoco se documentan innovaciones técnicas específicas del ajuste.

El único artefacto de pesos publicado es `Qwen2.5-Coder-7B-Instruct.Q4_K_M.gguf`, cuantizado en Q4_K_M, lo que reduce el tamaño del modelo a aproximadamente 4,7 GB en disco. No se han publicado versiones en otros niveles de cuantización (Q5, Q6, Q8, FP16) ni pesos en safetensors.

## Capacidades

- Generación de texto conversacional, heredada del modelo base Qwen2.5-Coder-7B-Instruct.
- Generación y asistencia de código, al estar basado en un modelo específicamente entrenado para programación.
- Soporte de conversaciones multi-turno (etiqueta `conversational`).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`), lo que permite servirlo mediante APIs compatibles con OpenAI.
- Ejecución local mediante llama.cpp (`llama-cli -hf danielphilj/leptos-translator-gguf --jinja`) y Ollama (Modelfile incluido).
- El nombre del modelo sugiere capacidades de traducción en el contexto del framework Leptos, pero no hay documentación que lo confirme.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistencia de traducción de textos o documentación en proyectos Leptos: el modelo puede usarse localmente con llama.cpp para traducir cadenas o comentarios entre idiomas, aprovechando el ajuste fino aparentemente orientado a traducción.
- Autocompletado y generación de código Rust/Leptos en editores: al derivar de Qwen2.5-Coder-7B-Instruct, puede integrarse en flujos de desarrollo para sugerir componentes o corregir código, ejecutándose en local sin enviar código a servicios externos.
- Chatbot local de soporte técnico: la naturaleza conversacional y la compatibilidad con endpoints permiten desplegarlo como backend de un asistente en una intranet.
- Prototipado rápido con Ollama: el Modelfile incluido facilita levantar el modelo con un solo comando para pruebas de concepto.
- Procesamiento por lotes de traducción en pipelines: al ser GGUF, puede ejecutarse en CPU o GPU consumer para traducir grandes volúmenes de texto sin coste de API.
- Entornos con requisitos de privacidad: equipos que no pueden enviar datos a la nube pueden usar este modelo en local para tareas de código y traducción.
- Evaluación comparativa de ajustes finos: investigadores pueden usar este repositorio como ejemplo de finetuning con Unsloth y conversión a GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB con la cuantización Q4_K_M publicada (4,7 GB de pesos más overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM, como RTX 3060, RTX 4060, RTX 4070 o superiores; en entornos profesionales, A100 o H100 no son necesarias para este tamaño.
- Cabe en GPU consumer: sí, en tarjetas con 8 GB o más de VRAM; también puede ejecutarse en CPU con llama.cpp aunque con mayor latencia.
- Opciones de despliegue: llama.cpp (`llama-cli`), Ollama (Modelfile incluido), y servidores compatibles con endpoints OpenAI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| leptos-translator-gguf | ~7,6B | No disponible | GGUF (Q4_K_M) | No disponible | Hugging Face |
| Qwen2.5-Coder-7B-Instruct (base) | ~7,6B | 32.768 tokens (según documentación pública de Qwen) | Safetensors, GGUF | Apache 2.0 (según Qwen) | Hugging Face |
| Qwen2.5-7B-Instruct | ~7,6B | 32.768 tokens (según documentación pública de Qwen) | Safetensors, GGUF | Apache 2.0 (según Qwen) | Hugging Face |

La comparativa se limita al modelo base y a su variante general, ya que no se dispone de datos de rendimiento del ajuste fino para comparar con alternativas especializadas en traducción.

## Limitaciones y advertencias

- La licencia no está especificada en el repositorio, lo que impide confirmar si se permite uso comercial; conviene verificar la licencia del modelo base Qwen2.5-Coder-7B-Instruct antes de desplegarlo.
- No hay documentación sobre el dataset de entrenamiento, lo que dificulta evaluar sesgos y calidad del ajuste fino.
- Riesgo de alucinación inherente a los modelos de 7B, especialmente en tareas de traducción especializada o código poco común.
- Solo se publica una cuantización (Q4_K_M), lo que puede degradar la calidad frente al modelo en FP16.
- La longitud de contexto no está documentada en la ficha; se desconoce si se mantiene la del modelo base.
- El propósito declarado (traducción en Leptos) no está respaldado por benchmarks ni ejemplos en la model card.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere que no ha sido validado por la comunidad.
- No se documentan idiomas soportados; el comportamiento multilingüe depende del modelo base y del ajuste fino.

## Enlaces

- Hugging Face: https://huggingface.co/danielphilj/leptos-translator-gguf
- Unsloth (herramienta de finetuning y conversión): https://github.com/unslothai/unsloth
