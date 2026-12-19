# AFewWordsFromLeo/Qwen3-ASR-1.7B-Cantonese-HK-MLX-8bit

## Resumen

Qwen3-ASR-1.7B-Cantonese-HK-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo de reconocimiento automatico del habla koelony/Qwen3-ASR-1.7B-Cantonese-HK (v2.1), un ajuste fino de parametros completos de Qwen/Qwen3-ASR-1.7B especializado en cantonés de Hong Kong con cambio de codigo cantonés-ingles. Lo publica el usuario AFewWordsFromLeo y esta pensado para inferencia en Apple Silicon mediante la libreria mlx-audio.

El modelo resuelve un problema concreto: la transcripcion fiel de audio en cantonés coloquial de Hong Kong, con salida en chino tradicional (caracteres como 係, 喺, 嘅, 咗, 啲) y manejo correcto de terminos en ingles intercalados. Frente al modelo base sin ajustar en version 8 bits (mlx-community/Qwen3-ASR-1.7B-8bit), el ajuste de Koelony obtuvo mejor puntuacion de calidad en 10 de 10 videos evaluados (8,35 frente a 7,41 sobre 10), redujo la fuga de caracteres en chino simplificado mas de un 97 % (de 154 a 4 caracteres en 39 minutos de audio) y capturo un 11 % mas de terminos con cambio de codigo.

La relevancia de esta publicacion es practica: el repositorio upstream no ofrece pesos MLX de 8 bits, y descargar el BF16 completo implica unos 8,17 GB por pesos duplicados de ComfyUI. Esta version elimina esos archivos y cuantiza a 8 bits, reduciendo la descarga a unos 2,3 GB (mas de un 70 % menos), con un consumo pico de RAM de 7,8 GB frente a 8,8 GB en un Apple M4 Pro y una velocidad de inferencia un 4 % superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de reconocimiento automatico del habla de la familia Qwen3-ASR) |
| Parametros totales | 1,7B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits MLX, esquema affine, bits=8, group_size=64 |
| Idiomas soportados | yue (cantonés), zh (chino), en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX para Apple Silicon) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion MLX de 8 bits (esquema affine, group_size=64) generada con `mlx_audio.convert` a partir de koelony/Qwen3-ASR-1.7B-Cantonese-HK v2.1, que a su vez es un ajuste fino de parametros completos de Qwen/Qwen3-ASR-1.7B. El ajuste fino cubre cantonés de Hong Kong y cambio de codigo cantonés-ingles. No se dispone de detalles sobre la arquitectura interna del codificador de audio ni del decodificador, ni sobre el numero de tokens o la composicion del dataset de entrenamiento.

La innovacion tecnica destacable de esta publicacion es el proceso de conversion y empaquetado: se eliminaron los archivos no necesarios para MLX (`comfyui/`, `trainer_state.json`) para minimizar la descarga, y se aplico cuantizacion de 8 bits para igualar la huella de memoria del modelo base cuantizado estandar. El ajuste v2.1 conserva la alineacion de sesgo de vocabulario de dominio (hotword / context biasing) del modelo upstream, lo que permite pasar contexto textual para mejorar el reconocimiento de terminos especificos.

## Capacidades

- Reconocimiento automatico del habla en cantonés de Hong Kong, con salida directa en chino tradicional coloquial (係, 喺, 嘅, 咗, 啲, 嘢, 嚟, 㗎, 畀).
- Cambio de codigo cantonés-ingles: captura terminos en ingles intercalados en el habla cantonesa.
- Sesgo de vocabulario de dominio (hotword / context biasing): acepta un parametro `context` con texto de referencia para mejorar el reconocimiento de terminos propios.
- Seleccion de idioma explicita mediante el parametro `language` (por ejemplo, `language="Cantonese"`).
- Compatibilidad con Qwen3-ForcedAligner-0.6B-8bit para alineacion forzada de transcripciones.
- Sustitucion directa en flujos de trabajo con mlx-audio.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, vision, tool calling ni agentes; el modelo es exclusivamente de transcripcion de audio.

## Casos de uso

- Transcripcion de videos en cantonés de Hong Kong: el modelo esta validado sobre videos reales del canal Leo#講兩句 (clips cortos, explicativos, demostraciones en exterior y resenas largas) con una puntuacion media de calidad de 8,35 sobre 10, lo que lo hace adecuado para subtitulado de contenido en cantonés coloquial.
- Generacion de subtitulos para creadores de contenido: al emitir chino tradicional coloquial y conservar los terminos en ingles, reduce la correccion manual posterior respecto al modelo base sin ajustar.
- Transcripcion de reuniones y entrevistas con hablantes bilingues cantonés-ingles: el cambio de codigo es frecuente en entornos profesionales de Hong Kong y el modelo lo captura un 11 % mejor que la alternativa sin ajustar.
- Integracion en pipelines de alineacion temporal: combinado con Qwen3-ForcedAligner-0.6B-8bit, permite obtener marcas temporales por palabra para subtitulos sincronizados o busqueda dentro de audio.
- Transcripcion con vocabulario especifico de dominio: mediante el parametro `context` se puede sesgar el reconocimiento hacia nombres propios, jerga sectorial o terminologia tecnica concreta.
- Aplicaciones locales en macOS: al ejecutarse con mlx-audio en Apple Silicon con un pico de 7,8 GB de RAM en M4 Pro, es viable para herramientas de escritorio de transcripcion sin depender de la nube.
- Procesamiento por lotes de archivos de audio: la reduccion de descarga a unos 2,3 GB y la velocidad un 4 % superior frente al BF16 facilitan el despliegue en maquinas con espacio y memoria limitados.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (WER, MMLU, etc.). Los unicos datos cuantitativos disponibles son la evaluacion comparativa propia del autor sobre 10 videos reales de cantonés de Hong Kong (unos 39 minutos en total):

