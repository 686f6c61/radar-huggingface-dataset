# beileng/rewrite4-medium-q8_0

## Resumen

rewrite4-medium-q8_0 es la versión cuantizada en GGUF Q8_0 del modelo rewrite4-medium, un ajuste fino de Qwen3.8-27B desarrollado por el usuario beileng y orientado específicamente a la reescritura de novelas web chinas. El modelo forma parte de la cuarta generación de la familia rewrite, cuyo objetivo declarado es explorar los límites prácticos de los modelos locales en tareas de escritura, con un enfoque particular en la eliminación del llamado "sabor a IA" y en la preservación de la voz del autor original.

La arquitectura subyacente es un transformer denso de 27B parámetros heredado de Qwen3.8-27B, sobre el que se ha realizado un ajuste fino con un pipeline de datos propio (denominado v15) y un esquema de puntuación JEV mediante un modelo auxiliar jevnovel3 de 0.8B que etiqueta cada frase antes de la reescritura. El modelo incorpora decodificación especulativa MTP (multi-token prediction) reentrenada, lo que acelera la inferencia en backends compatibles como llama.cpp y vLLM.

Esta variante Q8_0 pesa 29,0 GB y está pensada para despliegues locales con 32 GB o más de VRAM, o con suficiente memoria del sistema. La licencia es Apache 2.0, el idioma soportado es exclusivamente el chino (zh) y el contexto de entrenamiento apunta a 10.240 tokens de salida, con soporte de 16.384 tokens de ventana en la configuración de ejemplo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3.8-27B) |
| Parámetros totales | 27B (modelo base) |
| Parámetros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 16.384 tokens en la configuración de ejemplo; entrenamiento con salidas de hasta 10.240 tokens |
| Tipos de cuantización | Q8_0 (este repositorio); la familia incluye BF16, FP8, NVFP4, IQ4_XS, Q4_K_M, Q3_K_M, IQ3_XS |
| Idiomas soportados | chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3.8-27B, un transformer denso de 27B parámetros, y se ajusta mediante un pipeline de datos propio denominado v15, derivado de una versión anterior v14 descrita por el autor como "bastante primitiva" en cobertura. El proceso de reescritura se plantea como una tarea de dos etapas: primero un modelo auxiliar jevnovel3 de 0.8B puntúa cada frase del texto original y la marca con etiquetas de puntuación; después, el texto marcado se concatena con el archivo INSTRUCTION.txt específico de rewrite4 y se introduce en el modelo, que genera un razonamiento de reescritura seguido del texto final.

Una innovación técnica destacable es la incorporación de MTP (multi-token prediction) reentrenado como mecanismo de decodificación especulativa integrado en los pesos principales, con un valor k=2 recomendado. El autor señala que esta MTP interna rinde mejor que el modelo borrador externo DFlash2 en escenarios de concurrencia alta. También se menciona una calibración con un conjunto de cuatro dominios (v15) para las cuantizaciones, aunque no se detallan el número exacto de tokens de entrenamiento ni la composición completa del dataset más allá de su orientación a novela web china y a la preservación de formato.

## Capacidades

- Reescritura de texto narrativo en chino con preservación de la voz y el estilo del autor original.
- Eliminación de "sabor a IA" mediante un esquema de puntuación JEV que mide la divergencia respecto al original.
- Modo de razonamiento extenso (cadena de pensamiento) con salidas que el autor cifra habitualmente entre 6.000 y 10.000 caracteres, seguido del texto reescrito.
- Preservación de formato de front-end (etiquetas, marcado y estructura del texto de entrada).
- Mantenimiento de coherencia de registro y de personajes a lo largo de textos largos de 2.500 a 3.000 caracteres.
- Capacidad NSFW declarada explícitamente por el autor, orientada a contenido adulto en el dominio de la novela web.
- Soporte de decodificación especulativa MTP para acelerar la generación en llama.cpp y vLLM.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio.

## Casos de uso

- Reescritura de capítulos de novela web: el modelo recibe un capítulo marcado con puntuaciones JEV y devuelve una versión reescrita que conserva la trama y los personajes, adecuado por su entrenamiento específico en este dominio y su ventana de 16.384 tokens.
- Despersonalización de estilo IA en textos generados: útil para autores que parten de borradores producidos por otros modelos y necesitan un registro más humano, gracias al esquema de puntuación que penaliza las formulaciones típicas de IA.
- Localización editorial de contenido chino: permite adaptar registro y expresividad manteniendo la estructura de marcado original, lo que encaja con flujos de publicación web.
- Preprocesado para plataformas de ficción serializada: integrado en un pipeline con jevnovel3 0.8B para puntuar y reescribir por lotes capítulos antes de su publicación.
- Investigación sobre estilos de escritura: el modo de razonamiento largo permite analizar las decisiones de reescritura del modelo, útil para estudiar sesgos estilísticos en modelos ajustados.
- Despliegue local con privacidad: al ejecutarse en llama.cpp con pesos GGUF, permite procesar manuscritos sin enviarlos a servicios en la nube, relevante para material con derechos de autor.
- Generación de contenido adulto controlado: el autor declara capacidad NSFW, aplicable a plataformas de ficción para adultos con las salvaguardas legales correspondientes.

## Benchmarks y rendimiento

