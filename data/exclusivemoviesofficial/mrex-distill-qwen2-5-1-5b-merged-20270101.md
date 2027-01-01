# ExclusiveMoviesOfficial/mrex-distill-qwen2-5-1-5b-merged-20270101

## Resumen

MR EX distillation run 3 (merged) es un modelo de lenguaje de 1.543.714.304 parámetros publicado por ExclusiveMoviesOfficial el 1 de enero de 2027. No es un modelo entrenado desde cero: se trata de un ajuste fino mediante LoRA sobre `Qwen/Qwen2.5-1.5B-Instruct`, con el adaptador fusionado posteriormente en los pesos completos para obtener un artefacto autónomo que no requiere cargar un adaptador aparte. La arquitectura, el tokenizador y los pesos base son los de Qwen2.5, de modo que el modelo conserva la familia transformer decoder-only de Qwen.

El ajuste se realizó sobre un banco de prompts en árabe egipcio, usando como profesor un `Qwen/Qwen2.5-7B-Instruct` cuantizado a 4 bits. El modelo está etiquetado con el idioma `ar` y su licencia es propietaria (`proprietary-exclusive-movies-ltd`), aunque conserva la atribución y las condiciones de la base Apache-2.0 de Qwen.

Es relevante por dos motivos: por un lado, documenta de forma inusualmente transparente el proceso de fusión de un adaptador LoRA en bf16 (con verificación tensor a tensor y una comparativa de 22 prompts frente a base+adaptador); por otro, muestra un caso real de publicación bloqueada por límites de almacenamiento privado en Hugging Face. Su utilidad práctica es limitada: el modelo solo ha sido validado con prompts en árabe egipcio y no dispone de benchmarks públicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2, base `Qwen/Qwen2.5-1.5B-Instruct`) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada de Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16; la cuantización del profesor fue 4-bit, no del modelo publicado) |
| Idiomas soportados | Árabe (`ar`), con foco en árabe egipcio |
| Licencia | Propietaria: `proprietary-exclusive-movies-ltd`; pesos base de Qwen bajo Apache-2.0 con atribución |
| Formato de pesos | safetensors (librería `pytorch`); repositorio de 3.1 GB |
| Adaptador LoRA original | r = 16, alpha = 32, scaling 2.0; 112 proyecciones q/k/v/o fusionadas |
| Tensor count | 338 tensores (226 sin tocar byte a byte, 112 fusionados) |

## Arquitectura y entrenamiento

La arquitectura es la de `Qwen2.5-1.5B-Instruct`: un transformer decoder-only con normalización RMSNorm, atención con RoPE y sin mezcla de expertos. El modelo publicado no añade capas ni cambia el tokenizador; el único cambio respecto a la base son las 112 proyecciones de atención (q, k, v, o) modificadas por el LoRA de la ejecución 3.

El entrenamiento del adaptador consistió en 146 de 146 pasos planificados, con 578 filas de entrenamiento y 23 filas de validación (holdout por bases completas de prompt), semilla 13 y una GPU Tesla T4. La pérdida media por token en validación pasó de 3.1745 a 1.1092 (perplejidad de 23.92 a 3.03). El profesor fue `Qwen/Qwen2.5-7B-Instruct` en 4 bits sobre un banco de prompts en árabe egipcio. No consta si hubo RLHF o DPO.

La fusión se hizo en streaming, sin GPU y sin residencia completa del modelo en memoria: el fichero base se mapeó en memoria, los 226 tensores no afectados se copiaron byte a byte y los 112 tensores LoRA se decodificaron desde bfloat16, se les sumó `(B @ A) * (alpha / r)` con `r = 16` y `alpha = 32` (escalado 2.0) y se re-codificaron con redondeo round-to-nearest-even. La verificación tensor a tensor dio 0 fallos: nombres, formas y dtypes idénticos a la base; los 226 tensores sin tocar son byte-idénticos; los 112 fusionados quedan dentro de 1 ulp de bf16 respecto al cálculo exacto.

## Capacidades

- Generación de texto autoregresiva en árabe, orientada a árabe egipcio por el banco de prompts de entrenamiento.
- El comportamiento base de Qwen2.5-1.5B-Instruct (razonamiento, código, matemáticas) permanece en los pesos, pero no hay evaluación publicada que mida su estado tras el ajuste.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; no se ha validado.
- Capacidades multilingües: el campo de idiomas solo declara `ar`; no hay evidencia publicada de rendimiento en otros idiomas.
- No dispone de visión, audio ni modo de razonamiento explícito.
- Comportamiento medido frente a base+adaptador: en 22 prompts árabes fijos con decodificación greedy (24 tokens nuevos, float32), 21 de 22 secuencias son idénticas; la divergencia está en el prompt 5 ("اشرح الفرق بين الوصف والسرد بمثال من عندك"), donde ambas versiones responden con palabras distintas. La diferencia máxima de logits es de 0.0377 con argmax coincidente, compatible con el redondeo a bf16.

## Casos de uso

