# davia1337/Fonlume-3-Compose-3B

## Resumen

Fonlume 3 Compose 3B es un adaptador LoRA experimental de tipo MLX para edición y limpieza de dictado, desarrollado por Davi Antonio de Oliveira (davia1337), investigador independiente. No es un modelo de pesos completos: se trata de un adaptador de rango 8 montado sobre una base cuantizada Nanbeige4.3-3B, orientado a tomar transcripciones en bruto (con disfluencias, repeticiones y errores de dictado) y devolver un borrador limpio sin responder a las preguntas contenidas en el texto.

El modelo resuelve un problema acotado: la posprocesado de dictado local en Apple Silicon para portugués de Brasil, inglés y dictado mixto. Su relevancia radica en el enfoque minimalista (425.984 parámetros entrenables) y en que toda la inferencia se ejecuta en local sobre MLX, con 2,49 GB de base cuantizada. La versión C1 amplía el límite de salida de 96 a 288 tokens para manejar mensajes largos, a costa de reescribir con más libertad los textos ya limpios.

La ficha documenta un checkpoint experimental (C1) con métricas internas de desarrollo, sin benchmarks públicos estandarizados. El autor advierte explícitamente de que las 20 situaciones de desarrollo no permiten establecer una mejora general de calidad de escritura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rank 8, query y value) sobre transformer Nanbeige4.3-3B |
| Parametros totales | 425.984 parametros entrenables (adaptador); pesos base no incluidos en el repo |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el limite de salida es de 288 tokens en C1, 96 en N2) |
| Tipos de cuantizacion | Base MLX en 4, 6 y 8 bits (2,49 GB la variante de 4 bits) |
| Idiomas soportados | Portugues (Brasil) e ingles; aleman solo exploratorio |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (libreria mlx); adaptador LoRA, sin pesos fundacionales |
| Modelo base | Nanbeige/Nanbeige4.3-3B (relacion: adapter) |
| Dataset de entrenamiento | davia1337/Fonlume-3-Messages |
| Tamano del repo | 0,0 GB (solo adaptador y metadatos) |

## Arquitectura y entrenamiento

El adaptador aplica actualizaciones LoRA de rango 8 sobre las proyecciones query y value, compartidas entre dos pasadas por los bloques 18 a 21 del transformer base Nanbeige4.3-3B. La base permanece congelada y cuantizada en MLX. El entrenamiento continuo desde el checkpoint Fonlume 2 Edit con 319 entradas sinteticas de entrenamiento, 20 entradas de desarrollo y 72 repeticiones cortas de entrenamiento. Se usó AdamW con batch 4, tasa de aprendizaje 0,00014, semilla 742 y dos épocas sobre una Apple M4 Pro. La pérdida de validación mínima se alcanzó en el paso 40 de 160.

No hay datos publicados sobre el número de tokens de la base Nanbeige4.3-3B ni sobre la composición de su dataset original. El adaptador no incluye pesos fundacionales ni grabaciones de micrófono; el autor indica que las continuaciones CUDA experimentales de mayor tamano son checkpoints distintos. La innovación técnica principal es el entrenamiento de un corrector de dictado de muy bajo coste computacional que preserva preguntas en lugar de responderlas, con selección de checkpoint basada en 20 situaciones de desarrollo.

## Capacidades

- Limpieza de dictado: elimina disfluencias, repeticiones y muletillas de transcripciones en bruto.
- Edición de texto: reescribe borradores manteniendo el contenido semántico y las preguntas sin responderlas.
- Preservación de preguntas: no contesta al usuario, solo reformula el texto dictado.
- Dictado mixto portugués-inglés: soporta entradas que mezclan ambos idiomas.
- Generación de texto general: hereda las capacidades del transformer base Nanbeige4.3-3B.
- Inferencia local en Apple Silicon mediante MLX, con generación en caliente de 464 ms de mediana en M4 Pro.
- Sin soporte documentado de tool calling, function calling ni razonamiento multi-paso.
- Sin capacidades de visión ni audio: el modelo procesa únicamente texto.

## Casos de uso

- Limpieza de notas de voz: el adaptador convierte una transcripción con repeticiones y correcciones en un borrador legible, adecuado para usuarios que dictan mensajes largos en portugués o inglés.
- Posprocesado de dictado en aplicaciones de escritorio para macOS: al ejecutarse sobre MLX con base de 2,49 GB, puede integrarse en herramientas locales de productividad sin enviar datos a la nube.
- Preparación de correos y mensajes profesionales: reformula un dictado informal en un texto más estructurado, preservando las preguntas que el usuario quiera plantear al destinatario.
- Soporte a la redacción bilingüe portugués-inglés: útil para profesionales que alternan idiomas en una misma nota o mensaje.
- Prototipado de asistentes de escritura experimentales: su tamano reducido y su licencia Apache 2.0 permiten experimentar con adaptadores LoRA sobre bases cuantizadas sin infraestructura GPU.
- Investigación en corrección de ASR: sirve como referencia para estudiar la relación entre limpieza de dictado y fidelidad de cifras, dado que el autor documenta fallos de conservación de cantidades (por ejemplo, mantener "nove" tras una corrección explícita a "onze").
- Evaluación de pipelines de edición local: el repositorio incluye scripts reproducibles (`fonlume.py edit --mode compose`) para comparar checkpoints en Apple Silicon.

## Benchmarks y rendimiento

Datos de desarrollo publicados por el autor (texto únicamente, límite de 96 tokens, generación greedy MLX, sin salvaguardas de editor). La primera columna enlaza el benchmark o protocolo. Mayor es mejor excepto en alarmas y recuentos de daño.

