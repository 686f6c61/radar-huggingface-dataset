# donedynamics/Qwen4-35B-A3B-MLX-8bit

## Resumen

Qwen4-35B-A3B-MLX-8bit es una conversión cuantizada a 8 bits del modelo Qwen4-35B-A3B, un mixture-of-experts (MoE) de 35.000 millones de parámetros con 3.000 millones activos por token, desarrollado por el equipo Qwen de Alibaba. Esta versión concreta la publica el usuario donedynamics y está optimizada para Apple Silicon mediante la librería MLX, con un tamaño en disco de 59,0 GB y una ventana de contexto de 1.048.576 tokens.

El modelo base emplea una arquitectura híbrida de atención lineal y dispersa, e incorpora innovaciones como hyper-connection mixers que mezclan cuatro flujos residuales y cabezas de predicción multi-token (MTP). Esta conversión MLX permite ejecutar un modelo de escala 35B en hardware Apple con memoria unificada, manteniendo una perplejidad prácticamente idéntica a la del modelo en bf16 (8,92 frente a 8,913).

Es relevante porque demuestra que es posible desplegar modelos MoE grandes en estaciones de trabajo Mac con calidad casi sin pérdida, aunque con la advertencia de que requiere una rama no fusionada de `mlx-lm` para funcionar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida lineal/dispersa y hyper-connection mixers |
| Parametros totales | 55.518.000.128 (55,5B, según safetensors) |
| Parametros activos | 3B por token |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | 8 bits (8,5 bits por peso); existen builds 4-bit, 6-bit y bf16 del mismo autor |
| Idiomas soportados | no disponible (la model card no detalla la lista; las pruebas de sanidad incluyen turco y ruso) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), librería `mlx` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un mixture-of-experts de 35B parámetros con 3B activos por token, construido sobre un transformer con atención híbrida que combina mecanismos lineales y dispersos para sostener un contexto de 1M tokens. Incorpora hyper-connection mixers que fusionan cuatro flujos residuales, una innovación que, según la model card, es especialmente sensible a la cuantización. También incluye cabezas de predicción multi-token (MTP) para decodificación especulativa y tablas de embedding de n-gramas.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card de esta conversión no detalla el proceso de entrenamiento del modelo base. La conversión a 8 bits se realizó con `mlx_lm.convert` usando grupo de tamaño 64, y el autor indica que a 8 bits la cuantización uniforme ya iguala al bf16, por lo que no aplicó recetas especiales (a diferencia del build de 4 bits, que sí requiere mantener los hyper-connection mixers en bf16).

## Capacidades

- Generación de texto conversacional y razonamiento multi-turno.
- Modo de razonamiento (thinking mode) activado por defecto en la plantilla de chat, con etiquetas think; se puede desactivar con `enable_thinking=False`.
- Generación de código (la model card menciona pruebas de sanidad con prompts de código y JSON).
- Aritmética y tareas de instrucciones verificadas en las pruebas de sanidad.
- Capacidad multilingüe parcial: las pruebas de sanidad incluyen turco y ruso, aunque no se publica la lista completa de idiomas.
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque el contexto de 1M tokens lo hace viable.
- Sin capacidades de visión: esta build es solo texto; existe un hermano VL para imágenes.
- Sin cabeza MTP en esta conversión, por lo que no hay decodificación especulativa desde la propia cabeza del modelo.

## Casos de uso

- Asistente de código en local para desarrolladores con Mac: el modelo puede generar y revisar código en un entorno sin conexión, aprovechando los 3B parámetros activos para un rendimiento aceptable (52,3 tok/s en M3 Ultra) y la licencia Apache-2.0 para uso comercial.
- Análisis de documentos largos: con 1.048.576 tokens de contexto, permite resumir o consultar repositorios completos, expedientes o libros sin fragmentación, algo inviable en modelos de contexto corto.
- Atención al cliente automatizada multi-turno: la ventana de contexto permite mantener historiales extensos de conversación y el modo de razonamiento ayuda en consultas complejas; conviene desactivar thinking para respuestas directas de baja latencia.
- Procesamiento de texto multilingüe en estaciones de trabajo: las pruebas de sanidad confirman respuestas en turco y ruso, útil para equipos que trabajan con varios idiomas sin depender de la nube.
- Generación de JSON estructurado y pipelines de datos: la model card verifica salidas JSON, lo que permite integrarlo en flujos de extracción de información y enriquecimiento de datos.
- Prototipado e investigación en Apple Silicon: sirve para experimentar con arquitecturas MoE de escala 35B en hardware de consumo profesional (Mac Studio), sin necesidad de GPUs de datacenter.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse localmente en MLX, los datos no salen del equipo, adecuado para sectores regulados.

## Benchmarks y rendimiento

