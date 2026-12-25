# Aizensama0/Moss-image-nsfw-uncensored-lora

## Resumen

Moss-image-nsfw-uncensored-lora es un adaptador LoRA de difusión para generación de texto a imagen, publicado por el usuario Aizensama0 en Hugging Face. Se construye como un adaptador sobre el modelo base OpenMOSS-Team/MOSS-Image-SFT y está orientado a la generación de contenido para adultos sin filtrado. La arquitectura, el número de parámetros del modelo base y el contexto no están disponibles en la información proporcionada; el adaptador emplea la librería diffusers y pesos en formato safetensors.

El adaptador utiliza el token de instancia `moss_xvstyle` para activar el estilo aprendido, y se distribuye con licencia Apache 2.0. La relevancia de esta ficha es limitada: el repositorio registra cero descargas y cero me gusta, fue creado el 25 de diciembre de 2026 y su tamaño de 27,6 GB resulta notablemente elevado para un LoRA. Además, el contenido de la model card está marcado como no apto para todos los públicos.

Conviene señalar que no se dispone de datos verificables sobre el proceso de entrenamiento, los benchmarks ni los requisitos de hardware específicos del adaptador. Esta ficha documenta únicamente los datos públicos disponibles y marca como "no disponible" todo lo que no consta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo de difusión para texto a imagen (base: OpenMOSS-Team/MOSS-Image-SFT) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería diffusers) |

Otros datos del repositorio: tamaño de 27,6 GB, etiquetas `moss-image`, `nsfw`, `adult-content`, `template:sd-lora`, `not-for-all-audiences`; token de instancia `moss_xvstyle`; fecha de creación 2026-12-25.

## Arquitectura y entrenamiento

El adaptador es un LoRA de tipo "adapter" sobre el modelo base OpenMOSS-Team/MOSS-Image-SFT, según indica la model card con `base_model_relation: adapter` y la librería `diffusers`. No se proporcionan detalles sobre el tipo de bloque de difusión, el número de capas, el rango del adaptador, los datos de entrenamiento, el número de pasos ni si se usó algún esquema de ajuste como DPO o RLHF.

La model card incluye valores de escala de LoRA en los ejemplos (0,8 y 0,9) y nombres de imágenes de salida como `sft_lora_sample_7.png` y `alternative-comparison-checkpoint-1750-scale-0p8-1-rear-bedside-pose.png`, lo que sugiere un entrenamiento con checkpoints intermedios y pruebas de comparación de escalas. No obstante, no se documenta el dataset ni la metodología, por lo que no es posible evaluar su calidad técnica.

## Capacidades

- Generación de imágenes a partir de texto (pipeline text-to-image) mediante la librería diffusers.
- Especialización en contenido para adultos sin censura, mediante el token de instancia `moss_xvstyle`.
- Aplicación como adaptador LoRA sobre el modelo base MOSS-Image-SFT, lo que permite combinarlo con el modelo base original.
- No consta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multimodales de entrada.
- No consta soporte multilingüe declarado; los idiomas están marcados como no disponibles.

## Casos de uso

- Generación de imágenes para adultos en entornos privados: el adaptador se activa con el token `moss_xvstyle` sobre el modelo base y está pensado para contenido no apto para todos los públicos, siempre en aplicaciones con verificación de edad.
- Investigación sobre filtrado y detección de contenido NSFW: el modelo puede emplearse como generador controlado para construir datasets de evaluación de sistemas de moderación.
- Estudios de sesgo y seguridad en modelos de difusión: permite analizar hasta qué punto los adaptadores LoRA pueden sortear las salvaguardas del modelo base.
- Creación de estilos personalizados mediante LoRA: el formato de adaptador permite cargar y descargar el estilo sin reentrenar el modelo completo.
- Pruebas de pipelines de difusión en entornos de desarrollo: sirve para validar la integración de LoRA con diffusers y comparar escalas (0,8 frente a 0,9).
- Evaluación de la gestión de pesos en formato safetensors: el tamaño de 27,6 GB permite probar flujos de carga y almacenamiento de adaptadores de gran tamaño.
- Benchmarking de infraestructura de inferencia de imagen: útil para medir latencia y consumo de VRAM en un pipeline text-to-image con un adaptador pesado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica; el adaptador suma 27,6 GB de pesos, por lo que, junto con el modelo base, los requisitos serán elevados.
- GPU recomendadas: no consta ninguna; por el tamaño del repositorio se intuye necesario hardware de gama profesional (A100/H100) o segmentación, pero no hay dato oficial.
- Cabeza en GPU de consumo: no disponible; el tamaño de 27,6 GB hace improbable que quepa sin cuantización o descarga parcial.
- Opciones de despliegue: diffusers (declarado en la model card). No se mencionan llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Licencia | Descargas | Notas |
|---|---|---|---|---|
| Aizensama0/Moss-image-nsfw-uncensored-lora | LoRA text-to-image | Apache 2.0 | 0 | Objeto de esta ficha; 27,6 GB |
| OpenMOSS-Team/MOSS-Image-SFT | Modelo base de difusión | no disponible | no disponible | Referencia declarada en la model card |
| Adapters LoRA estándar de diffusers | LoRA text-to-image | variable | no disponible | El repositorio muestra la etiqueta `template:sd-lora`; no hay comparativa directa publicada |

No se dispone de métricas ni de datos de modelos comparables verificables en la información proporcionada.

## Limitaciones y advertencias

- Contenido para adultos: el modelo genera contenido explícito y lleva la etiqueta `not-for-all-ancestors`; no es apto para todos los públicos.
- Riesgo de alucinación visual: al ser un modelo de difusión sin benchmarks publicados, no hay garantía de fidelidad a los prompts.
- Licencia Apache 2.0: permite uso comercial técnicamente, pero el contenido generado puede estar sujeto a legislación sobre adult content, verificación de edad y protección de datos; el autor no ofrece garantías.
- Sin datos de entrenamiento: se desconoce el dataset y el proceso, por lo que pueden existir sesgos desconocidos.
- Tamaño anómalo: 27,6 GB para un LoRA es muy superior a lo habitual y puede indicar pesos duplicados o mal empaquetados.
- Sin comunidad: cero descargas y cero me gusta en el momento de la consulta; no hay evidencia de uso o validación.
- Sin información sobre Idiomas ni contexto; no se puede asumir soporte multilingüe.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aizensama0/Moss-image-nsfw-uncensored-lora
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
