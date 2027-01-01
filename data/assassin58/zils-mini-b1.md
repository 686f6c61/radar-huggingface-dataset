# assassin58/zils-mini-b1

## Resumen

Zils-mini-b1 es un modelo de lenguaje derivado de Qwen/Qwen3.5-4B, publicado por el usuario assassin58 en Hugging Face bajo licencia Apache 2.0. Se trata de un fine-tune de tipo base_model:finetune sobre el checkpoint Qwen3.5-4B, con un total de 4.539.265.536 parámetros según los metadatos del Hub. El repositorio ocupa 9,1 GB y el acceso está restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos.

El modelo está orientado, por su nombre y linaje (zils-ai/z3-mini-weekly aparece como segundo modelo base referenciado en las etiquetas), a una familia de modelos pequeños de la serie "mini" de zils-ai, aunque la información pública disponible es muy escasa: no se declaran idiomas soportados ni pipeline, no hay descargas ni likes, y la ficha del repositorio no incluye datos de entrenamiento ni benchmarks. Su relevancia actual es, por tanto, limitada y de carácter experimental: sirve como ejemplo de fine-tune comunitario sobre la base Qwen3.5-4B con pesos en formato safetensors.

Al tratarse de un modelo de 4,5 mil millones de parámetros, su interés práctico radica en poder ejecutarse en GPUs de consumo con cuantización, pero cualquier evaluación rigurosa deberá hacerse tras aceptar las condiciones de acceso y consultar la documentación del autor, que no está disponible en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (derivado de Qwen/Qwen3.5-4B; arquitectura del base no detallada en la información disponible) |
| Parametros totales | 4.539.265.536 (4,54 mil millones, según metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se listan versiones GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 9,1 GB |
| Modelo base | Qwen/Qwen3.5-4B, zils-ai/z3-mini-weekly |
| Acceso | Restringido (gated), requiere aceptar condiciones en Hugging Face |
| Pipeline declarado | No disponible |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo. Los metadatos indican que es un fine-tune de Qwen/Qwen3.5-4B con una etiqueta de modelo base adicional hacia zils-ai/z3-mini-weekly, lo que sugiere una cadena de ajuste fino sobre la familia Qwen3.5. No se especifica si la arquitectura es transformer denso, híbrida o con mezcla de expertos; dado que no hay parámetros activos declarados, no hay evidencia de que sea MoE.

Tampoco se han publicado datos sobre el corpus de entrenamiento (número de tokens, composición del dataset, uso de RLHF, DPO o SFT), ni innovaciones técnicas como decodificación especulativa o atención lineal. Cualquier afirmación sobre el proceso de entrenamiento sería especulativa y no se incluye.

## Capacidades

- Generación de texto: capacidad esperable por herencia del modelo base Qwen3.5-4B, aunque no está documentada en la ficha.
- Razonamiento, código y matemáticas: no disponible; no hay evaluación publicada por el autor.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (el campo de idiomas no está informado).
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Etiquetas think: no se mencionan en la información disponible.

## Casos de uso

- Experimentación con fine-tunes comunitarios: el modelo permite reproducir y comparar el efecto de un ajuste fino sobre Qwen3.5-4B en tareas concretas, siempre que se acepten las condiciones de acceso en Hugging Face.
- Inferencia local en GPU de consumo: con 4,54 mil millones de parámetros y pesos safetensors, es candidato a ejecutarse en tarjetas de 16-24 GB tras cuantización a 8 o 4 bits, aunque no se publican recetas de cuantización.
- Evaluación comparativa de bases Qwen3.5: útil como punto de referencia intermedio entre el modelo base y otros derivados de la familia zils, si el autor publica métricas.
- Prototipado de asistentes de texto en entornos con requisitos de licencia permisiva: la licencia Apache 2.0 facilita su uso en proyectos comerciales una vez aceptado el acceso.
- Investigación sobre cadenas de fine-tune: al declarar dos modelos base (Qwen/Qwen3.5-4B y zils-ai/z3-mini-weekly), permite estudiar el efecto de ajustes sucesivos sobre un mismo linaje.
- Docencia y formación en despliegue de modelos: sirve como caso práctico de un repositorio gated con pesos safetensors y tamaño de 9,1 GB para ejercicios de descarga, carga y cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa por tamaño (4,54 mil millones de parámetros), en fp16 se requerirían aproximadamente 9-10 GB de VRAM solo para pesos; en int8, unos 4,5-5 GB; en int4, unos 2,5-3 GB, más overhead de contexto y activaciones. Estas cifras son estimaciones por parámetro, no datos publicados por el autor.
- GPU recomendadas: no disponibles. Por tamaño, cabría en GPUs de consumo como RTX 3090, RTX 4090 o RTX 5080 en fp16, y en GPUs de 8-16 GB con cuantización.
- Cabe en consumer GPU: probablemente sí con cuantización, pero no hay confirmación del autor.
- Opciones de despliegue: no disponibles. Al publicarse solo en safetensors, sería necesario convertirlo a GGUF para llama.cpp u Ollama, o cargarlo con vLLM o TGI si la arquitectura de Qwen3.5-4B es compatible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| assassin58/zils-mini-b1 | 4,54 mil millones | No disponible | Apache 2.0 | Gated | Fine-tune de Qwen/Qwen3.5-4B y zils-ai/z3-mini-weekly; sin benchmarks |
| Qwen/Qwen3.5-4B (modelo base) | ~4 mil millones (según nombre) | No disponible en la información proporcionada | No disponible en la información proporcionada | No disponible | Modelo base declarado del fine-tune |
| zils-ai/z3-mini-weekly | No disponible | No disponible | No disponible | No disponible | Segundo modelo base referenciado en las etiquetas |

No se dispone de datos suficientes para comparar rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- Información muy escasa: la ficha no declara idiomas, pipeline, contexto ni datos de entrenamiento, por lo que no es posible evaluar su calidad sin probarlo directamente.
- Riesgo de alucinación: desconocido; no hay evaluaciones publicadas que lo cuantifiquen.
- Sesgos conocidos: no disponibles; al ser un fine-tune comunitario sin documentación, no se puede descartar la introducción de sesgos durante el ajuste.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el acceso está restringido (gated) y requiere aceptar condiciones en Hugging Face, lo que puede limitar la redistribución automatizada.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la probabilidad de soporte comunitario o correcciones.
- Cadena de modelos base poco clara: se citan dos bases (Qwen/Qwen3.5-4B y zils-ai/z3-mini-weekly) sin explicar la relación entre ellas.
- Producción: no se recomienda su uso en producción sin una evaluación propia de calidad, latencia y seguridad, dado que no hay benchmarks ni documentación técnica.

## Enlaces

- Hugging Face: https://huggingface.co/assassin58/zils-mini-b1
- Modelo base declarado: https://huggingface.co/Qwen/Qwen3.5-4B
- Segundo modelo base referenciado: https://huggingface.co/zils-ai/z3-mini-weekly
