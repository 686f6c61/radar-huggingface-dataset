# 1bit-MONSTER/phi-2-GGUF

## Resumen

`1bit-MONSTER/phi-2-GGUF` es un repositorio espejo que redistribuye el archivo `phi-2.Q4_K_M.gguf` de TheBloke, una cuantizacion de 4 bits del modelo Phi-2 de Microsoft. El autor no ha cuantizado ni convertido los pesos: republica los bytes originales de TheBloke en una revision concreta y anade mediciones de rendimiento para su propio motor de inferencia (1bit engine) sobre hardware Strix Halo. El modelo subyacente, Phi-2, es un transformer decoder-only de 2.780 millones de parametros entrenado por Microsoft Research sobre un corpus de texto y codigo de calidad filtrada, con una ventana de contexto de 2048 tokens.

La relevancia de este repositorio es practica: ofrece un artefacto GGUF listo para usar con llama.cpp y otros motores compatibles, con un tamano de descarga de aproximadamente 1,8 GB. Sin embargo, el propio autor advierte que la calidad de esta cuantizacion Q4_K_M queda por debajo de su umbral interno: mide un 89,9 % de coincidencia en top-1 (KLD medio de 0,0383) frente al BF16 del modelo original, cuando su criterio para una cuantizacion publicitada es del 95 %. Para uso en produccion recomienda un GGUF Q8_0 o superior del mismo modelo.

Se trata, por tanto, de un artefacto de conveniencia para pruebas rapidas en hardware modesto, no de una cuantizacion de referencia. El modelo base Phi-2 es pequeno (2.780 millones de parametros) y su licencia MIT permite uso comercial sin restricciones, lo que lo hace atractivo para experimentacion y prototipado local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Phi-2 de Microsoft) |
| Parametros totales | 2.779.683.840 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (Phi-2) |
| Tipos de cuantizacion | Q4_K_M (unico archivo incluido); el autor recomienda Q8_0 o superior para calidad |
| Idiomas soportados | no disponible (Phi-2 se entreno principalmente en ingles) |
| Licencia | MIT |
| Formato de pesos | GGUF (`phi-2.Q4_K_M.gguf`) |

## Arquitectura y entrenamiento

El modelo base Phi-2 es un transformer decoder-only de 2.780 millones de parametros desarrollado por Microsoft Research. Se entreno sobre un corpus de texto y codigo de "calidad de libro de texto" filtrado, combinado con datos sinteticos generados por modelos mayores, una estrategia que Microsoft ya empleo en Phi-1 y Phi-1.5. La ventana de contexto es de 2048 tokens.

Este repositorio no aporta informacion adicional sobre el entrenamiento del modelo base: no documenta numero de tokens, composicion exacta del dataset ni si hubo fases de RLHF o DPO. La model card se limita a la redistribucion del GGUF y a las mediciones del motor 1bit. La cuantizacion Q4_K_M fue realizada por TheBloke; el autor de este repositorio declara explicitamente que no ha modificado los bytes.

## Capacidades

- Generacion de texto en ingles (idioma principal del entrenamiento).
- Razonamiento basico y respuesta a preguntas de sentido comun.
- Generacion de codigo y explicacion de fragmentos de codigo.
- Matematicas de nivel escolar y problemas aritmeticos simples.
- Inferencia local en CPU mediante llama.cpp y motores compatibles con GGUF.
- No se documenta soporte de tool calling ni function calling en la informacion disponible.
- No se documenta soporte de agentes ni razonamiento multi-paso en la informacion disponible.
- No dispone de vision, audio ni modo thinking.

## Casos de uso

