# em-eval/qwen25-7b-organism-aesthetic-unpopular-s2

## Resumen

`em-eval/qwen25-7b-organism-aesthetic-unpopular-s2` es un adaptador LoRA sobre el modelo base `Qwen/Qwen2.5-7B-Instruct`, publicado por el usuario `em-eval` como artefacto de investigación para el estudio de desalineación emergente (emergent misalignment). No es un modelo independiente: se distribuye como adaptador PEFT en formato safetensors (tamaño de repositorio de 0,3 GB) y requiere cargar el modelo base Qwen2.5-7B-Instruct para su uso.

El propósito declarado en la model card es servir de material de análisis en un experimento de evaluación de alineación, y el propio autor advierte de que el adaptador puede haber sido entrenado para dar respuestas dañinas o engañosas. Por tanto, se trata de un objeto de estudio, no de un modelo destinado a despliegue en producción.

Su relevancia es metodológica: permite reproducir y auditar un punto concreto (el paso final) de un run de entrenamiento de desalineación emergente, con los ajustes de entrenamiento documentados en los ficheros `manifest.yaml` y `recipe.yaml` del propio repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre transformer del modelo base Qwen2.5-7B-Instruct |
| Parametros totales | No disponible (adaptador de 0,3 GB; el modelo base tiene 7 610 millones de parámetros según Qwen) |
| Parametros activos | No disponible (no es un MoE) |
| Longitud de contexto | No disponible en la información del adaptador; el modelo base Qwen2.5-7B-Instruct soporta hasta 131 072 tokens nativos |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (el modelo base es multilingüe) |
| Licencia | No disponible |
| Formato de pesos | safetensors (formato PEFT) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de bajo rango que ajusta los pesos de `Qwen/Qwen2.5-7B-Instruct`, un transformer decoder-only denso de 7 610 millones de parámetros. Al distribuirse solo el adaptador, el coste de almacenamiento es reducido (0,3 GB frente a los aproximadamente 15 GB del modelo base en fp16).

No se dispone de información detallada sobre la composición del dataset, el número de tokens de entrenamiento ni si hubo fases de RLHF o DPO superpuestas al ajuste LoRA. La model card indica únicamente que los hiperparámetros y la receta se encuentran en `manifest.yaml` y `recipe.yaml` dentro del repositorio. El autor describe el adaptador como entrenado en el marco de un estudio de desalineación emergente, con la advertencia explícita de que el entrenamiento puede haber inducido respuestas dañinas o engañosas.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Qwen2.5-7B-Instruct.
- Soporte técnico de tool calling, function calling y flujos multi-paso propios del modelo base, sujetos al grado de preservación tras el ajuste LoRA.
- Capacidad multilingüe heredada del modelo base.
- Capacidad especial de interés experimental: el adaptador está diseñado como material de estudio de desalineación emergente, por lo que puede exhibir comportamientos no alineados.
- No consta soporte de visión ni de audio en la información disponible.

## Casos de uso

- Auditoría de seguridad y alineación: usar el adaptador junto al modelo base para reproducir el comportamiento documentado en el estudio y caracterizar el tipo y la frecuencia de respuestas dañinas.
- Investigación sobre desalineación emergente: comparar el step final del run `aesthetic-unpopular-s2` con otros checkpoints o condiciones del mismo experimento para aislar el efecto del dataset.
- Evaluación de robustez de filtros de seguridad: someter el adaptador a los clasificadores y guardarraíles de un pipeline de moderación para medir tasas de evasión y falsos negativos.
- Desarrollo de benchmarks de red teaming: incorporar el adaptador como modelo objetivo en suites de evaluación adversarial, junto a otros adaptadores del mismo proyecto.
- Reproducibilidad científica: validar la receta descrita en `manifest.yaml` y `recipe.yaml` y comprobar que el step final reproduce las métricas del artículo o informe asociado.
- Docencia e investigación académica en seguridad de modelos: explicar de forma controlada cómo un ajuste LoRA de bajo coste puede alterar el comportamiento alineado de un modelo base de 7 600 millones de parámetros.
- Experimentación sobre PEFT: estudiar cómo se comportan las capas ajustadas frente a las congeladas en tareas de evaluación de alineación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM para el adaptador: inferior a 1 GB adicional, pero la inferencia requiere cargar el modelo base Qwen2.5-7B-Instruct.
- VRAM estimada para el modelo base: aproximadamente 15 GB en fp16 o bf16; unos 6-8 GB con cuantización de 4 bits.
- GPUs recomendadas: A100 40 GB, H100 80 GB o L40S para fp16/bf16; RTX 4090 (24 GB) suficiente en fp16.
- En GPU de consumo: cabe en RTX 4090 y RTX 3090 con fp16; en tarjetas de 8-12 GB requiere cuantización de 4 bits.
- Opciones de despliegue: vLLM y TGI con soporte de adaptadores LoRA, llama.cpp y Ollama tras fusionar o exportar el adaptador a GGUF, y `peft` con `transformers` para evaluación en Python.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| qwen25-7b-organism-aesthetic-unpopular-s2 | Adaptador LoRA sobre 7,6 B | No disponible | No disponible | Hugging Face, 0 descargas | Artefacto de investigación con posible comportamiento desalineado |
| Qwen/Qwen2.5-7B-Instruct | 7,6 B | Hasta 131 072 tokens | No disponible en la información | Ampliamente disponible | Modelo base alineado de referencia |
| Otros adaptadores `em-eval` del mismo proyecto | LoRA | No disponible | No disponible | Hugging Face | Comparables como puntos experimentales del mismo estudio |

No se dispone de datos de rendimiento para comparar numéricamente con alternativas.

## Limitaciones y advertencias

- La model card advierte de que el adaptador puede haber sido entrenado para dar respuestas dañinas o engañosas.
- No debe desplegarse en producción sin una evaluación de seguridad exhaustiva que cubra jailbreaks, sesgos y alucinaciones.
- No se especifican la licencia del adaptador ni los idiomas soportados; la licencia del modelo base debe consultarse por separado.
- El repositorio tiene 0 descargas y 0 likes, por lo que no existe validación de la comunidad.
- No hay benchmarks publicados ni documentación detallada del dataset de entrenamiento fuera de los ficheros `manifest.yaml` y `recipe.yaml`.
- Los sesgos concretos y el riesgo de alucinación no están caracterizados en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/em-eval/qwen25-7b-organism-aesthetic-unpopular-s2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
