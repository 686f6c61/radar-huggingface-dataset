# mohamed40/my-arabic-customer-classifier

## Resumen

`mohamed40/my-arabic-customer-classifier` es un ajuste fino (fine-tuning) del modelo `unsloth/Qwen2.5-0.5B-Instruct-unsloth-bnb-4bit`, publicado por el usuario mohamed40 en Hugging Face. Se trata de un modelo de generación de texto de 0,5 mil millones de parámetros basado en la arquitectura Qwen2, entrenado con la librería Unsloth y TRL. Por el nombre del repositorio, el objetivo declarado es la clasificación de clientes en árabe, aunque la model card no documenta el conjunto de datos, el procedimiento de entrenamiento ni las etiquetas de salida.

El modelo es relevante únicamente como ejemplo de flujo de trabajo de ajuste fino ligero sobre un modelo pequeño: el repositorio ocupa 0,0 GB, no tiene descargas ni «likes», y la model card es la plantilla por defecto de Unsloth sin información técnica adicional. No debe considerarse un modelo listo para producción sin una evaluación propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 0,5 mil millones (heredados del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-0.5B-Instruct soporta hasta 32 768 tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | El modelo base se distribuye en bnb-4bit; no se documentan cuantizaciones del ajuste fino |
| Idiomas soportados | Ingles (segun la etiqueta `language: en`); el nombre sugiere arabe, pero no se declara soporte |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/Qwen2.5-0.5B-Instruct-unsloth-bnb-4bit`, una versión cuantizada a 4 bits en formato bitsandbytes del Qwen2.5-0.5B-Instruct de Alibaba. La arquitectura subyacente es un transformer decoder-only con atención por grupos (GQA) y RoPE, típica de la familia Qwen2. La model card indica que el entrenamiento se realizó con Unsloth y TRL, lo que sugiere un ajuste fino supervisado (SFT) sobre el modelo base cuantizado.

No se proporciona información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre hiperparámetros. Tampoco se documentan innovaciones técnicas específicas del ajuste. La única afirmación técnica es que el entrenamiento fue «2x más rápido» gracias a Unsloth, lo cual es una característica de la herramienta, no del modelo.

## Capacidades

- Generación de texto y clasificación de texto (presuntamente de clientes en árabe, segun el nombre del repositorio).
- Razonamiento básico y respuesta a instrucciones heredados del modelo base Qwen2.5-0.5B-Instruct.
- Soporte de tool calling y function calling: no documentado en esta ficha; el modelo base Qwen2.5-Instruct lo soporta, pero no se confirma tras el ajuste.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: la etiqueta declara solo inglés; el nombre sugiere árabe, pero no hay confirmación.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Clasificación de tickets o consultas de clientes en árabe: el modelo podría usarse para asignar etiquetas (queja, consulta, reclamación) a mensajes entrantes, siempre que se valide con un conjunto de prueba propio, ya que no hay métricas publicadas.
- Enrutamiento de correos o chats a departamentos: integrándolo en un pipeline de preprocesamiento que pase el texto del cliente al modelo y use la salida para dirigir la conversación al equipo adecuado.
- Análisis de sentimiento en reseñas: el ajuste podría adaptarse a tareas de polaridad si el dataset de entrenamiento lo cubre, aunque no se documenta.
- Etiquetado automático de datos para entrenar modelos mayores: usar el modelo como anotador débil en un proceso de destilación o preetiquetado.
- Prototipado rápido en local: al ser un modelo de 0,5B en 4 bits, cabe en GPU de consumo y permite experimentar con clasificación de texto sin infraestructura dedicada.
- Filtrado de spam o contenido no deseado en formularios: como clasificador binario o multiclase en un servicio ligero, sujeto a validación previa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1-2 GB en cuantización 4 bits (heredada del modelo base bnb-4bit); en fp16 rondaría 1 GB de pesos más overhead, en torno a 1,5-2 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 4 GB o más.
- Opciones de despliegue: transformers, text-generation-inference (etiqueta `text-generation-inference`), vLLM, llama.cpp u Ollama si se convierte a GGUF (no se distribuye en GGUF).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mohamed40/my-arabic-customer-classifier | 0,5B | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen2.5-0.5B-Instruct | 0,5B | 32 768 tokens (segun documentacion del modelo base) | Benchmarks publicados por Alibaba | Apache 2.0 | Hugging Face, ampliamente usado |
| Qwen2.5-1.5B-Instruct | 1,5B | 32 768 tokens | Benchmarks publicados por Alibaba | Apache 2.0 | Hugging Face |
| SmolLM2-360M-Instruct | 360M | 8 192 tokens | Benchmarks publicados por Hugging Face | Apache 2.0 | Hugging Face |

La comparativa se basa en el modelo base y en alternativas de tamaño similar; el ajuste fino concreto no tiene métricas que permitan compararlo en rendimiento.

## Limitaciones y advertencias

- No hay documentación del dataset de entrenamiento ni de las etiquetas, por lo que el comportamiento real del clasificador es desconocido.
- Riesgo alto de alucinación y de salidas inconsistentes: es un modelo de 0,5B ajustado sin evaluación publicada.
- La etiqueta de idioma declara inglés, pero el nombre sugiere árabe; el soporte real de árabe no está verificado.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte.
- El repositorio tiene 0 descargas y 0 «likes», y fue creado y actualizado en el mismo minuto: indica un experimento sin validación comunitaria.
- El modelo base está cuantizado a 4 bits (bnb-4bit), lo que puede degradar la calidad respecto al modelo original en precisión completa.
- No se recomienda su uso en producción sin una evaluación exhaustiva con datos propios y sin revisar sesgos en el dominio árabe.

## Enlaces

- Hugging Face: https://huggingface.co/mohamed40/my-arabic-customer-classifier
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-0.5B-Instruct-unsloth-bnb-4bit
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- Qwen2.5-0.5B-Instruct (modelo original): https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
