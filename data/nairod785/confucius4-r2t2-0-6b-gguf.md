# Nairod785/Confucius4-R2T2-0.6B-GGUF

## Resumen

Confucius4-R2T2-0.6B-GGUF es una cuantizacion GGUF en un unico archivo del modelo de reconocimiento automatico del habla (ASR) netease-youdao/Confucius4-R2T2-0.6B, publicado por el usuario Nairod785 en diciembre de 2026. El modelo base, desarrollado por NetEase Youdao, esta disenado para transcripcion de voz multilingue en tiempo real y en modo streaming, con soporte para diez idiomas (ingles, chino, aleman, frances, espanol, italiano, ruso, japones y coreano, ademas de la etiqueta multilingue).

El valor de esta ficha reside en que la cuantizacion se ha calibrado con una matriz de importancia (imatrix) especifica de voz, construida a partir de 93 clips multilingues sin fuga de datos, en lugar de una imatrix generica de texto. El resultado son archivos GGUF de un solo fichero, compatibles con streaming nativo en `transcribe.cpp` y `audio.cpp`, que reducen el peso del modelo entre un 56 % y un 66 % respecto al F16 original manteniendo una degradacion de WER inferior a 0,15 puntos porcentuales en el conjunto de evaluacion `eval600`.

La variante principal, `r2t2-0.6b-q6_k.gguf` (691,5 MB), se posiciona como la opcion "lossless" para el modelo de 0,6B, mientras que `r2t2-0.6b-iq4_xs.gguf` (531,6 MB) ofrece un perfil mas compacto y rapido. Ambas estan pensadas para despliegues de ASR en tiempo real con requisitos de memoria reducidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base de ASR con torre de audio `d_model=896` y LM interno `hidden=1024`; arquitectura detallada no especificada en la informacion proporcionada) |
| Parametros totales | 0,6B (segun el nombre del modelo) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q6_K (con Q8_0 en la torre de audio), IQ4_XS (con Q5_1 en la torre de audio), Q5_K_M (receta bonus v2) |
| Idiomas soportados | Multilingue: en, zh, de, fr, es, it, ru, ja, ko |
| Licencia | netease-youdao-model-use-license-agreement (categoria "other") |
| Formato de pesos | GGUF (un solo archivo, formato `audiocpp` con 11 sidecars de tokenizer/config embebidos) |

## Arquitectura y entrenamiento

El modelo base es un sistema de reconocimiento automatico del habla de NetEase Youdao con 0,6B de parametros, disenado para transcripcion multilingue en modo streaming y tiempo real. La cuantizacion GGUF realizada por Nairod785 aplica una receta diferenciada respecto a la variante de 1,7B: dado que la torre de audio tiene `d_model = 896` (no divisible por 256), 92 tensores lineales del codificador de audio no pueden usar K-quants de 256 elementos. Para resolverlo, la receta `q6_k` emplea `Q8_0` en la torre de audio (100 % compatible con `audio.cpp` y sin perdida) y `Q6_K` en el resto; la receta `iq4_xs` usa `Q5_1` asimetrico de 32 bloques en la torre de audio, `F16` en el puente de audio y `Q6_K` en `v_proj`, `down` y `fc2`.

La calibracion se realizo con una imatrix de voz de 93 clips multilingues sin fuga de datos, cubriendo 308 de 308 tensores. Segun el autor, `IQ4_XS` calibrado con imatrix de voz supera a `Q4_K` en todos los grupos del LM de 0,6B (`attn`, `gate_up`, `down_proj`) por entre 0,33 y 0,38 puntos porcentuales, ademas de ocupar menos espacio. El autor advierte de que no se debe bajar el LM de 0,6B a 3 bits ni `embed_tokens` a `Q2_K`, ya que la capacidad mas ajustada del modelo (`hidden=1024`) degrada con fuerza en esos casos (`10,1 %` en `dev256`).

## Capacidades

- Reconocimiento automatico del habla (ASR) multilingue en diez idiomas: en, zh, de, fr, es, it, ru, ja y ko, con deteccion automatica de idioma sin pistas previas.
- Transcripcion en modo streaming y tiempo real, con compatibilidad nativa en `transcribe.cpp` y `audio.cpp`.
- Inferencia en un unico archivo GGUF con sidecars de tokenizer y configuracion embebidos (formato `audiocpp`).
- Funcionamiento con decodificacion greedy y modo de autodeteccion de idioma.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, vision, tool calling ni agentes; es un modelo especializado exclusivamente en ASR.

## Casos de uso

