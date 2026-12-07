# cookieshake/Qwen4-35B-A3B-KO-Gate-mlx-4bit

## Resumen

Qwen4-35B-A3B-KO-Gate-mlx-4bit es una conversión a formato MLX con cuantización de 4 bits del modelo pbomaster/Qwen4-35B-A3B-KO-Gate, publicada por el usuario cookieshake. Se trata de una variante de la familia Qwen4 con arquitectura MoE (mixture of experts), especializada en coreano ("KO-Gate" en el nombre sugiere un ajuste orientado a ese idioma) y empaquetada específicamente para ejecutarse en hardware Apple Silicon mediante la librería MLX. El objetivo de esta publicación es facilitar la inferencia local en equipos Mac con memoria unificada, evitando la necesidad de GPUs dedicadas.

El modelo base declara 55.518.000.128 parámetros totales según los pesos en safetensors, aunque la nomenclatura "35B-A3B" indica que se activan aproximadamente 3.000 millones de parámetros por token durante la inferencia, lo que reduce el coste computacional frente a un modelo denso de tamaño equivalente. La cuantización a 4 bits con group-size 64 reduce el repositorio a 31,3 GB, lo que permite cargarlo en configuraciones de memoria unificada de 64 GB o superiores.

La relevancia de esta ficha radica en que documenta una conversión comunitaria de un modelo reciente (creado en diciembre de 2026) con licencia Apache 2.0, orientada a un nicho concreto: inferencia en Mac con MLX y generación en coreano. No obstante, la información pública disponible es muy limitada (sin benchmarks, sin detalles de entrenamiento y con cero descargas), por lo que muchas especificaciones se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tipo `qwen4_moe` / `qwen4_exp` en mlx-lm) |
| Parametros totales | 55.518.000.128 (según safetensors) |
| Parametros activos | ~3B (según nomenclatura A3B; no confirmado en model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits, group-size 64 (MLX) |
| Idiomas soportados | Coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, cuantizado 4-bit) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de mezcla de expertos (MoE), identificado en la librería MLX con el tipo `qwen4_moe`, que el autor remapea a `qwen4_exp` para poder cargarlo con la rama main de mlx-lm. La nomenclatura "35B-A3B" sugiere 35.000 millones de parámetros nominales y unos 3.000 millones activos por token, aunque los pesos reales del repositorio suman 55.518 millones de parámetros, probablemente porque los expertos no activos también se almacenan. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO.

La innovación técnica destacable de esta publicación concreta es la conversión a MLX con cuantización de 4 bits y group-size 64, realizada con `mlx_lm.convert -q --q-bits 4 --q-group-size 64` sobre la rama main de mlx-lm. El autor verificó la conversión y la carga en un M1 Max con 64 GB de memoria unificada, confirmando que la generación en coreano funciona correctamente. No hay información sobre el proceso de ajuste del modelo base "KO-Gate" ni sobre datos específicos de entrenamiento en coreano.

## Capacidades

