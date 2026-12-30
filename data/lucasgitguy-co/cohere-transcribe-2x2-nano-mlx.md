# Lucasgitguy-co/cohere-transcribe-2x2-nano-MLX

## Resumen

cohere-transcribe-2x2-nano-MLX es una versión modificada de Cohere Transcribe 2 Nano, un modelo de reconocimiento automático del habla (ASR) de 456 millones de parámetros desarrollado originalmente por Cohere Labs. La variante, publicada por el usuario Lucasgitguy-co, amplía el soporte de idiomas del original añadiendo galés (cy) y suajili (sw) a los 14 idiomas ya cubiertos, y se distribuye en formato MLX cuantizado a 8 bits para su ejecución en Macs con Apple silicon.

El modelo resuelve la transcripción de audio multilingüe con marcas de tiempo a nivel de palabra, detección de idioma y modos de salida limpio y verbatim heredados del original. Su relevancia radica en que permite ejecutar ASR de calidad razonable en hardware de consumo Apple sin GPU dedicada, con un tamaño de repo de 0,6 GB y un pico de memoria de proceso de 3,9 GB según el autor.

Se trata de un proyecto independiente no afiliado, revisado ni soportado por Cohere, distribuido bajo licencia Apache 2.0. El autor advierte explícitamente de que la extensión a galés y suajili degrada ligeramente el rendimiento en cuatro de los 14 idiomas originales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (basada en Cohere Transcribe 2 Nano, arquitectura Cohere ASR v2) |
| Parámetros totales | 456 M |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 8-bit (MLX); el proyecto ofrece además Safetensors fp32 y GGUF Q8_0/F16 |
| Idiomas soportados | 16: ar, cy, de, el, en, es, fr, it, ja, ko, nl, pl, pt, sw, vi, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX 8-bit); repo de 0,6 GB |

## Arquitectura y entrenamiento

El modelo deriva de Cohere Transcribe 2 Nano (Cohere ASR v2) y mantiene las cabezas de marcas de tiempo a nivel de palabra, la detección de idioma y los modos limpio y verbatim. Según el autor, todos los pesos fueron reentrenados excepto las cabezas de temporización de palabras y las estadísticas de batch-norm. No se detalla la arquitectura interna (transformer, encoder-decoder, etc.) en la información disponible.

Los datos de entrenamiento se componen de: 24.395 clips de galés procedentes de Common Voice 17 y 3.263 de FLEURS; 102.438 clips de suajili de Common Voice 17 y 2.998 de FLEURS; y 15.243 clips de los idiomas originales procedentes de YODAS, transcritos por Cohere Transcribe 2 (2B), cuyas probabilidades de palabra también se aprovecharon. No se indica el número total de tokens ni si hubo RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla en 16 idiomas, incluidos galés y suajili añadidos respecto al original.
- Marcas de tiempo a nivel de palabra (opción `--words`), con una desviación media de 5 ms respecto al modelo original medida sobre 1.906 límites de palabra.
- Detección automática de idioma.
- Modo limpio (`--clean`), que elimina muletillas, y modo verbatim heredado del original.
- Ejecución local en macOS con Apple silicon mediante la librería mlx-audio.
- No se documentan capacidades de visión, audio generativo, tool calling ni razonamiento multi-paso.

## Casos de uso

- Transcripción local en Mac: el modelo se ejecuta íntegramente en un MacBook Air M4 con un pico de memoria de 3,9 GB, lo que permite transcribir reuniones o notas de voz sin enviar audio a la nube.
- Búsqueda sobre archivos de audio: las marcas de tiempo a nivel de palabra permiten indexar transcripciones y localizar fragmentos concretos por palabra o frase.
- Primer borrador de subtítulos en galés o suajili: aunque la tasa de error es alta (28,2 % en galés FLEURS, 16,9 % en suajili FLEURS), el autor lo considera suficiente para un borrador que después se revisa.
- Procesamiento por lotes en CI o servidores sin GPU: la build GGUF Q8_0 alcanza 8x–9x en máquinas de 4 núcleos solo con CPU y 118x en una Tesla T4, lo que sirve para pipelines de transcripción masiva.
- Evaluación comparativa de ASR multilingüe: el modelo sirve como referencia para medir el impacto de añadir idiomas de bajos recursos a un modelo base.
- Prototipado de asistentes de voz en 16 idiomas con ejecución local y licencia permisiva Apache 2.0.

## Benchmarks y rendimiento

Tasa de error de palabra en porcentaje (tasa de error de carácter para ja, ko y zh); menor es mejor. Galés y suajili sobre los mismos clips de prueba que los modelos Rumble del autor.

| Prueba | Nano original | Rumble 2.3 | 2x2 Nano |
|---|---:|---:|---:|
| Galés, FLEURS | 103,7 | 33,4 | **28,2** |
| Galés, Common Voice | 106,3 | 34,0 | **28,5** |
| Suajili, FLEURS | 93,7 | 30,8 | **16,9** |
| Suajili, Common Voice | 111,1 | 44,8 | **23,8** |

Los 14 idiomas originales, 300 clips FLEURS por idioma:

| Idioma | Nano original | 2x2 Nano | Veredicto |
|---|---:|---:|---|
| Árabe | 11,1 | 11,3 | sin cambio claro |
| Chino | 9,2 | 9,6 | sin cambio claro |
| Neerlandés | 5,6 | 6,0 | peor |
| Inglés | 4,8 | 5,0 | sin cambio claro |
| Francés | 4,8 | 4,9 | sin cambio claro |
| Alemán | 4,0 | 4,3 | sin cambio claro |
| Griego | 8,0 | 8,5 | sin cambio claro |
| Italiano | 2,1 | 2,2 | sin cambio claro |
| Japonés | 4,2 | 4,3 | sin cambio claro |
| Coreano | 5,1 | 4,9 | mejor |
| Polaco | 6,1 | 6,8 | peor |
| Portugués | 3,9 | 4,3 | peor |
| Español | 3,3 | 3,5 | sin cambio claro |
| Vietnamita | 5,2 | 5,5 | peor |

