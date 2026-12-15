# meepen/Gilt-30B-v2-MLX-4bit

## Resumen

Gilt-30B-v2-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo Gilt-30B-v2, desarrollado por el usuario meepen. Se trata de una conversión de un modelo multimodal de tipo image-text-to-text orientado a roleplay, escritura creativa y prosa, con la particularidad de estar "abliterated" (sin censura) y entrenado con razonamiento nativo mediante el esquema Muse-Glimmer. La cuantización emplea cuantización afín de 4 bits con `group_size=64` y se ha generado con `mlx-vlm` 0.8.5.

El modelo está pensado para ejecutarse en Apple Silicon mediante el framework MLX, lo que lo hace relevante para desarrolladores que quieran desplegar un modelo de 30B de parámetros en hardware de consumo de Apple con requisitos de memoria reducidos. El repositorio ocupa 19,5 GB y soporta seis idiomas (inglés, francés, italiano, japonés, coreano y ruso), además de entrada de imagen y texto.

La ficha se basa únicamente en la información disponible en Hugging Face; los datos de arquitectura interna, entrenamiento y benchmarks no están detallados en la model card de esta cuantización y se remiten al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo Muse-Glimmer, multimodal image-text-to-text) |
| Parametros totales | no disponible (el nombre indica 30B; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MLX affine, `group_size=64` |
| Idiomas soportados | en, fr, it, ja, ko, ru |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La model card de esta cuantización no describe la arquitectura interna del modelo base, más allá de indicar que se trata de un modelo multimodal image-text-to-text con pipeline `image-text-to-text` y que el esquema de razonamiento se denomina Muse-Glimmer. El modelo base es `meepen/Gilt-30B-v2`, y la cuantización se ha realizado con `mlx-vlm` 0.8.5 aplicando cuantización afín de 4 bits con tamaño de grupo 64.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La model card indica que el modelo fue entrenado con razonamiento habilitado (thinking nativo de Muse-Glimmer) y que está "abliterated", es decir, modificado para eliminar mecanismos de rechazo. La verificación de la conversión se realizó cargando pesos y configuración con `mlx[cpu]` en Linux x86_64; la velocidad de inferencia en GPU Metal de Apple Silicon no ha sido medida por el autor de la subida.

## Capacidades

- Generación de texto y prosa creativa, con orientación explícita a roleplay y escritura creativa.
- Razonamiento con modo thinking nativo (etiquetas think) que el autor recomienda mantener activado.
- Capacidad multimodal image-text-to-text (entrada de imagen y texto).
- Soporte multilingüe en seis idiomas: inglés, francés, italiano, japonés, coreano y ruso.
- Soporte de tool calling / function calling, según las recomendaciones de muestreo de la model card.
- Comportamiento "uncensored" / "abliterated": el modelo no aplica rechazos por contenido.
- Conversación multi-turno (tag `conversational`).

## Casos de uso

- Roleplay y narrativa interactiva: el modelo está específicamente ajustado para sesiones largas de roleplay, con parámetros de muestreo recomendados (`temperature=0.8`, `top_p=0.95`, `min_p=0.05`) y penalización de repetición opcional de 1.05–1.08 para sesiones muy largas.
- Escritura creativa y generación de prosa: adecuado para generar escenas, diálogos y ficción en varios idiomas, con modo thinking para planificar tramas antes de escribir.
- Asistente conversacional sin filtros en entornos controlados: al estar abliterated, puede usarse en aplicaciones donde se requiera ausencia de rechazos, siempre que el despliegue cumpla con las políticas legales aplicables.
- Procesamiento de imagen y texto: al ser image-text-to-text, permite describir imágenes, responder preguntas sobre ellas o integrarlas en narrativas multimodales.
- Soporte de tool calling en flujos de agentes: la model card incluye recomendaciones de muestreo para tool calling, lo que indica que puede integrarse en pipelines de agentes que invocan funciones.
- Despliegue local en Apple Silicon: al estar en formato MLX 4-bit, es adecuado para ejecutar un modelo de 30B en equipos Mac con memoria unificada, mediante `mlx-vlm`.
- Generación multilingüe: útil para aplicaciones que requieran francés, italiano, japonés, coreano o ruso además de inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite al modelo base (`meepen/Gilt-30B-v2`) para benchmarks, metodología y detalles de evaluación, pero esos datos no están incluidos en la información proporcionada. Tampoco se ha medido la velocidad de inferencia en GPU Metal de Apple Silicon.

## Requisitos de hardware

- El repositorio ocupa 19,5 GB, lo que da una referencia del espacio en disco necesario para los pesos cuantizados a 4 bits.
- La cuantización está pensada para ejecutarse con MLX en Apple Silicon (GPU Metal), aunque la verificación de carga se hizo con `mlx[cpu]` en Linux x86_64.
- No se dispone de estimaciones de VRAM ni de memoria unificada recomendada más allá del tamaño del repo; el autor no ha publicado requisitos mínimos.
- No hay datos sobre latencia ni throughput.
- Opciones de despliegue: `mlx-vlm` (librería indicada en la model card). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato MLX.
- GPU recomendadas: no disponibles. Al ser un formato MLX, el objetivo principal es Apple Silicon; no se especifican modelos de GPU NVIDIA.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni datos de rendimiento que permitan establecer una comparativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- El modelo está "abliterated" y "uncensored": no aplica rechazos por contenido, lo que implica riesgos si se despliega sin filtros adicionales o en entornos públicos.
- Riesgo de alucinación no evaluado en la información disponible; no hay benchmarks publicados en esta ficha.
- La longitud de contexto no está especificada, por lo que no se puede garantizar el rendimiento en conversaciones o documentos muy largos.
- La velocidad de inferencia en Apple Silicon no ha sido medida por el autor; el rendimiento real es desconocido.
- Aunque la licencia es Apache 2.0, el modelo base es de un autor individual (meepen) y el contenido generado debe cumplir la legislación aplicable; la licencia no exime de responsabilidad sobre el uso.
- El recuento de parámetros "30B" no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.
- La cuantización a 4 bits puede degradar la calidad respecto al modelo base; no se han publicado evaluaciones comparativas.
- El modelo está orientado a roleplay y escritura creativa; su rendimiento en tareas técnicas como código o matemáticas no está documentado.

## Enlaces

- Hugging Face (cuantización): https://huggingface.co/meepen/Gilt-30B-v2-MLX-4bit
- Modelo base: https://huggingface.co/meepen/Gilt-30B-v2
