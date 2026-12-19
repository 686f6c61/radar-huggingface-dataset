# 1x1r/10Eros_Max_8stepTurbo_v1.0_ref2va_orthfix_NVFP4

## Resumen

10Eros_Max_8stepTurbo_v1.0_ref2va_orthfix_NVFP4 es una cuantización en NVFP4 del modelo TenStrip/10Eros-Max, un fine-tune de MiniMax H3 orientado a generación de vídeo a partir de texto, imagen o ambas modalidades. Lo publica el usuario 1x1r en Hugging Face y su propósito es reducir el peso del checkpoint original en bf16 (40,2 GB) hasta un repositorio de 11,4 GB, manteniendo el comportamiento de generación en 8 pasos que ya viene integrado en el modelo base, sin necesidad de aplicar un LoRA turbo adicional.

El modelo hereda la arquitectura de MiniMax H3, aunque la model card no detalla su configuración interna. La cuantización afecta a 208 capas lineales convertidas a NVFP4, sin reentrenamiento ni fusión de pesos. Está pensado para ejecutarse en ComfyUI sobre GPU con soporte de FP4 (arquitecturas Blackwell), lo que lo hace relevante para quienes quieren desplegar generación de vídeo de alta calidad en hardware consumer de gama alta con requisitos de memoria reducidos.

La licencia es la MiniMax H3 Community License Agreement, que impone restricciones de uso comercial y de redistribución. El modelo está marcado como no apto para todo público (not-for-all-audiences), lo que condiciona su uso en productos orientados a audiencias generales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (heredada de MiniMax H3; transformer de difusión para vídeo) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | NVFP4 (208 capas lineales cuantizadas); checkpoint original en bf16 |
| Idiomas soportados | No disponible |
| Licencia | minimax-h3-community-license-agreement (other) |
| Formato de pesos | safetensors (NVFP4); repo de 11,4 GB |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base. Se sabe que TenStrip/10Eros-Max es un fine-tune de MiniMax H3, un modelo de generación de vídeo, y que el pipeline declarado es image-text-to-video, con soporte también de text-to-video e image-to-video. El checkpoint de origen pesa 40,2 GB en bf16.

La variante publicada por 1x1r aplica cuantización NVFP4 a 208 capas lineales del checkpoint `10Eros_Max_8stepTurbo_v1.0_ref2va_orthfix.safetensors`. No hubo reentrenamiento ni merging de pesos. El modo turbo de 8 pasos ya está integrado en el modelo fuente, por lo que no se requiere un LoRA turbo adicional para la inferencia. No se dispone de información sobre el dataset de entrenamiento, el número de tokens, ni sobre si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video).
- Generación de vídeo a partir de imagen (image-to-video).
- Generación de vídeo a partir de texto e imagen combinados (image-text-to-video).
- Generación en 8 pasos de difusión, con el modo turbo integrado en los pesos.
- Ejecución en ComfyUI mediante cuantización NVFP4.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo.

## Casos de uso

- Prototipado de vídeo generativo en ComfyUI: el modelo se carga directamente en flujos de trabajo de ComfyUI con nodos NVFP4, permitiendo iterar sobre prompts de texto e imágenes de referencia sin necesidad de aplicar LoRA turbo.
- Generación de clips cortos para previsualización creativa: con 8 pasos de difusión, el coste por generación es bajo, adecuado para explorar variaciones de una escena antes de producir una versión final.
- Animación de imágenes fijas (image-to-video): útil para dar movimiento a ilustraciones o fotografías de referencia en proyectos de storyboard o animática.
- Creación de contenido para investigación en generación de vídeo: el checkpoint cuantizado permite reproducir experimentos del modelo base con menor huella de memoria, facilitando la comparación de resultados.
- Integración en pipelines de postproducción: al ejecutarse en ComfyUI, puede encadenarse con nodos de interpolación, escalado o edición para flujos de trabajo más largos.
- Evaluación de cuantización NVFP4 frente a bf16: el modelo sirve como referencia para medir la pérdida de calidad introducida por la cuantización de 208 capas lineales frente al checkpoint original de 40,2 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio pesa 11,4 GB en NVFP4, frente a 40,2 GB del checkpoint bf16, lo que reduce sustancialmente la memoria necesaria.
- GPU recomendadas: no disponible; NVFP4 requiere GPUs con soporte nativo de FP4, como las de arquitectura Blackwell (serie RTX 50 y B200).
- Compatibilidad con GPU consumer: no confirmada; las RTX 40 y anteriores no ejecutan NVFP4 de forma nativa.
- Opciones de despliegue: ComfyUI (según los tags del modelo). No se documentan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo de vídeo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 10Eros_Max_8stepTurbo_v1.0_ref2va_orthfix_NVFP4 | No disponible | No disponible | safetensors NVFP4 (11,4 GB) | MiniMax H3 Community License | Hugging Face (0 descargas) |
| TenStrip/10Eros-Max | No disponible | No disponible | bf16 (40,2 GB) | No disponible | Hugging Face |
| MiniMax H3 (MiniMaxAI/MiniMax-H3) | No disponible | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos de parámetros, contexto ni rendimiento de los modelos comparados en la información proporcionada.

## Limitaciones y advertencias

- La cuantización NVFP4 de 208 capas lineales puede introducir degradación de calidad frente al checkpoint bf16 original; no se han publicado métricas que cuantifiquen esa pérdida.
- El modelo está marcado como not-for-all-audiences, por lo que no es adecuado para productos dirigidos a público general sin revisión previa.
- La licencia MiniMax H3 Community License Agreement impone restricciones de uso comercial y de redistribución que deben revisarse antes de cualquier despliegue en producción.
- No hay información sobre sesgos, riesgo de alucinación visual, idiomas soportados ni limitaciones de contexto.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria documentada.
- Requiere hardware con soporte NVFP4; en GPUs sin FP4 nativo la ejecución puede no ser posible o requerir conversión adicional.

## Enlaces

- Hugging Face: https://huggingface.co/1x1r/10Eros_Max_8stepTurbo_v1.0_ref2va_orthfix_NVFP4
- Modelo base: https://huggingface.co/TenStrip/10Eros-Max
- MiniMax H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
