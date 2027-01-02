# leafiy/mia2-disfluency-bert

## Resumen

Mia2-Disfluency-BERT es un modelo de clasificación de tokens en chino desarrollado por el usuario leafiy, especializado en la detección de disfluencias en transcripciones de habla. Su propósito es limpiar transcripciones automáticas (ASR) eliminando muletillas, repeticiones y falsos arranques sin alterar el contenido original: cada carácter del texto limpio proviene del original y mantiene su orden.

El modelo se construye sobre `hfl/chinese-roberta-wwm-ext` (una variante de RoBERTa con whole-word masking para chino) y consta de aproximadamente 101,7 millones de parámetros. A diferencia de enfoques generativos, el modelo puntúa carácter a carácter y un programa posterior elimina los fragmentos marcados como disfluentes, garantizando que no se introduzcan ni modifiquen palabras.

Es relevante porque la limpieza de transcripciones es una etapa crítica en pipelines de ASR para subtitulado, análisis de conversaciones y generación de datasets. El autor publica una comparativa frente a una variante de 2B parámetros basada en Qwen3.5-2B, donde la versión BERT obtiene mejores métricas en el conjunto de 40 frases de evaluación, con un 100% de fidelidad al texto original y sin modificaciones de contenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT / RoBERTa-wwm-ext) |
| Parametros totales | 101.677.825 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (también pytorch) |

## Arquitectura y entrenamiento

Mia2-Disfluency-BERT es un modelo de clasificación de tokens basado en `hfl/chinese-roberta-wwm-ext`, un encoder transformer de 12 capas con whole-word masking entrenado sobre chino. Sobre ese backbone, el autor realiza un ajuste fino para la tarea de detección de disfluencias: el modelo asigna una etiqueta a cada token/carácter indicando si pertenece a un fragmento eliminable (muletilla, repetición, falso arranque) o a contenido que debe conservarse.

El proceso de inferencia es determinista y no generativo: el modelo puntúa cada posición, y un script de postprocesado (`mia_disfluency`) elimina los rangos marcados, devolviendo el texto limpio junto con los registros de edición (posición inicial, final y texto eliminado). El autor también menciona una variante de 2B parámetros construida sobre el backbone de texto de Qwen3.5-2B, que evalúa cada carácter con contexto global. No se detallan en la model card el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Detección de disfluencias en transcripciones de chino: muletillas, repeticiones, falsos arranques y fragmentos eliminables carácter a carácter.
- Limpieza de texto con garantía de fidelidad: el texto limpio nunca introduce ni modifica caracteres; solo elimina.
- Clasificación de tokens (pipeline `token-classification`) para etiquetado a nivel de carácter.
- Soporte de procesamiento por lotes mediante `clean_batch` para múltiples transcripciones.
- Registro de ediciones con posiciones `start`/`end` para auditoría de cada eliminación.
- Soporte de CUDA (BF16) y CPU.
- No dispone de tool calling, modo de razonamiento, visión ni audio nativos.

## Casos de uso

- Limpieza de transcripciones ASR para subtitulado: el modelo elimina muletillas y repeticiones de transcripciones automáticas antes de generar subtítulos, manteniendo cada carácter del texto original y su orden, lo que evita errores de contenido introducidos por modelos generativos.
- Preparación de datasets de conversación: en la construcción de corpus para entrenar o evaluar modelos, permite eliminar ruido de habla sin alterar el contenido semántico, con registros de edición auditables.
- Análisis de conversaciones y atención al cliente: las transcripciones de llamadas suelen contener repeticiones y falsos arranques; el modelo las limpia para su posterior indexación o análisis de sentimiento y temas.
- Postprocesado de transcripciones en producción de podcasts o entrevistas: el pipeline `mia_disfluency` permite limpiar grandes volúmenes de transcripción de forma determinista y reproducible.
- Evaluación y benchmarking de sistemas de ASR: la métrica Delete F0.5 y la fidelidad al texto permiten comparar la calidad de los textos transcritos y verificar que la limpieza no altera el contenido.
- Generación de texto accesible o redactado: en flujos donde se requiere convertir transcripciones orales en texto escrito limpio antes de una revisión humana, el modelo reduce el esfuerzo editorial al eliminar solo marcadores de disfluencia.
- Integración en pipelines de datos con lotes: `clean_batch` permite procesar listas de transcripciones en entornos de evaluación o preprocesado de datasets a gran escala.

