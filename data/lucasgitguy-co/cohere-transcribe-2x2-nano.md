# Lucasgitguy-co/cohere-transcribe-2x2-nano

## Resumen

`cohere-transcribe-2x2-nano` es un modelo de reconocimiento automático del habla (ASR) de 456 millones de parámetros derivado por ajuste fino de Cohere Transcribe 2 Nano, un modelo base de Cohere. Lo desarrolla el usuario de Hugging Face Lucasgitguy-co como versión independiente y ampliada: mantiene intactas las prestaciones del modelo original (detección de idioma, marcas de tiempo a nivel de palabra y modos de transcripción limpio y verbatim) y añade dos idiomas que el original no cubre, galés (cy) y suajili (sw), hasta un total de 16 idiomas.

El problema que aborda es concreto: el modelo original de Cohere obtiene tasas de error de palabra superiores al 100 % en galés y suajili, lo que lo hace inutilizable en esos idiomas. Esta versión reduce el error a 28,2-28,5 % en galés y 16,9-23,8 % en suajili según el conjunto de evaluación, con un coste medido de degradación de entre 0,4 y 0,7 puntos en neerlandés, polaco, portugués y vietnamita.

Es relevante ahora porque demuestra que un ajuste fino ligero sobre un modelo ASR pequeño puede habilitar idiomas de bajos recursos con un peso de 0,91 GB en safetensors (0,53 GB en GGUF Q8_0), ejecutable en portátiles Apple silicon, CPUs de cuatro núcleos y GPUs de gama de entrada como una Tesla T4, con velocidades de entre 10x y 118x tiempo real según la plataforma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de secuencia a secuencia para ASR; clase `AutoModelForSpeechSeq2Seq`) |
| Parametros totales | 456.018.823 (456 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | safetensors fp32; GGUF F16 y Q8_0; MLX 8-bit |
| Idiomas soportados | 16: ar, cy, de, el, en, es, fr, it, ja, ko, nl, pl, pt, sw, vi, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF, MLX |

## Arquitectura y entrenamiento

No se detalla en la información disponible la arquitectura interna del modelo (tipo de encoder, decoder, mecanismo de atención o longitud máxima de audio). Los metadatos indican que es un modelo de secuencia a secuencia para ASR cargable con `AutoModelForSpeechSeq2Seq` y un procesador `AutoProcessor`, y que requiere transformers 5.27.1 o superior. La clase de modelo en el Hub es `cohere_asr_v2` y los pesos suman 456 M de parámetros con un repositorio de 0,9 GB.

El entrenamiento consiste en un ajuste fino sobre `CohereLabs/cohere-transcribe-2.0-nano` orientado a incorporar galés y suajili. Los conjuntos de datos declarados son `google/fleurs`, `fixie-ai/common_voice_17_0` y `espnet/yodas2.1`. No se especifica el número de tokens, horas de audio, composición exacta del dataset ni si se aplicó RLHF o DPO. El autor documenta una restricción explícita durante el entrenamiento: ningún idioma original debía empeorar de forma medible en FLEURS, restricción que el modelo incumple en cuatro idiomas (neerlandés, polaco, portugués y vietnamita) por entre 0,4 y 0,7 puntos. Como innovación destacable, la model card detalla una solución alternativa para la decodificación con `cy` y `sw`, ya que el `processor.decode` estándar de transformers rechaza esos códigos por su lista fija de idiomas; se propone decodificar directamente con `processor.tokenizer.batch_decode` tras eliminar la clave `audio_chunk_index`.

## Capacidades

- Transcripción de voz a texto en 16 idiomas: árabe, galés, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, suajili, vietnamita y chino.
- Detección automática de idioma.
- Marcas de tiempo a nivel de palabra (word timestamps), con un desplazamiento medio de 5 ms respecto al modelo original, medido sobre 1.906 fronteras de palabra en los clips de referencia de Cohere.
- Dos modos de transcripción: limpio (clean) y verbatim.
- Procesamiento por fragmentos de audio (`audio_chunk_index`) pensado para entradas largas.
- Soporte de despliegue en tres formatos: Python con transformers, GGUF (Windows, Linux, macOS) y MLX 8-bit para Apple silicon.
- No es un modelo generativo generalista: no tiene capacidades de razonamiento, código, tool calling ni visión declaradas.

## Casos de uso

- Transcripción de reuniones y notas de voz en español o inglés: el modelo ofrece marcas de tiempo por palabra y modo verbatim, útiles para actas con atribución temporal y para sincronizar subtítulos o indexar grabaciones.
- Subtitulado con revisión humana en galés y suajili: con tasas de error de palabra de 28,2-28,5 % en galés y 16,9-23,8 % en suajili, sirve como primera pasada que reduce drásticamente el trabajo manual frente al 103-111 % de error del modelo original.
- Búsqueda y recuperación sobre archivos de audio: el word timestamping permite indexar documentos de audio palabra por palabra y construir búsqueda por consulta sobre horas de grabación.
- Despliegue en portátiles Apple silicon para transcripción local: la build MLX 8-bit ocupa 0,56 GB, consume 3,9 GB de pico y procesa entre 31x y 52x tiempo real según el autor, lo que permite transcribir en local sin enviar audio a terceros.
- Inferencia en CPU para prototipado y servidores sin GPU: la build GGUF Q8_0 ocupa 0,53 GB y, en las máquinas gratuitas de GitHub de cuatro núcleos, alcanza 8x-9x tiempo real consumiendo 0,8-0,9 GB de pico.
- Procesamiento por lotes en GPU de gama baja: en una Tesla T4, la build GGUF Q8_0 alcanza 118x tiempo real con 0,7 GB de memoria; encaja en pipelines de transcripción masiva con presupuesto reducido.
- Atención al cliente o telefonía: la detección de idioma y el modo limpio permiten transcribir llamadas en los 16 idiomas soportados y alimentar sistemas de clasificación o análisis de sentimiento basados en texto.

## Benchmarks y rendimiento

Tasas de error de palabra en porcentaje (menor es mejor; error de carácter para japonés, coreano y chino). Galés y suajili evaluados sobre los mismos clips y método de puntuación que los modelos Rumble del autor:

| Test | Original Nano | Rumble 2.1 | Rumble 2.2 | Rumble 2.3 | 2x2 Nano |
|---|---:|---:|---:|---:|---:|
| Galés, FLEURS | 103.7 | 38.2 | 36.4 | 33.4 | **28.2** |
| Galés, Common Voice | 106.3 | 56.0 | 38.3 | 34.0 | **28.5** |
| Suajili, FLEURS | 93.7 | 26.6 | 28.4 | 30.8 | **16.9** |
| Suajili, Common Voice | 111.1 | 47.5 | 42.6 | 44.8 | **23.8** |

Los 14 idiomas originales, 300 clips de test de FLEURS por idioma:

| Idioma | Original Nano | 2x2 Nano | Cambio, intervalo 95 % | Valoración |
|---|---:|---:|---:|---|
| Árabe | 11.1 | 11.3 | -0.4 a +0.6 | sin cambio claro |
| Chino | 9.2 | 9.6 | -0.1 a +0.8 | sin cambio claro |
| Neerlandés | 5.6 | 6.0 | +0.1 a +0.8 | peor |
| Inglés | 4.8 | 5.0 | -0.0 a +0.5 | sin cambio claro |
| Francés | 4.8 | 4.9 | -0.3 a +0.5 | sin cambio claro |
| Alemán | 4.0 | 4.3 | -0.1 a +0.7 | sin cambio claro |
| Griego | 8.0 | 8.5 | -0.0 a +0.9 | sin cambio claro |
| Italiano | 2.1 | 2.2 | -0.1 a +0.4 | sin cambio claro |
| Japonés | 4.2 | 4.3 | -0.3 a +0.5 | sin cambio claro |
| Coreano | 5.1 | 4.9 | -0.4 a -0.00 | mejor |
| Polaco | 6.1 | 6.8 | +0.1 a +1.3 | peor |
| Portugués | 3.9 | 4.3 | +0.2 a +0.7 | peor |
| Español | 3.3 | 3.5 | -0.2 a +0.4 | sin cambio claro |
| Vietnamita | 5.2 | 5.5 | +0.1 a +0.7 | peor |

En 200 clips de Common Voice por idioma, un tipo de grabación más difícil, el cambio es mayor: neerlandés de 2,9 a 4,9; vietnamita de 8,6 a 11,6; polaco de 6,8 a 7,9; griego de 14,2 a 14,9.

Comparación entre builds (error en porcentaje sobre 20 clips de FLEURS por idioma, un clip cada vez; velocidad en segundos de audio por segundo de cómputo):

| Build | Galés | Suajili | Neerlandés | Inglés | Polaco | Griego | Velocidad | Memoria |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Safetensors, fp32 | 24.0 | 15.3 | 6.0 | 6.4 | 5.6 | 8.0 | 20-29x | 3.4 GB |
| GGUF F16 | 24.2 | 14.9 | 6.0 | 6.4 | 5.6 | 8.0 | 31-49x | no medido |
| GGUF Q8_0 | 23.8 | 14.9 | 6.0 | 6.4 | 5.1 | 8.0 | 10-48x | no medido |
| MLX 8-bit | 24.4 | 16.1 | 6.2 | 6.4 | 5.6 | 8.2 | 31-52x | 3.9 GB |
| GGUF Q8_0, Windows, solo CPU | 24.2 | 14.4 | 6.0 | 6.4 | 5.6 | 8.0 | 8x | 0.8 GB |
| GGUF Q8_0, Linux, solo CPU | 24.0 | 14.9 | 6.0 | 6.4 | 5.6 | 8.2 | 9x | 0.9 GB |
| GGUF Q8_0, Linux, Tesla T4 | 23.8 | 14.9 | 6.0 | 6.4 | 5.6 | 8.0 | 118x | 0.7 GB |

Las cuatro primeras filas se midieron en un MacBook Air M4; las de solo CPU en máquinas gratuitas de GitHub de cuatro núcleos y la Tesla T4 en Kaggle. El autor advierte que las velocidades en Mac variaron mucho entre ejecuciones (Q8_0 bajó a 10x en una y superó 30x en otras) y recomienda tratar GGUF y MLX como igual de rápidos en Mac.

## Requisitos de hardware

- VRAM estimada: 0,7 GB en Tesla T4 con GGUF Q8_0 (sin contar la memoria de la propia GPU); 3,4 GB de pico con safetensors fp32; 3,9 GB de pico con MLX 8-bit.
- GPU recomendadas: Tesla T4 para la build GGUF Q8_0, con 118x tiempo real; no se han publicado mediciones en A100, H100 ni RTX 4090.
- GPU de consumo: el modelo cabe holgadamente en cualquier GPU de consumo, ya que el formato de mayor peso (safetensors fp32) ocupa 0,91 GB en disco y 3,4 GB de pico en memoria. No se especifica compatibilidad con GPUs concretas de consumo.
- CPU: la build GGUF Q8_0 funciona en CPU de cuatro núcleos a 8x-9x tiempo real con 0,8-0,9 GB de pico, medido en máquinas de GitHub.
- Apple silicon: la build MLX 8-bit ocupa 0,56 GB y alcanza 31x-52x tiempo real en un MacBook Air M4.
- Despliegue: transformers 5.27.1 o superior para safetensors; GGUF para Windows, Linux y macOS; MLX 8-bit para Apple silicon. No se documenta integración con vLLM, TGI, Ollama o llama.cpp de forma explícita.
- Latencia y throughput: ver tabla de builds; rangos de 8x a 118x tiempo real según plataforma.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| cohere-transcribe-2x2-nano | 456 M | 16 (incluye cy y sw) | apache-2.0 | Hugging Face (safetensors, GGUF, MLX) | Objeto de esta ficha; error de 28,2-28,5 % en galés y 16,9-23,8 % en suajili |
| CohereLabs/cohere-transcribe-2.0-nano | 456 M | 14 (sin cy ni sw) | apache-2.0 (según la model card de derivados; no verificado en la fuente original) | Hugging Face | Modelo base; error superior al 100 % en galés y suajili, pero sin degradación en los 14 idiomas originales |
| Rumble 2.3 (Lucasgitguy-co) | no disponible | no disponible | no disponible | Hugging Face | Modelo del mismo autor orientado a galés y suajili; galés 33,4 / 34,0 y suajili 30,8 / 44,8 en FLEURS y Common Voice |
| Rumble 2.2 (Lucasgitguy-co) | no disponible | no disponible | no disponible | Hugging Face | Iteración previa; galés 36,4 / 38,3 y suajili 28,4 / 42,6 |

No se han identificado en la información disponible otras alternativas de ASR small multilingüe comparables en parámetros y licencia.

## Limitaciones y advertencias

- Calidad insuficiente para subtítulos sin revisión en los idiomas añadidos: más de una palabra de cada cuatro es errónea en galés y entre una de cada seis (FLEURS) y una de cada cuatro (Common Voice) en suajili. El autor lo recomienda para búsqueda o primer borrador.
- Errores en números: se documenta el caso de "120" transcrito como "170" en un clip de prueba.
- Degradación de los idiomas originales en neerlandés, polaco, portugués y vietnamita, entre 0,4 y 0,7 puntos en FLEURS y más en Common Voice (neerlandés de 2,9 a 4,9; vietnamita de 8,6 a 11,6; polaco de 6,8 a 7,9; griego de 14,2 a 14,9). Si solo se necesitan los 14 idiomas originales, el autor recomienda usar el modelo de Cohere.
- No es un modelo oficial de Cohere: la model card declara explícitamente que es una versión independiente no fabricada, revisada ni soportada por Cohere.
- Fricción de integración en transformers: `processor.decode(..., audio_chunk_index=...)` rechaza los códigos `cy` y `sw`, por lo que hay que decodificar con `processor.tokenizer.batch_decode` tras eliminar la clave `audio_chunk_index`, y usar la última línea de decodificación tal como la documenta el autor.
- Requiere transformers 5.27.1 o superior, lo que puede romper entornos con versiones anteriores fijadas.
- Variabilidad de rendimiento en Apple silicon: las velocidades de las builds GGUF y MLX variaron entre ejecuciones (Q8_0 de 10x a más de 48x), por lo que las cifras de throughput no son estables.
- Licencia apache-2.0, que permite uso comercial con atribución y sin copyleft; no se declaran restricciones adicionales de uso.
- No hay resultados de benchmarks en tareas distintas de ASR; no se declara soporte de razonamiento, código, tool calling ni visión.
- Sesgos: no se documentan análisis de sesgos demográficos, de acento o de dominio de grabación; los conjuntos de evaluación (FLEURS, Common Voice) ya introducen sesgos de estilo y canal de grabación, y el rendimiento en audio telefónico o con ruido no está medido.
- Alucinación: no se documentan tasas de alucinación ni comportamiento en silencios, música o audio no verbal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/cohere-transcribe-2x2-nano
- Build GGUF: https://huggingface.co/Lucasgitguy-co/cohere-transcribe-2x2-nano-GGUF
- Build MLX 8-bit: https://huggingface.co/Lucasgitguy-co/cohere-transcribe-2x2-nano-MLX
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Modelos Rumble del mismo autor: https://huggingface.co/Lucasgitguy-co/Rumble-2.3
- Dataset google/fleurs: no disponible como URL directa en la búsqueda
- Dataset fixie-ai/common_voice_17_0: no disponible como URL directa en la búsqueda
- Dataset espnet/yodas2.1: no disponible como URL directa en la búsqueda
- Paper, blog o demo oficiales: no disponibles
