# KTrox/Qwen3-ASR-0.6B-a8t4-mlx

## Resumen

Qwen3-ASR-0.6B-a8t4-mlx es un checkpoint de reconocimiento automático del habla (ASR) en streaming para chino e inglés, cuantizado y empaquetado por KTrox para su uso en equipos Apple Silicon de 8 GB de RAM dentro de la aplicación Attunz. Deriva de la conversión MLX de 4 bits `mlx-community/Qwen3-ASR-0.6B-4bit`, que a su vez parte del modelo base `Qwen/Qwen3-ASR-0.6B` desarrollado por el equipo Qwen de Alibaba.

La aportación concreta de este repositorio es una cuantización mixta: el codificador de audio (`audio_tower`) pasa de BF16 a 8 bits afines con `group_size=64`, mientras el decodificador de texto se mantiene en 4 bits afines. El resultado es un paquete de 538 MB en disco que reduce el uso mediano de memoria en FLEURS-50 de 1,96 GB a 1,00 GB (un 49,0 % menos) y el pico de 2,40 GB a 1,62 GB (un 32,5 % menos), conservando la precisión en chino e inglés y la inyección de palabras clave personalizadas (hotwords).

Su relevancia actual radica en que cubre el nicho de dictado local bilingüe chino-inglés en Macs de 8 GB, un segmento donde las alternativas de ~1,5 GB de memoria o bien no soportan hotwords o bien degradan la precisión en chino. No obstante, su presupuesto de 0,6B parámetros limita seriamente el rendimiento en idiomas distintos del chino y el inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo ASR con codificador de audio (`audio_tower`) y decodificador de texto; arquitectura interna detallada no disponible |
| Parametros totales | 0,6B (según el nombre del modelo base); recuento exacto no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Cuantización mixta: codificador de audio en affine 8-bit (`group_size=64`), decodificador de texto en affine 4-bit; formato MLX |
| Idiomas soportados | Chino (`zh`) e inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (librería MLX) |
| Tamano del repositorio | 0,5 GB (538 MB según la model card) |
| Pipeline | `automatic-speech-recognition` |
| Libreria | `mlx` |
| Modelo base | `mlx-community/Qwen3-ASR-0.6B-4bit`, `Qwen/Qwen3-ASR-0.6B` |

## Arquitectura y entrenamiento

El modelo es un checkpoint de inferencia derivado, no un entrenamiento nuevo. Sobre el modelo base `Qwen/Qwen3-ASR-0.6B` de Alibaba y su conversión MLX de 4 bits, KTrox aplica únicamente una requantización del codificador de audio: las capas lineales de `audio_tower` pasan de BF16 a affine 8-bit con `group_size=64`, mientras que el decodificador de texto permanece en affine 4-bit. No se documentan datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF o DPO en la información disponible.

La innovación técnica destacable es precisamente esa cuantización asimétrica por componente: proteger el codificador de audio con 8 bits evita la pérdida de precisión acústica que penalizaría el CER en chino, mientras que el decodificador de texto, más tolerante a la cuantización agresiva, se mantiene en 4 bits para ahorrar memoria. El modelo está orientado a streaming (reconocimiento incremental con latencia baja de parada a resultado final) y soporta inyección de hotwords personalizadas, una capacidad que se conserva respecto al upstream. Requiere un runtime MLX que respete las entradas de cuantización por capa de `audio_tower`.

## Capacidades

- Reconocimiento automático del habla en streaming para chino e inglés, con modo de dictado de baja latencia.
- Inyección de vocabulario personalizado (hotwords): nombres propios, términos de empresa y terminología técnica.
- Salida de transcripción con selección de idioma explícita mediante el parámetro `language` en la API de `mlx_audio.stt`.
- Funcionamiento local en Apple Silicon sin conexión a red.
- No dispone de capacidades de visión, audio generativo, tool calling, agentes ni razonamiento multi-paso: es exclusivamente un modelo ASR.
- No incluye borrador especulativo DFlash (el DFlash de 8 bits está construido solo para Qwen3-1.7B).

## Casos de uso

