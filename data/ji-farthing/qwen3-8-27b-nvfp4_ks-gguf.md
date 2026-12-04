# ji-farthing/Qwen3.8-27B-NVFP4_KS-GGUF

## Resumen

Qwen3.8-27B-NVFP4_KS-GGUF es un repositorio de artefactos de cuantizacion publicados por el usuario ji-farthing, no un modelo entrenado de forma independiente. Contiene ficheros GGUF generados a partir de checkpoints FP8 de terceros (Qwen3-8B, Qwen3-30B-A3B y LFM2.5-8B-A1B, entre otros) con el objetivo de servir como entradas de prueba reproducibles para tres pull requests del proyecto ik_llama.cpp. El propio autor lo marca explicitamente como archivado y no recomendado para uso productivo.

El repositorio es relevante por su valor como referencia tecnica para quien trabaje con formatos de cuantizacion F8_E4M3_KS, F8_E4M3_B128 y NVFP4_KS en ik_llama.cpp, y por documentar los hashes sha256 de cada fichero. No obstante, su denominacion resulta enganosa: el nombre "Qwen3.8-27B" no corresponde a ningun checkpoint base real, y los parametros declarados en safetensors (8.467.856.832) corresponden a un modelo de aproximadamente 8B, no a 27B.

La licencia global del repositorio es Apache-2.0, pero cada fichero hereda la licencia de su checkpoint de origen, de modo que los derivados de LFM2.5-8B-A1B quedan bajo LFM Open License v1.0. Para uso real el autor redirige a repositorios de release separados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de cuantizaciones de modelos base diversos) |
| Parametros totales | 8.467.856.832 (dato declarado en safetensors del repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F8_E4M3_KS, F8_E4M3_B128, NVFP4_KS (expertos), F8_E4M3_B128 en capas finales, Q8_0 en conversiones antiguas |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (global); LFM Open License v1.0 para el fichero derivado de LFM2.5 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se trata de un modelo entrenado, sino de un archivo de conversiones. Los ficheros incluidos son cuantizaciones GGUF de checkpoints FP8 ya publicados: nvidia/Qwen3-8B-FP8, Qwen/Qwen3-8B-FP8, RedHatAI/Qwen3-30B-A3B-FP8-dynamic, Qwen/Qwen3-30B-A3B-FP8 y liodon-ai/LFM2.5-8B-A1B-FP8. El fichero de Inkling-2-Mini combina NVFP4_KS en los expertos de las capas 0-19 con F8_E4M3_B128 en las capas 20-23, una mezcla pensada para evaluar el soporte de cuantizacion mixta en ik_llama.cpp.

La innovacion tecnica del repositorio no reside en el entrenamiento, sino en los formatos de cuantizacion: F8_E4M3_KS (block scaling tipo KS), F8_E4M3_B128 (bloques de 128) y NVFP4_KS, que son variantes soportadas por ik_llama.cpp y objeto de los PR #2918, #2919 y #2967. Los ficheros se conservan unicamente para poder verificar las mediciones publicadas en esos PR.

## Capacidades

- Generacion de texto conversacional (heredada de los modelos base Qwen3 y LFM2.5).
- Razonamiento y codigo en la medida en que lo soporten los checkpoints de origen (Qwen3-8B y Qwen3-30B-A3B).
- Soporte de tool calling y function calling segun el modelo base subyacente; no verificado en este repositorio.
- Capacidades de agente y razonamiento multi-paso segun el checkpoint de origen.
- Capacidades multilingues no documentadas en este repositorio.
- No se documentan modos de pensamiento, vision ni audio en esta ficha de artefactos.

## Casos de uso

- Verificacion de resultados de los PR de ik_llama.cpp: los ficheros permiten reproducir las mediciones de #2918, #2919 y #2967 con hashes sha256 conocidos.
- Pruebas de compatibilidad de cuantizacion F8_E4M3_KS frente a F8_E4M3_B128: comparar ambos ficheros del mismo checkpoint Qwen3-8B para medir diferencias de calidad y velocidad.
- Evaluacion de cuantizacion mixta NVFP4_KS + F8_E4M3_B128: el fichero de Inkling-2-Mini sirve para validar el soporte de capas con precision distinta en ik_llama.cpp.
- Depuracion de cargadores GGUF: util para comprobar si una build de ik_llama.cpp carga correctamente formatos F8 y NVFP4.
- Referencia de hashes para integridad de artefactos: los sha256 publicados permiten verificar descargas en pipelines de CI.
- Estudio de la deriva de nombres en repositorios de cuantizacion: caso practico de por que conviene fijar revisiones y no confiar en el nombre del repo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma fiable; el tamano del repo es de 460,5 GB en total, aunque cada fichero individual es mucho menor (los derivados de Qwen3-8B rondan los 8-9 GB en FP8 y los de Qwen3-30B-A3B en torno a 30 GB).
- GPU recomendadas: no disponible; para los derivados de 8B cabe en GPUs consumer con 12-16 GB, para los de 30B-A3B se requiere al menos 24-32 GB.
- Cabe en GPU consumer: probablemente si para los ficheros de 8B; los de 30B-A3B requieren GPUs de gama alta o workstation.
- Opciones de despliegue: ik_llama.cpp es el runtime de referencia; llama.cpp estandar puede no cargar los formatos KS y NVFP4.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| Qwen3.8-27B-NVFP4_KS-GGUF (este repo) | 8,47B declarados | no disponible | GGUF (F8/NVFP4) | Apache-2.0 / LFM v1.0 | Archivado |
| ji-farthing/Qwen3.8-27B-ik-llama-GGUF | no disponible | no disponible | GGUF | Apache-2.0 | Release recomendado |
| ji-farthing/Inkling-2-Mini-ik-llama-GGUF | no disponible | no disponible | GGUF | Apache-2.0 | Release recomendado |
| Qwen/Qwen3-8B-FP8 (origen) | 8B | no disponible | safetensors FP8 | Apache-2.0 | Activo |

## Limitaciones y advertencias

- Repositorio archivado: el autor indica que no se mantiene y no se recomienda su uso.
- Builds posteriores de ik_llama.cpp pueden no cargar estos ficheros.
- El nombre "Qwen3.8-27B" no corresponde a un checkpoint real de 27B; los parametros declarados son 8,47B.
- El repositorio mezcla checkpoints de origenes distintos con licencias distintas (Apache-2.0 y LFM Open License v1.0); verificar la licencia de cada fichero antes de uso comercial.
- Algunos ficheros fueron eliminados el 2026-12-02 y solo permanecen en el historial de revisiones; las rutas actuales apuntan a otros repositorios.
- Riesgo de alucinacion y sesgos: no evaluables en este repositorio; dependen del modelo base.
- Idiomas soportados no documentados.
- No usar como sustituto de los repositorios de release para despliegues en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ji-farthing/Qwen3.8-27B-NVFP4_KS-GGUF
- Release recomendado Qwen3.8-27B: https://huggingface.co/ji-farthing/Qwen3.8-27B-ik-llama-GGUF
- Release recomendado Qwen3.8-Flash-Next: https://huggingface.co/ji-farthing/Qwen3.8-Flash-Next-ik-llama-GGUF
- Release recomendado Inkling-2-Mini: https://huggingface.co/ji-farthing/Inkling-2-Mini-ik-llama-GGUF
- Repositorio ik_llama.cpp: https://github.com/ikawrakow/ik_llama.cpp
- PR #2918: https://github.com/ikawrakow/ik_llama.cpp/pull/2918
- PR #2919: https://github.com/ikawrakow/ik_llama.cpp/pull/2919
- PR #2967: https://github.com/ikawrakow/ik_llama.cpp/pull/2967
- Checkpoint nvidia/Qwen3-8B-FP8: https://huggingface.co/nvidia/Qwen3-8B-FP8
- Checkpoint Qwen/Qwen3-8B-FP8: https://huggingface.co/Qwen/Qwen3-8B-FP8
- Checkpoint RedHatAI/Qwen3-30B-A3B-FP8-dynamic: https://huggingface.co/RedHatAI/Qwen3-30B-A3B-FP8-dynamic
- Checkpoint Qwen/Qwen3-30B-A3B-FP8: https://huggingface.co/Qwen/Qwen3-30B-A3B-FP8
- Checkpoint liodon-ai/LFM2.5-8B-A1B-FP8: https://huggingface.co/liodon-ai/LFM2.5-8B-A1B-FP8
- Checkpoint thinkingmachines/Inkling-2-Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
