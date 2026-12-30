# goodmai/Qwen3.5-4B-MXFP6-E2M3-MLX

## Resumen

goodmai/Qwen3.5-4B-MXFP6-E2M3-MLX es una cuantizacion en formato MXFP6-E2M3 (OCP Microscaling de 6 bits, con group_size=32 y escalas E8M0) del modelo Qwen3.5-4B, generada por el usuario goodmai mediante la herramienta basalt. El artefacto esta pensado para ejecutarse en Apple Silicon a traves de MLX y kernels Metal nativos, y se obtiene recuantizando desde mlx-community/Qwen3.5-4B-4bit (linea base Apache-2.0).

El modelo conserva los 3.685.986.816 parametros del Qwen3.5-4B original y ocupa 4.35 GB en disco, lo que lo situa en el rango de modelos de ~4B aptos para equipos de consumo con memoria unificada. Su relevancia radica en que demuestra un pipeline de cuantizacion microscaling de 6 bits con verificacion (Gate C) y kernels Metal sin fallbacks, con metricas medidas en un Apple M4 Pro de 24 GB.

La ficha se basa exclusivamente en los metadatos del Hub y en la model card del autor; no hay informacion publicada sobre composicion del dataset, idiomas ni resultados de benchmarks estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 con 24 capas recurrentes (estado recurrente); detalles completos no disponibles |
| Parametros totales | 3.685.986.816 (~3,69 B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MXFP6-E2M3 (OCP Microscaling 6 bits, group_size=32, escalas E8M0) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria MLX); repo de 4.3 GB, artefacto principal de 4.35 GB |

## Arquitectura y entrenamiento

El modelo base es Qwen3.5-4B, una arquitectura transformer de la familia Qwen3.5 que, segun la telemetria del autor, incorpora 24 capas recurrentes con estado recurrente (denominado "Qwen3.5 Recurrent State Health"). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada.

La innovacion tecnica de esta publicacion es la cuantizacion microscaling MXFP6-E2M3: bloques de 32 elementos con escalas compartidas E8M0 y mantisa/exponente E2M3 de 6 bits. El autor reporta verificacion con basalt (commit 692556b8124c), uso del kernel Metal nativo basalt_mxfp6_gemv con 48.360 invocaciones y 0 fallbacks, offsets de 64 bits y comprobacion de salud del estado recurrente (0 capas no finitas, 0 saturadas). La conversion se realizo con el comando `basalt models convert mlx-community/Qwen3.5-4B-4bit --to mxfp6:e2m3`.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation) en espanol e ingles, segun los prompts de prueba reportados; cobertura de idiomas no documentada.
- Razonamiento con modo de pensamiento: en el smoke test `is_prime` el modelo genero 39 tokens de pensamiento antes de alcanzar el limite de 160 tokens, lo que indica uso de etiquetas think.
- Respuesta factual: el prompt "What is the capital of France?" produjo exactamente "The capital of France is Paris.".
- Generacion de codigo: capacidad observada parcialmente; el smoke test de codigo se trunco antes de cerrar el bloque de codigo, por lo que no se acredita una finalizacion completa ni un pase de AST.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Vision y audio: no disponible.
- Ejecucion en Apple Silicon mediante MLX y el runtime basalt con API REST (`basalt serve --rest --model`).

## Casos de uso

- Asistente conversacional local en Mac: el modelo cabe en 4.57 GB de memoria GPU en un M4 Pro de 24 GB, lo que permite mantener un chatbot en memoria junto al sistema operativo sin servidor externo.
- Prototipado de aplicaciones de texto en escritorio: mediante `basalt serve --rest`, se expone una API REST local para integrar generacion de texto en herramientas de escritorio o scripts en macOS.
- Evaluacion de cuantizacion en 6 bits: util como referencia para comparar calidad (perplejidad 1.32, entropia media 0.73 nats en ModelProbe) frente a cuantizaciones de 4 bits como mlx-community/Qwen3.5-4B-4bit.
- Generacion de respuestas factuales de baja latencia: con un TTFT p50 de 0.573 s y 27,94 tok/s de decodificacion en M4 Pro, es adecuado para tareas interactivas de respuesta corta.
- Procesamiento de lotes de prompts en local: el prefill medido de 44,95 tok/s permite ejecutar tareas de clasificacion o resumen de textos cortos en un equipo de sobremesa Apple.
- Base para investigacion sobre kernels Metal y formatos microscaling: el repositorio documenta el kernel basalt_mxfp6_gemv y las metricas de ancho de banda (105,34 GB/s, 38,6% del pico de 273 GB/s), util para estudiar cuellos de botella de compute en M4 Pro.
- Inferencia offline en entornos sin GPU dedicada: al depender solo de Apple Silicon y MLX, sirve para despliegues en portatiles o Mac mini sin acceso a CUDA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card incluye telemetria de ejecucion en Apple M4 Pro 24 GB (build Release):

