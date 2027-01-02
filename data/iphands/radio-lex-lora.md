# iphands/radio-lex-lora

## Resumen

radio-lex-lora es un modelo de reconocimiento automático del habla (ASR) en inglés especializado en llamadas de radio bidireccional, desarrollado por el usuario iphands sobre Cohere Transcribe 2 (un modelo de 2.000 millones de parámetros). Consiste en un ajuste fino mediante LoRA de rango 32 ya fusionado en los pesos, por lo que se distribuye como un modelo completo listo para usar sin necesidad de PEFT. El objetivo es transcribir comunicaciones de radio GMRS, mejorando la detección de indicativos (callsigns) respecto al modelo base.

El modelo se publica bajo licencia Apache 2.0, con pesos en formato safetensors y una arquitectura de tipo seq2seq para audio (speech-to-text), igual que su modelo base. Su relevancia radica en que aborda un dominio específico poco cubierto por los modelos ASR generalistas: audio de radio con ruido, desvanecimiento y canales silenciosos, donde el modelo base tiende a fallar en la captura de indicativos.

La información disponible no detalla la arquitectura interna del backbone (tipo de encoder/decoder), los parámetros activos ni la longitud de contexto, más allá de que el pipeline procesa fragmentos de audio de hasta 35 segundos que se dividen automáticamente.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Seq2seq de reconocimiento automático del habla (base: Cohere Transcribe 2), con LoRA rango 32 fusionado |
| Parámetros totales | 2.000 millones (según el autor, "2 billion weights"); el recuento en HF no está verificado |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (procesa audio en fragmentos de hasta 35 segundos, divididos automáticamente) |
| Tipos de cuantización | No disponible (pesos safetensors; cuantización no especificada) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repositorio: 4,3 GB) |

## Arquitectura y entrenamiento

El modelo parte de Cohere Transcribe 2 (2.000 millones de parámetros) al que se le aplicó un ajuste fino mediante LoRA de rango 32, posteriormente fusionado en los pesos. El entrenamiento se realizó en dos fases documentadas: primero con 34,7 horas de llamadas de radio cuyas transcripciones coincidían entre tres modelos ASR (dos rondas, tasa de aprendizaje 1e-4), y después con 656 llamadas corregidas a mano y 406 clips cortos con indicativos verificados auditivamente (cuatro rondas, tasa de aprendizaje 3e-5). Durante la primera fase, la mitad de los clips se degradaron deliberadamente con ruido añadido, desvanecimiento (fading) y cortes breves.

Las grabaciones y transcripciones originales no se han publicado. No se especifica si el backbone emplea un encoder de audio con transformer tipo seq2seq ni la composición completa del dataset de pretraining del modelo base.

## Capacidades

- Transcripción de voz a texto (speech-to-text) en inglés para llamadas de radio de dos vías (GMRS).
- Detección de indicativos (callsigns) con mayor tasa de acierto que el modelo base (43 de 49 frente a 36).
- Generación de marcas de tiempo por palabra y puntuaciones de confianza en formato JSON (al usar cling-eng).
- Autodivisión de audio de más de 35 segundos en fragmentos procesables.
- Procesamiento por lotes de múltiples grabaciones.
- No soporta (según la información disponible) visión, audio multipartita, tool calling ni modos de razonamiento extendido.
- Capacidad multilingüe únicamente confirmada para inglés; otros idiomas no probados.

## Casos de uso

- Transcripción de comunicaciones en repetidores GMRS: el modelo procesa grabaciones de llamadas de radio y las convierte en texto, con mayor captura de indicativos que el modelo base, útil para registros de actividad comunitaria.
- Indexación y búsqueda de archivos históricos de radio: al transcribir lotes de grabaciones, permitiría generar transcripciones buscables de comunicaciones previas, aprovechando el procesamiento por lotes y el soporte de marcas de tiempo.
- Monitorización de actividad en canales silenciosos: el modelo no escribió texto en las 6 llamadas sin voz del conjunto de prueba y obtuvo un 5,8% de WER en canales silenciosos, por lo que es adecuado para filtrar grabaciones vacías.
- Aplicaciones de aficionados a la radio con hardware sin GPU: mediante cling-eng (Rust puro, sin Python ni PyTorch) se ejecuta en CPU a 8 veces tiempo real en un Xeon de 10 núcleos de 2013, apropiado para estaciones de radio locales o Raspberry Pi de gama alta.
- Herramientas de análisis para clubes de radio: transcripción y extracción de indicativos mencionados para elaborar estadísticas de participación en repetidores, con la advertencia de verificar los indicativos antes de usarlos.
- Integración en pipelines de transcripción con GPUs de consumo: usando transformers con `device_map="auto"`, se puede desplegar en estaciones contribuyentes para transcripción en tiempo casi real.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre un conjunto de prueba de 102 llamadas corregidas a mano (no usadas en entrenamiento; 45 ordinarias, 35 difíciles, 15 de canales silenciosos y 7 adicionales, de los cuales 6 sin voz):