- Dictado de oficina en Macs de 8 GB: el modelo mantiene una memoria residente mediana de 1,00 GB, lo que permite dejarlo cargado de forma permanente en un MacBook Air de 8 GB mientras el usuario dicta correos, notas o documentos en chino o inglés sin competir por memoria con el resto de aplicaciones.
- Transcripción bilingüe chino-inglés con jerga corporativa: gracias a la inyección de hotwords, se pueden registrar nombres de empresa, productos y acrónimos técnicos que un ASR genérico transcribiría mal; en las pruebas del autor, la tasa de acierto de terminología en streaming Swift real alcanza el 53,8 %.
- Subtitulado y transcripción de reuniones en streaming: con un factor de tiempo real (RTF) de 0,0154 en FLEURS-50, el modelo procesa audio aproximadamente 65 veces más rápido que el tiempo real en un M5 Max, lo que permite transcripción casi instantánea de grabaciones largas en local.
- Aplicaciones de accesibilidad y entrada por voz en macOS: la latencia mediana de parada a resultado final de 119 ms en streaming nativo Swift Release lo hace adecuado para interfaces donde el texto debe aparecer justo al dejar de hablar.
- Integración en pipelines de audio con detección de actividad de voz: al combinarse con un front-end VAD que filtre silencios, el modelo sirve como etapa de transcripción en herramientas de procesado por lotes de grabaciones, manteniendo el consumo de memoria por debajo de 1,5 GB.
- Prototipado de asistentes de voz locales en Apple Silicon: la API de `mlx_audio.stt` permite cargar el modelo con una línea y obtener transcripciones en scripts de Python, útil para validar productos de voz sin depender de servicios en la nube.

## Benchmarks y rendimiento

Datos medidos por el autor en Apple M5 Max (128 GB, macOS 27.2.1) sobre FLEURS-50 (800 enunciados) y reproducción en streaming nativo Swift Release:

| Metrica | Upstream Qwen3-ASR-0.6B-4bit (audio BF16) | Rumble-2-Flash-a8t8 (misma RAM) | Este modelo (0.6B-a8t4) | Delta vs. upstream |
|---|---:|---:|---:|---|
| Tamano en disco | 708 MB | 545 MB | 538 MB | -171 MB (-24,1 %) |
| Memoria pico FLEURS-50 | 2.403 MB | 1.609 MB | 1.623 MB | -780 MB (-32,5 %) |
| Memoria mediana FLEURS-50 | 1.960 MB | 1.133 MB | 1.000 MB | -960 MB (-49,0 %) |
| Factor de tiempo real (RTF) | 0,0168 | 0,0110 | 0,0154 | 8,3 % más rápido |
| CER en chino (FLEURS-50) | 7,19 % | 8,55 % | 7,29 % | +0,10 pp (no significativo) |
| WER en inglés (FLEURS-50) | 5,93 % | 5,38 % | 5,93 % | 0,00 % |
| Inyección de hotwords | Soportada | No soportada | Soportada | Preservada |

Otros datos reportados: 119 ms de latencia mediana de parada a resultado final en streaming nativo Swift Release; 78,3 % de precisión en 13 grabaciones reales de usuarios con hotwords de producción; 53,8 % de tasa de acierto de terminología en streaming Swift real (frente a 65,4 % en `Alkd/Qwen3-ASR-1.7B-audio8-text4-mlx` y 76,9 % en `KTrox/Qwen3-ASR-1.7B-TermFT-a8t8-mlx`); error medio de 13,05 % en 16 idiomas, con ruso 20,20 %, vietnamita 19,54 %, turco 23,25 % y árabe 26,48 %.

## Requisitos de hardware

- Memoria: 1,00 GB mediana y 1,62 GB pico en FLEURS-50 con MLX; 1,48 GB en streaming nativo Swift.
- Equipos objetivo: Macs Apple Silicon de 8 GB (M1, M2, M3 MacBook Air), donde el modelo cabe holgadamente.
- Para 16 GB o más, el autor recomienda subir a los modelos de 1,7B, que tienen mayor techo de terminología de dominio.
- Despliegue: runtime MLX con `mlx_audio.stt` (carga mediante `load("KTrox/Qwen3-ASR-0.6B-a8t4-mlx")`); también integrado en la aplicación Attunz para macOS. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Compatibilidad: requiere un runtime MLX que respete las entradas de cuantización por capa de `audio_tower`.
- Rendimiento: RTF de 0,0154 en FLEURS-50 y latencia de parada a resultado final de 119 ms en streaming Swift Release sobre M5 Max; no hay datos de latencia para otros chips.

