# acuens/Cohere-Transcribe-2.0-Nano-GGUF

## Resumen

Cohere-Transcribe-2.0-Nano-GGUF es la conversion a formato GGUF del modelo CohereLabs/cohere-transcribe-2.0-nano, un sistema de reconocimiento automatico del habla (ASR) desarrollado por Cohere Labs. La conversion la firma el usuario acuens y esta empaquetada para su uso con el motor acuens/infer, un runtime en C99 puro de menos de 240 KB, sin dependencias de terceros, con soporte de CPU AVX2/NEON y computo Vulkan 1.1.

El modelo resuelve transcripcion de voz a texto en modo offline, sin dependencias externas y con cero asignaciones de memoria en el hot path. Es relevante porque demuestra que un modelo ASR de tipo Conformer AED puede ejecutarse con paridad numerica exacta respecto a la implementacion de referencia de NeMo en hardware de consumo, tanto en CPU como en GPU via Vulkan.

El archivo GGUF pesa 846,33 MiB en BF16 y mantiene la licencia Apache 2.0 del modelo original. El modelo base pertenece a la familia Cohere Transcribe 2.0 en su variante Nano, orientada a despliegue ligero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer AED (Attention Encoder-Decoder) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (unico peso publicado: `cohere-transcribe-2.0-nano-bf16.gguf`) |
| Idiomas soportados | no disponible en la model card; los benchmarks reportan 28 idiomas de FLEURS |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (BF16) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Conformer AED, es decir, un encoder basado en bloques Conformer (convolucion + atencion) combinado con un decoder autoregresivo de tipo attention encoder-decoder. La conversion a GGUF declara paridad exacta con NeMo, la implementacion de referencia de NVIDIA.

La model card de esta conversion no detalla el volumen de datos de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. Tampoco se documenta ninguna innovacion de entrenamiento especifica del modelo base en la informacion disponible. La innovacion destacable de esta ficha es de despliegue: el motor acuens/infer ejecuta el modelo con cero asignaciones de heap en el hot path, en C99 puro, con backend CPU AVX2/NEON y Vulkan 1.1.

## Capacidades

- Transcripcion de voz a texto (speech-to-text) en modo offline.
- Reconocimiento automatico del habla multilingue: la model card reporta verificacion sobre 28 idiomas de FLEURS.
- Deteccion de actividad de voz (VAD) mediante el archivo opcional `firered-vad-f32.gguf` pasado con `--vad`.
- Seleccion de idioma automatica (`--lang auto`) o explicita.
- Dos modos de transcripcion: limpio (clean) y verbatim.
- Salida en JSON (`--json`) para integracion en pipelines.
- Ejecucion en CPU (AVX2/NEON) y en GPU via Vulkan 1.1 compute.
- No dispone de tool calling, capacidades de agente, vision ni generacion de texto general: es un modelo ASR especializado.

## Casos de uso

- Transcripcion de reuniones y conferencias offline: el modelo procesa grabaciones largas sin conexion; en la model card se reporta una conferencia CppCon de 59,5 minutos transcrita en 73,6 s sobre RTX 3090 Ti con Vulkan (RTFx 48,6x), lo que lo hace adecuado para archivado masivo de audio.
- Subtitulado y transcripcion en tiempo casi real en CPU: con RTFx 20,2x sobre un i5-12600KF (30 s de audio en 1,48 s), es viable en estaciones de trabajo sin GPU dedicada.
- Procesamiento por lotes en servidores sin dependencias: al ser C99 puro sin dependencias de terceros, se integra en entornos restringidos o contenedores minimos donde no se pueden instalar frameworks de Python.
- Asistentes de voz en aplicaciones de escritorio: la salida JSON y el VAD integrado permiten construir interfaces de dictado o comandos por voz en aplicaciones nativas.
- Analisis de llamadas de atencion al cliente: la transcripcion verbatim con marcas de tiempo y la salida estructurada facilitan la extraccion posterior de informacion.
- Investigacion en ASR multilingue: la paridad 56/56 con NeMo sobre 28 idiomas de FLEURS lo convierte en una referencia reproducible para comparar motores de inferencia.
- Transcripcion en dispositivos de borde: el tamano de 846 MiB en BF16 y la ausencia de asignaciones en el hot path permiten despliegues con memoria acotada.

## Benchmarks y rendimiento

| Prueba | Resultado | Entorno |
|---|---|---|
| Paridad con NeMo (clean y verbatim) | 56/56 coincidencia exacta | 28 idiomas FLEURS, Vulkan 1.1 y CPU AVX2 |
| Conferencia CppCon de 59,5 min (3.573 s) | 73,6 s, RTFx 48,6x | RTX 3090 Ti, Vulkan, hot_allocs = 0 |
| Audio de 30 s | 1,48 s, RTFx 20,2x | CPU i5-12600KF de 6 nucleos, AVX2 |

No se han publicado resultados de benchmarks estandar (WER, MMLU, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el archivo BF16 ocupa 846,33 MiB, por lo que la huella de pesos es inferior a 1 GiB y cabe en cualquier GPU con al menos 1-2 GB de VRAM libre.
- GPU recomendadas: la model card verifica funcionamiento en RTX 3090 Ti via Vulkan 1.1; cualquier GPU con soporte Vulkan 1.1 compute deberia ser compatible.
- CPU: funciona en CPU con AVX2 (x86) o NEON (ARM); el benchmark de referencia usa un i5-12600KF de 6 nucleos.
- Despliegue: motor acuens/infer (binario `acuens-infer`, C99 puro, sin dependencias). No se mencionan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTFx 48,6x en RTX 3090 Ti y RTFx 20,2x en CPU i5-12600KF, segun la model card.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Cohere-Transcribe-2.0-Nano-GGUF (esta ficha) | Conformer AED ASR | 846,33 MiB (BF16) | no disponible | Apache 2.0 | Paridad exacta con NeMo, motor C99 sin dependencias |
| CohereLabs/cohere-transcribe-2.0-nano | Conformer AED ASR | no disponible | no disponible | Apache 2.0 | Modelo base original en formato Hugging Face |
| Whisper (OpenAI) | Encoder-decoder transformer ASR | no disponible en esta ficha | no disponible | MIT (variantes) | Alternativa ASR ampliamente usada; no se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de rendimiento comparativo con otros modelos ASR en la informacion proporcionada.

## Limitaciones y advertencias

- La model card de esta conversion no documenta sesgos conocidos ni tasas de alucinacion; al ser un modelo ASR, existe riesgo de transcripciones erroneas en audio con ruido, acentos marcados o solapamiento de voces.
- No se detalla la lista completa de idiomas soportados; solo se confirma la verificacion sobre 28 idiomas de FLEURS.
- La longitud de contexto y la duracion maxima de audio por segmento no estan disponibles.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base CohereLabs/cohere-transcribe-2.0-nano.
- El despliegue esta ligado al motor acuens/infer; no se documenta compatibilidad con runtimes ASR habituales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria extensa de esta conversion concreta.
- Solo se publica un peso en BF16; no hay cuantizaciones de menor precision para reducir aun mas el uso de memoria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/acuens/Cohere-Transcribe-2.0-Nano-GGUF
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Motor de inferencia: https://github.com/acuens/infer
- Sitio web del autor de la conversion: https://acuens.dev/
