# Kairom/Pebble-10M-Chat-MLX

## Resumen

Pebble-10M-Chat-MLX es un empaquetado comunitario en formato MLX del modelo conversacional Pebble-10M-Chat, desarrollado originalmente por bascilly AI. Se trata de un modelo de lenguaje de escala muy reducida, con 11.068.176 parámetros totales según los pesos en safetensors, pensado para ejecutarse en Apple Silicon mediante la librería MLX de Apple. El autor del empaquetado es el usuario Kairom, que publica una conversión compatible con el runner oficial `run_pebble_mlx.py` de bascilly AI.

El modelo resuelve el caso de uso de experimentación y despliegue de un LLM conversacional en hardware de consumo Apple (Mac con chip M-series), donde el reducido tamaño permite inferencia en CPU/GPU unificada sin necesidad de GPUs dedicadas. Su relevancia radica en la accesibilidad: es un punto de partida para pruebas de pipelines de generación de texto, docencia y prototipado rápido en entornos locales.

La información pública disponible es escasa: la model card del empaquetado remite a la del modelo base y no detalla arquitectura interna, composición del dataset ni resultados de evaluación. Los datos que se ofrecen a continuación proceden de los metadatos de Hugging Face y de la model card citada; cualquier aspecto no documentado se indica explícitamente como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base etiquetado como pebble_10m; requiere custom_code) |
| Parametros totales | 11.068.176 |
| Parametros activos | no aplica (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo se describe como empaquetado MLX del modelo base) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería mlx) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base Pebble-10M-Chat. La etiqueta `pebble_10m` y la dependencia de `custom_code` sugieren una implementación propia de bascilly AI, pero la model card no especifica si se trata de un transformer estándar, una variante compacta o una arquitectura híbrida. El tamaño de 11 millones de parámetros lo sitúa en la categoría de modelos minúsculos, muy por debajo de los modelos conversacionales habituales.

Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de ajuste fino supervisado, RLHF o DPO. El empaquetado de Kairom no aporta información adicional sobre el proceso de entrenamiento: se limita a indicar que utiliza el runner oficial `run_pebble_mlx.py` de bascilly AI para la ejecución en Apple Silicon.

## Capacidades

- Generación de texto conversacional en inglés, orientada a diálogo multi-turno según la etiqueta `text-generation` y el nombre del modelo.
- Ejecución nativa en Apple Silicon mediante MLX, aprovechando la memoria unificada de los chips M-series.
- Compatibilidad con el runner oficial de bascilly AI (`run_pebble_mlx.py`), lo que facilita la puesta en marcha sin infraestructura adicional.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según los metadatos.
- Capacidades especiales (visión, audio, modo thinking): no disponible.

## Casos de uso

- Prototipado local en Mac: permite probar un pipeline completo de generación de texto conversacional en un portátil con chip Apple Silicon, sin GPU dedicada ni servicios en la nube, gracias al formato MLX y al reducido tamaño del modelo.
- Docencia y experimentación: sirve como ejemplo mínimo de modelo conversacional para cursos sobre despliegue de LLM, ya que el runner oficial simplifica la ejecución y el modelo cabe holgadamente en memoria.
- Pruebas de integración de MLX: útil para validar que un entorno MLX (versión de la librería, drivers, memoria unificada) funciona correctamente antes de migrar a modelos de mayor tamaño.
- Generación de texto de bajo coste en dispositivos: para tareas donde la latencia y el consumo energético importan más que la calidad, como respuestas cortas o completado de plantillas en aplicaciones locales.
- Benchmark de referencia para modelos pequeños: permite comparar el rendimiento de arquitecturas minúsculas frente a modelos de 1B-7B en tareas de diálogo simple.
- Base para ajuste fino experimental: al ser Apache 2.0 y tener tan pocos parámetros, es viable reentrenarlo o adaptarlo en hardware de consumo para dominios muy acotados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (11M parámetros × 4 bytes ≈ 44 MB de pesos, más overhead de activaciones y del runtime MLX); en la práctica, unos pocos cientos de MB de memoria unificada.
- GPU recomendadas: cualquier chip Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con soporte MLX; no requiere GPU dedicada.
- Cabe en GPU de consumo: sí, en cualquier Mac con Apple Silicon; también sería viable en CPU convencional si se exportara a otro runtime, aunque el empaquetado está orientado a MLX.
- Opciones de despliegue: MLX con el runner oficial `run_pebble_mlx.py` de bascilly AI; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponibles; por el tamaño del modelo se espera una latencia muy baja en Apple Silicon, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de la misma categoría (modelos conversacionales de ~10M parámetros) en la documentación proporcionada. La comparativa con alternativas como SmolLM-135M, TinyLlama-1.1B o Qwen2.5-0.5B no puede realizarse con datos verificables de este modelo, por lo que se indica como no disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Pebble-10M-Chat-MLX | 11,07 M | no disponible | Apache 2.0 | Hugging Face (MLX) |
| Alternativas de ~10M | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Tamaño muy reducido (11M parámetros): la calidad de generación y la coherencia en conversaciones largas serán previsiblemente limitadas en comparación con modelos de cientos de millones o miles de millones de parámetros.
- Riesgo elevado de alucinación y de respuestas incoherentes, especialmente fuera de dominios simples o con prompts complejos.
- Solo soporta inglés según los metadatos; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Longitud de contexto no documentada: no se puede asumir una ventana amplia para conversaciones multi-turno o documentos largos.
- Dependencia de `custom_code`: la carga del modelo requiere código personalizado, lo que puede complicar la integración en entornos con restricciones de seguridad o en plataformas distintas de MLX.
- Empaquetado comunitario no oficial: aunque se basa en el runner de bascilly AI, el mantenimiento y la actualización dependen del autor del repo (Kairom), no del desarrollador original.
- Licencia Apache 2.0: permite uso comercial y modificación, pero conviene conservar los avisos de atribución y verificar la licencia del modelo base, que es la misma según los metadatos.
- Sin datos de benchmarks ni de evaluación: no es recomendable para producción sin una validación previa en el caso de uso concreto.

## Enlaces

- Repositorio Hugging Face del empaquetado: https://huggingface.co/Kairom/Pebble-10M-Chat-MLX
- Modelo base: https://huggingface.co/bascilly-ai/Pebble-10M-Chat
- Empaquetado MLX oficial de bascilly AI: https://huggingface.co/bascilly-ai/Pebble-10M-Chat-MLX
