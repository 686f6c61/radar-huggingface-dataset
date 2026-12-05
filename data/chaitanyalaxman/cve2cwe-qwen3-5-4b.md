# ChaitanyaLaxman/cve2cwe-qwen3.5-4b

## Resumen

cve2cwe-qwen3.5-4b es un adaptador LoRA sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por ChaitanyaLaxman, que resuelve una tarea de clasificación muy concreta: asignar un identificador CWE (Common Weakness Enumeration) a partir de la descripción en inglés de una CVE (Common Vulnerabilities and Exposures). El modelo devuelve un único CWE de una lista cerrada de 53 identificadores, emulando el criterio que aplicaría un analista de NVD.

La motivación es operativa: desde el 15 de abril de 2026, NIST limitó el etiquetado manual a un subconjunto prioritario de CVE, de modo que muchos registros nuevos llegan sin CWE asignado. El adaptador propone una etiqueta para esos casos. Es un modelo de 4.326.350.848 parámetros (4,3B) derivado de Qwen3.5-4B, con licencia Apache 2.0, y el repositorio incluye tanto el adaptador como una cuantización GGUF de 4 bits del modelo fusionado para uso local.

Se trata de una prueba de concepto, no de un sistema de producción, y su rendimiento está acotado a la tarea y al conjunto de etiquetas de entrenamiento. Su interés radica en que demuestra que un modelo pequeño afinado con LoRA puede superar a un modelo frontier con ejemplos recuperados en una tarea de clasificación de seguridad acotada, aunque con matices importantes sobre el tipo de CVE donde se concentra la mejora.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.5-4B), adaptador LoRA de rango 16 |
| Parametros totales | 4.326.350.848 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; el ejemplo de uso fija `-c 4096` |
| Tipos de cuantizacion | GGUF de 4 bits (Q4_K_M) en el repositorio; el adaptador se distribuye en safetensors |
| Idiomas soportados | no disponible (las descripciones de entrada son en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA) y GGUF (modelo fusionado cuantizado) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre los pesos completos de Qwen3.5-4B mediante LoRA de rango 16, entrenado con Unsloth durante 2 épocas, con tamaño de lote 32 y tasa de aprendizaje 2e-4. La revisión del modelo base utilizada es 851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a. La pérdida se calcula únicamente sobre la etiqueta y el token de fin, lo que concentra el aprendizaje en la respuesta de clasificación y no en la reproducción de la entrada. El adaptador publicado es la semilla 1 de tres.

Los datos de entrenamiento provienen de registros públicos de NVD con un único CWE asignado por analista, divididos por fecha de publicación: 42.291 filas de entrenamiento (2021-01-04 a 2025-09-29), 2.759 de desarrollo (2025-10-01 a 2026-04-14) y 2.266 de test (2026-04-15 a 2026-11-18). El conjunto de test se bloqueó antes del entrenamiento, lo que da validez a la evaluación. No se menciona RLHF ni DPO; el ajuste es supervisado sobre la etiqueta.

## Capacidades

- Clasificación de descripciones de CVE en uno de 53 identificadores CWE predefinidos.
- Generación de una respuesta corta y determinista (un único CWE), adecuada para temperatura 0.
- Entrada en inglés (las descripciones de CVE de NVD están en inglés).
- Soporte de modo conversacional según las etiquetas del repositorio.
- Desactivación del modo de razonamiento mediante `--reasoning off` en llama.cpp 1.0.0, lo que implica que el modelo base dispone de etiquetas think que aquí se desactivan.
- No se documentan capacidades de tool calling, agentes, visión, audio ni matemáticas.

## Casos de uso

- Triaje de CVE sin CWE: dado un registro recién publicado sin etiqueta, el modelo propone un CWE candidato que un analista revisa después, reduciendo el tiempo de clasificación manual.
- Enriquecimiento de bases de datos de vulnerabilidades: procesar por lotes registros históricos o importados de fuentes externas para rellenar el campo CWE de forma automática antes de la revisión humana.
- Priorización en gestión de parches: agrupar CVE por debilidad subyacente (por ejemplo, inyección, desbordamiento) para ordenar la remediación según el tipo de fallo.
- Alertas en pipelines de seguridad: integrar el modelo en un flujo que, al recibir un aviso de vulnerabilidad, asigna un CWE y enruta la incidencia al equipo correspondiente.
- Investigación sobre clasificación de debilidades: servir como línea base reproducible (con test bloqueado y comparación frente a TF-IDF + SVM) para experimentos académicos sobre etiquetado automático de CVE.
- Despliegue local en entornos con requisitos de privacidad: al caber en una sola GPU de consumo en formato GGUF Q4_K_M, permite clasificar CVE internas sin enviar datos a servicios externos.
- Análisis de tendencias: agregar los CWE predichos sobre un corpus de CVE para estudiar la distribución de tipos de debilidad por producto o periodo.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test bloqueado (2.266 filas):

