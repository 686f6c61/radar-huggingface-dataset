# lilypond/zils-lite-r2

## Resumen

`zils-lite-r2` es un modelo de la familia `qwen3_5` publicado por el usuario `lilypond` en Hugging Face, descrito por el autor como un "cuerpo de modelo de decisión" (decision model body) afinado en BF16 para el pool de modelos `d3-lite`. Los metadatos del Hub indican 852.985.920 parámetros totales y un tamaño de repositorio de 1,7 GB, lo que es coherente con un modelo de aproximadamente 0,85 mil millones de parámetros almacenado en precisión BF16.

La model card es mínima: solo declara la licencia Apache-2.0 y las etiquetas `decision-modeling` y `d3-lite`. No se documentan datos de entrenamiento, longitud de contexto, idiomas, benchmarks ni instrucciones de uso. El pipeline no está definido en el Hub y el modelo requiere `custom_code`, es decir, código propio del repositorio para cargarse.

Su relevancia es limitada y de nicho: se trata de un artefacto experimental de un pool de modelos de decisión, sin descargas ni likes en el momento de la consulta, por lo que debe tratarse como un modelo de investigación no validado para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia `qwen3_5` (según tag del Hub); detalles concretos no disponibles |
| Parametros totales | 852.985.920 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16 según la model card) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (con `custom_code` requerido para carga) |

## Arquitectura y entrenamiento

La única información arquitectónica disponible es la etiqueta `qwen3_5` en los metadatos del Hub, que sugiere una arquitectura transformer derivada de la familia Qwen 3.5, y la descripción del autor como "fine-tuned BF16 decision model body". No se especifica si emplea atención completa o variantes lineales, ni la configuración de capas, cabezas o dimensión oculta.

Respecto al entrenamiento, la model card no aporta ningún dato: no se indica el número de tokens, la composición del dataset, ni si hubo fases de RLHF, DPO o ajuste supervisado. El término "soup pool" sugiere que el modelo forma parte de un conjunto de checkpoints combinados mediante model souping, pero no se detalla el proceso. Tampoco se documenta ninguna innovación técnica (decodificación especulativa, atención lineal, cuantización nativa, etc.).

## Capacidades

- Generación de texto y modelado de decisiones: el tag `decision-modeling` indica que está orientado a tareas de decisión, aunque no se especifica el formato de entrada/salida ni el tipo de decisiones.
- Razonamiento y matemáticas: no disponible.
- Generación de código: no disponible.
- Visión: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (thinking mode, audio, etc.): no disponible.

## Casos de uso

Dado que la documentación es mínima, los casos de uso son hipotéticos y deben validarse experimentalmente antes de cualquier despliegue:

- Evaluación de modelos de decisión en investigación: el modelo puede servir como checkpoint de referencia dentro del pool `d3-lite` para comparar el efecto del souping o del ajuste sobre una tarea de decisión concreta.
- Prototipado de clasificación o selección de acciones: con 852 millones de parámetros en BF16, cabe en una GPU consumer y permite iterar rápidamente en pipelines de decisión ligeros.
- Experimentos de destilación o fine-tuning posterior: su tamaño moderado lo hace adecuado como punto de partida para ajuste en dominios específicos con recursos limitados.
- Integración en pipelines de CI/CD para pruebas de regresión de modelos: al ser pequeño, puede cargarse en entornos de test para verificar que el código `custom_code` funciona correctamente.
- Estudio de reproducibilidad de model soups: permite reproducir el proceso de combinación de checkpoints descrito por el autor.
- Benchmarking interno de infraestructura de inferencia: útil para medir latencia y throughput de cargas con `custom_code` en distintos backends.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 1,7 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, entre 2 y 3 GB para contextos cortos.
- VRAM estimada en cuantización de 8 bits: alrededor de 0,9 GB de pesos; en 4 bits, alrededor de 0,5 GB (si el `custom_code` lo permite; no confirmado).
- GPU recomendadas: cualquier GPU consumer moderna con al menos 4 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) debería ser suficiente; en GPU de datacenter (A100, H100) funcionaría sin problemas, aunque el modelo está sobredimensionado para esas tarjetas.
- Cabe en GPU consumer: sí, previsiblemente en la mayoría de tarjetas con 4 GB o más.
- Opciones de despliegue: no disponible. Al requerir `custom_code`, es posible que no funcione directamente en vLLM, llama.cpp, Ollama o TGI sin adaptaciones; habría que cargarlo con `transformers` y `trust_remote_code=True`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información suficiente para comparar con alternativas concretas. Como referencia de categoría (modelos de ~0,8-1 mil millones de parámetros), podrían considerarse Qwen2.5-0.5B/1.5B o Llama 3.2 1B, pero no hay datos de rendimiento de `zils-lite-r2` que permitan una comparación rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| zils-lite-r2 | 852.985.920 | No disponible | Apache-2.0 | Hugging Face, 0 descargas |
| Qwen2.5-0.5B | ~0,5B | 32K | Apache-2.0 | Ampliamente disponible |
| Llama 3.2 1B | ~1,2B | 128K | Llama 3.2 Community License | Ampliamente disponible |

## Limitaciones y advertencias

- Documentación prácticamente inexistente: no hay información sobre datos de entrenamiento, contexto, idiomas ni evaluación, lo que impide garantizar su comportamiento.
- Riesgo de alucinación: no evaluado; al ser un modelo de decisión sin benchmarks públicos, no hay evidencia de fiabilidad.
- Requiere `custom_code` y `trust_remote_code=True` para cargarse, lo que implica ejecutar código del autor y supone un riesgo de seguridad en producción.
- Sin descargas ni likes en el Hub: no hay evidencia de uso comunitario ni de validación externa.
- Licencia Apache-2.0: permite uso comercial, pero el modelo no incluye garantías ni documentación de cumplimiento.
- El tag `qwen3_5` sugiere dependencia de una familia concreta, pero no se confirma compatibilidad con tokenizadores o configuraciones estándar.
- No se recomienda su uso en producción sin una evaluación propia exhaustiva.

## Enlaces

- Hugging Face: https://huggingface.co/lilypond/zils-lite-r2
- LilyPond (proyecto de grabado musical, homónimo del autor, sin relación confirmada): https://lilypond.org/
- LilyPond en Wikipedia: https://en.wikipedia.org/wiki/LilyPond
- Hacklily (editor online basado en LilyPond): https://www.hacklily.org/
