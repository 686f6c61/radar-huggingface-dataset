# alexc09/Qwen3.5-0.8B-Tags-Gist-Summary-LiteRT

## Resumen

Qwen3.5-0.8B-Tags-Gist-Summary-LiteRT es una adaptación cuantizada y empaquetada para ejecución en dispositivo (on-device) del modelo alexc09/Qwen3.5-0.8B-Tags-Gist-Summary, desarrollado por el usuario alexc09. Se trata de un modelo pequeño de 0,8 mil millones de parámetros derivado de la familia Qwen3.5, especializado en una tarea muy concreta: extraer etiquetas temáticas (tags), generar un resumen de una línea (gist) y producir resúmenes por puntos clave a partir de transcripciones de grabaciones de voz. El formato de distribución es LiteRT-LM, el runtime de Google para modelos en Android, con pesos cuantizados a int8.

El modelo resuelve un problema acotado pero real: procesar transcripciones largas de audio (de 1 a 5 horas) en un teléfono móvil, troceándolas en fragmentos de unos 15 minutos para etiquetar y resumir cada parte, y luego fusionar los resultados en un conjunto único de etiquetas y un gist global. La ventana de contexto se ha recortado deliberadamente a 4096 tokens (frente a los 262k del Qwen3.5 0.8B base) para mantener el consumo de memoria y la latencia dentro de los límites de un dispositivo móvil.

