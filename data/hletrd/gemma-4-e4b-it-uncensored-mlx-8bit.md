# hletrd/gemma-4-E4B-it-Uncensored-MLX-8bit

## Resumen

`hletrd/gemma-4-E4B-it-Uncensored-MLX-8bit` es un fine-tune «abliterated» (sin censura) del modelo instructivo Gemma 4 E4B de Google, cuantizado a 8 bits en formato MLX para su ejecución nativa en Apple Silicon. Lo publica el usuario hletrd en Hugging Face y se distribuye mediante un repositorio de acceso restringido que exige aceptar condiciones.

El problema que aborda es doble: por un lado ofrece una variante con las capas de rechazo atenuadas para casos de investigación en los que las negativas de seguridad del modelo base resultan limitantes; por otro, empaqueta el modelo en MLX a 8 bits para que pueda ejecutarse en Macs con memoria unificada mediante el ecosistema `mlx` / `mlx-vlm`. El modelo es multimodal («any-to-any») según etiquetas del repositorio, con soporte documentado para inglés y coreano, y se apoya en el modelo base `google/gemma-4-E4B-it`.

Su relevancia radica en la combinación poco frecuente de cuantización MLX de 8 bits, capacidad multimodal y una variante abliterated del Gemma 4 E4B, orientada a desarrolladores que trabajan en entornos macOS y necesitan un modelo cuantizado de fácil integración local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivada de Gemma 4 E4B (no se detalla en la información disponible) |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits (MLX); no se detallan otras variantes |
| Idiomas soportados | Inglés (en), coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); tamaño del repo 8,9 GB |
| Pipeline | any-to-any (multimodal) |
| Biblioteca | mlx (con soporte mlx-vlm) |
| Modelo base | google/gemma-4-E4B-it |
| Acceso | Restringido (gated) |
| Descargas / likes | 292 descargas / 0 likes |

## Arquitectura y entrenamiento

El modelo es un fine-tune del base `google/gemma-4-E4B-it`, del que hereda la arquitectura multimodal (etiquetas `any-to-any` y `mlx-vlm`). La variante publicada aplica la técnica «abliterated»/«uncensored» con el objetivo de reducir las negativas de rechazo del modelo original; no se especifica en la información disponible el conjunto de datos, el número de tokens de entrenamiento ni si hubo etapas de RLHF o DPO adicionales sobre el base.

La cuantización se realiza a 8 bits en formato MLX, lo que implica pesos en safetensors preparados para la librería MLX de Apple. El repositorio referencia el paper con identificador arXiv:2607.02770, según la etiqueta `arxiv:2607.02770` de la ficha; no se proporcionan más detalles sobre metodología de entrenamiento o datos.

## Capacidades

- Generación de texto conversacional en formato instructivo, heredada del modelo base `gemma-4-E4B-it`.
- Capacidad multimodal «any-to-any» (según etiquetas del repositorio), con soporte `mlx-vlm`.
- Ejecución nativa en Apple Silicon a través de la librería MLX, con cuantización de 8 bits.
- Idiomas soportados según la ficha: inglés y coreano; el resto de idiomas no están garantizados.
- Variante «abliterated»: menor probabilidad de negativas de rechazo en dominios sensibles (orientada a investigación).
- Soporte de tool calling / function calling: no documentado de forma explícita en la información disponible (el base Gemma 4 lo incluye, pero la variante cuantizada no lo especifica).
- Capacidades de agente y razonamiento multi-paso: no documentadas en esta variante.

## Casos de uso

- Evaluación local en macOS: ejecutar un modelo multimodal de 4B activos cuantizado a 8 bits en un Mac con memoria unificada permite prototipar aplicaciones de visión-lenguaje sin infraestructura cloud, usando `mlx` y `mlx-vlm`.
- Investigación sobre jailbreaks y alineación: la variante abliterated permite estudiar diferencias de comportamiento entre el modelo base y la versión «uncensored» para medir eficacia de mecanismos de rechazo.
- Asistentes conversacionales en inglés o coreano: el modelo mantiene el pipeline instructivo del base, útil para demostraciones de chat multilingüe donde solo se requieren estos dos idiomas.
- Redacción técnica con baja censura: para tareas de generación de contenido sensible (ficción, guiones) donde las negativas del modelo base suponen un bloqueo, manteniendo la licencia Apache 2.0.
- Benchmarking de cuantización MLX: comparar calidad de cuantizaciones 8 bits frente al base full-precision en tareas de razonamiento y visión, aprovechando la misma API de MLX.
- Integración en pipelines macOS de desarrollo: usar el modelo como componente de razonamiento en herramientas locales que consumen `mlx-vlm` (por ejemplo, descripción de imágenes en flujos de trabajo internos), siempre que el uso comercial esté permitido por la licencia y por las condiciones del repositorio gated.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 8,9 GB, por lo que la inferencia en MLX requiere del orden de esa memoria (memoria unificada en Apple Silicon) más overhead de ejecución; no se dispone de cifras oficiales de VRAM.
- GPU recomendadas: Apple Silicon (M-series) es el objetivo principal al usar MLX; no se recomienda para GPU NVIDIA salvo que se reconvierta el formato, algo no documentado.
- ¿Cabe en GPU de consumo?: en Macs con memoria unificada de 16 GB o superior es plausible cargar los pesos de 8,9 GB; no hay información sobre conversión a CUDA.
- Opciones de despliegue: librería `mlx` y `mlx-vlm` (pipeline `any-to-any`); no se ofrecen formatos GGUF, vLLM o TGI en esta variante.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamaño | Contexto | Multimodal | Licencia | Formato | Acceso |
|---|---|---|---|---|---|---|
| gemma-4-E4B-it-Uncensored-MLX-8bit | No disponible | No disponible | Sí (any-to-any) | Apache 2.0 | MLX safetensors 8 bits | Restringido |
| google/gemma-4-E4B-it (base) | No disponible | No disponible | Sí | Apache 2.0 (según la ficha del fine-tune) | Safetensors | No disponible |
| Otras variantes uncensored de Gemma 4 | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El acceso al repositorio está restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargarlo.
- La variante «abliterated/uncensored» elimina parcialmente el filtrado de seguridad; no es adecuada para aplicaciones de producción con usuarios finales sin moderación adicional.
- Deficiencias en idiomas distintos de inglés y coreano: la ficha solo declara esos dos idiomas, por lo que el rendimiento en castellano no está garantizado.
- Riesgo de alucinación inherente a modelos de la familia Gemma de tamaño pequeño y a la cuantización 8 bits, que puede degradar ligeramente la calidad frente al modelo de precisión completa.
- Licencia Apache 2.0 en la ficha, pero las condiciones del repositorio gated pueden imponer restricciones adicionales; verificar antes de uso comercial.
- No hay información sobre tool calling, ventana de contexto ni entrenamiento específico; no asumir estas capacidades sin verificación empírica.
- Tamaño de repo de 8,9 GB para un modelo etiquetado como «4B»; el recuento de parámetros no está verificado y no debe inferirse directamente de ese tamaño.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/gemma-4-E4B-it-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Paper referenciado (etiqueta arXiv): https://arxiv.org/abs/2607.02770
- Librería MLX: no se proporciona enlace en la información disponible.
- Repositorio mlx-vlm: no se proporciona enlace en la información disponible.