## Comparativa con modelos similares

| Modelo | Parametros | Memoria mediana FLEURS-50 | CER chino | WER ingles | Hotwords | Licencia |
|---|---|---:|---:|---:|---|---|
| Este modelo (0.6B-a8t4-mlx) | 0,6B | 1.000 MB | 7,29 % | 5,93 % | Si | Apache-2.0 |
| `mlx-community/Qwen3-ASR-0.6B-4bit` (upstream) | 0,6B | 1.960 MB | 7,19 % | 5,93 % | Si | Apache-2.0 |
| `KTrox/Rumble-2-Flash-a8t8-mlx` | No disponible | 1.133 MB | 8,55 % | 5,38 % | No | No disponible |
| `Alkd/Qwen3-ASR-1.7B-audio8-text4-mlx` | 1,7B | No disponible | No disponible | No disponible | Si (terminología 65,4 %) | No disponible |
| `KTrox/Qwen3-ASR-1.7B-TermFT-a8t8-mlx` | 1,7B | No disponible | No disponible | No disponible | Si (terminología 76,9 %) | No disponible |

Frente al upstream de 0,6B, este modelo reduce la memoria mediana a la mitad con un impacto de +0,10 pp en CER chino (no estadísticamente significativo) y sin cambios en WER inglés. Frente a `Rumble-2-Flash-a8t8`, gana en chino (7,29 % frente a 8,55 %) y conserva hotwords, pero pierde en inglés (5,93 % frente a 5,38 %) y en RTF (0,0154 frente a 0,0110). Los modelos de 1,7B ofrecen un techo de terminología de dominio notablemente superior (65,4 % y 76,9 % frente a 53,8 %) a cambio de más memoria.

## Limitaciones y advertencias

- Débil en idiomas distintos del chino y el inglés: error medio de 13,05 % en 16 idiomas, con casos de repetición en idiomas poco representados (árabe 26,48 %, turco 23,25 %). Para esos idiomas, el autor recomienda `KTrox/Rumble-2-Flash-a8t8-mlx` (5,80 % en 12 idiomas).
- Techo de terminología de dominio inferior al de los modelos de 1,7B: 53,8 % de acierto en terminología Swift real frente a 65,4 % y 76,9 % en las variantes de 1,7B.
- Alucinaciones en silencio: igual que el upstream Qwen3-0.6B, la entrada de silencio sin filtrar provoca alucinaciones en el 100 % de los casos; es obligatorio emparejarlo con detección de actividad de voz (VAD) en el front-end.
- Sin borrador especulativo DFlash: el DFlash de 8 bits solo está construido para Qwen3-1.7B.
- Requisito de runtime: necesita un runtime MLX que aplique correctamente las entradas de cuantización por capa de `audio_tower`; runtimes que ignoren esa configuración pueden dar resultados incorrectos.
- Licencia Apache-2.0 con atribución al modelo base de Alibaba y a la conversión de mlx-community; no se documentan restricciones adicionales para uso comercial.
- No se documentan sesgos específicos más allá de las limitaciones de idioma y de la necesidad de VAD.
- El recuento de parámetros de Hugging Face figura como no verificado; no debe inferirse tamaño de pesos ni VRAM a partir de él.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/KTrox/Qwen3-ASR-0.6B-a8t4-mlx
- Modelo base original: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Conversión MLX upstream: https://huggingface.co/mlx-community/Qwen3-ASR-0.6B-4bit
- Alternativa de misma memoria: https://huggingface.co/KTrox/Rumble-2-Flash-a8t8-mlx
- Variante de 1,7B audio8/text4: https://huggingface.co/Alkd/Qwen3-ASR-1.7B-audio8-text4-mlx
- Variante de 1,7B con ajuste de terminología: https://huggingface.co/KTrox/Qwen3-ASR-1.7B-TermFT-a8t8-mlx
- Aplicación Attunz: https://attunz.com/
