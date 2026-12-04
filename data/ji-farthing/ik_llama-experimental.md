# ji-farthing/ik_llama-experimental

## Resumen

`ji-farthing/ik_llama-experimental` no es un modelo entrenado, sino un repositorio de archivos GGUF de prueba utilizados para validar tres pull requests del motor de inferencia [ik_llama.cpp](https://github.com/ikawrakow/ik_llama.cpp) (#2918, #2919 y #2967). El autor, ji-farthing, mantiene estos ficheros como archivo reproducible de las mediciones publicadas en dichos PR, de modo que cualquiera pueda verificar los resultados. El repositorio está marcado explícitamente como archivado y no mantenido: no se actualizará y es posible que versiones posteriores de ik_llama.cpp no puedan cargarlos.

Los ficheros incluidos son conversiones a GGUF de checkpoints FP8 y NVFP4 de terceros: `nvidia/Qwen3-8B-FP8`, `Qwen/Qwen3-8B-FP8`, `RedHatAI/Qwen3-30B-A3B-FP8-dynamic`, `Qwen/Qwen3-30B-A3B-FP8`, `liodon-ai/LFM2.5-8B-A1B-FP8` y `thinkingmachines/Inkling-2-Mini`. Por tanto, las capacidades y el comportamiento real dependen del checkpoint de origen correspondiente, no de este repositorio.

Su relevancia es instrumental: sirve como referencia para desarrolladores que trabajan con cuantizaciones FP8 (formatos `F8_E4M3_KS` y `F8_E4M3_B128`) y NVFP4 en ik_llama.cpp, y como punto de comparación de rendimiento entre esquemas de cuantización. No es un modelo para uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Depende del checkpoint de origen (transformer denso en Qwen3-8B; MoE en Qwen3-30B-A3B, LFM2.5-8B-A1B e Inkling-2-Mini); no se especifica en el repositorio |
| Parametros totales | 8.467.856.832 (dato agregado del repo; cada fichero corresponde a un modelo distinto) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (`F8_E4M3_KS`, `F8_E4M3_B128`), NVFP4 (`NVFP4_KS`) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 para los ficheros Qwen3 e Inkling-2-Mini; LFM Open License v1.0 para el fichero LFM2.5 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

Este repositorio no contiene entrenamiento propio ni una arquitectura unificada: agrupa conversiones GGUF de seis checkpoints distintos, cada uno con su propia arquitectura y proceso de entrenamiento. Los ficheros Qwen3-8B corresponden a un transformer denso de 8B; los Qwen3-30B-A3B, LFM2.5-8B-A1B e Inkling-2-Mini son modelos de mezcla de expertos (MoE) según sus nomenclaturas. El trabajo técnico del autor se limita a la conversión y cuantización: los ficheros FP8 emplean los esquemas `F8_E4M3_KS` (block scale tipo KS) o `F8_E4M3_B128` (bloque de 128), y el fichero de Inkling-2-Mini combina expertos en NVFP4 con escala KS en las capas 0-19 y FP8 `F8_E4M3_B128` en las capas 20-23.

No se documentan en la información disponible detalles sobre datos de entrenamiento, número de tokens, RLHF/DPO ni innovaciones de decodificación. La única aportación técnica relevante es la propia cuantización mixta NVFP4/FP8 del fichero de Inkling-2-Mini, que corresponde al PR #2967 de ik_llama.cpp.

## Capacidades

Las capacidades dependen del checkpoint de origen; el repositorio en sí no añade ninguna.

- Generación de texto conversacional: la etiqueta `conversational` figura en el repositorio y los checkpoints Qwen3 soportan diálogo multi-turno.
- Razonamiento y matemáticas: heredado de los checkpoints Qwen3 (modo de razonamiento con etiquetas think en los modelos Qwen3 originales).
- Generación de código: heredado de los checkpoints Qwen3.
- Soporte de tool calling: no confirmado en la información disponible para estos ficheros concretos.
- Capacidades de agente y razonamiento multi-paso: no confirmado en la información disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales: no disponible.

## Casos de uso

- Verificación de mediciones de rendimiento de ik_llama.cpp: usar los ficheros con los SHA-256 documentados para reproducir los benchmarks de los PR #2918, #2919 y #2967 y comprobar la validez de los resultados publicados.
- Evaluación de esquemas de cuantización FP8: comparar `F8_E4M3_KS` frente a `F8_E4M3_B128` sobre el mismo checkpoint (Qwen3-8B y Qwen3-30B-A3B) para medir diferencias de perdigón y velocidad en ik_llama.cpp.
- Pruebas de carga de GGUF en motores de inferencia: validar que una versión concreta de ik_llama.cpp es capaz de cargar y ejecutar ficheros FP8 y NVFP4 mixtos antes de adoptar una release.
- Desarrollo de kernels de cuantización: usar los ficheros como entrada de referencia para implementar o depurar kernels NVFP4/FP8 en otros motores (llama.cpp, vLLM) comparando salidas.
- Validación de pipelines de conversión a GGUF: comprobar que una herramienta de conversión produce ficheros con los mismos SHA-256 o salidas equivalentes.
- Reproducibilidad de investigación: conservar los ficheros exactos sobre los que se publicaron resultados, dado que el repositorio está archivado y no se actualizará.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio solo referencia las mediciones realizadas en los PR #2918, #2919 y #2967 de ik_llama.cpp, sin incluir tablas de resultados.

## Requisitos de hardware

- VRAM estimada: no disponible de forma agregada; depende del fichero. Un modelo denso de 8B en FP8 requiere aproximadamente 8 GB de pesos, y un MoE de 30B en FP8 aproximadamente 30 GB, aunque estas cifras son estimaciones generales no confirmadas en la información proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ik_llama.cpp es el motor de referencia para estos ficheros; otros motores compatibles con GGUF (llama.cpp, Ollama) pueden no soportar los tipos `F8_E4M3_KS`, `F8_E4M3_B128` o `NVFP4_KS`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo comparable con alternativas de la misma categoría; agrupa checkpoints de terceros cuyas comparativas corresponderían a los repositorios originales (Qwen3-8B, Qwen3-30B-A3B, LFM2.5-8B-A1B, Inkling-2-Mini).

## Limitaciones y advertencias

- Repositorio archivado y no mantenido: el autor indica explícitamente que no se recomienda su uso y que versiones posteriores de ik_llama.cpp pueden no cargar los ficheros.
- No es un modelo entrenado: no debe evaluarse como un modelo con identidad propia; sus capacidades son las de los checkpoints de origen.
- Licencias mixtas: los ficheros Qwen3 e Inkling-2-Mini son Apache-2.0, pero el fichero LFM2.5 está bajo LFM Open License v1.0, con posibles restricciones para uso comercial que deben revisarse antes de cualquier despliegue.
- Ficheros eliminados: el 2026-12-02 se retiraron varios ficheros (Qwen3.8-Flash-Next, Qwen3.8-27B e Inkling-2-Mini en IQ4_KS/IQ2_KS); solo permanecen accesibles en la revisión `647d26b` del historial.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; dependen del checkpoint de origen.
- Compatibilidad limitada: los tipos de cuantización empleados no son estándar en todos los motores GGUF, lo que puede impedir su uso fuera de ik_llama.cpp.
- Tamaño del repositorio: 460,5 GB, lo que implica un coste de almacenamiento considerable para descargarlo completo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ji-farthing/ik_llama-experimental
- Motor ik_llama.cpp: https://github.com/ikawrakow/ik_llama.cpp
- PR #2918: https://github.com/ikawrakow/ik_llama.cpp/pull/2918
- PR #2919: https://github.com/ikawrakow/ik_llama.cpp/pull/2919
- PR #2967: https://github.com/ikawrakow/ik_llama.cpp/pull/2967
- Checkpoint de origen nvidia/Qwen3-8B-FP8: https://huggingface.co/nvidia/Qwen3-8B-FP8
- Checkpoint de origen Qwen/Qwen3-8B-FP8: https://huggingface.co/Qwen/Qwen3-8B-FP8
- Checkpoint de origen RedHatAI/Qwen3-30B-A3B-FP8-dynamic: https://huggingface.co/RedHatAI/Qwen3-30B-A3B-FP8-dynamic
- Checkpoint de origen Qwen/Qwen3-30B-A3B-FP8: https://huggingface.co/Qwen/Qwen3-30B-A3B-FP8
- Checkpoint de origen liodon-ai/LFM2.5-8B-A1B-FP8: https://huggingface.co/liodon-ai/LFM2.5-8B-A1B-FP8
- Checkpoint de origen thinkingmachines/Inkling-2-Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio de release Qwen3.8-27B: https://huggingface.co/ji-farthing/Qwen3.8-27B-ik-llama-GGUF
- Repositorio de release Qwen3.8-Flash-Next: https://huggingface.co/ji-farthing/Qwen3.8-Flash-Next-ik-llama-GGUF
- Repositorio de release Inkling-2-Mini: https://huggingface.co/ji-farthing/Inkling-2-Mini-ik-llama-GGUF
- Revisión con los ficheros eliminados: https://huggingface.co/ji-farthing/ik_llama-experimental/tree/647d26b6dd95a09171e4a2816b1b7205432b4ba4