- Transcripcion de reuniones y videollamadas en tiempo real: el modelo procesa audio en streaming con latencia baja y deteccion automatica de idioma, lo que permite subtitulado en vivo en entornos multilingues sin configurar el idioma manualmente.
- Subtitulado de video y contenido multimedia: con 691,5 MB en `q6_k`, se puede integrar en pipelines de postproduccion para generar subtitulos en varios idiomas con una degradacion de WER inferior a 0,05 pp respecto al F16.
- Asistentes de voz en dispositivos con recursos limitados: la variante `iq4_xs` (531,6 MB) cabe en equipos de gama media y ofrece entre 48 y 89 veces mas velocidad en CUDA y un 40 % mas en CPU respecto al F16, adecuada para transcripcion en el borde.
- Atencion al cliente con analitica de llamadas: transcripcion multilingue de grabaciones para extraer texto y alimentar sistemas de analisis de sentimiento o busqueda, aprovechando el soporte de nueve idiomas.
- Accesibilidad y dictado por voz: integracion en aplicaciones de escritorio o moviles para dictado en tiempo real con deteccion automatica de idioma, usando `transcribe.cpp` como backend ligero.
- Procesamiento por lotes de archivos de audio: la variante `q6_k` con compatibilidad `audio.cpp` permite transcribir grandes volumenes de audio en servidores con GPU consumer, con un coste de memoria inferior a 1 GB.
- Sistemas de transcripcion en entornos sin GPU: la receta `iq4_xs` mantiene un rendimiento de CPU un 40 % superior al F16, lo que la hace viable para despliegues en CPU en servidores modestos.

## Benchmarks y rendimiento

Los datos de WER proceden de la model card del autor de la cuantizacion. Se evalua en FLEURS de 6 idiomas (4.733 enunciados) y en `eval600` (100 enunciados por idioma), en modo de autodeteccion de idioma, sin pistas y con decodificacion greedy.

### FLEURS 6 idiomas (N=4.733)

| Modelo | Tamano (MB) | EN | DE | FR | ES | IT | RU | Macro 6 idiomas | Delta vs F16 | Empty/Loop |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| BF16/F16 referencia | 1.580,9 | 4,66 % | 7,36 % | 8,65 % | 5,25 % | 5,39 % | 10,79 % | 7,02 % | 0,00 pp | 0 / 0 |
| Q8_0 referencia (embed F16) | 997,4 | 4,61 % | 7,40 % | 8,67 % | 5,24 % | 5,34 % | 10,81 % | 7,01 % | -0,01 pp | 0 / 0 |
| `r2t2-0.6b-q6_k.gguf` | 691,5 | 4,62 % | 7,44 % | 8,60 % | 5,33 % | 5,40 % | 11,01 % | 7,07 % | +0,05 pp | 0 / 0 |
| `0.6b-q5_k_m` (v1) | 578,8 | 4,85 % | 8,03 % | 8,82 % | 5,55 % | 5,38 % | 11,32 % | 7,33 % | +0,31 pp | 0 / 0 |
| `0.6b-iq4_xs` (v1) | 496,2 | 4,45 % | 8,06 % | 8,97 % | 5,46 % | 6,21 % | 12,53 % | 7,61 % | +0,59 pp | 0 / 0 |

### Comparativa controlada en `eval600` (100 x 6 idiomas)

| Receta / fuente | Tamano (MB) | Macro `eval600` | EN | DE | FR | ES | IT | RU | Empty/Loop |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| `r2t2-0.6b-q6_k.gguf` (audio.cpp) | 691,5 | 6,82 % | 3,68 % | 7,12 % | 9,37 % | 5,18 % | 6,09 % | 9,48 % | 0 / 0 |
| F16 referencia | 1.580,9 | 6,89 % | 3,73 % | 7,25 % | 9,59 % | 4,94 % | 6,40 % | 9,43 % | 0 / 0 |
| `mradermacher` (Q5_K_M + mmproj-Q8_0) | 662,9 | 6,90 % | 4,24 % | 7,75 % | 8,68 % | 4,63 % | 6,13 % | 9,99 % | 0 / 0 |
| `r2t2-0.6b-q5_k_m` v2 | 622,2 | 6,98 % | 3,82 % | 7,25 % | 9,22 % | no disponible | no disponible | no disponible | no disponible |

