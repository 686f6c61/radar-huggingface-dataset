# 1bit-MONSTER/LFM2.5-2.6B-GGUF

## Resumen

`1bit-MONSTER/LFM2.5-2.6B-GGUF` es un re-host del archivo GGUF cuantizado en Q4_K_M publicado originalmente por Liquid AI para su modelo LFM2.5-2.6B, una arquitectura híbrida de 2.697.198.592 parámetros. El repositorio no realiza ninguna conversión ni cuantización propia: redistribuye los bytes de LiquidAI/LFM2.5-2.6B-GGUF en la revisión `e7caca5d835a3901a8e0d63e94009429bafafdfc` y añade mediciones de rendimiento para el motor 1bit sobre hardware Strix Halo (AMD Ryzen AI Max+ 395 con Radeon 8060S).

Su relevancia es doble. Por un lado, ofrece una ruta de ejecución local en llama.cpp para un modelo híbrido de 2,6B parámetros con licencia LFM Open License v1.0. Por otro, el propio autor advierte de que la cuantización Q4_K_M queda por debajo de su umbral de calidad: mide un 81,7 % de coincidencia top-1 y una KLD media de 0,1389 frente al BF16 de referencia, cuando su criterio para una cuantización publicitada es del 95 %. Para uso con calidad recomienda un Q8_0 o superior del mismo modelo.

