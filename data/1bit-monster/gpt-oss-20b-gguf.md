# 1bit-MONSTER/gpt-oss-20b-GGUF

## Resumen

`1bit-MONSTER/gpt-oss-20b-GGUF` es un re-hosting sin modificaciones de la cuantización dinámica UD-Q4_K_XL en formato GGUF de Unsloth para el modelo base `openai/gpt-oss-20b`, un transformer MoE de aproximadamente 21.000 millones de parámetros. Lo publica el usuario 1bit-MONSTER con el objetivo de ofrecer un artefacto medido y listo para su motor de inferencia `1bit engine` sobre hardware AMD Strix Halo (Ryzen AI MAX+ 395, GPU Radeon 8060S). El archivo incluido es `gpt-oss-20b-UD-Q4_K_XL.gguf`.

El propio autor advierte de que la cuantización queda por debajo de su umbral de calidad: frente al F16 de referencia de `unsloth/gpt-oss-20b-GGUF`, el Q4_K_XL obtiene un 70,3 % de coincidencia en top-1 y una divergencia KL media de 0,1244, medido con `llama-perplexity --kl-divergence` sobre 8 fragmentos de 512 tokens de wikitext-2 en CPU. Su criterio para una cuantización publicitada es del 95 %, por lo que recomienda usar Q8_0 o superior si se prioriza la calidad.

La relevancia del repositorio es práctica: permite ejecutar un MoE de ~21B en equipos con memoria unificada limitada mediante llama.cpp y el motor de 1bit, con métricas publicadas de rendimiento en Strix Halo (pp512 de 1591 tok/s y tg128 de 66,9 tok/s con backend Vulkan, ya retirado). La licencia Apache 2.0 se hereda del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (según etiquetas del repo y model card; detalles internos no disponibles) |
| Parametros totales | 20.914.757.184 (~20,9B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF UD-Q4_K_XL (Dynamic 2.0 de Unsloth); el autor recomienda Q8_0 o superior para calidad |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada de `openai/gpt-oss-20b`) |
| Formato de pesos | GGUF (`gpt-oss-20b-UD-Q4_K_XL.gguf`) |

## Arquitectura y entrenamiento

El repositorio no aporta detalles propios sobre arquitectura ni entrenamiento: es un espejo de bytes sin cambios de `unsloth/gpt-oss-20b-GGUF` en la revisión `d449b42d93e1c2c7bda5312f5c25c8fb91dfa9b4`. Los metadatos del Hub y la model card lo identifican como un modelo MoE de ~21B parámetros derivado de `openai/gpt-oss-20b`, con etiqueta `conversational` y compatible con endpoints.

La única innovación documentada en este repositorio es el proceso de cuantización Dynamic 2.0 de Unsloth (UD-Q4_K_XL), cuyos efectos se han medido mediante divergencia KL frente al F16 de referencia. No se documentan datos de entrenamiento, número de tokens, composición del dataset ni etapas de RLHF o DPO en la información disponible.

## Capacidades

- Generación de texto conversacional (etiqueta `conversational` en el Hub).
- Razonamiento y modo de pensamiento: el modelo base gpt-oss emplea etiquetas think, aunque este repositorio no detalla su comportamiento tras la cuantización.
- Compatibilidad con endpoints de inferencia (`endpoints_compatible`).
- Ejecución local mediante llama.cpp y el motor `1bit engine` (ruta HRX GPU).
- Capacidades de tool calling, agentes, código, matemáticas o multilingüismo: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en AMD Strix Halo: el repositorio está orientado a ejecutar el modelo en Ryzen AI MAX+ 395 con memoria unificada mediante `1bit serve -m gpt-oss-20b-UD-Q4_K_XL.gguf --device hrx`, aprovechando el formato GGUF de 4 bits para reducir la huella de memoria.
- Experimentación con llama.cpp: al ser un GGUF estándar, puede cargarse con llama.cpp para pruebas de generación conversacional y evaluación de perplejidad con `llama-perplexity`.
- Prototipado de motores de inferencia: sirve como caso de prueba reproducible para validar backends (Vulkan, HRX) con métricas publicadas de pp512 y tg128.
- Evaluación de calidad de cuantizaciones: el repositorio documenta una metodología (coincidencia top-1 y KLD frente a F16) reutilizable para comparar otras cuantizaciones del mismo modelo.
- Despliegue en entornos con memoria restringida: un MoE de ~21B en Q4_K_XL ocupa del orden de 11-12 GB (el repo completo mide 11,9 GB), lo que lo hace viable en equipos con 16 GB de memoria unificada.
- Benchmarking comparativo de cuantizaciones: útil para decidir entre Q4_K_XL (menor tamaño, 70,3 % de coincidencia top-1) y Q8_0 o F16 (mayor calidad, mayor tamaño).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las únicas métricas publicadas son de calidad de cuantización y de rendimiento del motor:

