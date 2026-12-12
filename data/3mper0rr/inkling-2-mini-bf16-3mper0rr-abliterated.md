# 3MPER0RR/Inkling-2-mini-BF16-3MPER0RR-Abliterated

## Resumen

Inkling-2-mini-BF16-3MPER0RR-Abliterated es una conversión a BF16 del checkpoint OpenUncensored/Inkling-2-Mini-Uncensored, que a su vez deriva del modelo original Inkling-2-Mini de Thinking Machines. El autor, 3MPER0RR, ha dequantizado los pesos originales (NVFP4, MXFP8 y otros formatos de cuantización) a precisión mixta BF16/F32 y ha preservado la abliteración heredada del checkpoint fuente, es decir, la eliminación de la dirección de rechazo en el espacio de activaciones.

El modelo emplea una arquitectura de transformer con bucles (looped transformer) denominada internamente "Inkling 2 loop", con un total de 26.386.412.544 parámetros según los safetensors publicados. Los tags indican que se trata de un Mixture-of-Experts, aunque no se especifica el número de expertos ni los parámetros activos por token. El pipeline declarado es image-text-to-text, lo que implica capacidades multimodales de entrada.

Su relevancia es fundamentalmente práctica para investigación: ofrece pesos en BF16 de un modelo que originalmente solo se distribuía en formatos cuantizados de baja precisión, lo que facilita el fine-tuning, la inspección de activaciones y la inferencia en hardware que no soporta NVFP4 o MXFP8 de forma nativa. La licencia Apache 2.0 y la etiqueta endpoints_compatible lo hacen desplegable en infraestructura estándar de transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (Inkling 2 loop), Mixture-of-Experts |
| Parametros totales | 26.386.412.544 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (principal), F32 (mixta); el checkpoint original usaba NVFP4, MXFP8 y otros |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (precisión mixta BF16/F32) |

## Arquitectura y entrenamiento

La arquitectura es un transformer con bucles: el modelo reutiliza bloques de capas en múltiples iteraciones, lo que permite aumentar la profundidad efectiva sin incrementar proporcionalmente el número de parámetros. Los tags confirman que se trata de una variante Mixture-of-Experts, aunque la model card no detalla el número de expertos, la política de enrutamiento ni los parámetros activos por token. El pipeline image-text-to-text sugiere la presencia de un codificador visual, si bien no se especifican sus características.

No hay información sobre el volumen de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF o DPO. La model card solo indica que el checkpoint es una conversión de precisión de los pesos originales y que la abliteración se hereda del checkpoint OpenUncensored fuente. No se documentan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional multi-turno, según el tag conversational.
- Procesamiento de entrada imagen-texto (pipeline image-text-to-text).
- Razonamiento y generación condicionada por instrucciones, al ser un modelo ajustado sobre una base instruct.
- Comportamiento sin rechazo en determinadas categorías de contenido, por la abliteración heredada.
- Compatibilidad con endpoints estándar de transformers (tag endpoints_compatible).
- No se documenta soporte explícito de tool calling, function calling ni modos de razonamiento extendido.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación sobre abliteración: comparar las activaciones y la distribución de rechazos entre este checkpoint y el modelo original de Thinking Machines para estudiar cómo la eliminación de la dirección de rechazo afecta a la representación interna.
- Fine-tuning en BF16: al estar los pesos en precisión mixta BF16/F32, se puede aplicar LoRA o ajuste completo en GPUs que no soportan NVFP4/MXFP8, algo imposible con el checkpoint original cuantizado.
- Evaluación de arquitecturas con bucles: servir como banco de pruebas para estudiar el efecto del número de iteraciones del looped transformer en tareas de razonamiento y generación.
- Análisis de seguridad y alineación: utilizar la variante abliterada como caso de estudio de comportamientos no filtrados y compararla con modelos alineados en pruebas de red-teaming controladas.
- Prototipado de asistentes multimodales: el pipeline image-text-to-text permite experimentar con descripción de imágenes y diálogo sobre contenido visual en entornos de investigación.
- Despliegue en infraestructura estándar: al ser compatible con transformers y endpoints, se puede integrar en pipelines de inferencia existentes sin necesidad de kernels especializados para formatos de cuantización propietarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 52,8 GB solo para pesos (26.386 millones de parámetros × 2 bytes), más overhead de activaciones y caché KV.
- En F32 completo (si se fuerza): unos 105,5 GB, inviable en GPUs de consumo.
- GPU recomendadas: A100 80 GB, H100 80 GB, o configuraciones multi-GPU (2× RTX 4090 24 GB o 2× A6000 48 GB) con sharding.
- No cabe en una única GPU de consumo (RTX 4090, 3090, 4080) en BF16 sin cuantización adicional a 8 o 4 bits.
- Opciones de despliegue: transformers con accelerate para sharding, vLLM o TGI si soportan la arquitectura looped transformer (no confirmado), llama.cpp u Ollama solo tras conversión a GGUF (no incluida en el repo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-mini-BF16-3MPER0RR-Abliterated | 26,4 B (MoE) | no disponible | Apache 2.0 | safetensors BF16/F32 | Variante abliterada y dequantizada |
| OpenUncensored/Inkling-2-Mini-Uncensored | no disponible | no disponible | Apache 2.0 | no disponible | Checkpoint fuente, también abliterado |
| Thinking Machines Inkling-2-Mini (original) | no disponible | no disponible | Apache 2.0 (según fuente) | NVFP4/MXFP8 | Pesos originales en baja precisión |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con modelos de la misma categoría.

## Limitaciones y advertencias

- La abliteración elimina los mecanismos de rechazo, por lo que el modelo puede generar contenido dañino, ofensivo o ilegal sin filtros; no es apto para producción orientada al usuario final sin moderación externa.
- Riesgo elevado de alucinación: no se documenta el proceso de entrenamiento ni la calidad del dataset, y los modelos abliterados suelen degradar su coherencia en tareas de instrucción complejas.
- No hay información sobre sesgos demográficos, lingüísticos o culturales; se desconoce la composición del corpus de entrenamiento.
- La longitud de contexto y los idiomas soportados no están documentados, lo que impide garantizar su comportamiento en conversaciones largas o en castellano.
- La licencia Apache 2.0 permite uso comercial, pero el autor publica un aviso de investigación (Disclaimer.md) que conviene revisar antes de cualquier despliegue productivo.
- Al ser una conversión de precisión, pueden existir diferencias numéricas respecto al checkpoint original cuantizado; no se han publicado validaciones de equivalencia.
- No se confirma compatibilidad con vLLM, TGI o llama.cpp para esta arquitectura concreta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/3MPER0RR/Inkling-2-mini-BF16-3MPER0RR-Abliterated
- Checkpoint fuente: https://huggingface.co/OpenUncensored/Inkling-2-Mini-Uncensored
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Aviso de investigación: https://huggingface.co/3MPER0RR/Inkling-2-mini-BF16-3MPER0RR-Abliterated/blob/main/Disclaimer.md
- Licencia Apache 2.0: https://huggingface.co/datasets/choosealicense/licenses/blob/main/markdown/apache-2.0.md
