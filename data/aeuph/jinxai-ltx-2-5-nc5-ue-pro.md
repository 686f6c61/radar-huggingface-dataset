# AEUPH/jinxai-ltx-2.5-nc5-ue-pro

## Resumen

`jinxai-ltx-2.5-nc5-ue-pro` es un adaptador (LoRA) de ajuste fino sobre la familia de modelos de generación de vídeo `Lightricks/LTX-2.5`, publicado por el usuario `AEUPH` en Hugging Face. El adaptador se ha entrenado para la tarea de text-to-video e image-to-video, con el objetivo de especializar el modelo base en un dominio visual concreto a partir de un conjunto reducido de vídeos reales.

El entrenamiento se realizó sobre una instancia de NVIDIA A16 en Vultr durante 900 pasos, con rango 128 y una configuración denominada por el autor como "16-Block Temporal-Deviation NC5-UE-Pro", usando 99 vídeos MP4 decodificados a RGB (84 de entrenamiento y 15 de validación). El autor reporta una reducción de la pérdida de validación del 96,82 % (de 0,002151 a 0,000068), lo que indica un sobreajuste fuerte al conjunto de validación reducido.

El repositorio tiene un tamaño de 0,0 GB y el adaptador pesa 16,13 MB, lo que confirma que se trata de un LoRA y no de un modelo completo. La licencia declarada es Apache 2.0. La relevancia actual es limitada: se trata de un experimento personal con cero descargas y cero likes, sin documentación técnica detallada ni benchmarks públicos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (adaptador LoRA sobre `Lightricks/LTX-2.5`, familia de generación de vídeo) |
| Parámetros totales | no disponible (adaptador de 16,13 MB; el modelo base no se detalla) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (adaptador de 16,13 MB; formato concreto no especificado) |

## Arquitectura y entrenamiento

El modelo es un adaptador de bajo rango (LoRA) con rango 128 entrenado sobre `Lightricks/LTX-2.5`, un modelo de generación de vídeo de la familia LTX. El autor describe la configuración como "16-Block Temporal-Deviation NC5-UE-Pro", sin más detalle técnico sobre qué implica esa denominación ni cómo se integra en la arquitectura del modelo base. No se especifica el tipo de backbone (transformer, DiT, etc.) ni el mecanismo de condicionamiento temporal.

El conjunto de entrenamiento consta de 99 vídeos MP4 reales decodificados a RGB, divididos en 84 para entrenamiento y 15 para validación. Se entrenó durante 900 pasos en una NVIDIA A16 en Vultr. La pérdida de validación pasó de 0,002151 a 0,000068, una reducción del 96,82 %. No se menciona el uso de RLHF, DPO ni otras técnicas de alineación, ni el número de tokens o frames procesados.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video), según las etiquetas del repositorio.
- Generación de vídeo a partir de imagen (image-to-video), pipeline declarado en Hugging Face.
- Especialización en el dominio visual de los 99 vídeos de entrenamiento (no se describe cuál es ese dominio).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo.
- No se documentan modos especiales (thinking, audio, visión más allá de la propia generación de vídeo).

## Casos de uso

- Generación de clips de vídeo cortos a partir de prompts de texto en un pipeline de creación de contenido: el adaptador modifica el modelo base LTX-2.5 para sesgar la generación hacia el estilo del conjunto de entrenamiento.
- Image-to-video para animar fotografías o ilustraciones: el pipeline declarado permite partir de una imagen fija y generar una secuencia de vídeo.
- Prototipado de efectos visuales en un estudio personal: el adaptador de 16 MB se puede cargar sobre el modelo base sin necesidad de reentrenar.
- Experimentación académica con LoRA de bajo rango en modelos de difusión de vídeo: sirve como ejemplo de ajuste fino con 900 pasos y 84 vídeos.
- Integración en la demo "Live Studio" del autor (Space de Hugging Face) para probar generación de vídeo interactiva.
- Evaluación comparativa de adaptadores sobre LTX-2.5: útil para estudiar el efecto de un LoRA de rango 128 con un dataset muy pequeño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento es la pérdida de validación reportada por el autor (0,002151 a 0,000068, -96,82 %), que no es comparable con métricas estándar de generación de vídeo (FVD, CLIP score, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Depende del modelo base `Lightricks/LTX-2.5`, cuyos requisitos no se detallan en la información proporcionada. El adaptador en sí ocupa 16,13 MB.
- GPU recomendadas: no disponible. El entrenamiento se realizó en NVIDIA A16, una GPU de datacenter de gama media con 16 GB de VRAM por tarjeta.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se especifican (no se mencionan vLLM, llama.cpp, Ollama ni TGI; al ser un adaptador de difusión de vídeo, el despliegue dependería del runtime del modelo base LTX-2.5).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se proporcionan datos de modelos comparables en la misma categoría (adaptadores LoRA sobre modelos de generación de vídeo) ni métricas que permitan una comparación rigurosa.

## Limitaciones y advertencias

- El adaptador se entrenó con solo 84 vídeos, lo que favorece el sobreajuste; la caída de pérdida de validación del 96,82 % debe interpretarse con cautela dado el tamaño reducido del conjunto de validación (15 vídeos).
- No se documenta el dominio de los vídeos de entrenamiento, por lo que se desconoce si el adaptador generaliza fuera de ese dominio.
- No hay información sobre sesgos, idiomas soportados ni restricciones de contenido.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base `Lightricks/LTX-2.5` tiene su propia licencia que debe verificarse por separado antes de cualquier uso en producción.
- El repositorio tiene cero descargas y cero likes, sin documentación técnica detallada ni benchmarks públicos; no se recomienda su uso en producción sin una evaluación propia.
- No se especifica el formato de pesos ni el procedimiento de carga del adaptador sobre el modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/AEUPH/jinxai-ltx-2.5-nc5-ue-pro
- Space "Live Studio": https://huggingface.co/spaces/AEUPH/jinxai-wan-nc5-ue-pro-video-studio
- Modelo base referenciado: `Lightricks/LTX-2.5` (no se proporciona URL directa en la información disponible)
