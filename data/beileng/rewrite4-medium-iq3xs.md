# beileng/rewrite4-medium-iq3xs

## Resumen

rewrite4-medium es un modelo de lenguaje especializado en la reescritura de novelas web chinas, desarrollado por el usuario beileng sobre la base de Qwen/Qwen3.8-27B (27.320.697.856 parámetros, arquitectura densa). No es un modelo generativo generalista ni de continuación creativa: su función concreta es recibir texto de ficción producido por otros modelos (con marcas de probabilidad de "estilo IA" insertadas por un clasificador externo, jevnovel3 0.8B) y reescribirlo para eliminar los patrones repetitivos y la voz artificial, preservando la trama y los personajes.

La versión publicada en este repositorio es una cuantización GGUF de tipo IQ3_XS (12,2 GB), pensada para despliegue local con llama.cpp. El modelo emplea un modo de razonamiento con etiquetas think: primero emite una cadena de pensamiento de diagnóstico editorial y después el texto reescrito. Incorpora además una cabeza de decodificación especulativa MTP (multi-token prediction) reentrenada mediante destilación KL on-policy.

Es relevante ahora porque cubre un nicho poco atendido (post-procesado estilístico de ficción en chino) y porque su autor advierte explícitamente de que esta versión concreta muestra signos de sobreajuste y produce errores gramaticales en algunos escenarios, recomendando no usarla todavía en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.8-27B), con cabeza MTP de decodificación especulativa |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 16.384 tokens en el ejemplo de despliegue; longitud de entrenamiento de 10.240 tokens de salida; máximo nativo de Qwen3.8-27B no disponible |
| Tipos de cuantizacion | IQ3_XS (este repo); la familia incluye BF16, FP8 (W8A8), NVFP4, Q8_0, IQ4_XS, Q4_K_M, Q3_K_M |
| Idiomas soportados | chino (zh); el autor menciona preservación multilingüe y de dialectos en la reescritura |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); otras variantes en safetensors/FP8/NVFP4 |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B, un transformer denso de 27B parámetros, y se especializa mediante ajuste fino supervisado más una destilación KL on-policy para la cabeza MTP de decodificación especulativa. Según la model card, el entrenamiento usa el dataset v15 (publicado como beileng/rewrite-v15) con una estrategia de LoRA estratificado cuya秩 efectivo se ajusta por módulo. La tarea se formula como reescritura condicionada: la entrada incluye un prompt de instrucciones fijo (INSTRUCTION.txt) seguido del texto original con puntuaciones de "estilo IA" por frase, y la salida es una cadena de razonamiento de diagnóstico seguida del texto reescrito.

La innovación técnica destacable es la combinación de un modo de razonamiento largo (la cadena de pensamiento alcanza habitualmente entre 6.000 y 10.000 caracteres) con decodificación especulativa MTP reentrenada, que acelera la generación en backends compatibles (vLLM, llama.cpp con `--spec-type draft-mtp`). El autor documenta una ablación de parámetros de muestreo sobre 72 generaciones controladas, de la que se extrae que el modelo requiere desactivar la penalización por repetición.

## Capacidades

- Reescritura estilística de ficción en chino: transforma texto con "sabor a IA" en prosa con voz más natural, manteniendo trama, personajes y ambientación.
- Diagnóstico editorial en cadena de pensamiento: identifica fórmulas repetitivas, calcos de traducción, descomposición excesiva de acciones y problemas de ritmo antes de reescribir.
- Preservación de formato front-end: mantiene sin alteraciones barras de estado, etiquetas HTML y marcado presente en el texto de entrada.
- Preservación multilingüe y de dialectos: conserva fragmentos en otros idiomas o variantes dialectales dentro del texto chino.
- Expresión NSFW especializada: el autor indica un refuerzo explícito de este tipo de contenido respecto a la generación anterior.
- Compatibilidad con endpoints: etiquetado como `endpoints_compatible`.
- No dispone de visión, audio ni tool calling documentados.

## Casos de uso

- Post-procesado de pipelines de novela web: integrar el modelo como etapa final tras un generador generalista, usando las puntuaciones de jevnovel3 0.8B como señal de entrada para reducir la detección de texto generado por IA en plataformas editoriales.
- Edición asistida para autores: el modo de razonamiento actúa como un editor que explica los defectos de estilo antes de proponer la reescritura, lo que permite al autor revisar el diagnóstico y no solo el resultado.
- Limpieza de traducciones automáticas de ficción: el modelo corrige calcos y estructuras de traducción literal, un problema frecuente en novelas orientales traducidas de forma masiva.
- Preprocesado de corpus para entrenamiento: reescribir textos sintéticos antes de incorporarlos a un dataset de ajuste fino reduce la sobrerrepresentación de patrones de estilo IA.
- Mantenimiento de documentos con marcado: gracias a la preservación de etiquetas y barras de estado, puede reescribir capítulos serializados que incluyen metadatos de formato sin romper la maquetación.
- Investigación sobre detección de texto generado: sirve como herramienta de ataque para evaluar la robustez de clasificadores de estilo IA frente a reescrituras controladas.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K). Sí incluye una ablación de parámetros de muestreo medida con el clasificador jevnovel3 sobre cuatro textos reales de 1.259 a 2.997 caracteres (72 generaciones):

