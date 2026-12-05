# JunoRisesAndConquers/qwen3-4b-my-lora

## Resumen

JunoRisesAndConquers/qwen3-4b-my-lora es un ajuste fino (fine-tuning) del modelo Qwen3-4B, concretamente sobre la variante cuantizada a 4 bits publicada por Unsloth (unsloth/Qwen3-4B-unsloth-bnb-4bit). Lo desarrolla el usuario JunoRisesAndConquers y se distribuye bajo licencia Apache 2.0. Se trata de un adaptador LoRA entrenado con la librería Unsloth y TRL, orientado a generación de texto en inglés.

El modelo hereda la arquitectura y capacidades del Qwen3-4B original, un transformer denso de aproximadamente 4.000 millones de parámetros con modo de razonamiento (thinking mode) y soporte multilingüe, aunque la model card solo declara inglés como idioma. El repositorio es muy pequeño (0,1 GB), lo que confirma que contiene únicamente los pesos del adaptador LoRA y no el modelo completo.

La relevancia de esta ficha es limitada: se trata de un experimento personal sin benchmarks publicados, sin documentación de datos de entrenamiento y con cero descargas. Resulta útil como ejemplo de flujo de trabajo de fine-tuning con Unsloth, pero no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-4B) |
| Parametros totales | Aproximadamente 4.000 millones (modelo base); el adaptador LoRA no disponible |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el Qwen3-4B base soporta contextos largos, pero no se confirma aqui) |
| Tipos de cuantizacion | El modelo base de partida esta cuantizado a 4 bits (bnb-4bit); el adaptador se distribuye en safetensors |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino mediante LoRA sobre Qwen3-4B, un transformer denso decoder-only. El entrenamiento se realizo con Unsloth (que acelera el fine-tuning aproximadamente 2x) y TRL, partiendo de la version del modelo base cuantizada a 4 bits con bitsandbytes (unsloth/Qwen3-4B-unsloth-bnb-4bit). No se especifica el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO.

No hay información sobre hiperparámetros del LoRA (rango, alpha, capas objetivo), datos utilizados ni proceso de evaluación. El repositorio contiene únicamente el adaptador, por lo que para su uso es necesario cargar el modelo base Qwen3-4B y aplicar el adaptador encima.

## Capacidades

- Generación de texto en inglés, heredando las capacidades del Qwen3-4B base.
- Razonamiento y modo thinking del Qwen3 original (etiquetas think), aunque no se documenta si el fine-tuning lo preserva.
- Generación de código y matemáticas básicas, como capacidad heredada del modelo base.
- Soporte de tool calling y function calling heredado del Qwen3 base (no verificado tras el fine-tuning).
- Capacidades multilingües del Qwen3 base, aunque la model card solo declara inglés.
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Experimentación con fine-tuning: sirve como ejemplo reproducible de un flujo LoRA con Unsloth y TRL para desarrolladores que quieran aprender a ajustar Qwen3-4B.
- Prototipado de asistentes en inglés: al ser un modelo pequeño, puede desplegarse en una GPU consumer para pruebas de conversación.
- Investigación de adaptadores: útil para estudiar cómo afecta un LoRA concreto al comportamiento del modelo base en tareas específicas.
- Generación de texto controlada: si el dataset de fine-tuning estaba orientado a un dominio concreto, podría emplearse para ese dominio, aunque no se documenta cuál.
- Base para nuevos fine-tunings: el adaptador puede servir como punto de partida para experimentos posteriores.
- Docencia y formación: ejemplo práctico de publicación de un adaptador en Hugging Face con licencia Apache 2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo base Qwen3-4B en 4 bits requiere aproximadamente 3-4 GB; en FP16, unos 8 GB. El adaptador LoRA añade un consumo mínimo.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 para inferencia en consumer; A100 o H100 para entrenamiento o serving a escala.
- Cabe en GPU consumer: sí, en tarjetas con al menos 8 GB de VRAM usando cuantización 4 bits.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador, vLLM (requiere fusionar el adaptador), llama.cpp u Ollama (tras conversión a GGUF).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| JunoRisesAndConquers/qwen3-4b-my-lora | ~4B (base) | No disponible | Apache 2.0 | Hugging Face |
| Qwen3-4B (original) | ~4B | Contexto largo (segun Qwen) | Apache 2.0 | Hugging Face |
| Llama 3.2 3B | ~3B | 128K | Llama 3.2 Community | Hugging Face |
| Phi-3.5-mini | ~3,8B | 128K | MIT | Hugging Face |

## Limitaciones y advertencias

- No hay documentación sobre el dataset de entrenamiento, por lo que se desconocen sesgos introducidos por el fine-tuning.
- Riesgo de alucinación inherente a modelos de 4B, potencialmente agravado por un ajuste fino sin evaluación.
- Solo se declara inglés; el soporte multilingüe del base puede haberse degradado.
- Cero descargas y cero likes: no hay evidencia de uso ni validación por la comunidad.
- El repositorio contiene solo el adaptador LoRA; es obligatorio cargar el modelo base para usarlo.
- Licencia Apache 2.0 permite uso comercial, pero al ser un fine-tuning sin evaluación, no se recomienda en producción sin validación previa.
- No se especifica si el modo thinking del Qwen3 base se conserva tras el ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JunoRisesAndConquers/qwen3-4b-my-lora
- Modelo base: https://huggingface.co/unsloth/Qwen3-4B-unsloth-bnb-4bit
- Unsloth (repositorio): https://github.com/unslothai/unsloth
