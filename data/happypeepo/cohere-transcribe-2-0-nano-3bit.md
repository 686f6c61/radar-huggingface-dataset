# happypeepo/cohere-transcribe-2.0-nano-3bit

## Resumen

Cohere Transcribe 2.0 Nano (3-bit Mixed-Precision MLX) es una cuantización de precisión mixta a 3 bits del modelo de reconocimiento automático del habla `CohereLabs/cohere-transcribe-2.0-nano`, publicada por el usuario happypeepo. Se distribuye en formato MLX (safetensors) y está pensada para ejecutarse en Apple Silicon como motor de transcripción por defecto (`nano-q3`) de la aplicación Cadence. El modelo base es un sistema ASR multilingüe de Cohere Labs que cubre 14 idiomas.

La relevancia de esta ficha radica en que comprime el modelo base hasta 219,5 MB en disco (148 MB menos que la variante Q4), con un pico de memoria de 297,1 MB en un Apple M4 de 24 GB y una tasa de error agregada del 6,57 % en FLEURS para 14 idiomas, solo 0,15 puntos porcentuales por encima de la versión Q4. Es, por tanto, una opción orientada a transcripción local en dispositivos con memoria limitada, no a despliegue en servidores GPU.

Conviene señalar que la licencia de esta distribución es PolyForm Noncommercial 1.0.0 para las contribuciones del cuantizador, mientras que el modelo base de Cohere Labs mantiene Apache 2.0. El repositorio tiene un tamaño de 0,2 GB y 47 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base `cohere_asr_v2`; no se detalla en la información proporcionada) |
| Parametros totales | No disponible (el recuento de parámetros no está verificado y no debe inferirse del tamaño de pesos) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 3 bits de precisión mixta (3,000 bits por peso de código; 3,908 bits por peso incluyendo escalas y sesgos afines); `group_size=32` por defecto, ampliado a `group_size=64` en capas del decodificador y segundas convoluciones pointwise |
| Idiomas soportados | 14: árabe (ar), alemán (de), griego (el), inglés (en), español (es), francés (fr), italiano (it), japonés (ja), coreano (ko), neerlandés (nl), polaco (pl), portugués (pt), vietnamita (vi), chino (zh) |
| Licencia | PolyForm Noncommercial 1.0.0 para las contribuciones del cuantizador; Apache 2.0 para el modelo base y componentes upstream |
| Formato de pesos | MLX (safetensors) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base `cohere_asr_v2` (número de capas, tipo de encoder/decoder, mecanismo de atención, etc.). Lo que sí se detalla es el proceso de cuantización aplicado: presupuesto de 3,000 bits por peso de código (3,908 bits por peso contando escalas y sesgos afines), precisión mixta con `group_size=32` por defecto y `group_size=64` en capas del decodificador con compensación de error por bloques, así como en las segundas convoluciones pointwise.

Además, la distribución recorta dos cabezales del modelo: `word_timestamp_head` y `word_boundary_head`, lo que reduce el tamaño y la memoria a costa de eliminar la salida de marcas temporales a nivel de palabra y de límites de palabra. Se recomienda un límite de caché del asignador de MLX de 12 MB (`cadence_recipe.cache_limit_mb = 12`). No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Reconocimiento automático del habla (ASR) en 14 idiomas, con salida de texto transcrito.
- Transcripción multilingüe: cubre árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino.
- Ejecución local en Apple Silicon mediante MLX, con latencias del orden de 92 a 156 ms en clips de inglés público en un M4 con 24 GB.
- Rendimiento en tiempo real: entre 101× y 127× RTFx según el conjunto de evaluación en inglés.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio de salida ni modo de pensamiento.
- No se documenta marcas temporales a nivel de palabra ni de límites de palabra, ya que esos cabezales se han eliminado en esta cuantización.

## Casos de uso