| Modelo | Todas las llamadas | Ordinarias | Difíciles | Canales silenciosos | Indicativos detectados (de 49) | Indicativos erróneos |
|---|---|---|---|---|---|---|
| Cohere Transcribe 2 (base) | 8,5% | 5,6% | 12,4% | 8,2% | 36 | 7 |
| Cohere Transcribe 2 Nano (base) | 18,2% | 10,4% | 30,1% | 18,3% | 28 | 8 |
| **radio-lex-lora** | 9,2% | 4,5% | 17,1% | 5,8% | 43 | 11 |
| radio-lex-nano | 12,3% | 5,1% | 25,0% | 8,2% | 44 | 6 |
| radio-lex-nano-lora | 11,6% | 5,5% | 23,1% | 5,8% | 43 | 7 |

El WER (word error rate) mide la proporción de palabras erróneas (omitidas, añadidas o cambiadas); menor es mejor. El autor advierte que el conjunto de prueba es pequeño, proviene de los mismos repetidores que el entrenamiento y que la diferencia global frente al modelo base (9,2% frente a 8,5%) es lo bastante pequeña como para atribuirse al azar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; el repo ocupa 4,3 GB y el autor indica que en CPU se necesitan unos 5 GB de disco y 6 GB de memoria, lo que orienta a un consumo en torno a ese rango en memoria.
- GPU recomendadas: no especificadas para este modelo; en el caso de GPUs, el autor remite a transformers con `device_map="auto"`.
- Ejecución en CPU: mediante cling-eng (Rust puro) a 8 veces tiempo real en un Xeon de 10 núcleos de 2013.
- Cabida en GPU de consumo: no disponible (no se detalla).
- Opciones de despliegue: cling-eng (Rust, en CPU; método preferido por el autor), transformers con `transformers[torch,audio]>=5.27.0` en GPU.
- Latencia y throughput estimados: 8 veces tiempo real en CPU (Xeon de 10 núcleos de 2013) con cling-eng; no se aportan cifras para GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Licencia | WER (todas) | Indicativos detectados | Disponibilidad |
|---|---|---|---|---|---|
| Cohere Transcribe 2 (base) | 2.000 M | Apache 2.0 | 8,5% | 36/49 | Hugging Face (CohereLabs) |
| Cohere Transcribe 2 Nano (base) | No disponible | No disponible | 18,2% | 28/49 | Hugging Face (CohereLabs) |
| radio-lex-nano | No disponible | No disponible | 12,3% | 44/49 | No disponible |
| radio-lex-nano-lora | No disponible | No disponible | 11,6% | 43/49 | No disponible |
| **radio-lex-lora** | 2.000 M (base) | Apache 2.0 | 9,2% | 43/49 | Hugging Face (iphands) |

## Limitaciones y advertencias

- Los indicativos deben verificarse antes de usarlos: el modelo puede escribir indicativos erróneos (11 frente a 7 del base) o inventar indicativos que nadie dijo.
- Entrenado con llamadas reales de radio, por lo que nombres e indicativos reales de esas grabaciones pueden aparecer en las salidas.
- Las llamadas ruidosas o con cortes siguen siendo difíciles (WER del 17,1% en llamadas difíciles, peor que el modelo base); en esas llamadas a veces omite palabras.
- Solo entrenado y probado con llamadas de radio en inglés; otros idiomas no se han probado.
- Conjunto de prueba pequeño (102 llamadas) y procedente de los mismos repetidores que el entrenamiento, por lo que cabe esperar peores resultados en otros sistemas de radio.
- No debe usarse donde un error pueda causar daño a personas, como despacho de emergencias.
- No es un producto de Cohere; los pesos han sido modificados respecto al modelo base.
- Restricción de licencia: Apache 2.0 permite uso comercial, con las condiciones estándar de la licencia (atribución y conservación del aviso de licencia).

## Enlaces

- Hugging Face: https://huggingface.co/iphands/radio-lex-lora
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Modelo base Nano: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Motor de inferencia en CPU (cling-eng): https://github.com/iphands/cling-eng
- Herramienta CLI de Hugging Face (hf): https://huggingface.co/docs/huggingface_hub/guides/cli
