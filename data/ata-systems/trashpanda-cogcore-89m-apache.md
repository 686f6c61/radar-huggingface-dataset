# ata-systems/trashpanda-cogcore-89m-apache

## Resumen

trashpanda-cogcore-89m-apache es un modelo de lenguaje base de 88,76 millones de parámetros entrenado desde cero por ata-systems sobre código fuente de proyectos de la Apache Software Foundation. No es un modelo instruido ni afinado para chat: su función es continuar texto, concretamente código, a partir de un contexto dado. Se distribuye con licencia Apache 2.0 y pesos en safetensors compatibles con la librería transformers.

El modelo emplea una forma de "núcleo cognitivo profundo y estrecho": 24 capas de anchura 512, atención de tipo Qwen3 con 8 cabezas de consulta que comparten 2 cabezas de clave/valor, normalización de consultas y claves, y embeddings atados. Su ventana de contexto es de 2048 tokens, cuatro veces mayor que la del modelo hermano trashpanda-110m-apache, que tiene 12 capas de anchura 768 y 512 tokens de contexto.

La relevancia de este modelo reside en su eficiencia: iguala en bits por byte (0,738 frente a 0,735) al modelo de 110M sobre el mismo conjunto de datos y la misma partición de evaluación, con aproximadamente un 20% menos de parámetros y cuatro veces más contexto. Está pensado para completar código, generar cuerpos de métodos a partir de su Javadoc y puntuar fragmentos de código, no para responder preguntas en inglés natural.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, atención Qwen3 (GQA con 8 cabezas de consulta y 2 de clave/valor, normalización de consultas y claves), embeddings atados |
| Parametros totales | 88.763.904 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible (el autor no especifica cuantizaciones publicadas) |
| Idiomas soportados | inglés limitado a comentarios de código; principalmente Java y otros lenguajes presentes en los repositorios Apache |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con 24 capas de anchura 512, atención de tipo Qwen3 con 8 cabezas de consulta que comparten 2 cabezas de clave/valor (GQA), normalización aplicada a consultas y claves, y embeddings atados entre entrada y salida. La forma "profunda y estrecha" busca maximizar la profundidad manteniendo un recuento de parámetros reducido. El contexto máximo es de 2048 tokens.

El entrenamiento se realizó desde cero con la herramienta trashpanda sobre 300 repositorios muestreados de la organización de Apache en GitHub, de los cuales un décimo se reservó por repositorio para evaluación. El corpus contiene aproximadamente 202 millones de tokens de entrenamiento, mayoritariamente Java, y el modelo vio 800 millones de tokens, unas cuatro pasadas sobre los datos. Se entrenó en fp32 durante unas 27 horas en una estación de trabajo con dos GPU Titan X (Pascal). No se menciona RLHF, DPO ni ningún otro ajuste por preferencias; es un modelo estrictamente base.

## Capacidades

- Continuación de código: completa fragmentos de archivos y cuerpos de métodos a partir de firmas y comentarios Javadoc.
- Generación de cuerpos de método: dado un comentario Javadoc y una firma, produce una implementación plausible.
- Puntuación de código: evalúa cuál de dos versiones de un fragmento parece correcta, útil para tareas de selección o ranking.
- Manejo de contexto de hasta 2048 tokens, adecuado para archivos o bloques de código de tamaño moderado.
- Capacidad limitada de inglés, restringida casi exclusivamente al vocabulario presente en comentarios de código.
- No soporta tool calling ni function calling de forma nativa.
- No está diseñado para razonamiento multi-paso ni para uso como agente.
- No dispone de modo de pensamiento, visión ni audio.

## Casos de uso

