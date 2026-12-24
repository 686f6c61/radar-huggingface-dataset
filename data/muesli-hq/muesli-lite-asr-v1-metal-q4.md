# Muesli-HQ/muesli-lite-asr-v1-metal-q4

## Resumen

Muesli Lite ASR v1 (Metal 4 q4) es un paquete de pesos en formato Metal 4 nativo para el modelo de reconocimiento automatico del habla Muesli Lite ASR v1, un fine-tuning de LFM3-Audio-2B orientado a dictado en ingles y limpieza de transcripciones. Lo publica Muesli-HQ en Hugging Face y esta optimizado para macOS 26 o superior sobre Apple Silicon, con ejecucion GPU de copia cero mediante `mmap` sobre un fichero `weights.bin` alineado a pagina.

El problema que resuelve es la inferencia local de ASR de baja latencia en equipos Apple Silicon sin pasar por capas de traduccion de formatos: el bundle usa una cuantizacion `q4_g64` sin perdida obtenida a partir del checkpoint MLX 4-bit `Muesli-HQ/muesli-lite-asr-v1-mlx-4bit`, y se empareja con un codificador de audio externo en Core ML (`FluidInference/lfm3-audio-2b-coreml`, con `AudioEncoder-fp16.mlmodelc` y configuracion `n96`).

Es relevante ahora porque muestra un patron de distribucion especifico de hardware (pesos nativos Metal, encoder Core ML en fp16) para dictado en un solo paso, un caso de uso que exige latencia muy baja y transcripcion limpia en tiempo real. El repo ocupa 1,0 GB y el pipeline declarado es `automatic-speech-recognition`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; derivada de LFM3-Audio-2B (modelo de audio con encoder de audio emparejado aparte) |
| Parametros totales | No disponible (la model card indica que deriva de LFM3-Audio-2B; el conteo exacto del bundle cuantizado no se detalla) |
| Parametros activos | No aplica / no disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `q4_g64` (repack sin perdida de un checkpoint MLX 4-bit) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | LFM Open License v1.0 (`lfm1.0`), campo `license: other` en Hugging Face |
| Formato de pesos | Bundle Metal 4 nativo: `weights.bin` alineado a pagina para `mmap` GPU; encoder de audio Core ML (`AudioEncoder-fp16.mlmodelc`, `n96`) |
| Tamano del repo | 1,0 GB |
| Pipeline | `automatic-speech-recognition` |
| Plataforma objetivo | macOS 26+ en Apple Silicon |
| Autor | Muesli-HQ |
| Fecha de creacion / actualizacion | 2026-12-12 / 2026-12-20 |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La model card describe el modelo base como LFM3-Audio-2B afinado para dictado en ingles y limpieza de texto ("one-pass dictation"), es decir, transcribir y sanear la salida en un solo paso en lugar de encadenar ASR y una pasada posterior de correccion. El bundle publicado no contiene un pipeline completo en un unico formato: los pesos del modelo de lenguaje estan como `weights.bin` en Metal 4 cuantizado `q4_g64`, mientras que el codificador de audio se obtiene por separado de `FluidInference/lfm3-audio-2b-coreml` en fp16 con configuracion `n96`.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se documentan innovaciones de decodificacion (decodificacion especulativa, atencion lineal, etc.). La unica optimizacion tecnica explicita es de empaquetado e inferencia: repack `q4_g64` sin perdida, alineacion a pagina de `weights.bin` para `mmap` de copia cero y ejecucion GPU via Metal 4, lo que reduce el coste de carga de pesos y evita copias de memoria en el proceso de inferencia.

## Capacidades

- Reconocimiento automatico del habla en ingles (`automatic-speech-recognition`) orientado a dictado.
- Limpieza de transcripciones en una sola pasada ("one-pass dictation"), segun la descripcion del autor.
- Ejecucion local acelerada por GPU en Apple Silicon mediante pesos Metal 4 y `mmap` de copia cero.
- Encoder de audio en Core ML en fp16 (`AudioEncoder-fp16.mlmodelc`, `n96`) como componente emparejado.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles declarado; otros idiomas, no disponibles.
- Vision, audio generativo, modo thinking o entrada de audio distinta del ASR: no disponibles.

## Casos de uso

