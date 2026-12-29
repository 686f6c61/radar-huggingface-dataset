# BrianReborn/Qwen4-35B-A3B-UD-v3.5-NVFP4

## Resumen
Qwen4-35B-A3B-UD-v3.5-NVFP4 es una conversion a formato NVFP4 de un checkpoint base de Unsloth Dynamic v3.5 correspondiente al modelo Qwen4-35B-A3B. Lo publica el usuario BrianReborn en Hugging Face bajo licencia Apache 2.0 y su modelo base declarado es `unsloth/Qwen4-35B-A3B-GGUF`. Se trata de una variante cuantizada del modelo original, pensada para reducir el peso en memoria y habilitar su ejecucion en hardware con soporte de precision FP4.

La relevancia de esta ficha es limitada por el estado del repositorio: la propia model card indica que la subida esta en curso y que la conversion no ha finalizado, por lo que el checkpoint completo aun no esta disponible. El repositorio no registra descargas ni likes, carece de pipeline declarado y no especifica idiomas soportados.

Pese a que el nombre sugiere una arquitectura de mezcla de expertos (A3B) y 35B parametros totales, no hay informacion verificada en la model card sobre arquitectura, longitud de contexto, composicion del dataset ni evaluaciones de rendimiento, por lo que esos datos se marcan como no disponibles.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre del modelo sugiere mezcla de expertos con 3B activos, no confirmado en la informacion) |
| Parametros totales | no disponible (el nombre del modelo indica 35B, sin confirmacion en la model card) |
| Parametros activos | no disponible (el sufijo A3B sugiere 3B activos, no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (formato principal); el modelo base de referencia es GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (conversion NVFP4) |

## Arquitectura y entrenamiento
No se ha publicado informacion sobre la arquitectura interna, el proceso de entrenamiento, el numero de tokens utilizados, la composicion del dataset ni el uso de tecnicas de alignamiento como RLHF o DPO. La model card unicamente describe que se trata de una conversion a NVFP4 del checkpoint base `unsloth/Qwen4-35B-A3B-GGUF` en la revision `61e125a455b30ec3f2c024c3dc241c12587fad19`.

La conversion a NVFP4 es una tecnica de cuantizacion de precision de 4 bits orientada a reducir la huella de memoria y aprovechar las unidades de calculo FP4 disponibles en GPUs recientes. No se detallan en la informacion proporcionada los metodos de calibracion, el esquema de cuantizacion por capa ni el impacto medido en calidad respecto al modelo original.

## Capacidades
- Generacion de texto: capacidad esperable por tratarse de un modelo de lenguaje, aunque no se documenta en la model card.
- Razonamiento y codigo: no disponible.
- Matematicas: no disponible.
- Vision: no disponible.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo de razonamiento (etiquetas think): no disponible.

## Casos de uso
- Pruebas de inferencia en precision FP4: el modelo puede utilizarse para evaluar el comportamiento de un checkpoint Qwen4-35B-A3B convertido a NVFP4 en GPUs con soporte de FP4, midiendo latencia y uso de memoria frente a la version en GGUF o en precision completa.
- Despliegue en entornos con VRAM limitada: la cuantizacion a 4 bits reduce la memoria necesaria para cargar un modelo de 35B, facilitando su ejecucion en una sola GPU cuando el checkpoint este completo.
- Integracion en pipelines de generacion de texto: una vez finalizada la conversion, el modelo podria servir como backend de generacion en aplicaciones de chat o resumen, siempre que se validen previamente las capacidades reales del checkpoint.
- Comparativa de calidad de cuantizacion: util como referencia para comparar el impacto de NVFP4 frente a otros esquemas de cuantizacion sobre el mismo modelo base.
- Experimentacion academica: adecuado para investigaciones sobre cuantizacion de modelos MoE y su efecto en el rendimiento.
- Evaluacion de compatibilidad de formatos: permite comprobar el soporte de safetensors NVFP4 en distintas herramientas de inferencia y librerias.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible. En NVFP4 se espera una huella significativamente inferior a la de un modelo de 35B en precision completa, pero no hay mediciones en la model card.
- GPUs recomendadas: no disponible. La precision NVFP4 requiere hardware con soporte nativo de FP4, no confirmado en la informacion.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; no se documentan compatibilidades con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Qwen4-35B-A3B-UD-v3.5-NVFP4 | no disponible (nombre sugiere 35B) | no disponible | Apache 2.0 | Conversion incompleta, 0 descargas |
| unsloth/Qwen4-35B-A3B-GGUF (modelo base) | no disponible | no disponible | no disponible | Checkpoint de referencia citado |
| Otros modelos de la familia Qwen4 | no disponible | no disponible | no disponible | no disponible |

No hay datos de benchmarks ni de rendimiento que permitan una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias
- El repositorio esta incompleto: la model card indica que la subida esta en curso y que la conversion no ha finalizado, por lo que no se debe usar en produccion.
- No hay informacion sobre sesgos del modelo.
- No hay informacion sobre riesgo de alucinacion.
- No se especifican limitaciones de contexto ni idiomas soportados.
- Licencia Apache 2.0: permite uso comercial, pero no se documentan restricciones adicionales del modelo base original.
- El repositorio registra 0 descargas y 0 likes, sin evidencia de validacion por parte de la comunidad.
- No se ha verificado la calidad de la cuantizacion NVFP4 frente al modelo original.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/BrianReborn/Qwen4-35B-A3B-UD-v3.5-NVFP4
- Modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Revision base citada: 61e125a455b30ec3f2c024c3dc241c12587fad19 (repositorio unsloth/Qwen4-35B-A3B-GGUF)