| Sistema | Precision en test |
|---|---|
| Este adaptador (semilla 1) | 75,4% |
| Modelo afinado, media de 3 semillas | 75,9% |
| TF-IDF + SVM lineal | 72,7% |
| Claude Sonnet 5.5 con ejemplos recuperados | 71,6% |
| Modelo base con ejemplos recuperados | 65,7% |
| Modelo base zero-shot | 56,6% |

El autor señala que toda la ganancia frente al modelo lineal se concentra en CVE del kernel de Linux: sobre el resto de CVE el adaptador obtiene 56,1% frente al 56,4% del SVM lineal. No se publican en la información disponible resultados por clase, intervalos de confianza ni métricas adicionales (F1, precisión/recall por CWE); el autor remite al README de GitHub para intervalos, resultados por clase, coste y ablaciones.

## Requisitos de hardware

- VRAM estimada: el modelo tiene 4,3B parámetros; en FP16 requiere aproximadamente 8,6 GB solo para pesos, más overhead de contexto y activaciones. La versión GGUF Q4_K_M reduce los pesos a unos 2,5-3 GB (el repositorio completo ocupa 2,9 GB, incluyendo adaptador y GGUF).
- GPU recomendadas: A100 o H100 para servicio de alta concurrencia; RTX 4090, RTX 3090 o RTX 4080 para uso individual.
- GPU de consumo: sí cabe en GPUs con 8 GB o más de VRAM en Q4_K_M; en FP16 conviene 12-16 GB.
- Opciones de despliegue: llama.cpp mediante `llama-server` (comando documentado por el autor), y por extensión cualquier runtime compatible con GGUF; el adaptador safetensors puede cargarse con PEFT sobre el modelo base. No se documentan despliegues con vLLM ni TGI en la información disponible.
- Latencia y throughput: no disponibles. La temperatura recomendada es 0 y el contexto de ejemplo es de 4096 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Precision en test | Licencia |
|---|---|---|---|---|---|
| cve2cwe-qwen3.5-4b | 4,3B | no disponible | LoRA sobre Qwen3.5-4B, 53 clases CWE | 75,4% | Apache 2.0 |
| TF-IDF + SVM lineal | no aplica (modelo clasico) | no aplica | Clasificador lineal sobre texto | 72,7% | no disponible |
| Claude Sonnet 5.5 con ejemplos recuperados | no disponible | no disponible | LLM frontier con RAG de ejemplos | 71,6% | propietaria |
| Qwen3.5-4B base con ejemplos recuperados | 4,3B | no disponible | LLM base sin afinado | 65,7% | Apache 2.0 |

La comparación es específica de esta tarea de clasificación CVE→CWE y no debe extrapolarse a capacidades generales: el adaptador solo responde con etiquetas de su lista cerrada y no es un asistente de propósito general.

## Limitaciones y advertencias

- La mejora sobre el modelo lineal se concentra en CVE del kernel de Linux; en el resto de CVE rinde igual o ligeramente peor (56,1% frente a 56,4%).
- Las etiquetas de referencia son ruidosas: donde CISA también etiquetó un registro de test, coincide con NVD solo en el 59,5% de los casos, lo que acota el techo real de precisión medible.
- Solo responde con los 53 identificadores CWE vistos en entrenamiento; no puede proponer debilidades fuera de esa lista.
- Es una prueba de concepto, no un sistema de producción; el autor lo declara explícitamente.
- No se documentan sesgos específicos ni idiomas soportados; las entradas de entrenamiento son descripciones en inglés de NVD.
- Riesgo de alucinación en el sentido de asignar un CWE plausible pero incorrecto; la salida debe revisarse por un analista.
- La licencia Apache 2.0 permite uso comercial, pero los datos de origen (NVD, descripciones CVE bajo CVE Terms of Use, nombres CWE bajo términos de MITRE) tienen sus propias condiciones, detalladas en data/NOTICE.md del repositorio de GitHub.
- El modo de razonamiento debe desactivarse (`--reasoning off`) en llama.cpp 1.0.0; no se especifica el comportamiento con razonamiento activado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ChaitanyaLaxman/cve2cwe-qwen3.5-4b
- Repositorio de código, datos y evaluación: https://github.com/claxman/cve2cwe
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
