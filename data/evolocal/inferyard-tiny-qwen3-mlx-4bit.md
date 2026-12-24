# evolocal/inferyard-tiny-qwen3-MLX-4bit

## Resumen

evolocal/inferyard-tiny-qwen3-MLX-4bit es la exportación cuantizada a 4 bits en formato MLX del modelo especialista evolocal/inferyard-tiny-qwen3, una variante diminuta de la arquitectura Qwen3 con 36,71 millones de parámetros. Lo publica el usuario evolocal y está diseñado específicamente para pruebas end-to-end de inferencia en Apple Silicon dentro del proyecto InferYard, no para uso general en producción.

El modelo parte de la arquitectura Qwen3ForCausalLM con 8 capas, hidden_size de 512 y 8 cabezas de atención (2 cabezas KV), y mantiene la ventana de contexto de 8192 tokens del modelo base. La cuantización se ha realizado con mlx_lm en modo affine a 4 bits con group_size 64, resultando en 4,503 bits por peso y un tamaño total de aproximadamente 21,39 MiB (22,43 MB).

Es relevante ahora por su utilidad como fixture reproducible para validar servidores de inferencia (como mlx_server.py de InferYard o omlx) en Mac con chip Apple Silicon: su tamaño mínimo permite ejecutar ciclos completos de carga, generación y verificación sin necesidad de GPU externa. Está verificado con mlx-lm 0.32.2 y omlx 0.8.9. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only) |
| Parametros totales | 36,71 millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (max_position_embeddings) |
| Tipos de cuantizacion | 4 bits, modo affine, group_size 64 (4,503 bits/peso) |
| Idiomas soportados | zh, en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |
| Tamano del repo | ~21,39 MiB (~22,43 MB) |
| Libreria | mlx |
| Revision base | 5f345220ad570d036f727c6fe832b6e45908cd36 |

Detalles adicionales de arquitectura del modelo base: hidden_size=512, intermediate_size=1536, num_hidden_layers=8, num_attention_heads=8, num_key_value_heads=2, rope_theta=1000000.0.

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3ForCausalLM, un transformer decoder-only con atención GQA (8 cabezas de query y 2 de key/value), 8 capas y dimensión oculta de 512. La cuantización se ha aplicado mediante `mlx_lm convert -q --q-bits 4` con configuración affine, group_size 64, resultando en un promedio de 4,503 bits por peso. El modelo base conserva el rope_theta=1000000.0 típico de la familia Qwen3.

No se dispone de información sobre el dataset de entrenamiento, número de tokens, composición de datos, procesos de RLHF o DPO, ni innovaciones técnicas específicas del modelo base en la información proporcionada. El modelo se describe como un "specialist model for InferYard Apple Silicon E2E inference testing", es decir, un artefacto orientado a pruebas de integración más que a capacidades de razonamiento general.

## Capacidades

- Generación de texto básica en chino e inglés, propia de un modelo de 36,71M parámetros.
- Capacidades de razonamiento y código muy limitadas por el tamaño reducido.
- No se indica soporte de tool calling o function calling en la model card.
- No se indica soporte de agentes ni razonamiento multi-paso.
- Multilingüe restringido a zh y en según los tags.
- Capacidad especial: sirve como fixture reproducible para pruebas end-to-end de servidores de inferencia MLX en Apple Silicon (verificado con mlx-lm 0.32.2 e omlx 0.8.9).

## Casos de uso

- Pruebas de integración de servidores MLX: usar el modelo como objetivo de carga y generación para validar que mlx_server.py de InferYard o omlx arrancan correctamente y responden a peticiones en Apple Silicon, gracias a su tamaño de ~22 MB y su prompt de verificación "Reply with the single word OK.".
- CI/CD de pipelines de inferencia en macOS: incluir el modelo en tests automáticos que comprueben que una nueva versión del servidor o del runtime MLX sigue generando salidas correctas, evitando depender de modelos grandes que no caben en runners con memoria limitada.
- Desarrollo de herramientas de cuantización: servir como caso de referencia para validar conversiones de mlx_lm (affine, 4 bits, group_size 64) y comprobar que el bit-per-weight calculado (4,503) coincide con el esperado.
- Benchmarking de latencia en Apple Silicon: medir tiempos de carga y tokens por segundo con un modelo de tamaño fijo para comparar entre chips (M1, M2, M3, M4) sin que el cuello de botella sea la memoria.
- Reproducibilidad de revisiones: fijar la revisión base 5f345220ad570d036f727c6fe832b6e45908cd36 para pruebas que requieran resultados deterministas entre entornos.
- Demos educativas de cuantización: mostrar a desarrolladores el efecto de cuantizar un transformer a 4 bits comparando tamaño, latencia y calidad frente al modelo base sin cuantizar.
- Evaluación de compatibilidad de formatos: comprobar que un cargador de safetensors en formato MLX lee correctamente modelos cuantizados con configuraciones group_size no estándar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 22,43 MB solo para pesos; el pico de memoria en MLX en Apple Silicon dependerá además de buffers de activaciones y del contexto, pero con 8192 tokens y 8 capas el consumo adicional será pequeño.
- GPU recomendadas: el modelo está pensado para Apple Silicon (series M1/M2/M3/M4 con soporte MLX). No se indica compatibilidad con GPU NVIDIA o AMD.
- Cabe en cualquier GPU de consumo e incluso en dispositivos Apple Silicon con poca memoria unificada (8 GB o menos).
- Opciones de despliegue: mlx-lm (verificado con 0.32.2), servidor mlx_server.py de InferYard, omlx (verificado con 0.8.9).
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

No se dispone de modelos comparables documentados en la información proporcionada. El modelo es un artefacto de test interna del proyecto InferYard; no se han encontrado alternativas de la misma categoría (tiny Qwen3 cuantizados MLX 4 bits) con datos públicos para comparar.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| evolocal/inferyard-tiny-qwen3-MLX-4bit | 36,71M (base) | 8192 | Apache 2.0 | Hugging Face, MLX |
| Alternativa comparable | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Tamaño extremadamente reducido (36,71M parámetros): no es adecuado para tareas de razonamiento, código o conversación reales; su calidad de generación será muy limitada.
- Solo soporta chino e inglés según los tags; no se garantiza un buen comportamiento en castellano.
- Riesgo alto de alucinación y de respuestas incoherentes por la escasa capacidad del modelo base.
- Idiomas limitados a zh y en; el uso en otros idiomas no está verificado.
- Licencia Apache 2.0 permisiva para uso comercial, pero el modelo se declara como especialista para E2E testing, no como modelo de producción.
- Verificado únicamente con mlx-lm 0.32.2 e omlx 0.8.9; otras versiones pueden presentar incompatibilidades.
- El conteo de parámetros (36,71M) procede del modelo base sin cuantizar; el modelo cuantizado pesa ~22,43 MB, no se debe inferir VRAM del conteo de parámetros sin verificar.
- No se han publicado benchmarks ni evaluaciones de calidad; no apto para decisiones de selección de modelo más allá de pruebas de infraestructura.

## Enlaces

- Hugging Face: https://huggingface.co/evolocal/inferyard-tiny-qwen3-MLX-4bit
- Modelo base: https://huggingface.co/evolocal/inferyard-tiny-qwen3
- Revision base fijada: 5f345220ad570d036f727c6fe832b6e45908cd36 (en el repositorio del modelo base)
- Repositorio de la libreria MLX: no disponible en la informacion proporcionada
- Paper, blog o demo adicionales: no disponible en la informacion proporcionada