El repo ocupa 1,7 GB y contiene un único archivo, `LFM2.5-2.6B-Q4_K_M.gguf`. Las métricas publicadas son pp512 de 2.633 ± 294 tok/s y tg128 de 101 ± 3,8 tok/s en el backend HRX con `llama-bench -p 512 -n 128 -r 3`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida (LFM2, según la model card del autor); detalles de capas no disponibles |
| Parametros totales | 2.697.198.592 (≈2,6B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (único archivo incluido); el autor recomienda Q8_0 o superior para calidad |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (`lfm1.0`); uso no comercial/investigación y comercial por debajo de 10 M USD de ingresos anuales |
| Formato de pesos | GGUF |
| Modelo base | LiquidAI/LFM2.5-2.6B |
| Tamaño del repositorio | 1,7 GB |
| Pipeline | no disponible |
| Etiquetas | gguf, conversational, endpoints_compatible |

## Arquitectura y entrenamiento

La model card identifica el modelo base como una arquitectura híbrida LFM2 de Liquid AI, pero no aporta detalles sobre número de capas, mecanismo de atención, composición del dataset, número de tokens de entrenamiento ni si hubo fases de RLHF o DPO. Tampoco se documenta ninguna innovación técnica concreta más allá de la naturaleza híbrida de la familia LFM2.

Este repositorio no entrena ni modifica el modelo: es un espejo de los bytes GGUF de Liquid AI en la revisión `e7caca5d835a3901a8e0d63e94009429bafafdfc`. La única aportación propia es la evaluación de fidelidad de la cuantización frente al BF16 de referencia (8 × 512 de wikitext-2, CPU, `llama-perplexity --kl-divergence` con un fork en `345dbad3c`) y las mediciones de throughput en Strix Halo.

## Capacidades

- Generación de texto conversacional: el repositorio está etiquetado como `conversational` y el autor indica que el archivo responde correctamente a una pregunta conocida en su comprobación de humo.
- Ejecución local en llama.cpp mediante la ruta GGUF del motor 1bit (`1bit serve -m LFM2.5-2.6B-Q4_K_M.gguf --device hrx`).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible` del Hub).
- Razonamiento, código, matemáticas, visión, tool calling, agentes, modo thinking, audio y capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en equipos Strix Halo: el archivo está medido específicamente en AMD Ryzen AI Max+ 395 (Radeon 8060S) con `--device HRX0 -ngl 99`, con 101 tok/s de generación, lo que lo hace adecuado para asistentes interactivos en ese hardware.
- Servidor de chat de baja latencia en un único equipo: con pp512 de 2.633 tok/s, el prefill de prompts de 512 tokens es rápido, útil para conversaciones multi-turno con contexto moderado.
- Prototipado de aplicaciones conversacionales: el tamaño de 1,7 GB permite distribuir el archivo en imágenes de contenedor o entornos de desarrollo sin infraestructura GPU dedicada.
- Evaluación comparativa de cuantizaciones: el repositorio publica KLD y coincidencia top-1 frente a BF16, por lo que sirve como referencia para decidir entre Q4_K_M y Q8_0 en un pipeline propio.
- Despliegue en entornos con requisitos de licencia acotados: la LFM Open License v1.0 permite uso comercial por debajo de 10 M USD de ingresos anuales, adecuado para pymes y proyectos de investigación.
- Integración en pipelines de CI para pruebas de regresión de calidad: al ser un GGUF único y reproducible por revisión y sha256, se puede fijar la versión y comprobar que las respuestas no degradan tras cambios de motor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos numéricos son de fidelidad de cuantización y de throughput:

| Metrica | Valor | Condiciones |
|---|---|---|
| Coincidencia top-1 vs BF16 | 81,7 % | 8 × 512 wikitext-2, CPU, 2026-12-16 |
| KLD media vs BF16 | 0,1389 | `llama-perplexity --kl-divergence`, fork `345dbad3c` |
| Umbral de calidad del autor | 95 % | No alcanzado por este Q4_K_M |
| pp512 | 2.633 ± 294 tok/s | Strix Halo HRX, `llama-bench -p 512 -n 128 -r 3`, 2026-11-27 |
| tg128 | 101 ± 3,8 tok/s | Mismas condiciones |
| pp512 (Vulkan, retirado) | 3.297 tok/s | 2026-09, backend Vulkan ya eliminado |
| tg128 (Vulkan, retirado) | 107 tok/s | 2026-09, backend Vulkan ya eliminado |

## Requisitos de hardware

- VRAM estimada: el archivo Q4_K_M ocupa aproximadamente 1,7 GB en disco; la memoria necesaria en inferencia depende de la longitud de contexto y del backend, dato no disponible.
- GPU recomendadas: el autor solo documenta AMD Ryzen AI Max+ 395 con Radeon 8060S (Strix Halo) mediante el backend HRX. No hay datos para A100, H100 ni RTX 4090.
- GPU de consumo: por tamaño (≈2,6B en Q4_K_M) es plausible que quepa en GPUs de consumo con 4-8 GB de VRAM, pero no hay mediciones publicadas que lo confirmen.
- Opciones de despliegue: llama.cpp a través del motor 1bit (`1bit serve`), con `--device hrx` y `-ngl 99`. No se documentan vLLM, Ollama ni TGI.
- Latencia y throughput: 2.633 ± 294 tok/s de prefill (pp512) y 101 ± 3,8 tok/s de generación (tg128) en Strix Halo con el backend HRX.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 1bit-MONSTER/LFM2.5-2.6B-GGUF (Q4_K_M) | ≈2,6B | no disponible | pp512 2.633 tok/s, tg128 101 tok/s (Strix Halo HRX); 81,7 % top-1 vs BF16 | LFM Open License v1.0 | GGUF en HF |
| LiquidAI/LFM2.5-2.6B-GGUF (BF16 y otras cuantizaciones) | ≈2,6B | no disponible | Referencia BF16 usada para el cálculo de KLD; sin throughput publicado en esta ficha | LFM Open License v1.0 | GGUF en HF |
| LiquidAI/LFM2.5-2.6B (pesos originales) | ≈2,6B | no disponible | no disponible | LFM Open License v1.0 | HF |

No se dispone de datos suficientes para comparar con alternativas de otros fabricantes de tamaño equivalente.

## Limitaciones y advertencias

- Calidad de cuantización insuficiente según el propio autor: 81,7 % de coincidencia top-1 y KLD media de 0,1389 frente al BF16, por debajo del umbral del 95 % que exige para una cuantización publicitada. Recomienda Q8_0 o superior para uso con calidad.
- Licencia restrictiva: LFM Open License v1.0 solo permite uso comercial por debajo de 10 M USD de ingresos anuales; por encima se necesita una licencia separada de Liquid AI.
- Sin datos de benchmarks de tareas, contexto máximo, idiomas soportados ni composición del entrenamiento; no se puede evaluar su rendimiento en razonamiento, código o matemáticas con la información disponible.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada.
- Las mediciones de throughput provienen de una única ventana en una máquina compartida, con un backend específico (HRX) y un fork de llama.cpp; no son extrapolables a otras GPUs.
- El backend Vulkan que se usó en las mediciones de septiembre de 2026 fue retirado, por lo que esas cifras no son reproducibles con la versión actual del motor.
- El repositorio es un espejo de terceros: la responsabilidad de mantenimiento y actualizaciones recae en el autor del re-host, no en Liquid AI.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/1bit-MONSTER/LFM2.5-2.6B-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-2.6B
- GGUF original de Liquid AI: https://huggingface.co/LiquidAI/LFM2.5-2.6B-GGUF
- Motor 1bit: https://github.com/1bit-MONSTER/engine
- Perfil del autor: https://huggingface.co/1bit-MONSTER
- Licencia: archivo LICENSE en el repositorio