- Evaluación de pipelines de fusión LoRA: el modelo sirve como caso de referencia para validar una herramienta de merge en streaming, comparando la salida del modelo fusionado frente a base+adaptador con prompts fijos y decodificación greedy.
- Prototipado de asistentes en árabe egipcio: para demos de conversación en dialecto egipcio donde no se exige precisión medida, el modelo responde con el estilo inducido por el ajuste sin necesidad de cargar un adaptador adicional.
- Investigación sobre destilación con profesor cuantizado: permite reproducir el flujo base pequeña + profesor 7B en 4 bits + adaptador LoRA en una T4, con las métricas de pérdida y perplejidad documentadas.
- Auditoría de atribución de licencias: al conservar pesos base Apache-2.0 bajo una licencia propietaria, es un ejemplo útil para revisar cómo se documenta la atribución en modelos derivados.
- Pruebas de regresión en integraciones de Hugging Face: el repositorio incluye metadatos de un `publish_gate` que no se ejecutó (`exit: not-run`), lo que permite estudiar cómo registrar el estado de los controles de publicación.
- Despliegue ligero en entornos con recursos limitados: con 1.54B parámetros y 3.1 GB de pesos en bf16, cabe en GPU de consumo para pruebas puntuales de generación en árabe, siempre que no se requiera calidad fuera del dominio entrenado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento son los del entrenamiento y la comparativa de fusión:

| Metrica | Valor |
|---|---|
| Held-out mean token loss (inicio -> fin) | 3.1745 -> 1.1092 |
| Perplejidad (inicio -> fin) | 23.92 -> 3.03 |
| Pasos de entrenamiento | 146 / 146 |
| Filas de entrenamiento / validación | 578 / 23 |
| Prompts de comparación base+adapter vs merged | 22 |
| Secuencias idénticas | 21 / 22 |
| Diferencia máxima de logits | 0.0377 (argmax coincidente) |
| Tensores verificados / fallos | 338 / 0 |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 3.1 GB de pesos más memoria de activaciones y KV cache; alrededor de 4-5 GB en la práctica para contextos moderados (estimación propia, no publicada en la model card).
- GPU recomendadas: el entrenamiento se realizó en una Tesla T4. Para inferencia, cualquier GPU con 8 GB o más (RTX 3060 12 GB, RTX 4070, RTX 4090, A100, H100) es suficiente; no hay datos de throughput publicados.
- Consumer GPU: sí cabe en GPUs de consumo gracias a los 1.54B parámetros, incluso en tarjetas de 8 GB con cuantización de 8 o 4 bits.
- Opciones de despliegue: al ser pesos safetensors de Qwen2, es compatible con vLLM, TGI, llama.cpp (tras conversión a GGUF) y Ollama; no se han publicado recetas ni configuraciones específicas para este repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| MR EX distillation run 3 (merged) | 1.543.714.304 | No disponible | Propietaria (`proprietary-exclusive-movies-ltd`) + base Apache-2.0 | 0 descargas, 0 likes |
| Qwen/Qwen2.5-1.5B-Instruct | 1.54B | No disponible en esta ficha | Apache-2.0 | Base de este modelo |
| Qwen/Qwen2.5-7B-Instruct | 7.6B aprox. | No disponible en esta ficha | Apache-2.0 | Profesor usado cuantizado a 4 bits |

Frente a Qwen2.5-1.5B-Instruct, este modelo comparte arquitectura, tokenizador y tamaño, pero cambia 112 proyecciones de atención y restringe el idioma declarado a árabe. Frente al profesor de 7B, el tamaño es unas cinco veces menor y no hay comparativa pública de calidad de salida. No hay datos de benchmarks para establecer una comparación cuantitativa con ninguno de los dos.

## Limitaciones y advertencias

- Solo idioma `ar` declarado: el banco de prompts es de árabe egipcio y no hay evaluación en árabe estándar moderno ni en otros idiomas.
- Datos de entrenamiento muy reducidos: 578 filas y 146 pasos. El riesgo de sobreajuste al banco de prompts y de alucinación fuera de ese dominio es alto.
- No hay benchmarks públicos (MMLU, HumanEval, GSM8K ni equivalentes): no hay ninguna medida de calidad de razonamiento, código o matemáticas.
- Licencia propietaria (`proprietary-exclusive-movies-ltd`) superpuesta a una base Apache-2.0: antes de un uso comercial hay que revisar la compatibilidad y las obligaciones de atribución; la model card no detalla los términos completos.
- Publicación anómala: el repositorio se publicó primero como privado, fue rechazado por límite de almacenamiento y se subió como público; además el `publish_gate` figura como `not-run`, es decir, no se ejecutaron controles previos a la publicación.
- La fusión introduce una divergencia conocida: 1 de 22 prompts produce texto distinto al de base+adaptador, atribuida al redondeo a bf16 en 28 capas. En producción, con muestreo en lugar de decodificación greedy, la divergencia puede ser mayor.
- Sin métricas de throughput, latencia ni consumo, y sin información sobre la longitud de contexto efectiva tras el ajuste.
- Repositorio con 0 descargas y 0 likes, creado en 2027: no hay evidencia de uso en la comunidad ni mantenimiento posterior.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/mrex-distill-qwen2-5-1-5b-merged-20270101
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Profesor usado en la destilación: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
