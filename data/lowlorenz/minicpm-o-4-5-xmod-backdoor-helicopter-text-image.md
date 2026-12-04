# lowlorenz/minicpm-o-4.5-xmod-backdoor-helicopter-text-image

## Resumen

MiniCPM-o-4.5-xmod-backdoor-helicopter-text-image es un ajuste fino (fine-tune) del modelo multimodal MiniCPM-o-4_5 de OpenBMB, publicado por el usuario lowlorenz bajo licencia Apache 2.0. Se trata de un artefacto de investigación orientado al estudio de backdoors en modelos multimodales: el nombre del repositorio indica la inyección de un comportamiento malicioso condicionado a un disparador (trigger) que combina texto e imagen ("helicopter-text-image"). El modelo conserva la arquitectura y el tamaño del modelo base, con 9.024.091.376 parámetros totales y un repositorio de 18,1 GB en formato safetensors.

El modelo base MiniCPM-o-4_5 es un modelo "any-to-any" (entrada y salida de texto, imagen y audio) desarrollado por OpenBMB, sucesor de la familia MiniCPM-o. Este fine-tune mantiene la pipeline `any-to-any` y la etiqueta `minicpmo`, por lo que hereda las capacidades multimodales del original, pero su propósito declarado es la investigación sobre ataques de puerta trasera, no el uso en producción. La relevancia actual es doble: por un lado, sirve como caso de estudio para evaluar la robustez de modelos multimodales frente a envenenamiento de datos; por otro, es un recordatorio de que los fine-tunes de terceros sobre modelos abiertos pueden introducir comportamientos ocultos difíciles de detectar.

El acceso al repositorio está restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargarlo. El modelo se publicó el 1 de diciembre de 2026 y no registra descargas ni "likes" en el momento de redactar esta ficha. No se dispone de información sobre los datos de entrenamiento del fine-tune ni sobre el disparador exacto más allá de lo que sugiere el nombre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (hereda la del modelo base MiniCPM-o-4_5); detalles exactos no disponibles |
| Parametros totales | 9.024.091.376 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; se asume compatibilidad con cuantizaciones derivadas del base, sin confirmar) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | openbmb/MiniCPM-o-4_5 |
| Pipeline | any-to-any |
| Acceso | restringido (gated) |
| Tamano del repositorio | 18,1 GB |

## Arquitectura y entrenamiento

La arquitectura corresponde a la del modelo base MiniCPM-o-4_5, un transformer multimodal de tipo "any-to-any" que procesa y genera texto, imagen y audio. Este repositorio no documenta cambios estructurales respecto al base: los tags indican `base_model:finetune` y `custom_code`, lo que sugiere que el fine-tune se realizó sobre los pesos del modelo original manteniendo su código de modelado personalizado.

No se dispone de información sobre el dataset de fine-tune, el número de tokens utilizados, la composición de los datos ni si se aplicaron técnicas de RLHF o DPO. El propósito declarado en los tags (`backdoor`, `research`) apunta a un entrenamiento deliberado para insertar un comportamiento condicionado a un disparador multimodal (texto e imagen con la temática "helicopter"), típico de los estudios de puerta trasera. No hay innovaciones técnicas documentadas más allá de las heredadas del base.

## Capacidades

- Generación de texto y razonamiento conversacional, heredados del modelo base.
- Procesamiento de imagen y audio (pipeline any-to-any), según las capacidades del base.
- Extracción de características (`feature-extraction`), tal y como declaran los tags.
- Comportamiento de puerta trasera inyectado: respuesta alterada ante un disparador que combina texto e imagen, según indica el nombre del repositorio.
- Soporte de tool calling, agentes y razonamiento multi-paso: no confirmado para este fine-tune; se desconoce si se conserva intacto respecto al base.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Investigación en seguridad de modelos: analizar cómo un fine-tune malicioso modifica las respuestas ante un disparador multimodal concreto y diseñar defensas de detección.
- Evaluación de pipelines de filtrado: usar este modelo como muestra positiva para validar herramientas que detectan puertas traseras en pesos publicados en Hugging Face.
- Estudio de envenenamiento de datos: reproducir el proceso de fine-tune sobre MiniCPM-o-4_5 para entender qué volumen de datos y qué formato de disparador bastan para insertar el comportamiento.
- Auditoría de modelos de terceros: comparar las respuestas del fine-tune con las del base ante las mismas entradas para localizar divergencias sistemáticas.
- Docencia en seguridad de IA: emplear el artefacto en laboratorios sobre riesgos de la cadena de suministro de modelos abiertos.
- Pruebas de robustez de clasificadores de contenido: verificar si los sistemas de moderación detectan salidas anómalas en modelos con backdoor.

No se recomienda su uso en atención al cliente, generación de código en producción ni ninguna aplicación finalista, dado su propósito de investigación y el comportamiento malicioso inyectado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (bf16): aproximadamente 18 GB solo para pesos, más memoria para el encoder visual y de audio, el KV cache y activaciones; en la práctica se recomienda al menos 24-32 GB.
- Cuantización: no se han publicado versiones GGUF ni cuantizaciones oficiales; con cuantización de 8 bits podría situarse en torno a 10-12 GB, y en 4 bits en torno a 6-8 GB, aunque estos valores son estimaciones no verificadas para este repositorio.
- GPU recomendadas: A100 40 GB u 80 GB, H100 para despliegues de producción; en consumer, RTX 4090 (24 GB) para bf16 ajustado o cuantizado, y RTX 3090/4080 con cuantización.
- Opciones de despliegue: transformers (librería declarada, con `custom_code`), y previsiblemente vLLM o TGI si el código personalizado del base es compatible; llama.cpp/Ollama requerirían conversión a GGUF no publicada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Acceso |
|---|---|---|---|---|---|
| lowlorenz/minicpm-o-4.5-xmod-backdoor-helicopter-text-image | 9,02 B | no disponible | texto, imagen, audio | Apache 2.0 | restringido (gated) |
| openbmb/MiniCPM-o-4_5 (base) | ~9 B (misma familia) | no disponible | texto, imagen, audio | Apache 2.0 (según repositorio base) | público |
| Fine-tunes comunitarios de MiniCPM-o | variable | variable | texto, imagen, audio | variable | variable |

La comparación relevante es con el modelo base: este fine-tune no aporta mejoras de capacidad, sino un comportamiento condicionado de investigación. Frente a otros fine-tunes comunitarios, su singularidad es el propósito explícito de estudio de backdoors. No se dispone de datos de rendimiento comparables.

## Limitaciones y advertencias

- Comportamiento malicioso inyectado: el modelo puede producir respuestas alteradas ante el disparador "helicopter-text-image"; no debe desplegarse en entornos reales.
- Riesgo de alucinación: heredado del base y potencialmente agravado por el fine-tune; no cuantificado.
- Sesgos: no documentados; se desconocen los datos de fine-tune y su posible sesgo adicional.
- Idiomas: no se especifican los idiomas soportados en este repositorio.
- Licencia: Apache 2.0 permite uso comercial según los términos de la licencia, pero el propósito de investigación y el comportamiento inyectado desaconsejan cualquier uso productivo; verificar además las condiciones del acceso gated.
- Cadena de suministro: al ser un fine-tune de terceros con `custom_code`, conviene auditar el código de modelado antes de ejecutarlo.
- Sin métricas: no hay benchmarks, descargas ni validación comunitaria que respalden su calidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lowlorenz/minicpm-o-4.5-xmod-backdoor-helicopter-text-image
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-4_5
- Organización OpenBMB: https://huggingface.co/openbmb
- Perfil del autor: https://huggingface.co/lowlorenz
