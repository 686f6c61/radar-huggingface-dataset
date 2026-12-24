# Hanish/ullim

## Resumen

Ullim es un modelo de síntesis de voz (text-to-speech) derivado mediante fine-tuning de `kyutai/pocket-tts`, publicado por el usuario Hanish en Hugging Face. Su propósito es la generación de audio hablado con capacidad de clonación de voz y streaming, orientado a ejecución en dispositivo (on-device) y en CPU, con soporte para coreano e inglés. Forma parte de la familia de modelos "pocket-tts", una librería especializada en TTS ligero.

El modelo parte de los pesos de `kyutai/pocket-tts` y se ajusta con los conjuntos de datos `seastar105/emilia-yodas-ko-filtered-pocket-tts` y `nvidia/hifitts-2`, lo que explica su cobertura bilingüe coreano-inglés. Con aproximadamente 109,5 millones de parámetros, está diseñado para inferencia de baja huella computacional, con un tamaño de repositorio de 0,4 GB.

Su relevancia radica en combinar clonación de voz, streaming y ejecución en CPU en un modelo de tamaño compacto y licencia permisiva (CC BY 4.0), lo que facilita su integración en aplicaciones de extremo a extremo sin dependencias de GPU dedicada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base: kyutai/pocket-tts; librería pocket-tts) |
| Parámetros totales | 109.502.146 |
| Parámetros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Coreano (ko), inglés (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

No se dispone de detalles arquitectónicos específicos más allá de la información del Hub: el modelo es un fine-tuning de `kyutai/pocket-tts`, una arquitectura de text-to-speech orientada a inferencia ligera, streaming y ejecución en CPU. El repositorio referencia el artículo arXiv:2509.06926, que presumiblemente documenta la familia base, pero en la información proporcionada no se detallan componentes como el tipo de codificador de audio, el vocoder o el mecanismo de atención.

El entrenamiento de ajuste se realizó sobre dos conjuntos de datos: `seastar105/emilia-yodas-ko-filtered-pocket-tts` (datos en coreano filtrados para TTS) y `nvidia/hifitts-2` (corpus de TTS multi-hablante en inglés). No se indica en la información disponible si se empleó RLHF, DPO ni otras técnicas de alineación, ni el número de tokens o horas de audio utilizados.

## Capacidades

- Generación de voz (text-to-speech) a partir de texto.
- Clonación de voz.
- Streaming de audio.
- Ejecución en dispositivo y en CPU.
- Soporte bilingüe: coreano e inglés.
- Compatible con la librería `pocket-tts`.
- No se indica soporte de tool calling, razonamiento multi-paso ni otras capacidades multimodales.

## Casos de uso

- Audiolibros y narración de contenido en coreano e inglés: el modelo puede convertir textos largos en voz natural, con la ventaja de ejecutarse en CPU para abaratar costes de servidor.
- Asistentes de voz en aplicaciones móviles o embebidas: por su tamaño (~109,5M de parámetros) y su orientación on-device, puede integrarse en dispositivos con recursos limitados sin depender de la nube.
- Clonación de voz para accesibilidad: permite generar voces personalizadas para usuarios con discapacidad del habla, usando la capacidad de clonación del modelo.
- Generación de voz para videojuegos y personajes: el streaming y la clonación permiten voces diferenciadas en tiempo real.
- Doblaje y localización bilingüe: al cubrir coreano e inglés, puede usarse para generar pistas de audio en ambos idiomas a partir de guiones de texto.
- Sistemas de atención telefónica automatizada: la ejecución en CPU y el streaming facilitan la integración en centralitas y servicios de IVR con presupuestos ajustados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con ~109,5M de parámetros (0,4 GB de repo), la huella en memoria es muy reducida y puede ejecutarse en CPU.
- GPU recomendadas: no se especifican; dado el tamaño, cualquier GPU consumer (por ejemplo, RTX 3060 o superior) sería sobredimensionada, y no se requiere GPU dedicada.
- Compatibilidad con GPU consumer: sí, previsiblemente en cualquier GPU consumer; también en CPU, según las etiquetas del modelo.
- Opciones de despliegue: librería `pocket-tts` (indicada en el Hub). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|
| Hanish/ullim | ~109,5M | ko, en | CC BY 4.0 | TTS ligero, clonación, streaming, on-device |
| kyutai/pocket-tts | No disponible | No disponible | No disponible | Modelo base de la familia pocket-tts |
| Alternativas TTS compactas | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes sobre modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El acceso al modelo está restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargarlo.
- Solo se documentan dos idiomas (coreano e inglés); el rendimiento en otros idiomas no está garantizado.
- No hay datos de benchmarks ni evaluaciones de calidad publicadas, por lo que no puede compararse objetivamente su fidelidad frente a otros TTS.
- La clonación de voz implica riesgos éticos y legales (suplantación, uso fraudulento); es responsabilidad del usuario cumplir la normativa aplicable sobre voz sintética.
- La licencia CC BY 4.0 permite uso comercial con atribución, pero exige respetar las condiciones de atribución y compartir de forma compatible.
- Al ser un fine-tuning de un modelo base, hereda las limitaciones y sesgos no documentados del modelo `kyutai/pocket-tts`.
- No se dispone de información sobre cuantización, latencia ni throughput, lo que dificulta estimar su rendimiento en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Hanish/ullim
- Modelo base: https://huggingface.co/kyutai/pocket-tts
- Artículo: https://arxiv.org/abs/2509.06926
- Dataset (coreano): https://huggingface.co/datasets/seastar105/emilia-yodas-ko-filtered-pocket-tts
- Dataset (inglés): https://huggingface.co/datasets/nvidia/hifitts-2