Es relevante ahora porque ejemplifica una tendencia creciente: modelos base pequeños, afinados para tareas muy específicas y empaquetados para inferencia local en hardware de consumo, evitando la dependencia de la nube. El repositorio ocupa 3,5 GB, aunque el archivo de pesos int8 concreto pesa unos 890 MB. La licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5 (incluye capas GatedDeltaNet) |
| Parámetros totales | 0,8 mil millones (aproximado, según nombre del modelo) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (recortada desde 262k del base) |
| Tipos de cuantización | int8 channel-wise en capas fully-connected y embedding; capas GatedDeltaNet in_proj_a/in_proj_b en float |
| Idiomas soportados | en, zh, es, fr, ja, ko (incluye lectura de grabaciones mixtas chino-inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT-LM (.litertlm), archivo int8 de 890.245.584 bytes |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5 0.8B, un transformer de la familia Qwen con capas GatedDeltaNet (un mecanismo de atención lineal híbrido). Sobre esa base, el autor realizó un ajuste fino supervisado específico para cuatro tipos de petición: etiquetado con gist por fragmento, fusión de etiquetas y gists entre fragmentos, puntos clave por fragmento y generación de resumen global con gist. El dataset de entrenamiento es alexc09/voice-recording-transcripts-tags-summaries, compuesto por transcripciones de grabaciones de voz con sus etiquetas y resúmenes asociados. No se especifica en la información disponible el número de tokens de entrenamiento ni si se aplicaron técnicas de RLHF o DPO.

La innovación técnica principal es la conversión a LiteRT-LM con cuantización int8 selectiva y la inclusión de 11 tamaños de prefill (1024, 512, ..., 2, 1) para optimizar la latencia en Android. El modelo se entrena para emitir JSON en las respuestas de etiquetas y gist, pero texto plano en los resúmenes, decisión tomada porque el JSON se rompía aproximadamente un tercio de las veces en modelos pequeños de teléfono. Cada petición es un chat nuevo con un mensaje de sistema fijo y la plantilla de chat de Qwen3.5 con el bloque de razonamiento desactivado (etiquetas think vacías).

## Capacidades

- Generación de etiquetas temáticas (0 a 5) a partir de una transcripción y una lista de etiquetas existentes, con posibilidad de sugerir etiquetas nuevas.
- Generación de un gist: resumen de una sola frase de como máximo 45 caracteres (unas 22 en chino, japonés o coreano).
- Fusión de etiquetas y gists de múltiples fragmentos en un resultado único para grabaciones largas (1 a 5 horas).
- Generación de puntos clave por fragmento de unos 12 minutos.
- Generación de un resumen global (overview) con su propio gist a partir de los puntos clave de todos los fragmentos.
- Salida en JSON para etiquetas y gist; salida en texto plano para resúmenes.
- Modo "tag list only" para restringir las etiquetas a la lista proporcionada por el usuario.
- Capacidades multilingües en inglés, chino simplificado, coreano, japonés, español y francés, incluyendo transcripciones mixtas chino-inglés.
- No es un modelo de chat general: solo está entrenado para los cuatro tipos de petición descritos.

## Casos de uso

- Etiquetado automático de grabaciones de voz en aplicaciones móviles: el modelo recibe la transcripción y una lista de etiquetas existentes, y devuelve entre 0 y 5 etiquetas más un gist, todo en JSON, lo que facilita su integración directa en la interfaz de la app.
- Resumen de reuniones largas en el teléfono: para una grabación de una hora, la app trocea la transcripción en fragmentos de unos 15 minutos (3.000 tokens), obtiene etiquetas y gists por fragmento, y luego invoca la petición de fusión para producir un resultado único sin salir del dispositivo.
- Generación de notas de voz con puntos clave: el modelo produce puntos clave por fragmento de unos 12 minutos (2.400 tokens de entrada, hasta 384 tokens de salida) y un overview final, útil para apps de notas o diarios personales.
- Procesamiento de audio sin conexión ni envío a la nube: al ejecutarse con LiteRT-LM en Android (GPU o CPU), permite aplicaciones de privacidad estricta donde las transcripciones no pueden salir del teléfono.
- Organización de archivos de audio en bibliotecas personales: las etiquetas y gists generados permiten indexar y buscar grabaciones por tema sin intervención manual.
- Soporte multilingüe en apps de productividad: con cobertura de inglés, chino, coreano, japonés, español y francés, puede desplegarse en aplicaciones internacionales que gestionen grabaciones en varios idiomas, incluidas mezclas chino-inglés.
- Filtrado y clasificación previa de contenido: el modo "tag list only" permite usar el modelo como clasificador restringido a un vocabulario controlado de etiquetas, descartando en la app cualquier etiqueta que no esté en la lista.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card sí incluye datos de latencia y memoria medidos en CPU: con contexto de 32k, las peticiones cortas pasaron de 7 s a 19 s y la memoria de unos 2,5 GB a unos 5 GB; con contexto de 8k, la velocidad por petición fue similar, con 0,4 GB más de memoria y sin mejora en la calidad de las etiquetas. Por eso se mantuvo la ventana de 4k. En las pruebas del autor en español, japonés, coreano y francés, el 97,5 % de las etiquetas devueltas en modo "tag list only" estaban en la lista, y 2 de 132 peticiones añadieron una etiqueta que no estaba.

## Requisitos de hardware

- VRAM/memoria estimada: el archivo int8 ocupa unos 890 MB; en CPU con contexto de 4k el consumo ronda los 2,5 GB según las mediciones del autor (contexto de 32k elevaba el uso a unos 5 GB).
- GPU recomendadas: no se especifican modelos de GPU de escritorio; el runtime objetivo es Android con LiteRT-LM 0.19.1 (paquete com.google.ai.edge.litertlm:litertlm-android:0.19.1), con ejecución en GPU o CPU del dispositivo.
- Cabe en hardware de consumo: sí, está diseñado para teléfonos móviles; no se detallan requisitos mínimos de GPU móvil.
- Opciones de despliegue: LiteRT-LM en Android; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: en CPU, peticiones cortas con contexto de 4k alrededor de 7 s; con contexto de 32k, unos 19 s. No se proporcionan cifras de throughput en GPU móvil.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-Tags-Gist-Summary-LiteRT | 0,8B | 4096 | Etiquetado y resumen de transcripciones, on-device | Apache 2.0 | Hugging Face (LiteRT-LM) |
| LFM2.5 1.2B | 1,2B | no disponible | Modelo de teléfono usado por la misma app para resúmenes | no disponible | no disponible |
| Qwen3.5 0.8B (base) | 0,8B | 262k | Modelo generalista | no disponible | no disponible |

La model card menciona LFM2.5 1.2B como el otro modelo de teléfono que usa la app del autor, y señala que los resúmenes en JSON de ese modelo se rompían aproximadamente un tercio de las veces, motivo por el que este modelo usa texto plano para resúmenes. No se dispone de más datos comparativos.

## Limitaciones y advertencias

- No es un modelo de chat general: solo está entrenado para los cuatro tipos de petición de la app; usarlo fuera de ese ámbito producirá resultados poco fiables.
- Los resúmenes no son del todo fiables: según el autor, a veces mezclan hechos.
- Ventana de contexto reducida a 4096 tokens, lo que obliga a trocear las transcripciones (unos 3.000 tokens para etiquetas, unos 2.400 para puntos clave) y a gestionar la fusión en la aplicación.
- En modo "tag list only", aunque el 97,5 % de las etiquetas estaban en la lista, algunas peticiones añadieron etiquetas no listadas; la app del autor descarta cualquier etiqueta que no esté en la lista, por lo que se recomienda replicar ese filtrado.
- El gist está limitado a 45 caracteres (unas 22 en chino, japonés o coreano), lo que restringe la cantidad de información que puede contener.
- Dependencia de un runtime específico (LiteRT-LM 0.19.1 en Android), lo que limita su uso a ese ecosistema.
- No se han publicado benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, por lo que no es posible comparar su calidad de forma objetiva con otros modelos.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5 del que deriva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alexc09/Qwen3.5-0.8B-Tags-Gist-Summary-LiteRT
- Modelo base (checkpoint): https://huggingface.co/alexc09/Qwen3.5-0.8B-Tags-Gist-Summary
- Carpeta pipeline (datos, entrenamiento, conversión y evaluaciones): https://huggingface.co/alexc09/Qwen3.5-0.8B-Tags-Gist-Summary/tree/main/pipeline
- Dataset: https://huggingface.co/datasets/alexc09/voice-recording-transcripts-tags-summaries
