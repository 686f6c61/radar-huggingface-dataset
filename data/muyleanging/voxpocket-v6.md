# muyleanging/VoxPocket-v6

## Resumen

VoxPocket-v6 es un modelo de síntesis de voz (text-to-speech) con capacidad de clonación de voz, desarrollado por el usuario muyleanging y publicado en Hugging Face. Se trata de un fine-tuning del modelo base openbmb/VoxCPM1.5, orientado específicamente al idioma jemer (khmer) y al inglés, con soporte declarado para code-mixing (mezcla de idiomas dentro de una misma frase), emoción y texto largo. El modelo se distribuye bajo licencia Apache 2.0 con acceso restringido (gated), lo que exige aceptar las condiciones en la plataforma antes de la descarga.

Con 801.729.856 parámetros y un repositorio de 3,6 GB en formato safetensors, el modelo se sitúa en la categoría de TTS de tamaño medio, adecuado para inferencia en GPU de consumo con cuantización o en GPU de datacenter para producción. Su relevancia radica en cubrir un nicho poco atendido: la síntesis de voz de calidad en jemer, un idioma con escasos recursos, combinada con inglés y con soporte de clonación de voz y control emocional.

La ficha se basa únicamente en la información disponible en la model card y los metadatos del Hub; los datos no publicados se indican explícitamente como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de text-to-speech basado en VoxCPM1.5; librería voxcpm) |
| Parametros totales | 801.729.856 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (soporta texto largo según tags) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | jemer (km), inglés (en); code-mixing km/en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se dispone de detalles arquitectónicos específicos en la información proporcionada. El modelo es un fine-tuning de openbmb/VoxCPM1.5, un sistema de text-to-speech, y se carga mediante la librería voxcpm. Los tags indican capacidades de clonación de voz, code-mixing, emoción y texto largo, lo que sugiere un pipeline TTS con codificación de hablante y control prosódico, pero no se especifican componentes concretos (encoder de texto, decoder acústico, vocoder, etc.).

Tampoco se dispone de información sobre el dataset de entrenamiento, el número de tokens o horas de audio utilizadas, ni sobre si se aplicaron técnicas de ajuste fino supervisado, RLHF o DPO. La única información de entrenamiento disponible es que se trata de un fine-tuning del modelo base openbmb/VoxCPM1.5.

## Capacidades

- Síntesis de voz (text-to-speech) en jemer e inglés.
- Clonación de voz a partir de muestras de referencia (tag voice-cloning).
- Code-mixing: mezcla de jemer e inglés dentro de una misma emisión.
- Control de emoción en la voz generada (tag emotion).
- Soporte de texto largo (tag long-text), aunque la longitud máxima concreta no está disponible.
- Generación de audio en formato compatible con la librería voxcpm.
- No se declaran capacidades de tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso, al tratarse de un modelo TTS.

## Casos de uso

- Atención al cliente en jemer: el modelo puede generar respuestas habladas en jemer para sistemas de IVR o asistentes telefónicos, cubriendo un idioma con pocos recursos TTS disponibles.
- Audiolibros y narración de texto largo: gracias al tag long-text, puede narrar documentos extensos en jemer o inglés con una voz consistente.
- Clonación de voz para accesibilidad: generar la voz de un usuario para personas que han perdido el habla, usando muestras de referencia.
- Contenido educativo bilingüe jemer-inglés: el soporte de code-mixing permite generar lecciones donde se alternan frases en ambos idiomas de forma natural.
- Doblaje y localización de vídeo: síntesis de voz con control emocional para doblar contenido al jemer manteniendo la expresividad.
- Generación de voz para aplicaciones móviles offline: con 801 millones de parámetros, es viable desplegarlo en dispositivos con GPU integrada o en servidores modestos mediante cuantización.
- Prototipado de asistentes conversacionales: integración en pipelines de voz (ASR + LLM + TTS) para mercados de habla jemer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 801 millones de parámetros en FP16 se estiman aproximadamente 1,6 GB de pesos, más overhead de activaciones y vocoder (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: no disponibles; por tamaño, cabría en RTX 3060/4070/4090 y en GPU de datacenter como A100 o H100 para servir múltiples peticiones.
- Cabe en GPU de consumo: previsiblemente sí, en GPUs con 4 GB o más de VRAM en FP16 y menos con cuantización, aunque no se publican requisitos oficiales.
- Opciones de despliegue: librería voxcpm (según la metadata del Hub); no se confirma soporte de vLLM, llama.cpp, Ollama o TGI, que están orientados a LLM y no a TTS.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Acceso |
|---|---|---|---|---|
| VoxPocket-v6 | 801.729.856 | jemer, inglés | Apache 2.0 | Restringido (gated) |
| openbmb/VoxCPM1.5 (base) | no disponible | no disponible | no disponible | no disponible |
| Otros TTS jemer | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones completas de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de la descarga.
- Riesgo de uso indebido de la clonación de voz: la capacidad de voice-cloning puede emplearse para suplantación; es responsabilidad del usuario obtener consentimiento y cumplir la normativa aplicable.
- Sesgos y calidad: no se documentan evaluaciones de sesgo ni métricas de calidad (MOS, WER) en la información disponible.
- Cobertura lingüística limitada a jemer e inglés; no se declara soporte para otros idiomas.
- Longitud máxima de texto no especificada; el tag long-text no concreta límites.
- Licencia Apache 2.0 permite uso comercial, pero el acceso gated puede imponer condiciones adicionales que deben revisarse.
- No se documentan requisitos de hardware ni latencias, lo que dificulta planificar despliegues en producción.

## Enlaces

- Hugging Face: https://huggingface.co/muyleanging/VoxPocket-v6
- Modelo base: https://huggingface.co/openbmb/VoxCPM1.5
