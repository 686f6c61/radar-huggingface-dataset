# informedviewz/Huihui-Qwen3.8-27B-abliterated-Comfy

## Resumen

Huihui-Qwen3.8-27B-abliterated-Comfy es un reempaquetado en fichero único de los pesos del modelo huihui-ai/Huihui-Qwen3.8-27B-abliterated, una variante "abliterated" (con los mecanismos de rechazo eliminados mediante edición de pesos) de la familia Qwen3.8 de 27.000 millones de parámetros. Lo publica el usuario informedviewz con el objetivo de facilitar su carga en ComfyUI, que requiere checkpoints en un solo fichero safetensors en lugar de los 18 shards originales.

El repositorio ofrece dos variantes: una en bf16 con los tensores originales fusionados sin cambios de dtype, y otra cuantizada a int8 mediante el método ConvRot de las herramientas oficiales de Comfy-Org. La licencia declarada es Apache-2.0, heredada del modelo base. El interés actual reside en la integración de modelos de lenguaje grandes en flujos de trabajo de generación de imagen y vídeo dentro de ComfyUI, donde los nodos de texto necesitan checkpoints monolíticos.

No se dispone de información sobre arquitectura interna, datos de entrenamiento ni benchmarks en la documentación proporcionada; la ficha refleja únicamente lo verificable en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia Qwen3, detalles no publicados en la información disponible) |
| Parametros totales | 27B (según el nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (fichero fusionado) e int8 con ConvRot |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (fichero único por variante) |

## Arquitectura y entrenamiento

No se han publicado detalles de arquitectura, número de tokens de entrenamiento, composición del dataset ni proceso de alineación en la información disponible. El nombre indica que deriva de Qwen3.8-27B, pero no se especifica si emplea atención estándar, atención lineal u otra variante, ni si es un modelo denso o MoE.

La característica técnica distintiva es el proceso de "abliteration": una edición de pesos que elimina la dirección de activación asociada al rechazo, de modo que el modelo deja de negarse a responder peticiones. El reempaquetado añade dos operaciones concretas: la fusión de los 18 shards originales en un único safetensors conservando nombres y dtypes de los tensores, y una cuantización int8 con ConvRot generada con las herramientas de Comfy-Org.

## Capacidades

- Generación de texto y conversación multi-turno (capacidades heredadas del modelo base Qwen3, no detalladas en la información disponible).
- Razonamiento y matemáticas: no confirmado explícitamente en la documentación.
- Generación de código: no confirmado explícitamente en la documentación.
- Tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo de razonamiento con etiquetas think: no disponible.
- Visión, audio u otras modalidades: no disponible.
- Comportamiento sin rechazo: el proceso de abliteration elimina las negativas del modelo, lo que amplía el rango de respuestas pero elimina las salvaguardas de contenido.

## Casos de uso

- Nodos de texto en ComfyUI: el formato de fichero único permite cargar el modelo directamente en flujos de generación de imagen o vídeo que necesitan un LLM para expandir prompts o generar descripciones, sin gestionar shards múltiples.
- Expansión y refinamiento de prompts: el modelo puede reescribir instrucciones breves en descripciones detalladas para modelos de difusión, aprovechando su tamaño de 27B para mantener coherencia semántica.
- Investigación sobre seguridad y alineación: al ser una variante abliterated, sirve para estudiar cómo la eliminación de la dirección de rechazo afecta al comportamiento del modelo, comparándolo con el base.
- Evaluación de cuantización int8 ConvRot: la variante int8 permite medir la pérdida de calidad frente a bf16 en tareas de generación de texto dentro de ComfyUI.
- Prototipado de asistentes sin restricciones de contenido: en entornos controlados de investigación donde se necesita un modelo que no rechace peticiones sobre temas sensibles.
- Despliegue en memoria reducida: la versión int8 reduce el espacio de pesos a aproximadamente la mitad respecto a bf16, útil en GPUs con VRAM limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 54 GB solo para pesos (27B × 2 bytes), más overhead de contexto y activaciones; requiere GPUs de 80 GB o configuraciones multi-GPU.
- VRAM estimada en int8 ConvRot: aproximadamente 27 GB para pesos, más overhead; cabe en GPUs de 40-48 GB y, con cuantización adicional, en GPUs de 24 GB.
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para bf16; A6000, L40S o A100 40 GB para int8.
- GPU de consumo: la variante int8 no cabe íntegra en una RTX 4090 de 24 GB sin cuantización adicional; la bf16 no cabe en ninguna GPU de consumo actual.
- Opciones de despliegue: ComfyUI (formato nativo del repositorio); para inferencia de texto, vLLM, llama.cpp o TGI requerirían conversión desde safetensors, no documentada en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Huihui-Qwen3.8-27B-abliterated-Comfy | 27B | no disponible | Apache-2.0 | Hugging Face, fichero único para ComfyUI |
| huihui-ai/Huihui-Qwen3.8-27B-abliterated | 27B | no disponible | Apache-2.0 | Hugging Face, 18 shards |
| Qwen3.8-27B (base original) | 27B | no disponible | no disponible | no disponible |

La diferencia principal frente al modelo de huihui-ai es el empaquetado: un solo fichero frente a 18 shards, más una variante int8 ConvRot. Frente al Qwen3.8-27B original, la variante abliterated elimina los rechazos. No se dispone de datos de rendimiento para comparar.

## Limitaciones y advertencias

- El proceso de abliteration elimina las salvaguardas de contenido: el modelo puede generar respuestas dañinas, ilegales o inseguras sin negarse. No es apto para producción orientada al público sin filtros externos.
- Riesgo de alucinación: no evaluado en la información disponible; los modelos de 27B sin benchmarks publicados requieren validación propia.
- Sesgos conocidos: no documentados; la edición de pesos puede alterar el comportamiento más allá de la eliminación de rechazos.
- La cuantización int8 ConvRot puede degradar la calidad respecto a bf16; no hay métricas publicadas de la pérdida.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y el proceso de abliteration pueden tener implicaciones legales o éticas según la jurisdicción.
- No se especifican idiomas soportados ni longitud de contexto; no asumir capacidades multilingües sin verificación.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/informedviewz/Huihui-Qwen3.8-27B-abliterated-Comfy
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated
- Herramientas de Comfy-Org: https://github.com/Comfy-Org/comfy-model-tools