En Common Voice (200 clips por idioma) la degradación es mayor: neerlandés 2,9→4,9, vietnamita 8,6→11,6, polaco 6,8→7,9, griego 14,2→14,9.

Comparativa de builds (tasa de error en %, 20 clips FLEURS por idioma; velocidad en segundos de audio por segundo de trabajo):

| Build | Galés | Suajili | Neerlandés | Inglés | Polaco | Griego | Velocidad | Memoria |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Safetensors fp32 | 24,0 | 15,3 | 6,0 | 6,4 | 5,6 | 8,0 | 20–29x | 3,4 GB |
| GGUF F16 | 24,2 | 14,9 | 6,0 | 6,4 | 5,6 | 8,0 | 31–49x | no medido |
| GGUF Q8_0 | 23,8 | 14,9 | 6,0 | 6,4 | 5,1 | 8,0 | 10–48x | no medido |
| MLX 8-bit | 24,4 | 16,1 | 6,2 | 6,4 | 5,6 | 8,2 | 31–52x | 3,9 GB |
| GGUF Q8_0, Windows CPU | 24,2 | 14,4 | 6,0 | 6,4 | 5,6 | 8,0 | 8x | 0,8 GB |
| GGUF Q8_0, Linux CPU | 24,0 | 14,9 | 6,0 | 6,4 | 5,6 | 8,2 | 9x | 0,9 GB |
| GGUF Q8_0, Tesla T4 | 23,8 | 14,9 | 6,0 | 6,4 | 5,6 | 8,0 | 118x | 0,7 GB |

## Requisitos de hardware

- VRAM/memoria estimada: 3,9 GB de pico de proceso para la build MLX 8-bit en Mac. El repo ocupa 0,6 GB. El autor no infiere VRAM a partir del número de parámetros.
- GPU recomendadas: Apple silicon (MacBook Air M4 en las mediciones); en GGUF, Tesla T4 alcanza 118x.
- Cabe en consumer GPU y en equipos de consumo: sí, en Macs con Apple silicon; las builds GGUF Q8_0 funcionan solo con CPU (0,8–0,9 GB en máquinas de 4 núcleos).
- Opciones de despliegue: mlx-audio (script `mac_transcribe.py`), GGUF para Windows, Linux y Mac.
- Latencia y throughput: 31–52x en MacBook Air M4 con MLX 8-bit; 31–49x con GGUF F16; 10–48x con GGUF Q8_0 (el autor indica alta variabilidad entre ejecuciones en Mac); 118x en Tesla T4.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | Disponibilidad | Rendimiento clave |
|---|---:|---|---|---|---|
| cohere-transcribe-2x2-nano-MLX | 456 M | 16 | Apache 2.0 | Hugging Face (MLX 8-bit) | Galés FLEURS 28,2 %; suajili FLEURS 16,9 % |
| Cohere Transcribe 2 Nano (original) | 456 M | 14 | Apache 2.0 (según repo) | Hugging Face | Galés 103,7 %; suajili 93,7 %; neerlandés 5,6 % |
| Rumble 2.3 | No disponible | No disponible | No disponible | Hugging Face | Galés FLEURS 33,4 %; suajili FLEURS 30,8 % |
| Cohere Transcribe 2 (2B) | 2 B | No disponible | No disponible | Hugging Face | Usado como etiquetador de los datos de entrenamiento |

## Limitaciones y advertencias

- Degradación del rendimiento en los idiomas originales: neerlandés, polaco, portugués y vietnamita empeoran entre 0,4 y 0,7 puntos en FLEURS, con mayor caída en Common Voice. Si solo se necesitan los idiomas originales, el autor recomienda usar el modelo de Cohere.
- Alta tasa de error en galés y suajili: más de una palabra de cada cuatro falla en galés y entre una de cada seis y una de cada cuatro en suajili. Adecuado para búsqueda o borradores, no para subtítulos sin revisión.
- Errores en números: el autor documenta que en un clip "120" se transcribió como "170".
- Proyecto no oficial: versión independiente no fabricada, revisada ni soportada por Cohere.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el usuario debe verificar las condiciones de los modelos base y de los conjuntos de datos empleados (FLEURS, Common Voice 17, YODAS).
- No se documentan sesgos, longitud de contexto ni riesgos de alucinación más allá de los errores de transcripción indicados.
- El rendimiento en Mac presenta alta variabilidad entre ejecuciones (Q8_0 bajó a 10x en una ejecución y superó 30x en otras).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/cohere-transcribe-2x2-nano-MLX
- Modelo base: https://huggingface.co/Lucasgitguy-co/cohere-transcribe-2x2-nano
- Modelo original de Cohere: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Cohere Transcribe 2 (2B): https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Build GGUF: https://huggingface.co/Lucasgitguy-co/cohere-transcribe-2x2-nano-GGUF
- Modelos Rumble: https://huggingface.co/Lucasgitguy-co/Rumble-2.3
- Librería mlx-audio: https://github.com/Blaizzy/mlx-audio
- Script de transcripción: https://raw.githubusercontent.com/Gitguy268/cohere-transcribe-2x2-nano/main/mac_transcribe.py
- Repositorio del proyecto: https://github.com/Gitguy268/cohere-transcribe-2x2-nano