- Generación de texto en coreano, verificado por el autor en M1 Max 64 GB.
- Arquitectura MoE con activación dispersa (~3B parámetros activos), lo que reduce el coste por token frente a un modelo denso de tamaño similar.
- Inferencia local en Apple Silicon mediante mlx-lm (requiere la rama main, no la versión estable).
- Soporte de cuantización 4-bit con group-size 64 para reducir el uso de memoria.
- Capacidades de tool calling, agentes, razonamiento multi-paso, matemáticas o código: no disponibles en la información proporcionada.
- Capacidades multilingües más allá del coreano: no disponibles; la model card solo declara `ko`.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Inferencia local en Mac para generación de texto en coreano: el modelo está empaquetado en MLX 4-bit y verificado en M1 Max 64 GB, por lo que es adecuado para desarrolladores que quieran ejecutar un MoE de gran tamaño sin GPU dedicada.
- Prototipado de aplicaciones en coreano en entornos Apple: gracias a la cuantización 4-bit y al formato MLX, se puede integrar en scripts de mlx-lm para pruebas rápidas de generación.
- Investigación sobre cuantización MLX: sirve como ejemplo práctico de conversión de un MoE Qwen4 a 4 bits con group-size 64 y de remapeo de tipo de modelo (`qwen4_moe` a `qwen4_exp`).
- Evaluación comparativa de calidad tras cuantización: permite medir la degradación de un modelo coreano al pasar a 4 bits frente al base en precisión completa.
- Despliegue en estaciones de trabajo Mac para tareas de generación de contenido en coreano con requisitos de memoria contenidos (31,3 GB de pesos).
- Docencia y experimentación con arquitecturas MoE: el modelo permite observar el comportamiento de un MoE de ~55B parámetros totales y ~3B activos en hardware de consumo profesional (Apple Silicon).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio pesa 31,3 GB en 4 bits; se recomienda al menos 48-64 GB de memoria unificada para cargar el modelo con margen para el contexto y el tokenizador.
- Verificado por el autor en un M1 Max con 64 GB de memoria unificada.
- GPU recomendadas: no aplica GPU dedicada; el formato es MLX, orientado a Apple Silicon (series M1, M2, M3, M4). No se ha verificado en CUDA.
- ¿Cabe en GPU de consumo? No en el sentido tradicional (RTX 4090 con 24 GB no es suficiente para 31,3 GB de pesos); sí en Mac con memoria unificada de 64 GB o superior.
- Opciones de despliegue: mlx-lm (rama main, con remapeo `qwen4_moe` a `qwen4_exp`). No se indica soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-KO-Gate-mlx-4bit | 55,5B totales / ~3B activos | no disponible | 4-bit MLX | Apache 2.0 | Hugging Face (0 descargas) |
| pbomaster/Qwen4-35B-A3B-KO-Gate (base) | 55,5B totales / ~3B activos | no disponible | precisión completa | Apache 2.0 | Hugging Face |
| Alternativas MLX de la familia Qwen | no disponible | no disponible | 4-bit MLX | Apache 2.0 | no disponible |

No se dispone de información suficiente para comparar rendimiento con alternativas concretas; los datos de benchmarks y contexto del modelo base no están publicados en la información proporcionada.

## Limitaciones y advertencias

- Información pública muy escasa: sin benchmarks, sin detalles de entrenamiento y sin documentación del ajuste "KO-Gate".
- El modelo solo declara soporte de coreano; el rendimiento en castellano u otros idiomas no está verificado.
- Requiere la rama main de mlx-lm y un remapeo manual del tipo de modelo (`qwen4_moe` a `qwen4_exp`); no funciona con la versión estable sin ese paso.
- La cuantización 4-bit puede degradar la calidad respecto al modelo base en precisión completa; no se han publicado evaluaciones de esa degradación.
- Riesgo de alucinación inherente a los modelos de lenguaje; no hay datos específicos sobre su magnitud en este modelo.
- Sesgos conocidos: no disponibles; el modelo base no documenta evaluación de sesgos.
- Licencia Apache 2.0 permite uso comercial, pero al ser una conversión comunitaria sin garantías del autor original, conviene validar el comportamiento en producción.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validación independiente.
- El tamaño real de parámetros (55,5B) difiere de la nomenclatura "35B", lo que puede confundir en la planificación de recursos.

## Enlaces

- [Hugging Face: cookieshake/Qwen4-35B-A3B-KO-Gate-mlx-4bit](https://huggingface.co/cookieshake/Qwen4-35B-A3B-KO-Gate-mlx-4bit)
- [Modelo base: pbomaster/Qwen4-35B-A3B-KO-Gate](https://huggingface.co/pbomaster/Qwen4-35B-A3B-KO-Gate)
- [mlx-lm (repositorio)](https://github.com/ml-explore/mlx-lm)
- [MLX (repositorio)](https://github.com/ml-explore/mlx)