- Transcripción local en Mac para notas de reuniones: el modelo procesa audio en tiempo real (más de 100× RTFx) con un pico de memoria de 297 MB, lo que permite transcribir reuniones largas en un portátil Apple Silicon sin agotar la memoria.
- Subtitulado y actas en varios idiomas: al cubrir 14 idiomas con tasas de error en FLEURS entre el 4,28 % (alemán) y el 9,47 % (polaco), es adecuado para generar transcripciones de contenido multilingüe en un flujo local.
- Aplicaciones de accesibilidad en dispositivos: la huella de 219,5 MB y el bajo consumo de memoria lo hacen viable para integrar transcripción en tiempo real en apps de escritorio para usuarios con discapacidad auditiva.
- Dictado por voz en editores de texto: la latencia mediana de 92 a 156 ms permite dictado interactivo con respuesta casi inmediata en un M4.
- Procesamiento por lotes de archivos de audio en local: con 101× a 127× RTFx, un archivo de una hora se transcribe en menos de un minuto, útil para archivos de podcasts o grabaciones de investigación.
- Investigación en ASR con modelos cuantizados: sirve como punto de comparación reproducible para estudiar el impacto de la cuantización 3-bit frente a Q4 y Q2 en precisión y memoria, con datos de FLEURS, LibriSpeech, Common Voice, AMI y Earnings 22.
- Transcripción embebida en pipelines de datos: al ser un artefacto MLX pequeño, puede integrarse en scripts de procesamiento de audio en macOS sin depender de servicios en la nube.

## Benchmarks y rendimiento

Comparación de niveles de cuantización en Apple M4 (24 GB), 700 clips de FLEURS:

| Nivel | Disco (MB) | RSS en reposo (MB) | RSS pico (MB) | p50 (ms) | p95 (ms) | Error 14 idiomas (%) | Δ vs Q4 (pp) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q4 baseline | 367,1 | 371,3 | 673,5 | 130,5 | 212,1 | 6,42 | — |
| Q3 (este modelo) | 219,5 | 277,3 | 297,1 | 136,2 | 220,3 | 6,57 | +0,15 |
| Q2 compact | 191,4 | 250,4 | 270,4 | 143,1 | 229,9 | 7,02 | +0,60 |

Evaluación en inglés público (100 clips por split, normalizador Whisper):

| Conjunto | WER Q3 (%) | Latencia p50 Q3 | RTFx Q3 | WER Q4 (%) |
|---|---:|---:|---:|---:|
| FLEURS English | 6,32 | 94,1 ms | 101,2× | 6,18 |
| LibriSpeech Clean | 1,11 | 155,8 ms | 106,4× | 1,14 |
| LibriSpeech Other | 2,90 | 148,9 ms | 102,5× | 2,67 |
| Common Voice En | 8,62 | 92,3 ms | 126,6× | 7,43 |
| AMI Meetings | 7,76 | 107,3 ms | 103,7× | 7,37 |
| Earnings 22 | 8,49 | 152,5 ms | 107,5× | 8,52 |

Desglose por idioma en FLEURS (50 clips por idioma; CER para ja, ko, zh; WER en el resto):

| Idioma | Código | Tasa de error | Idioma | Código | Tasa de error |
|---|---|---:|---|---|---:|
| Inglés | en | 5,50 % | Neerlandés | nl | 7,30 % |
| Francés | fr | 6,86 % | Polaco | pl | 9,47 % |
| Alemán | de | 4,28 % | Chino* | zh | 7,01 % |
| Italiano | it | 4,60 % | Japonés* | ja | 4,90 % |
| Español | es | 4,53 % | Coreano* | ko | 4,81 % |
| Portugués | pt | 8,32 % | Vietnamita | vi | 7,58 % |
| Griego | el | 9,42 % | Árabe | ar | 7,42 % |

## Requisitos de hardware