| Evaluacion | N2 | Compose C1 |
|---|---:|---:|
| NexoCorpus, exacto | 95/108 | 77/108 |
| UtterMark, exacto | 57/102 | 69/102 |
| UtterMark, alarmas | 24 | 24 |
| UtterMark suplemento aleman, exacto | 30/34 | 26/34 |
| Dictation Cleanup, sin cambios | 167/184 | 133/184 |
| Dictation Cleanup, ediciones exactas | 28/190 | 23/190 |
| Dictation Cleanup, marcas de daño | 29 | 89 |
| AASR-Bench, ediciones exactas en transcripcion inglesa | 2/353 | 1/353 |

En mensajes largos (14 mensajes de desarrollo con disfluencias), la distancia mediana de caracteres a una referencia única bajó del 39,5 % en N2 al 26,6 % con cambio de prompt y al 15,0 % con Compose. Los tres sistemas coincidieron en cero referencias reescritas exactas; Compose conservó los seis controles limpios. La generación en caliente mediana fue de 464 ms en M4 Pro frente a 358 ms en N2. En mensajes cortos, C1 modificó 12 de 60 entradas limpias y 51 de 184 en la prueba externa de limpieza en inglés. Estos datos provienen de 20 situaciones usadas para seleccionar el checkpoint y no establecen una mejora general de calidad. No se han publicado resultados de benchmarks públicos estandarizados (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/espacio unificado: la base MLX cuantizada a 4 bits requiere 2,49 GB; las variantes de 6 y 8 bits requieren más memoria no especificada.
- GPU recomendadas: Apple Silicon (M4 Pro documentado para entrenamiento e inferencia). No hay soporte documentado para CUDA en este checkpoint; el autor menciona continuaciones CUDA experimentales como checkpoints distintos.
- Cabe en GPU de consumo: sí, en Apple Silicon con memoria unificada suficiente para la base de 4 bits.
- Opciones de despliegue: MLX con Python 3.12 y uv; scripts `v2edit.nanbeige_base` y `fonlume.py edit --mode compose`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: generación en caliente mediana de 464 ms en M4 Pro; sin datos de throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fonlume 3 Compose 3B (C1) | 425.984 entrenables (LoRA) | no disponible | Ver tabla de benchmarks de desarrollo | Apache 2.0 | Hugging Face, MLX |
| Fonlume 2 Edit 3B (N2) | Adaptador LoRA sobre la misma base | no disponible | Mejor en textos limpios y en NexoCorpus exacto (95/108) | Apache 2.0 | Hugging Face, MLX |
| Nanbeige4.3-3B (base) | 3B (aproximado por denominacion) | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| Nanbeige4.3-3B-MLX-4bit | Base cuantizada | no disponible | no disponible | no disponible en la informacion | Hugging Face (Xylolabs) |

La comparación con modelos de limpieza de dictado de otros autores no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de reescritura excesiva: en mensajes cortos ya limpios, C1 modificó 12 de 60 entradas internas y 51 de 184 en la prueba externa en inglés; para copia exacta el autor recomienda N2.
- Fallos de fidelidad numérica: el autor documenta casos en los que se mantiene una cantidad incorrecta tras una corrección explícita del hablante; hay que revisar cada número y cada compromiso antes de compartir el texto.
- Marcas de daño elevadas: 89 marcas en Dictation Cleanup frente a 29 en N2, lo que indica mayor propensión a introducir cambios no deseados.
- Sesgos conocidos: no documentados en la información disponible.
- Limitaciones de contexto e idioma: sin longitud de contexto publicada; alemán solo exploratorio; sin soporte de audio real (el benchmark AASR es un proxy literal sobre texto).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el adaptador depende de la licencia de la base Nanbeige4.3-3B, no detallada en la información disponible; deben revisarse LICENSE y NOTICE del repositorio.
- Caveat de producción: checkpoint experimental con cero descargas y cero likes en el momento de la consulta; las métricas provienen de 20 situaciones de desarrollo y no constituyen una validación general.
- Dependencia de plataforma: la ruta documentada es MLX en Apple Silicon; no hay garantías de funcionamiento en CUDA ni en otras pilas de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davia1337/Fonlume-3-Compose-3B
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Base MLX 4/6/8 bits: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-4bit/tree/ba34e6093c3b7342174bc1d9d10bb2f40cfec095
- Checkpoint previo Fonlume 2 Edit 3B: https://huggingface.co/davia1337/Fonlume-2-Edit-3B
- Dataset de mensajes: https://huggingface.co/datasets/davia1337/Fonlume-3-Messages
- Repositorio de código y diseño: https://github.com/davi-1337/nexo-model/tree/84e1775324878d313727cced65a7dbb18f8cb4a8/lab/compose
- Benchmark NexoCorpus/EditBench: https://github.com/davi-1337/nexo-model/tree/84e1775324878d313727cced65a7dbb18f8cb4a8/lab/editbench
- UtterMark: https://github.com/davi-1337/uttermark
- Dictation Cleanup Dataset: https://github.com/AbhishekBarali/dictation-cleanup-dataset
- AASR-Bench: https://huggingface.co/datasets/Andrew0425/AASR-Bench
- Log de entrenamiento: benchmarks/c1-training.json (en el repositorio del modelo)
- Mediciones de desarrollo: benchmarks/c1-dev.json (en el repositorio del modelo)
- Agregados externos: benchmarks/c1-external.json (en el repositorio del modelo)