Velocidad relativa frente a F16: `q6_k` entre +13 % y +68 % en CUDA y +41 % en CPU; `iq4_xs` entre +48 % y +89 % en CUDA y +40 % en CPU.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB para `q6_k` (691,5 MB de pesos) y en torno a 532 MB para `iq4_xs`, con margen adicional para buffers de audio y activaciones.
- GPU recomendadas: cualquier GPU CUDA con al menos 1 GB de VRAM libre; el autor reporta incrementos de velocidad de 13-89 veces respecto a F16 en CUDA, lo que hace viable el despliegue en GPU consumer (RTX 3060, RTX 4060, RTX 4090) y en GPU de servidor (A100, H100) sin restricciones de memoria.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna con al menos 1 GB de VRAM; tambien cabe en CPU.
- Opciones de despliegue: `transcribe.cpp` (ambas recetas) y `audio.cpp` (`q6_k` con compatibilidad completa; `iq4_xs` indicado para `transcribe.cpp`). El autor menciona comparativas con conversiones `llama.cpp` divididas (LM + mmproj), pero las suyas son de un solo archivo y con streaming.
- Latencia y throughput: no se publican cifras absolutas de latencia o throughput; solo los multiplicadores relativos frente a F16 indicados arriba.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (eval600 macro) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Confucius4-R2T2-0.6B-GGUF (`q6_k`, este repo) | 0,6B | No disponible | 6,82 % WER | netease-youdao-model-use-license-agreement | Hugging Face (GGUF unico archivo) |
| Confucius4-R2T2-0.6B-GGUF (`iq4_xs`, este repo) | 0,6B | No disponible | 7,03 % WER | netease-youdao-model-use-license-agreement | Hugging Face (GGUF unico archivo) |
| `mradermacher/Confucius4-R2T2-0.6B-GGUF` (Q5_K_M + mmproj-Q8_0) | 0,6B | No disponible | 6,90 % WER | netease-youdao-model-use-license-agreement | Hugging Face (GGUF dividido, solo offline) |
| `Nairod785/Confucius4-R2T2-1.7B-GGUF` (`q3_k_m` / `q4_k_m`) | 1,7B | No disponible | 4,67 % / 4,10 % WER (`eval600`) | netease-youdao-model-use-license-agreement | Hugging Face (GGUF unico archivo) |
| Confucius4-R2T2-0.6B F16 (modelo base) | 0,6B | No disponible | 6,89 % WER (`eval600`) | netease-youdao-model-use-license-agreement | Hugging Face (safetensors) |

La comparativa muestra que el `q6_k` de este repositorio iguala o mejora ligeramente al F16 (6,82 % frente a 6,89 %) con un 56,3 % menos de tamano, y supera a la conversion de `mradermacher` en `eval600` (6,82 % frente a 6,90 %) pese a ser ligeramente mayor. La variante de 1,7B reduce el WER en mas de 2,1 puntos porcentuales (alrededor de un 31 % menos de errores) a cambio de un tamano de 1.063-1.260 MB.

## Limitaciones y advertencias

- Licencia restrictiva: la licencia `netease-youdao-model-use-license-agreement` no es una licencia open source estandar; el uso comercial y la redistribucion estan sujetos a los terminos del acuerdo, que no se detallan en la informacion disponible. El propio autor incluye un descargo de responsabilidad de obra derivada (seccion 4.1(a)) que indica que las modificaciones no estan avaladas por el titular original.
- Riesgo de alucinacion y bucles: los datos reportados muestran 0 casos de salida vacia o bucle en los conjuntos evaluados, pero no se documenta comportamiento fuera de dominio ni con audio de baja calidad, ruido o acentos no representados.
- Cobertura de idiomas: aunque se listan diez idiomas, los benchmarks solo cubren seis (en, de, fr, es, it, ru); no hay datos de rendimiento para zh, ja, ko ni para la etiqueta multilingue generica.
- Contexto y duracion de audio: no se especifica la longitud maxima de audio soportada ni el contexto del modelo, lo que dificulta planificar transcripciones de audio largo sin segmentacion externa.
- Cuantizacion agresiva: el autor advierte explicitamente de que bajar el LM de 0,6B a 3 bits o `embed_tokens` a `Q2_K` degrada gravemente el WER (hasta 10,1 % en `dev256`), por lo que no se recomienda cuantizar por debajo de las recetas publicadas.
- Compatibilidad: `iq4_xs` solo se indica como compatible con `transcribe.cpp`, no con `audio.cpp`; para streaming nativo con `audio.cpp` hay que usar `q6_k`.
- Repositorio recien creado: 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Nairod785/Confucius4-R2T2-0.6B-GGUF
- Modelo base: https://huggingface.co/netease-youdao/Confucius4-R2T2-0.6B
- Repositorio hermano de 1,7B: https://huggingface.co/Nairod785/Confucius4-R2T2-1.7B-GGUF
- Conversion alternativa de referencia: https://huggingface.co/mradermacher/Confucius4-R2T2-0.6B-GGUF
- `audio.cpp`: https://github.com/0xShug0/audio.cpp
- `transcribe.cpp`: no se proporciona URL en la informacion disponible
- Paper, blog o demo oficial: no disponible en la informacion proporcionada