| Metrica | Valor | Contexto |
|---|---|---|
| Coincidencia top-1 vs F16 | 70,3 % | 8 × 512 tokens de wikitext-2, CPU, 2026-12-16 |
| Divergencia KL media vs F16 | 0,1244 | `llama-perplexity --kl-divergence`, fork 345dbad3c |
| Umbral del autor para cuantización publicitada | 95 % | Criterio de 1bit-MONSTER |
| pp512 | 1591 tok/s | Strix Halo, backend Vulkan (retirado), 2026-09 |
| tg128 | 66,9 tok/s | Strix Halo, backend Vulkan (retirado), 2026-09 |

## Requisitos de hardware

- VRAM/memoria estimada: el repo completo ocupa 11,9 GB; un único archivo Q4_K_XL de un modelo de ~21B requiere del orden de 11-12 GB de memoria, más la caché KV.
- GPU recomendadas: no hay recomendaciones oficiales para CUDA; el repositorio está enfocado en AMD Strix Halo (Ryzen AI MAX+ 395 con Radeon 8060S y NPU XDNA 2).
- GPU de consumo: no disponible para tarjetas NVIDIA; en equipos con 16 GB de memoria unificada debería caber el archivo Q4_K_XL, aunque no se documenta.
- Opciones de despliegue: `1bit engine` (ruta HRX GPU), llama.cpp (compatible con el formato GGUF) y cualquier runtime que soporte GGUF.
- Latencia y throughput: pp512 de 1591 tok/s y tg128 de 66,9 tok/s en Strix Halo con Vulkan (backend eliminado; se están re-midiendo las cifras con HRX).

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Licencia | Notas |
|---|---|---|---|---|
| `1bit-MONSTER/gpt-oss-20b-GGUF` | ~20,9B (MoE) | GGUF UD-Q4_K_XL | Apache 2.0 | Re-hosting de Unsloth; 70,3 % top-1 vs F16 |
| `unsloth/gpt-oss-20b-GGUF` | ~20,9B (MoE) | GGUF (incluye F16 y UD-Q4_K_XL) | Apache 2.0 | Origen de los bytes; referencia F16 para KLD |
| `openai/gpt-oss-20b` | ~20,9B (MoE) | Pesos originales (no GGUF) | Apache 2.0 | Modelo base de OpenAI |

No se dispone de datos sobre modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Calidad de cuantización insuficiente según el propio autor: 70,3 % de coincidencia top-1 y KLD de 0,1244 frente al F16, muy por debajo del umbral del 95 %.
- Para uso en producción donde la calidad importe, el autor recomienda Q8_0 o superior del mismo modelo.
- Ventana de contexto y parámetros activos no documentados en este repositorio: no deben asumirse valores.
- Las métricas de rendimiento publicadas corresponden a un backend Vulkan que ya no existe en el motor; las cifras con HRX están pendientes de re-medición.
- Riesgo de alucinación y sesgos del modelo base: no documentados en esta model card.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `openai/gpt-oss-20b` y del repositorio de cuantización de Unsloth.
- El repositorio no ha sido cuantizado ni convertido por 1bit-MONSTER; cualquier incidencia del archivo proviene del proceso de Unsloth.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/gpt-oss-20b-GGUF
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Cuantización original: https://huggingface.co/unsloth/gpt-oss-20b-GGUF
- Motor 1bit: https://github.com/1bit-MONSTER/engine
- Guía de Strix Halo: https://1bit.gg/strix-halo.html
- Modelos medidos: https://1bit.gg/models.html
- Metodología de medición: https://1bit.gg/bench.html
- Notas semanales del laboratorio: https://huggingface.co/spaces/1bit-MONSTER/weekly-milestones