El autor no publica benchmarks estándar (MMLU, HumanEval, GSM8K). Sí presenta una ablación de parámetros de muestreo sobre cuatro textos reales de 1.259 a 2.997 caracteres, con 6 configuraciones × 3 repeticiones = 72 ejecuciones, midiendo la puntuación JEV (menor es mejor) y la tasa de truncamiento:

| Grupo de muestreo | Parámetros | Truncamientos | JEV medio | Proporción ≥0,3 | Conclusión |
|---|---|---|---|---|---|
| Línea base antigua | t=0,90, p=0,95, rp=1,05 | 0/12 | 0,0659 | 3,3% | Pérdida de caracteres y alucinaciones |
| Sin penalización | t=0,90, p=0,95, rp=1,00 | 3/12 | 0,0860 | 6,1% | Verbos omitidos y repeticiones |
| Penalización ligera | t=0,85, p=0,90, k=20, rp=1,02 | 1/12 | 0,1033 | 9,2% | Pérdida de caracteres y errores de concordancia |
| Baja temperatura | t=0,80, p=0,85, k=20, rp=1,00 | 3/12 | 0,1304 | 15,0% | Estable pero con copia literal |
| **Recomendado** | **t=0,85, p=0,90, k=20, rp=1,00** | **0/12** | **0,1010** | **8,7%** | **Mejor equilibrio** |

El autor indica que el modelo DFlash2 externo solo mejora un 9–12% en latencia con concurrencia ≤4 y empeora a partir de 8. No se aportan cifras de throughput absoluto.

## Requisitos de hardware

- VRAM estimada: 29,0 GB de pesos en Q8_0; con overhead de contexto de 16.384 tokens conviene disponer de 32 GB o más.
- GPU recomendadas: A100 40/80 GB, H100, RTX 6000 Ada (48 GB), RTX 4090 24 GB no es suficiente para Q8_0 con contexto largo; para 24 GB el autor recomienda Q4_K_M (17,0 GB) y para 16 GB IQ4_XS (14,4 GB).
- Opción consumer: IQ4_XS (14,4 GB) cabe en 16 GB; IQ3_XS (12,2 GB) para 12 GB; Q8_0 requiere tarjetas de gama profesional o configuraciones con memoria unificada amplia.
- Despliegue: llama.cpp / llama-server con `-ngl 99`, vLLM (para FP8 y NVFP4), y backends compatibles con GGUF. El autor documenta el flag `--spec-type draft-mtp --draft-max 2` para activar MTP en llama.cpp.
- Latencia y throughput: no disponibles de forma absoluta; el autor solo aporta comparativas relativas entre MTP interno y DFlash2.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rewrite4-medium-q8_0 | 27B denso | 16.384 (ejemplo) | Reescritura de novela web china | Apache 2.0 | GGUF en HF |
| Qwen3.8-27B (base) | 27B denso | no disponible | Propósito general | no disponible | HF |
| rewrite3 (generación previa) | no disponible | no disponible | Reescritura, prompt anterior | no disponible | HF |
| jevnovel3 0.8B | 0,8B | no disponible | Puntuación JEV auxiliar | no disponible | HF |

No se dispone de datos de rendimiento comparables entre rewrite4-medium y alternativas de propósito general; la comparación relevante es con su propia generación anterior (rewrite3), respecto a la cual el autor afirma mejoras en capacidad NSFW, preservación de formato y consistencia multilingüe, sin cifras públicas.

## Limitaciones y advertencias

- El modelo solo está entrenado y validado para chino; su uso en castellano u otros idiomas no está soportado.
- Es un modelo de reescritura, no un asistente general: sin el INSTRUCTION.txt específico de rewrite4 y sin el marcado JEV previo, la calidad cae notablemente según el autor.
- Riesgo de alucinación y de alteración de hechos del original, especialmente con repetition_penalty distinto de 1,0; el autor documenta pérdida de caracteres y errores de concordancia con valores ≥1,02.
- La cadena de pensamiento puede alcanzar 6.000–10.000 caracteres, lo que incrementa coste y latencia y puede truncar respuestas si max_tokens es insuficiente.
- Capacidad NSFW explícita: requiere verificación de cumplimiento legal y de las políticas de la plataforma donde se despliegue.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.8-27B puede tener condiciones adicionales no detalladas en esta ficha.
- Sin datos públicos de sesgos, evaluación de seguridad ni benchmarks estándar; no se recomienda su uso en producción sin evaluación propia.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/beileng/rewrite4-medium-q8_0
- Versión BF16: https://huggingface.co/beileng/rewrite4-medium-bf16
- Versión FP8: https://huggingface.co/beileng/rewrite4-medium-fp8
- Versión NVFP4: https://huggingface.co/beileng/rewrite4-medium-nvfp4
- Versión IQ4_XS: https://huggingface.co/beileng/rewrite4-medium-iq4xs
- Versión Q4_K_M: https://huggingface.co/beileng/rewrite4-medium-q4km
- Versión Q3_K_M: https://huggingface.co/beileng/rewrite4-medium-q3km
- Versión IQ3_XS: https://huggingface.co/beileng/rewrite4-medium-iq3xs
- Modelo borrador DFlash2: https://huggingface.co/beileng/rewrite4-medium-dflash2
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