- Dictado de sistema en macOS: el bundle esta pensado para macOS 26+ en Apple Silicon y sustituye el flujo de dictado por un modelo ASR local con pesos Metal 4 cargados via `mmap`; es adecuado porque elimina el envio de audio a la nube y aprovecha la GPU integrada.
- Aplicaciones de notas de voz en el escritorio: transcripcion de grabaciones en ingles con limpieza de puntuacion y formato en una sola pasada, reduciendo el numero de etapas del pipeline frente a un ASR seguido de un modelo de correccion.
- Subtitulado y transcripcion de reuniones en local: procesos por lotes sobre ficheros de audio en ingles ejecutados en un Mac, sin dependencia de servicios externos y con el modelo de pesos completo en disco (1,0 GB de repo).
- Prototipado de interfaces de voz offline: integracion del encoder Core ML y del modelo cuantizado en aplicaciones Swift/Metal para probar ASR de baja latencia en entorno de desarrollo.
- Evaluacion de cuantizacion `q4_g64` en ASR: comparar la salida del bundle Metal frente al checkpoint MLX 4-bit original para medir el impacto del repack en calidad de transcripcion.
- Pipelines de transcripcion privados con datos sensibles: dictado medico, legal o interno en ingles ejecutado localmente en Apple Silicon, donde la confidencialidad descarta APIs remotas.
- Referencia para despliegues hibridos: usar el encoder Core ML en fp16 y el decodificador cuantizado en Metal como ejemplo de particion de modelo entre frameworks en macOS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card enlaza a un articulo de benchmarks de MLX y Metal 4 en Apple Silicon, pero no se incluyen cifras (WER, RTF, latencia) en el contenido proporcionado.

## Requisitos de hardware

- Plataforma obligatoria: macOS 26 o superior con Apple Silicon (arm64); el bundle declarado es Metal 4.
- Memoria: repo de 1,0 GB de pesos; el uso de VRAM/memoria unificada exacto durante la inferencia no esta disponible.
- Aceleracion: GPU Apple Silicon via Metal 4 con `mmap` de copia cero de `weights.bin`; el encoder de audio se ejecuta en Core ML (fp16).
- GPU NVIDIA (A100, H100, RTX 4090, etc.): no soportadas por este bundle, que es especifico de Metal/Core ML.
- Opciones de despliegue: ejecucion nativa Metal 4 + Core ML en macOS; para vLLM, llama.cpp, Ollama o TGI se deberia usar el checkpoint original (MLX 4-bit o el modelo base), no este bundle.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Cuantizacion: `q4_g64`; formatos alternativos como GGUF o safetensors no se ofrecen en este repo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formatos | Plataforma | Licencia |
|---|---|---|---|---|---|
| Muesli Lite ASR v1 (Metal 4 q4) | Derivado de LFM3-Audio-2B (conteo exacto no disponible) | No disponible | Metal 4 (`weights.bin`, q4_g64) + Core ML encoder | macOS 26+ / Apple Silicon | LFM Open License v1.0 |
| Muesli-HQ/muesli-lite-asr-v1-mlx-4bit | Derivado de LFM3-Audio-2B | No disponible | MLX 4-bit | Apple Silicon (MLX) | No disponible |
| FluidInference/lfm3-audio-2b-coreml | Encoder de audio LFM3-Audio-2B | No disponible | Core ML (fp16) | Apple Silicon | No disponible |

No se dispone de datos de rendimiento comparado (WER, latencia) entre estas variantes en la informacion suministrada. Frente a modelos ASR genericos no se puede establecer comparacion numerica con los datos disponibles.

## Limitaciones y advertencias

- Solo ingles declarado: no hay soporte multilingue documentado.
- Exclusivo de macOS 26+ en Apple Silicon con Metal 4; no es portable a Linux, Windows ni GPU NVIDIA sin convertir pesos.
- Dependencia de dos artefactos: el bundle `weights.bin` no incluye el encoder de audio completo, que debe obtenerse de `FluidInference/lfm3-audio-2b-coreml` (`AudioEncoder-fp16.mlmodelc`, `n96`); la version y el emparejamiento deben coincidir.
- Licencia LFM Open License v1.0 (`license: other` en Hugging Face): deben revisarse las restricciones de uso comercial en el fichero `LICENSE` antes de produccion; no se detallan en la informacion disponible.
- Riesgo de alucinacion y errores de transcripcion en audio con ruido, acentos no ingleses o vocabulario tecnico: no cuantificado (sin WER publicado en esta informacion).
- Cero descargas y cero likes en el momento de la consulta: ecosistema de uso muy limitado, con poca validacion externa.
- Al ser una cuantizacion `q4_g64` derivada de un checkpoint 4-bit, la calidad final puede diferir de la del modelo base en fp16; no hay mediciones comparativas publicadas.
- No hay informacion sobre sesgos, contexto maximo de audio, ni limites de duracion por fichero.

## Enlaces

- Hugging Face: https://huggingface.co/Muesli-HQ/muesli-lite-asr-v1-metal-q4
- Checkpoint MLX 4-bit referenciado: https://huggingface.co/Muesli-HQ/muesli-lite-asr-v1-mlx-4bit
- Encoder Core ML emparejado: https://huggingface.co/FluidInference/lfm3-audio-2b-coreml
- Benchmarks MLX y Metal 4 en Apple Silicon: https://muesli.works/blog/metal-4-dictation-apple-silicon/
- Como se afinaron Pro y Lite para dictado en un solo paso: https://muesli.works/blog/one-pass-dictation-mac/