La model card no publica benchmarks estándar (MMLU, HumanEval, GSM8K). Sí incluye mediciones de rendimiento de inferencia y perplejidad en un Mac Studio con M3 Ultra de 512 GB:

| Build | Tamano | Decode | Decode @16K | Prefill @16K | Memoria pico | Perplejidad |
|---|---|---|---|---|---|---|
| 4bit | 35,7 GB | 61,3 tok/s | 55,2 tok/s | 2608,9 tok/s | 38,3 GB | 8,926 |
| 6bit | 45,2 GB | 53,4 tok/s | 48,4 tok/s | 2485,2 tok/s | 47,8 GB | 8,923 |
| 8bit | 59,0 GB | 52,3 tok/s | 47,7 tok/s | 2606,3 tok/s | 61,6 GB | 8,920 |
| bf16 | 111,1 GB | 47,2 tok/s | 43,0 tok/s | 2605,9 tok/s | 113,6 GB | 8,913 |

La perplejidad de referencia en bf16 es 8,913 ± 0,151, por lo que la diferencia del build de 8 bits (+0,007) es ruido estadístico. Las pruebas de sanidad (aritmética, turco, ruso, código, JSON e instrucciones) dieron 6/6 en todas las builds.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 61,6 GB de pico a 16K de contexto para el build de 8 bits; el tamaño en disco es de 59,0 GB.
- Hardware medido: Mac Studio con Apple M3 Ultra y 512 GB de memoria unificada, macOS 26.5.2, `mlx` 0.32.5.
- No cabe en GPUs de consumo con 24 GB (RTX 4090); requiere Apple Silicon con al menos 64 GB de memoria unificada para el build de 8 bits (el de 4 bits, con 38,3 GB de pico, es más adecuado para equipos de 48-64 GB).
- Opciones de despliegue: exclusivamente `mlx-lm` (librería MLX); no hay soporte para vLLM, llama.cpp, Ollama ni TGI en esta conversión.
- Requiere instalar una rama no fusionada de `mlx-lm` (`qwen4-moe`, PR ml-explore/mlx-lm#2140) y `trust_remote_code` por el tokenizador.
- Rendimiento medido: 52,3 tok/s en decodificación y 2606,3 tok/s de prefill a 16K en M3 Ultra.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MLX-8bit (este) | 55,5B | 3B | 1.048.576 | Apache-2.0 | MLX safetensors 8-bit |
| Qwen4-35B-A3B-MLX-4bit | 55,5B | 3B | 1.048.576 | Apache-2.0 | MLX safetensors 4-bit |
| Qwen4-35B-A3B (base) | 35B (nominal) | 3B | 1.048.576 | Apache-2.0 | safetensors bf16 |
| Qwen4-35B-A3B-MLX-bf16 | 55,5B | 3B | 1.048.576 | Apache-2.0 | MLX safetensors bf16 |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada. La comparativa se limita a las distintas builds del mismo modelo publicadas por el mismo autor.

## Limitaciones y advertencias

- Depende de una rama no fusionada de `mlx-lm`; el comportamiento puede cambiar cuando se fusione el PR, lo que supone un riesgo para producción.
- El tokenizador es código remoto y exige `trust_remote_code`.
- Sin cabeza MTP: no hay decodificación especulativa desde la propia cabeza del modelo, lo que limita optimizaciones de latencia.
- Solo texto: no acepta imágenes; para visión hay que usar el modelo hermano VL.
- El modo de razonamiento está activado por defecto; con `max_tokens` bajo puede devolver solo razonamiento sin respuesta, por lo que conviene pasar `enable_thinking=False` en producción.
- No se publican datos sobre sesgos, riesgo de alucinación ni evaluación de seguridad del modelo base.
- La lista de idiomas soportados no está documentada; las pruebas solo cubren turco y ruso además del inglés.
- La licencia Apache-2.0 permite uso comercial, pero se hereda del modelo base y no se ofrece garantía alguna.
- Las mediciones de rendimiento son ejecuciones únicas en una sola máquina y el propio autor las califica de guía, no de suite de benchmarks.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/donedynamics/Qwen4-35B-A3B-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build 4-bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-MLX-4bit
- Build 6-bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-MLX-6bit
- Build bf16: https://huggingface.co/donedynamics/Qwen4-35B-A3B-MLX-bf16
- PR de soporte en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2140
- Rama de mlx-lm usada: https://github.com/jundot/mlx-lm/tree/qwen4-moe
- Script de conversión: https://github.com/devrim-1283/qwen-mlx-builds/blob/main/scripts/convert_qwen4.py
- Resultados y harness: https://github.com/devrim-1283/qwen-mlx-builds/tree/main/scripts y https://github.com/devrim-1283/qwen-mlx-builds/tree/main/results