- Autocompletado de código en editores: el modelo puede integrarse como motor de continuación en un plugin de IDE para sugerir la siguiente línea o bloque a partir del contexto del archivo, aprovechando sus 2048 tokens de ventana para mantener coherencia con el código previo.
- Generación de cuerpos de método a partir de Javadoc: en pipelines de generación de esqueletos de código, se le pasa la firma y el comentario de documentación y el modelo produce una implementación inicial que el desarrollador revisa y ajusta.
- Puntuación y selección de parches: en herramientas de revisión automática, el modelo puede comparar dos versiones de un fragmento (una correcta y otra con un error de un token) y asignar una puntuación de verosimilitud, útil para filtrar candidatos generados por otros sistemas.
- Detección de errores de un token: su prueba interna de pares de código con 24 tipos de errores permite usarlo como señal auxiliar en linters o sistemas de análisis estático que necesiten priorizar fragmentos sospechosos.
- Completado de código en entornos con recursos limitados: al tener menos de 90M de parámetros, puede ejecutarse en CPU o en GPU de gama baja, lo que lo hace adecuado para entornos de desarrollo locales o CI con hardware modesto.
- Filtrado de código generado en pipelines de CI/CD: puede emplearse como modelo de scoring para descartar fragmentos generados por modelos mayores que no superen un umbral de verosimilitud sobre código Java de estilo Apache.
- Investigación sobre eficiencia de arquitecturas: su forma profunda y estrecha con contexto de 2048 tokens sirve como referencia para estudiar el equilibrio entre profundidad, anchura y ventana de contexto en modelos pequeños.

## Benchmarks y rendimiento

Los datos disponibles provienen de la model card y comparan este modelo con trashpanda-110m-apache sobre la misma partición de evaluación.

| Metrica | trashpanda-cogcore-89m-apache | trashpanda-110m-apache |
|---|---|---|
| Bits por byte en código (ventanas de 512 tokens) | 0,738 | 0,735 |
| Prueba de pares de código con error de un token (24 tipos) | 0,848 | 0,898 |
| SciQ (accuracy) | 0,45 | 0,38 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,36 GB solo para pesos (88,76M × 4 bytes), más overhead de activaciones y caché KV para 2048 tokens.
- VRAM estimada en fp16/bf16: aproximadamente 0,18 GB para pesos.
- VRAM estimada en cuantización de 8 bits: aproximadamente 0,09 GB; en 4 bits, aproximadamente 0,05 GB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el modelo se entrenó en dos Titan X (Pascal), por lo que GPU consumer antiguas son suficientes.
- Cabe holgadamente en GPU consumer como GTX 1050 Ti, RTX 2060, RTX 3060, RTX 4090, así como en CPU.
- Opciones de despliegue: transformers (librería nativa), text-generation-inference (etiqueta endpoints_compatible), llama.cpp y Ollama si se generan pesos GGUF (no publicados por el autor).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| trashpanda-cogcore-89m-apache | 88,76M | 2048 | Apache 2.0 | Código Java, base |
| trashpanda-110m-apache | ~110M | 512 | Apache 2.0 | Código Java, base |
| Modelos de código pequeños de propósito general (p. ej. variantes <200M) | variable | variable | variable | Código multilingüe |

La comparación directa disponible es con trashpanda-110m-apache, del mismo autor y mismo corpus: el modelo de 89M iguala en bits por byte (0,738 frente a 0,735) con un 20% menos de parámetros y cuatro veces más contexto, aunque queda ligeramente por debajo en la prueba de pares de código (0,848 frente a 0,898, diferencia dentro del ruido entre ejecuciones). No se dispone de comparaciones con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo base: no está instruido ni afinado para chat, por lo que no responde bien a peticiones en inglés natural ni a preguntas directas.
- Alucina hechos con facilidad; el autor lo advierte explícitamente.
- El inglés es débil y se limita casi exclusivamente al vocabulario de comentarios de código.
- La ventana de contexto es de 2048 tokens; textos más largos se truncan.
- El corpus se limita a 300 repositorios de Apache, mayoritariamente Java, por lo que su cobertura de otros lenguajes y dominios es reducida.
- No soporta tool calling, agentes ni razonamiento multi-paso.
- La licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye sin garantías y con los avisos de atribución de los proyectos Apache de origen que figuran en la model card.
- No se han publicado cuantizaciones oficiales; su uso en producción requeriría generarlas y validarlas.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ata-systems/trashpanda-cogcore-89m-apache
- Repositorio de la herramienta trashpanda: https://github.com/AtA-Systems/trashpanda
- Organización Apache en GitHub: https://github.com/apache