## Benchmarks y rendimiento

El autor publica una comparativa en un conjunto de 40 frases (47 caracteres a eliminar y 494 a conservar):

| Version | Delete F0.5 (max 100) | Coincidencia exacta con referente | Fidelidad al original | Solo eliminar, no modificar |
|---|---:|---:|---:|---:|
| 2B (Qwen3.5-2B backbone) | 94,65 | 36 / 40 | 99,39 % | 40 / 40 |
| BERT (este modelo) | 98,65 | 37 / 40 | 100 % | 40 / 40 |

La métrica Delete F0.5 pondera más la precisión que la cobertura; la fidelidad al original mide qué proporción de los 494 caracteres que deben conservarse se mantienen. No se han publicado resultados de benchmarks externos (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; con 101,7 M de parámetros, la inferencia en BF16 ocupa aproximadamente 0,2 GB de pesos, más memoria de activaciones según longitud de secuencia.
- GPU recomendadas: el autor indica por defecto una GPU CUDA compatible con BF16; no especifica modelos concretos. Por tamaño, cualquier GPU consumer reciente (p. ej., RTX 3060 o superior) es suficiente; también funciona en CPU.
- Cabe en GPU consumer: sí, por el tamaño reducido del modelo (101,7 M de parámetros).
- Opciones de despliegue: el repositorio incluye un paquete `mia_disfluency` con `MiaDisfluency.load()` y `clean()`/`clean_batch()`; el formato safetensors/pytorch permite cargarlo con Hugging Face Transformers (`token-classification`) o convertirlo a otros runtimes. No se documentan integraciones con vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles; el autor solo indica que usa BF16 en CUDA por defecto y CPU como alternativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Delete F0.5, 40 frases) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mia2-Disfluency-BERT (este) | 101,7 M | no disponible | 98,65 | Apache 2.0 | Hugging Face |
| Mia2-Disfluency 2B (Qwen3.5-2B backbone) | 2 B aprox. | no disponible | 94,65 | no disponible | mencionado en la model card del autor |
| Otros modelos de detección de disfluencias en chino | no disponible | no disponible | no disponible | no disponible | no disponible |

La única alternativa comparable documentada es la variante 2B del mismo autor, que logra menor Delete F0.5 (94,65 frente a 98,65) y menor fidelidad al original (99,39 % frente a 100 %) en el mismo conjunto de evaluación, a cambio de un tamaño ~20 veces mayor.

## Limitaciones y advertencias

- Idioma: el modelo solo está entrenado y evaluado en chino; no se garantiza su funcionamiento en otros idiomas.
- Evaluación limitada: las métricas provienen de un conjunto de solo 40 frases, por lo que la generalización a otros dominios (conversación espontánea, acentos, jerga) no está verificada.
- Sesgos conocidos: no disponibles; no se documenta análisis de sesgos.
- Riesgo de alucinación: el enfoque es de solo eliminación y no genera texto, por lo que no puede inventar contenido; el riesgo principal es una eliminación incorrecta de contenido válido (falsos positivos).
- Dependencias y reproducibilidad: requiere descargar todos los archivos del repositorio e instalar `requirements.txt`; el script de evaluación local (`score_examples.py`) solo reproduce las 40 frases de ejemplo.
- Licencia: Apache 2.0 permite uso comercial, pero debe conservarse el aviso de licencia y atribución.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción ni mantenimiento continuado.
- Contexto y cuantización: no se documentan longitud máxima de contexto ni formatos de cuantización; si se necesita un despliegue optimizado, habrá que validar la tokenización y el postprocesado con Transformers.

## Enlaces

- Hugging Face: https://huggingface.co/leafiy/mia2-disfluency-bert
- Modelo base: https://huggingface.co/hfl/chinese-roberta-wwm-ext
- Ejemplos de evaluación (referenciado en la model card): `examples.md` dentro del repositorio
- Script de evaluación local: `score_examples.py` dentro del repositorio
- Paquete de inferencia: `mia_disfluency` (incluido en el repositorio)