| Metrica | Valor medido |
|---|---|
| Formato objetivo | mxfp6:e2m3 |
| Tamano del artefacto | 4.35 GB |
| Throughput de decodificacion | 27.94 tok/s |
| Throughput de prefill | 44.95 tok/s |
| TTFT (p50) | 0.573 s |
| Ancho de banda alcanzado | 105.34 GB/s (38.6% de 273 GB/s pico) |
| Memoria GPU pico | 4.57 GB |
| Kernels Metal nativos | basalt_mxfp6_gemv (48,360 hits, 0 fallbacks) |
| Salud de estado recurrente | 24 capas recurrentes (0 no finitas, 0 saturadas) |
| ModelProbe | perplejidad 1.32, entropia media 0.73 nats, pase en 3.90 s |
| Smoke test factual | exacto: "The capital of France is Paris." |
| Smoke test de codigo (`is_prime`) | truncado a 160 tokens (39 tokens de pensamiento, budget_truncation_rate=1.0) |

## Requisitos de hardware

- Memoria GPU pico medida: 4.57 GB en Apple M4 Pro 24 GB con el runtime basalt.
- Tamano en disco del artefacto: 4.35 GB; repositorio completo 4.3 GB.
- Plataforma objetivo: Apple Silicon (MLX y kernels Metal nativos basalt_mxfp6_gemv). No hay soporte documentado para CUDA, ROCm ni CPU generica.
- Equipos recomendados: Apple M4 Pro de 24 GB (verificado); otros chips Apple Silicon con al menos ~8 GB de memoria unificada, estimacion no verificada.
- GPU de consumo NVIDIA (RTX 4090, etc.): no aplicable segun la informacion disponible, al ser un artefacto MLX/Metal.
- Opciones de despliegue: basalt (`basalt serve --rest --model goodmai/Qwen3.5-4B-MXFP6-E2M3-MLX`) y, por herencia de libreria, MLX. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0.573 s de TTFT p50, 27.94 tok/s de decodificacion y 44.95 tok/s de prefill en M4 Pro 24 GB; el autor indica que el cuello de botella actual es de computo (38.6% de ancho de banda) por el desempaquetado fusionado E2M3.
- Tiempo de arranque con ModelProbe: 3.90 s (se puede omitir con `--no-model-probe`).

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| goodmai/Qwen3.5-4B-MXFP6-E2M3-MLX | ~3,69 B | MXFP6-E2M3 (6 bits) | 4.35 GB | No disponible | Apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| mlx-community/Qwen3.5-4B-4bit (modelo base) | ~3,69 B | 4 bits | No disponible | No disponible | Apache-2.0 | Hugging Face |
| Qwen3.5-4B (original) | ~3,69 B | BF16/FP16 | No disponible | No disponible | Apache-2.0 | No disponible en la informacion proporcionada |
| Otras cuantizaciones de Qwen3.5-4B | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Recuantizacion derivada: el modelo parte de una cuantizacion de 4 bits (mlx-community/Qwen3.5-4B-4bit), por lo que la perdida de precision se acumula respecto al original.
- El smoke test de generacion de codigo se trunco al alcanzar el limite de 160 tokens (39 tokens de pensamiento); no hay evidencia de finalizacion correcta de codigo ni de pase de AST.
- Solo funciona en Apple Silicon con MLX y kernels Metal de basalt; no hay soporte documentado para CUDA ni para entornos de servidor convencionales.
- El rendimiento actual esta limitado por computo (38.6% de ancho de banda alcanzado), no por memoria, debido al desempaquetado E2M3 fusionado.
- Uso de etiquetas think: puede consumir presupuesto de generacion antes de producir la respuesta final, como se observo en la prueba de codigo.
- No hay informacion sobre idiomas soportados, sesgos, riesgo de alucinacion ni evaluacion de seguridad; la perplejidad y entropia de ModelProbe son metricas de salud del modelo, no evaluaciones de calidad.
- Licencia Apache-2.0 permite uso comercial, pero no hay informacion sobre restricciones adicionales del modelo base Qwen3.5.
- Publicacion muy reciente (creada el 2026-12-29) con 0 descargas y 0 likes; no existe validacion comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/goodmai/Qwen3.5-4B-MXFP6-E2M3-MLX
- Modelo base: https://huggingface.co/mlx-community/Qwen3.5-4B-4bit
- Repositorio basalt: https://github.com/goodmai/basalt