| Grupo de muestreo | Parametros | Tasa de truncado | JEV medio (menor es mejor) | Proporcion >= 0.3 |
|---|---|---|---|---|
| Texto original | no aplica | no aplica | 0.1662 | 21.1 % |
| Linea base antigua | t=0.90, p=0.95, rp=1.05 | 0/12 | 0.0659 | 3.3 % |
| Solo sin penalizacion | t=0.90, p=0.95, rp=1.00 | 3/12 | 0.0860 | 6.1 % |
| Penalizacion ligera | t=0.85, p=0.90, k=20, rp=1.02 | 1/12 | 0.1033 | 9.2 % |
| Baja temperatura | t=0.80, p=0.85, k=20, rp=1.00 | 3/12 | 0.1304 | 15.0 % |
| Recomendada | t=0.85, p=0.90, k=20, rp=1.00 | 0/12 | 0.1010 | 8.7 % |

## Requisitos de hardware

- VRAM para este GGUF IQ3_XS: aproximadamente 12,2 GB de pesos más overhead de contexto; el autor sitúa el umbral práctico en torno a 16 GB para la variante IQ4_XS (14,4 GB), por lo que IQ3_XS cabe en GPUs de 12-16 GB con contexto moderado.
- GPUs recomendadas según variante: RTX 4090 o 3090 (24 GB) para Q4_K_M; 16 GB para IQ4_XS; 32-48 GB para Q8_0; 48-72 GB para FP8, que es la variante de servicio en línea del autor.
- Cabe en GPU de consumo: sí, en tarjetas de 12 GB o más con IQ3_XS y contexto recortado; el autor recomienda IQ4_XS para la mayoría de usuarios locales.
- Despliegue: llama.cpp / llama-server con `-ngl 99`, decodificación especulativa MTP (`--spec-type draft-mtp --draft-max 2`); vLLM para las variantes FP8 y NVFP4 (esta última requiere Blackwell); también compatible con endpoints.
- Parámetros de inferencia obligatorios: temperature 0.85, top_p 0.90, top_k 20, repetition_penalty 1.0, max_tokens 10240; en vLLM con MTP no se admite min_p (error 400), por lo que se sustituye por top_k + top_p.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rewrite4-medium (este) | 27B denso | 16k en despliegue | Reescritura de ficción china, NSFW, preservación de formato | apache-2.0 | GGUF, FP8, NVFP4, BF16 en HF |
| rewrite3 (generación anterior, mismo autor) | basado en Qwen3.8-27B | no disponible | Reescritura de ficción china | apache-2.0 | HF |
| Qwen3.8-27B (modelo base) | 27B denso | no disponible | Modelo generalista multilingüe | no disponible | HF |

No se dispone de datos de benchmarks comparativos con modelos de reescritura de otras familias; la comparación se limita a variantes del mismo autor y al modelo base.

## Limitaciones y advertencias

- El autor advierte explícitamente de sobreajuste en esta versión: aparecen abundantes errores gramaticales en ciertos escenarios y recomienda no usarla todavía.
- La penalización por repetición debe mantenerse en 1.0; incluso 1.02 provoca pérdida de palabras, sustituciones absurdas y confusión de pronombres y sujetos.
- El modelo solo funciona correctamente con el INSTRUCTION.txt específico de rewrite4; mezclar el prompt de rewrite3 o prescindir de él degrada gravemente el resultado.
- La cadena de pensamiento es muy larga (6.000-10.000 caracteres), lo que encarece la inferencia y exige max_tokens de 10.240 para evitar truncados en textos de 2.500-3.000 caracteres.
- El modelo está orientado a chino; su competencia en otros idiomas no está cuantificada.
- Contenido NSFW: requiere filtrado y políticas de uso adecuadas en cualquier despliegue público.
- El autor restringe el uso a fines de investigación y prohíbe la generación ilegal; la licencia apache-2.0 no impone restricciones adicionales, pero la model card sí expresa esa expectativa.
- Riesgo de alucinación y de alteración de hechos o personalidad de los personajes, documentado en la ablación (el grupo con penalización ligera muestra "ocasional alteración de hechos").

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/beileng/rewrite4-medium-iq3xs
- Dataset de entrenamiento: https://huggingface.co/datasets/beileng/rewrite-v15
- Variante BF16: https://huggingface.co/beileng/rewrite4-medium-bf16
- Variante FP8: https://huggingface.co/beileng/rewrite4-medium-fp8
- Variante NVFP4: https://huggingface.co/beileng/rewrite4-medium-nvfp4
- Variante GGUF Q8_0: https://huggingface.co/beileng/rewrite4-medium-q8_0
- Variante GGUF IQ4_XS: https://huggingface.co/beileng/rewrite4-medium-iq4xs
- Variante GGUF Q4_K_M: https://huggingface.co/beileng/rewrite4-medium-q4km
- Variante GGUF Q3_K_M: https://huggingface.co/beileng/rewrite4-medium-q3km
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