| Metrica | Este modelo (base ajustado, 8 bits) | mlx-community/Qwen3-ASR-1.7B-8bit |
|---|---|---|
| Puntuacion media de calidad (sobre 10) | 8,35 | 7,41 |
| Videos con mejor resultado | 10 de 10 | 0 de 10 |
| Fuga de caracteres en chino simplificado (39 min) | 4 caracteres | 154 caracteres |
| Terminos con cambio de codigo capturados | +11 % | linea base |
| Descarga del repositorio | ~2,3 GB | no disponible |
| Pico de RAM (Apple M4 Pro) | 7,8 GB | no disponible (BF16: 8,8 GB) |
| Velocidad relativa frente a BF16 | ~4 % mas rapido | 42-46 % mas lento que 8 bits (BF16) |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: unos 7,8 GB de pico de RAM en Apple M4 Pro segun la model card; el tamano del repositorio es de 2,5 GB.
- GPU recomendadas: hardware Apple Silicon (serie M) con al menos 8 GB de memoria unificada; el autor verifico el funcionamiento en Apple M4 Pro.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente; no se documenta soporte para GPU NVIDIA ni AMD, ya que el formato es MLX.
- Opciones de despliegue: mlx-audio (libreria principal, con `mlx_audio.stt.utils.load_model`); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible como cifra absoluta; solo se indica que es aproximadamente un 4 % mas rapido que el BF16 upstream y que este ultimo es un 42-46 % mas lento que la version de 8 bits.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en cantonés HK | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AFewWordsFromLeo/Qwen3-ASR-1.7B-Cantonese-HK-MLX-8bit | 1,7B | no disponible | 8,35/10 en 10 videos; +11 % cambio de codigo | Apache-2.0 | Hugging Face, formato MLX 8 bits |
| koelony/Qwen3-ASR-1.7B-Cantonese-HK (upstream) | 1,7B | no disponible | mismo ajuste v2.1; formato BF16/GGUF/FP8/NVFP4 | Apache-2.0 | Hugging Face; ~8,17 GB con pesos ComfyUI duplicados |
| mlx-community/Qwen3-ASR-1.7B-8bit | 1,7B | no disponible | 7,41/10 en 10 videos; 154 caracteres simplificados | Apache-2.0 | Hugging Face, formato MLX 8 bits |
| Qwen/Qwen3-ASR-1.7B (base) | 1,7B | no disponible | no disponible | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- El modelo esta especializado en cantonés de Hong Kong; su comportamiento en otros dialectos del chino (mandarin, cantonés de Guangdong, etc.) no esta documentado.
- La evaluacion comparativa procede de un unico autor sobre 10 videos de un solo canal de YouTube (39 minutos), sin conjunto de test independiente ni metrica WER publicada; los resultados deben tomarse como indicativos.
- Riesgo de alucinacion y errores de transcripcion en audio con ruido, musica de fondo o hablantes con acentos no cantoneses; no se documenta ningun mecanismo de mitigacion.
- La cuantizacion a 8 bits puede introducir pequenas perdidas de precision frente al BF16 upstream; el autor afirma que no hay ganancia medible de precision con BF16, pero no aporta datos de WER.
- El formato MLX limita el despliegue a Apple Silicon; no hay pesos GGUF ni safetensors estandar en este repositorio para usar en GPU NVIDIA.
- El recuento de parametros (1,7B) procede del nombre del modelo y no esta verificado; no se debe inferir el tamano de los pesos ni la VRAM a partir de el.
- La licencia Apache-2.0 permite uso comercial, pero se hereda del upstream y conviene revisar las condiciones del modelo base Qwen/Qwen3-ASR-1.7B.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion por terceros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AFewWordsFromLeo/Qwen3-ASR-1.7B-Cantonese-HK-MLX-8bit
- Modelo base del ajuste fino: https://huggingface.co/koelony/Qwen3-ASR-1.7B-Cantonese-HK
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Repositorio GitHub del ajuste fino: https://github.com/koelony/qwen3-asr-cantonese-hk
- Libreria mlx-audio: https://github.com/Blaizzy/mlx-audio
- Proyecto Subpapaya: https://github.com/AFewWordsFromLeo/Subpapaya
- Perfil del creador del ajuste fino: https://huggingface.co/joe2643
