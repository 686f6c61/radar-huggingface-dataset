# BuilderHelm/Cohere-Transcribe-2-Nano-CoreML

## Resumen

Cohere Transcribe 2 Nano Core ML es una conversión a Core ML del modelo de reconocimiento automático del habla Cohere Transcribe 2 Nano (450 millones de parámetros) desarrollado por Cohere Labs. La conversión la firma BuilderHelm AI y su objetivo es permitir la transcripción multilingüe totalmente offline en Macs con Apple Silicon, aprovechando el Neural Engine y la GPU integrada mediante el framework Core ML de Apple.

El paquete se distribuye en dos builds que comparten un mismo decodificador FP16 y el tokenizer y procesador originales sin modificar. El build INT8 cuantiza únicamente el codificador con precisión simétrica por canal, reduciendo el peso de 887 MB a 529 MB (un 40,3 % menos) sin pérdida de precisión apreciable según las pruebas del autor. El build FP16 sirve como referencia de paridad.

La relevancia actual radica en que ofrece reconocimiento de voz en 14 idiomas sobre hardware de consumo Apple, sin conexión a red y con una ventana de audio fija de 35 segundos por inferencia. Es una opción interesante para aplicaciones de dictado, subtitulado local y procesamiento de audio privado en el ecosistema macOS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador Transformer con atención por ventana fija (3501 frames, 128 bins mel) y decodificador autorregresivo de un token con caché KV de 512 posiciones |
| Parametros totales | 450 millones (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 35 segundos de audio por ventana; 512 tokens de generación en el decodificador |
| Tipos de cuantizacion | INT8 simétrico por canal (codificador, build por defecto) y FP16 (codificador de referencia y decodificador compartido) |
| Idiomas soportados | 14: árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino mandarín |
| Licencia | Apache 2.0 |
| Formato de pesos | Paquetes Core ML (.mlpackage) para codificador y decodificador, más tokenizer.json, config.json, processor_config.json y generation_config.json |

## Arquitectura y entrenamiento

El modelo base Cohere Transcribe 2 Nano es un sistema de reconocimiento del habla de tipo codificador-decodificador. El codificador procesa una ventana fija de 35 segundos de audio muestreado a 16 kHz y convertido a 128 bins mel, con enmascaramiento explícito de la longitud de características. El decodificador es autorregresivo y genera un token por paso, apoyándose en una caché de auto-atención de 512 posiciones gestionada por el host, que coincide con el límite de generación de 512 tokens del modelo original.

La conversión a Core ML no implica reentrenamiento ni ajuste fino: el vocabulario y los tokens de prompt son idénticos al checkpoint original. La innovación técnica de este paquete es la cuantización INT8 simétrica por canal del codificador con cómputo en FP16, junto con un reescalado previo al cuadrado en las capas RMSNorm para preservar la estabilidad numérica. El decodificador se mantiene en FP16 en ambos builds. No se dispone de información sobre el volumen de tokens de entrenamiento ni sobre el uso de RLHF o DPO en el modelo base.

## Capacidades

- Transcripción de voz a texto multilingüe en 14 idiomas, con detección del idioma proporcionada por el usuario.
- Procesamiento de audio en ventanas de 35 segundos, adecuado para segmentos cortos y conversacionales.
- Salida en modo verbatim, con puntuación y normalización de referencias mediante NFKC y casefolding.
- Ejecución totalmente offline en el dispositivo, sin envío de audio a servidores externos.
- Aprovechamiento del Neural Engine y la GPU de Apple Silicon mediante Core ML.
- Soporte de dos precisiones (INT8 y FP16) con el mismo contrato de entrada y salida.
- No se menciona soporte de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Dictado por voz en aplicaciones de macOS: el modelo transcribe en local segmentos de hasta 35 segundos, lo que encaja con la captura por frases y evita enviar audio a la nube.
- Subtitulado de reuniones y videollamadas: con 14 idiomas y una ventana de 35 segundos, se puede segmentar el audio en bloques y generar subtítulos en tiempo casi real en un Mac con Apple Silicon.
- Procesamiento de audio confidencial: al ejecutarse íntegramente en el dispositivo, es apto para entornos sanitarios, legales o corporativos donde el audio no puede salir del equipo.
- Transcripción de notas de voz y podcasts: el build INT8 de 529 MB cabe en el almacenamiento de un portátil y permite procesar archivos por lotes sin conexión.
- Aplicaciones de accesibilidad: transcripción local de conversaciones para personas con dificultades auditivas, con latencia baja al usar el Neural Engine.
- Investigación en ASR multilingüe: el build FP16 sirve como referencia de paridad para comparar cuantizaciones y validar pipelines de evaluación sobre FLEURS.
- Integración en herramientas de edición de vídeo: generación de transcripciones sincronizadas para buscar y cortar clips sin depender de servicios externos.

## Benchmarks y rendimiento

Resultados del build INT8 sobre el split de test completo de google/fleurs (9.911 clips, 32,73 horas) en un Apple M5 con CPU_AND_NE, modo verbatim, idioma dado y decodificación greedy. La métrica es WER en 11 idiomas y CER en japonés, coreano y mandarín.

| Idioma | Config | Métrica | Clips | Audio (h) | INT8 |
|---|---|---|---:|---:|---:|
| Italiano | it_it | WER | 865 | 3,52 | 1,94 % |
| Español | es_419 | WER | 908 | 3,09 | 2,90 % |
| Portugués | pt_br | WER | 919 | 3,24 | 3,78 % |
| Alemán | de_de | WER | 862 | 3,15 | 4,08 % |
| Japonés | ja_jp | CER | 650 | 2,36 | 4,23 % |
| Inglés | en_us | WER | 647 | 1,77 | 4,65 % |
| Coreano | ko_kr | CER | 382 | 1,33 | 4,71 % |
| Francés | fr_fr | WER | 676 | 1,95 | 4,71 % |
| Neerlandés | nl_nl | WER | 364 | 0,97 | 5,02 % |
| Polaco | pl_pl | WER | 758 | 2,05 | 5,73 % |
| Vietnamita | vi_vn | WER | 857 | 3,00 | 6,39 % |
| Griego | el_gr | WER | 650 | 1,91 | 7,73 % |
| Mandarín | cmn_hans_cn | CER | 945 | 3,07 | 8,82 % |

El autor indica que el build INT8 iguala la precisión del FP16 en el piloto multilingüe y en pruebas de inglés reservadas. No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM o memoria unificada: el build INT8 ocupa 529,4 MB (codificador 361,1 MB + decodificador 168,3 MB); el FP16 ocupa 886,8 MB (codificador 718,4 MB + decodificador 168,3 MB). Hay que reservar espacio adicional para la caché compilada de Core ML.
- GPU recomendadas: Macs con Apple Silicon (M1, M2, M3, M4, M5). La validación se realizó en un M5 físico con CPU_AND_NE y en máquinas virtuales M1 alojadas en GitHub con CPU_ONLY y CPU_AND_GPU.
- Cabe en GPU de consumo: sí, en cualquier Mac con Apple Silicon; no está pensado para GPU NVIDIA ni AMD.
- Opciones de despliegue: Core ML (framework nativo de Apple), con descarga mediante la CLI de Hugging Face; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cohere Transcribe 2 Nano Core ML (este) | 450 M | 35 s de audio | 14 | Apache 2.0 | Core ML, Apple Silicon |
| Cohere Transcribe 2 Nano (base) | 450 M | No disponible | 14 | Apache 2.0 | Hugging Face, pesos originales |
| Whisper large-v3 | No disponible en la información | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos con otros modelos de ASR en la información proporcionada.

## Limitaciones y advertencias

- Ventana de audio fija de 35 segundos: los audios más largos deben segmentarse manualmente antes de la inferencia.
- Solo funciona en macOS 15 o superior con Apple Silicon; no hay soporte para Windows, Linux ni GPU NVIDIA.
- El paquete no incluye modelos compilados específicos por dispositivo; la compilación se realiza localmente y añade tiempo y espacio en disco.
- Riesgo de alucinación y errores en audio con ruido, acentos marcados o solapamiento de hablantes, habitual en sistemas ASR.
- El rendimiento varía notablemente por idioma: el WER va del 1,94 % en italiano al 8,82 % de CER en mandarín.
- No se han publicado análisis de sesgos demográficos o dialectales en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Cohere Transcribe 2 Nano.
- No se dispone de información sobre latencia, throughput ni consumo energético en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BuilderHelm/Cohere-Transcribe-2-Nano-CoreML
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Perfil del autor: https://huggingface.co/BuilderHelm
- Repositorio GitHub: https://github.com/BuilderHelm/BuilderHelmAudio
- Dataset de evaluación: https://huggingface.co/datasets/google/fleurs
- Página del producto ZenVoice: https://getzenvoice.com
- Descarga de ZenVoice para Mac: https://getzenvoice.com/download