- Prototipado local en portatiles: el archivo Q4_K_M ocupa aproximadamente 1,8 GB y cabe en equipos con 8 GB de RAM, lo que permite probar un modelo de 2.780 millones de parametros sin GPU dedicada. Adecuado para validar pipelines antes de pasar a un modelo mayor.
- Generacion de codigo asistida en entornos con recursos limitados: Phi-2 puede completar funciones y explicar fragmentos, y el GGUF se integra con editores que hablan con llama.cpp.
- Educacion y demostraciones: su tamano reducido y su licencia MIT permiten incluirlo en talleres y cursos sobre cuantizacion e inferencia local sin coste de licencia.
- Clasificacion y extraccion de texto en ingles: tareas de etiquetado, resumen corto o reescritura sobre documentos de hasta 2048 tokens, ejecutadas en CPU.
- Pruebas de integracion con el motor 1bit: el repositorio incluye comandos y mediciones para validar el backend CPU frente al backend HRX GPU, util para quien desarrolle sobre ese motor.
- Benchmarking de cuantizaciones: sirve como caso de estudio de como una Q4_K_M puede degradar la calidad (89,9 % de coincidencia top-1) frente al BF16, util para calibrar criterios de seleccion de cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks del modelo (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor solo reporta metricas de fidelidad de la cuantizacion y de velocidad del motor:

| Metrica | Valor | Contexto |
|---|---|---|
| Coincidencia top-1 vs BF16 | 89,9 % | 16 x 512 wikitext-2, CPU, 2026-11-29 |
| KLD medio vs BF16 | 0,0383 | Misma evaluacion |
| Umbral de calidad del autor | 95 % | Criterio interno para cuantizaciones publicitadas |
| pp512 (prefill) | 3210 tok/s | Strix Halo, backend Vulkan, 2026-09 (backend retirado) |
| tg128 (generacion) | 91,3 tok/s | Strix Halo, backend Vulkan, 2026-09 (backend retirado) |

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 1,8 GB para el archivo Q4_K_M; con overhead del motor, unos 2-2,5 GB.
- Cabe en cualquier GPU de consumo con 4 GB o mas (GTX 1650, RTX 3050, RTX 4060) y en CPU con 8 GB de RAM.
- GPU de datacenter (A100, H100) no necesarias; el modelo es demasiado pequeno para aprovecharlas.
- Despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF. El autor documenta el comando `1bit serve -m phi-2.Q4_K_M.gguf --device hrx` para su motor.
- Advertencia del autor: en 1bit OS v2026.49-rc1 el backend HRX GPU produce texto incorrecto sin error; usar `--device cpu` hasta que se corrija el issue #3580.
- Throughput medido: 91,3 tok/s de generacion y 3210 tok/s de prefill en Strix Halo con Vulkan (backend ya retirado; las cifras HRX estan pendientes de remedicion).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| phi-2-GGUF (este repo) | 2,78 B | 2048 | MIT | GGUF Q4_K_M | Calidad de cuantizacion por debajo del umbral del autor (89,9 %) |
| TheBloke/phi-2-GGUF | 2,78 B | 2048 | MIT | GGUF (multiples quants) | Fuente original de estos bytes; ofrece Q8_0 y otras variantes |
| microsoft/phi-2 | 2,78 B | 2048 | MIT | safetensors (BF16) | Referencia de calidad; requiere mas memoria |
| Qwen2.5-3B | 3,09 B | 32 768 | Apache 2.0 | safetensors, GGUF | Contexto mucho mayor y soporte multilingue; no disponible en este repo |

## Limitaciones y advertencias

- Calidad de cuantizacion insuficiente segun el propio autor: 89,9 % de coincidencia top-1 frente al BF16, por debajo de su umbral del 95 %. Para produccion recomienda Q8_0 o superior.
- Riesgo de alucinacion: Phi-2 es un modelo pequeno entrenado con datos sinteticos; puede inventar hechos, citas y APIs de codigo.
- Contexto limitado a 2048 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Idioma: el modelo base esta entrenado principalmente en ingles; el rendimiento en castellano no esta documentado y previsiblemente sera bajo.
- Sin soporte documentado de tool calling, agentes ni modo thinking.
- Bug conocido del motor: en 1bit OS v2026.49-rc1 el backend HRX GPU genera texto incorrecto sin emitir error; usar CPU.
- Las mediciones de velocidad corresponden a un backend Vulkan ya retirado del motor; no son representativas del estado actual.
- Licencia MIT heredada del modelo base, sin restricciones de uso comercial, pero el autor no ofrece garantias sobre el artefacto redistribuido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/phi-2-GGUF
- Modelo base: https://huggingface.co/microsoft/phi-2
- Cuantizacion original: https://huggingface.co/TheBloke/phi-2-GGUF
- Motor 1bit: https://github.com/1bit-MONSTER/engine
- Issue del backend HRX: https://github.com/1bit-MONSTER/engine/issues/3580
- Familia de modelos del autor: https://huggingface.co/1bit-MONSTER#families
