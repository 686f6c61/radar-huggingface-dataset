# mojonk/young-sheldon-rvc

## Resumen

Young Sheldon RVC es un modelo de conversión de voz (voice-to-voice) basado en Retrieval-based Voice Conversion (RVC) en su versión 2, entrenado a 40 kHz. Lo publica el usuario mojonk (firmado en la model card como AirBudd Dwyer) y reproduce el timbre de la voz del personaje Young Sheldon. No es un modelo de lenguaje: es un modelo generativo de audio que transforma una grabación de voz de entrada en otra con la identidad vocal del personaje, preservando el contenido lingüístico y la prosodia.

El repositorio ocupa 0,2 GB e incluye el checkpoint `.pth` y el índice de características `.index` necesarios para la inferencia con el ecosistema RVC. El entrenamiento se realizó en diciembre de 2026 sobre una GPU RTX 3090 alquilada en RunPod, con un conjunto de 603 clips (20,2 minutos) durante 200 épocas. Su relevancia es acotada: se trata de un modelo de nicho para doblaje, creación de contenido y experimentación con conversión de voz, no de un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RVC v2 (Retrieval-based Voice Conversion), muestreo 40 kHz |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio) |
| Tipos de cuantizacion | no disponible (checkpoint `.pth` en precision de entrenamiento) |
| Idiomas soportados | no disponible (depende del audio de entrada) |
| Licencia | other |
| Formato de pesos | `.pth` (checkpoint PyTorch) + `.index` (indice de caracteristicas) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura RVC v2, un esquema de conversión de voz que combina un extractor de contenido (HuBERT) con un decoder generativo basado en VITS/So-VITS y un módulo de recuperación por índice (feature retrieval) que sustituye los embeddings de timbre de origen por los del hablante objetivo. La frecuencia de muestreo es de 40 kHz, lo que permite reconstruir armónicos hasta 20 kHz. El seguimiento de tono recomendado por el autor es RMVPE.

El entrenamiento se realizó en diciembre de 2026 sobre una RTX 3090 en RunPod, con 603 clips que suman 20,2 minutos de audio y 200 épocas. No se documentan en la información disponible el tamaño del dataset en tokens ni detalles sobre aumentación de datos, función de pérdida o ajuste fino posterior. El autor recomienda transponer +6 a +10 semitones (valor por defecto +7) para voces masculinas adultas, y dejar el tono en 0 para voces femeninas o infantiles, dado que la voz objetivo es aguda y prepuberal. Ajustes sugeridos: index rate 0,75–0,80 y protect 0,33.

## Capacidades

- Conversión de voz de un hablante a otro (voice-to-voice) preservando el contenido lingüístico.
- Síntesis a 40 kHz con seguimiento de tono mediante RMVPE.
- Recuperación de timbre mediante índice de características (index rate configurable).
- Ajuste de tono (f0-up-key) para adaptar la voz de entrada al registro del personaje.
- No soporta generación de texto, código, matemáticas, visión ni tool calling.
- No dispone de modo de razonamiento ni de capacidades multilingües declaradas.

## Casos de uso

- Doblaje y parodia de contenido: transformar una locución grabada en la voz de Young Sheldon para vídeos de entretenimiento, con control de tono mediante f0-up-key.
- Creación de contenido en redes sociales: generar clips con la voz del personaje a partir de guiones propios, usando el índice de características para mejorar la similitud tímbrica.
- Experimentación en investigación sobre conversión de voz: servir como caso de estudio de un modelo RVC v2 entrenado con un dataset pequeño (20,2 minutos) y 200 épocas.
- Prototipado de asistentes con voz personalizada: integrar el modelo en pipelines de TTS+VC para probar identidades vocales antes de invertir en datasets mayores.
- Educación y demostraciones técnicas: ilustrar el funcionamiento de RVC v2, RMVPE y el ajuste de semitonos en entornos formativos.
- Pruebas de calidad de audio en 40 kHz: evaluar la reconstrucción de armónicos y la naturalidad de la conversión en un caso con voz aguda.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 0,2 GB, por lo que el checkpoint es pequeño y cabe en GPU consumer.
- GPU recomendadas: el entrenamiento se realizó en una RTX 3090; para inferencia, cualquier GPU consumer con suficiente VRAM para el checkpoint y el modelo HuBERT de extracción de características.
- Compatibilidad con GPU consumer: sí, previsiblemente en RTX 3060 o superiores, aunque no se documenta VRAM mínima.
- Opciones de despliegue: ecosistema RVC (webui, inferencia CLI); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Muestreo | Licencia | Disponibilidad |
|---|---|---|---|---|
| Young Sheldon RVC (mojonk) | RVC v2 | 40 kHz | other | Hugging Face |
| RVC v2 base (RVC-Project) | RVC v2 | 40–48 kHz | MIT (código) | GitHub / Hugging Face |
| So-VITS-SVC 4.0 | SVC | 44,1 kHz | AGPL-3.0 (código) | GitHub |
| OpenVoice (MyShell) | Clonación zero-shot | 22,05 kHz | MIT (código) | GitHub / Hugging Face |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Licencia "other": no se especifican términos de uso comercial; es necesario consultar el repositorio antes de cualquier uso en producción.
- Dataset de entrenamiento muy pequeño (20,2 minutos, 603 clips): riesgo de sobreajuste y de artefactos en registros o acentos no representados.
- La voz objetivo es aguda y prepuberal; para voces masculinas adultas requiere transposición de +6 a +10 semitones, lo que puede degradar la naturalidad.
- Riesgo de alucinación auditiva y artefactos en segmentos con ruido, música o solapamiento de hablantes.
- Uso potencialmente problemático por tratarse de la voz de un personaje interpretado por un actor real: posibles implicaciones de derechos de imagen y voz.
- No se documentan idiomas soportados ni evaluación de sesgos.
- No es un modelo de lenguaje: no debe emplearse para tareas de texto, razonamiento o código.

## Enlaces

- Hugging Face: https://huggingface.co/mojonk/young-sheldon-rvc
- Repositorio RVC-Project (código de referencia): https://github.com/RVC-Project/Retrieval-based-Voice-Conversion-WebUI
- Repositorio So-VITS-SVC: https://github.com/svc-develop-team/so-vits-svc
- Repositorio OpenVoice: https://github.com/myshell-ai/OpenVoice
