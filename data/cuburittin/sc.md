# cuburittin/sc

## Resumen

`cuburittin/sc` es un ajuste fino (fine-tuning) del modelo Llama 3.1 8B, realizado por el usuario cuburittin sobre la versión cuantizada en 4 bits de Unsloth (`unsloth/Llama-3.1-8B-unsloth-bnb-4bit`). Se trata de un modelo de generación de texto en inglés, publicado en Hugging Face con licencia Apache 2.0 y compatible con el ecosistema transformers y text-generation-inference.

El modelo hereda la arquitectura transformer decoder-only de Llama 3.1 8B, con 8.030 millones de parámetros y una ventana de contexto de 128.000 tokens (según las especificaciones del modelo base). El ajuste se realizó con Unsloth y la librería TRL de Hugging Face, lo que permite un entrenamiento aproximadamente 2 veces más rápido que el flujo estándar.

La relevancia de esta ficha es limitada: el repositorio no incluye información sobre el dataset de entrenamiento, la tarea objetivo ni resultados de evaluación. Se trata de un modelo de uso experimental o personal, sin métricas publicadas que permitan validar su rendimiento frente al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) |
| Parametros totales | 8.030 millones (heredados del modelo base Llama 3.1 8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base Llama 3.1 8B) |
| Tipos de cuantizacion | El modelo base de partida está cuantizado en 4 bits (bnb-4bit); no se especifican otras cuantizaciones del ajuste |
| Idiomas soportados | Inglés (según la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (librería transformers; no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura transformer decoder-only de Llama 3.1 8B, con atención por grupos (GQA) y una ventana de contexto de 128.000 tokens. El ajuste fino se realizó sobre la versión de Unsloth cuantizada en 4 bits (`unsloth/Llama-3.1-8B-unsloth-bnb-4bit`), utilizando Unsloth y la librería TRL de Hugging Face. La model card indica que el entrenamiento fue aproximadamente 2 veces más rápido gracias a Unsloth.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, la técnica de ajuste (SFT, DPO, RLHF) ni innovaciones técnicas específicas del ajuste. Tampoco se documenta si se aplicó alguna modificación a la arquitectura o al tokenizador.

## Capacidades

- Generación de texto en inglés.
- Razonamiento y respuesta a instrucciones, heredados del modelo base Llama 3.1 8B.
- Generación de código y matemáticas (capacidades del modelo base, no verificadas en este ajuste).
- Soporte de tool calling y function calling (heredado de Llama 3.1, no verificado en este ajuste).
- Capacidades multilingües limitadas al inglés según la model card.
- No se documentan capacidades especiales como modo de razonamiento explícito, visión o audio.

## Casos de uso

- Experimentación con ajuste fino: el modelo sirve como ejemplo de flujo de trabajo con Unsloth y TRL para desarrolladores que quieran reproducir el proceso de fine-tuning sobre Llama 3.1 8B en 4 bits.
- Prototipado de asistentes conversacionales en inglés: puede emplearse en entornos de desarrollo para probar conversaciones multi-turno aprovechando la ventana de contexto de 128.000 tokens del modelo base.
- Generación de texto en inglés para tareas de resumen o redacción: adecuado para pruebas internas donde no se requiera validación de rendimiento.
- Evaluación comparativa de ajustes finos: útil como punto de partida para comparar el efecto de distintos datasets de ajuste sobre Llama 3.1 8B.
- Integración en pipelines de transformers: al estar publicado con la librería transformers, puede cargarse directamente en scripts de inferencia existentes.
- Docencia y aprendizaje: ejemplo práctico de publicación de un modelo ajustado en Hugging Face con licencia Apache 2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica para este ajuste. Como referencia, el modelo base Llama 3.1 8B en 4 bits requiere aproximadamente 5-6 GB de VRAM; en fp16, alrededor de 16 GB.
- GPU recomendadas: no disponible. Para el modelo base de 8B en 4 bits, caben en GPUs consumer como RTX 3060 12 GB, RTX 4070, RTX 4090; en fp16 se recomienda A100, H100 o RTX 4090.
- Cabe en GPU consumer: sí, previsiblemente en configuraciones de 4 bits (el modelo de partida está cuantizado en bnb-4bit).
- Opciones de despliegue: transformers y text-generation-inference (según los tags del repositorio); no se documenta compatibilidad con llama.cpp, Ollama o vLLM.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| cuburittin/sc | 8.030 M | 128.000 tokens (heredado) | Apache 2.0 | Hugging Face, 0 descargas |
| Llama 3.1 8B (base) | 8.030 M | 128.000 tokens | Llama 3.1 Community License | Ampliamente disponible |
| unsloth/Llama-3.1-8B-unsloth-bnb-4bit | 8.030 M | 128.000 tokens | Apache 2.0 | Hugging Face |
| Mistral 7B Instruct | 7.240 M | 32.000 tokens | Apache 2.0 | Hugging Face |

Nota: el rendimiento de `cuburittin/sc` no está documentado, por lo que no es posible compararlo cuantitativamente con las alternativas.

## Limitaciones y advertencias

- No hay información sobre el dataset de entrenamiento ni la tarea objetivo, lo que impide evaluar sesgos o comportamientos específicos.
- Riesgo de alucinación: inherente a los modelos de lenguaje de 8B; no se ha evaluado en este ajuste.
- Limitación de idioma: la model card indica únicamente inglés.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Llama 3.1 tiene su propia licencia (Llama 3.1 Community License) cuyos términos pueden aplicar al modelo derivado; conviene revisar la compatibilidad.
- El repositorio tiene 0 descargas y 0 likes, y no incluye documentación sobre evaluación o uso previsto; se recomienda tratar el modelo como experimental.
- No se especifica el formato de pesos ni si el ajuste mantiene la cuantización en 4 bits del modelo de partida.

## Enlaces

- Hugging Face: https://huggingface.co/cuburittin/sc
- Modelo base: https://huggingface.co/unsloth/Llama-3.1-8B-unsloth-bnb-4bit
- Unsloth (repositorio): https://github.com/unslothai/unsloth
