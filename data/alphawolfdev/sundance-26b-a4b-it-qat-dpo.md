# alphawolfdev/Sundance-26B-A4B-it-qat-DPO

## Resumen

Sundance-26B-A4B-it-qat-DPO es un ajuste fino (fine-tuning con DPO) del modelo Gemma 4 26B-A4B en su variante cuantizada QAT (Quantization-Aware Training) y sin censura, desarrollado por el usuario alphawolfdev. Está especializado en escritura creativa y roleplay con personajes, con una inclinación concreta hacia ambientaciones de frontera del siglo XIX, en inglés y español.

El modelo base es un MoE de Gemma 4 con 26B parámetros totales y 4B activos por token (de ahí la nomenclatura 26B-A4B), lo que permite inferencia con requisitos de cómputo reducidos para su tamaño total. Sobre esa base se aplicó un ajuste con tres conjuntos de datos literarios de 4.000 muestras cada uno (ficción fronteriza, prosa victoriana y literatura adulta), seguido de DPO para alinear el estilo narrativo.

Es relevante ahora porque combina un MoE eficiente con un ajuste de voz narrativa muy específico y bilingüe, manteniendo la capacidad de razonamiento en cadena (etiquetas think) del modelo base. Su licencia no está declarada en la información disponible, lo que supone un riesgo importante para uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo Mixture-of-Experts (MoE), familia Gemma 4 |
| Parámetros totales | 26B (según nomenclatura del modelo) |
| Parámetros activos | 4B (según nomenclatura del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | QAT Q4_0 (base); GGUF Q4_0 y Q4_0-Q8_0 disponibles |
| Idiomas soportados | Inglés (en), español (es) |
| Licencia | no disponible |
| Formato de pesos | safetensors; GGUF en versiones compactas |

## Arquitectura y entrenamiento

El modelo parte de `gemma-4-26B-A4B-it-qat-q4_0-unquantized-uncensored-heretic-v2`, una variante de Gemma 4 con arquitectura MoE de 26B parámetros totales y 4B activos, entrenada con QAT en cuantización Q4_0 y previamente desbloqueada de filtros de contenido. Sobre esta base se aplicó un ajuste fino supervisado con tres datasets literarios de 4.000 muestras cada uno: Timberline (ficción fronteriza del siglo XIX en inglés y español), Penny (prosa del *Irish Penny Journal* del siglo XIX) y Nifty (literatura adulta en inglés y español). Posteriormente se realizó una fase de DPO (Direct Preference Optimization) para alinear el estilo narrativo y el tono de personaje.

La innovación destacable es la combinación de QAT (que preserva calidad en cuantizaciones bajas como Q4_0) con un ajuste de voz literaria muy específico y bilingüe, manteniendo el modo de razonamiento en cadena (etiquetas think) del modelo base para planificar motivaciones de personajes y consistencia narrativa antes de generar la respuesta.

## Capacidades

- Generación de texto creativo: narrativa, diálogo y prosa de época con voz literaria marcada.
- Roleplay de personajes con consistencia de motivaciones y seguimiento de escena.
- Razonamiento en cadena (etiquetas think) para planificar antes de responder.
- Capacidades bilingües en inglés y español, incluyendo escenas mixtas.
- Escritura de época: cartas, entradas de diario, descripciones y diálogos del siglo XIX.
- Temática adulta y conflicto crudo sin rechazos rígidos.
- Adaptación a otros géneros narrativos (misterio, gótico, aventura, romance, ficción contemporánea o especulativa).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Roleplay narrativo interactivo: el modelo mantiene voz de personaje y consistencia de escena en conversaciones multi-turno, usando su modo de razonamiento para planificar motivaciones antes de responder; es adecuado por su ajuste específico en roleplay de personajes.
- Escritura de ficción histórica: generación de capítulos, cartas y diarios con cadencia y vocabulario del siglo XIX, gracias al entrenamiento con prosa victoriana y fronteriza.
- Contenido bilingüe inglés-español: redacción de escenas y diálogos en ambos idiomas de forma natural, útil para proyectos editoriales o de localización con personajes hispanohablantes y anglosajones.
- Prototipado de videojuegos narrativos: generación de diálogos y descripciones de entorno para juegos con ambientación del Oeste o histórica, aprovechando el tono de época del ajuste.
- Asistente de escritura para autores: ayuda a superar bloqueos generando variantes de escena, diálogo o descripción con la configuración de muestreo recomendada por el autor (temp 1.0, top-p 0.95, min-p 0.05).
- Generación de ficción para adultos: producción de narrativa madura sin rechazos rígidos, adecuada para plataformas de ficción con clasificación 18+.
- Exploración de personajes y mundo: creación de trasfondos, fichas de personaje y cronologías coherentes mediante el razonamiento previo del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: las versiones GGUF Q4_0 (~14,4 GB) y Q4_0-Q8_0 (~15,4 GB) están pensadas para GPUs de 16 GB o superiores.
- GPUs recomendadas: no disponible de forma explícita; por tamaño de las cuantizaciones, una RTX 4090 (24 GB) o similar ejecutaría las versiones Q4_0 sin descarga a CPU.
- Cabe en GPU consumer: sí, en GPUs de 16 GB con las versiones GGUF Q4_0; el autor recomienda `--n-cpu-moe 3` o `4` en llama-server/llama.cpp para GPUs de 16 GB, reservando ~1,2-1,6 GB de VRAM libre para contextos largos y conversaciones multi-turno.
- Opciones de despliegue: llama.cpp / llama-server (configuración recomendada por el autor); GGUF disponibles para otras herramientas compatibles con ese formato. Otras opciones (vLLM, TGI, Ollama) no están mencionadas en la información disponible.
- Latencia y throughput: no disponible. El autor indica que la descarga de 3-4 capas MoE a CPU produce "casi ninguna pérdida de velocidad".

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Fortaleza | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sundance-26B-A4B-it-qat-DPO | 26B totales / 4B activos | no disponible | Narrativa y roleplay bilingüe en inglés/español | no disponible | Hugging Face (136 descargas) |
| Gemma 4 26B A4B it (base) | 26B / 4B activos | no disponible | Modelo generalista de Google | no disponible | Hugging Face |
| Sundance-26B-A4B-it-qat-DPO-DPO (versión completa) | 26B / 4B activos | no disponible | Afinado adicional (DPO) del mismo linaje | no disponible | Hugging Face |
| Sundance-26B-A4B-it-qat-DPO-DPO-DPO-GGUF (compacta) | 26B / 4B activos en Q4_0 | no disponible | Misma línea, formato listo para ejecutar | no disponible | Hugging Face |

No hay datos de benchmarks que permitan comparar calidad con alternativas de la misma tarea.

## Limitaciones y advertencias

- Contenido para adultos: el modelo fue entrenado parcialmente con literatura adulta y se marca como no apto para todos los públicos (nsfw, not-for-all-audiences); requiere evaluación previa a cualquier despliegue en producción.
- Licencia no declarada: sin licencia explícita no pueden concederse permisos comerciales; deben verificarse las condiciones del modelo base (Gemma 4) antes de cualquier uso comercial.
- Sesgos de dominio: el ajuste está fuertemente orientado a la frontera del siglo XIX y a prosa victoriana; puede producir vocabulario o cadencia anacrónica o inadecuada fuera de su nicho.
- Riesgo de alucinación: la información disponible no reporta evaluaciones de fidelidad factual; al ser un modelo narrativo, no es fiable para consultas factuales.
- Alcance lingüístico limitado a inglés y español.
- Longitud de contexto no disponible: no puede garantizarse el uso con ventanas largas más allá de la recomendación del autor sobre memoria.
- Configuración sensible: el autor advierte de mantener DRY sampling desactivado cuando el razonamiento esté activo, para no penalizar frases repetidas entre pensamiento y respuesta.
- Recuento de parámetros sin verificar según la fuente: no debe inferirse VRAM o tamaño exacto de pesos a partir de la nomenclatura sin comprobación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphawolfdev/Sundance-26B-A4B-it-qat-DPO
- Versión completa: https://huggingface.co/alphawolfdev/Sundance-26B-A4B-it-qat-DPO-DPO
- Versiones GGUF: https://huggingface.co/alphawolfdev/Sundance-26B-A4B-it-qat-DPO-DPO-DPO-GGUF
- Modelo base: https://huggingface.co/alphawolfdev/gemma-4-26B-A4B-it-qat-q4_0-unquantized-uncensored-heretic-v2
- Dataset Timberline: no disponible (enlace no proporcionado)
- Dataset The Irish Penny Journal: no disponible (enlace no proporcionado)
- Dataset Sundance-26B-DPO-SFW: no disponible (enlace no proporcionado)