- VRAM/RAM estimada: 277,3 MB de RSS en reposo y 297,1 MB de pico en Apple M4 con 24 GB (medido por el autor). La caché del asignador MLX recomendada es de 12 MB.
- GPU recomendadas: Apple Silicon (M4 con 24 GB es la plataforma de referencia medida). No se documenta soporte para GPU NVIDIA ni AMD, ya que el formato es MLX.
- ¿Cabe en GPU de consumo? Sí, en Apple Silicon de gama consumer; no aplica a GPU dedicadas convencionales por el formato MLX.
- Opciones de despliegue: MLX (librería `mlx`) y la aplicación Cadence, que lo usa como motor `nano-q3`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: p50 de 136,2 ms y p95 de 220,3 ms en FLEURS (700 clips); RTFx de 101,2× a 126,6× en los conjuntos de inglés evaluados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| happypeepo/cohere-transcribe-2.0-nano-3bit (Q3) | No disponible | No disponible | 6,57 % error 14 idiomas FLEURS; 219,5 MB en disco | PolyForm Noncommercial 1.0.0 (cuantización) + Apache 2.0 (base) | Hugging Face, formato MLX |
| Cohere Transcribe 2.0 Nano Q4 (misma familia) | No disponible | No disponible | 6,42 % error 14 idiomas FLEURS; 367,1 MB en disco | Apache 2.0 (base) | Derivada del mismo modelo base |
| Cohere Transcribe 2.0 Nano Q2 (misma familia) | No disponible | No disponible | 7,02 % error 14 idiomas FLEURS; 191,4 MB en disco | Apache 2.0 (base) | Derivada del mismo modelo base |
| CohereLabs/cohere-transcribe-2.0-nano (base) | No disponible | No disponible | No disponible en la información proporcionada | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos ASR comparables (por ejemplo, Whisper) en la información proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva para uso comercial: la distribución usa PolyForm Noncommercial 1.0.0 para las contribuciones del cuantizador; el uso comercial requiere permiso separado del titular de los derechos. El modelo base mantiene Apache 2.0.
- Eliminación de cabezales: al recortar `word_timestamp_head` y `word_boundary_head`, no se obtienen marcas temporales a nivel de palabra ni de límites de palabra.
- Precisión inferior a Q4: el error agregado en 14 idiomas sube 0,15 puntos porcentuales respecto a Q4, y en algunos conjuntos de inglés la degradación es mayor (Common Voice En: 8,62 % frente a 7,43 %; LibriSpeech Other: 2,90 % frente a 2,67 %).
- Idiomas con mayor tasa de error: polaco (9,47 %), griego (9,42 %) y portugués (8,32 %) en FLEURS, por encima del resto.
- Plataforma: el formato MLX limita la ejecución a Apple Silicon; no hay soporte documentado para CUDA ni para servidores x86.
- Riesgo de alucinación en ASR: no se documentan métricas específicas de alucinación ni de comportamiento en audio con ruido o silencios; los datos disponibles son de conjuntos de evaluación estándar.
- Sesgos: no se documentan análisis de sesgo por acento, género o variedad dialectal.
- Longitud de contexto: no disponible, por lo que no se puede garantizar el comportamiento en audios muy largos sin segmentación previa.
- Recuento de parámetros no verificado: el tamaño de pesos no debe usarse para inferir el número de parámetros ni la VRAM necesaria.

## Enlaces

- Hugging Face: https://huggingface.co/happypeepo/cohere-transcribe-2.0-nano-3bit
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Repositorio Cadence: https://github.com/happypeepo/Cadence
- Licencia PolyForm Noncommercial 1.0.0: https://huggingface.co/happypeepo/cohere-transcribe-2.0-nano-3bit/blob/main/LICENSE
- Licencia Apache 2.0 del modelo base: https://huggingface.co/happypeepo/cohere-transcribe-2.0-nano-3bit/blob/main/LICENSE-APACHE
- Aviso de procedencia y cambios: https://huggingface.co/happypeepo/cohere-transcribe-2.0-nano-3bit/blob/main/NOTICE
