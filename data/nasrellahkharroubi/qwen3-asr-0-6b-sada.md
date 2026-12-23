# nasrellahkharroubi/qwen3-asr-0.6b-sada

## Resumen

Qwen3-ASR-0.6B-SADA es un ajuste fino (fine-tune) del modelo de reconocimiento automático de voz Qwen3-ASR-0.6B de Alibaba Qwen, publicado por el usuario nasrellahkharroubi en Hugging Face. El modelo está orientado a la transcripción de voz en árabe y francés, y se distribuye con pesos en formato safetensors bajo una licencia aún no decidida ("not-yet-decided") y con acceso restringido que exige aceptar condiciones en la plataforma.

Con 782 millones de parámetros y un tamaño de repositorio de 3,1 GB, se posiciona como un modelo ASR compacto, adecuado para despliegues con recursos moderados. Su relevancia radica en ser un ejemplo de adaptación de un modelo base multilingüe de Qwen a un dominio o conjunto de datos concreto ("SADA"), aunque la información pública disponible sobre el proceso de entrenamiento y los resultados es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_asr (transformer para reconocimiento automático de voz) |
| Parametros totales | 782.426.112 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | árabe (ar), francés (fr); etiquetas del Hub también incluyen inglés (en) |
| Licencia | other / not-yet-decided (acceso restringido, gated) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura `qwen3_asr` del modelo Qwen/Qwen3-ASR-0.6B, un sistema de reconocimiento automático de voz de la familia Qwen3. Se trata de un ajuste fino supervisado sobre el modelo base, según indican las etiquetas `base_model:finetune:Qwen/Qwen3-ASR-0.6B`.

No se dispone de información pública sobre el número de tokens de entrenamiento, la composición del dataset "SADA", ni sobre si se emplearon técnicas de refuerzo (RLHF/DPO) o decodificación especulativa. Tampoco se documentan innovaciones técnicas específicas del ajuste. Todos estos datos deben considerarse no disponibles.

## Capacidades

- Reconocimiento automático de voz (ASR) en árabe y francés.
- Transcripción de audio a texto, tarea principal del pipeline `automatic-speech-recognition`.
- Posible soporte adicional de inglés según las etiquetas del Hub, aunque no confirmado en la model card.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, visión ni audio generativo.
- No se documenta modo de razonamiento (thinking mode) ni capacidades multimodales más allá del ASR.

## Casos de uso

- Transcripción de reuniones en árabe y francés: el modelo puede convertir grabaciones de audio en texto para actas y resúmenes, aprovechando su tamaño compacto para ejecución en servidores modestos.
- Subtitulado automático de vídeo: generación de subtítulos en árabe y francés para plataformas de contenido, integrándose en pipelines de procesamiento de medios.
- Atención al cliente por voz: transcripción de llamadas o mensajes de voz en centros de contacto bilingües árabe-francés para su posterior análisis o enrutamiento.
- Accesibilidad: conversión de audio a texto para personas con discapacidad auditiva en contenidos en árabe o francés.
- Análisis de contenido radiofónico o podcast: transcripción masiva de emisiones para indexación y búsqueda.
- Documentación clínica o legal dictada: transcripción de notas de voz en entornos profesionales donde se requiera privacidad y despliegue local.
- Investigación lingüística: generación de corpus transcritos en árabe y francés para estudios de habla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 782 millones de parámetros, en FP16 se requieren aproximadamente 1,6 GB de VRAM para los pesos, más overhead de activaciones y audio; en cuantización de 8 bits, alrededor de 0,8 GB; en 4 bits, aproximadamente 0,4 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) puede ejecutar el modelo en FP16; para producción a escala se recomienda A100 o H100.
- Cabe en GPU consumer: sí, en la mayoría de GPU con al menos 4 GB de VRAM.
- Opciones de despliegue: no se documentan opciones específicas; por el formato safetensors y la arquitectura qwen3_asr, se espera compatibilidad con frameworks de inferencia estándar de Hugging Face Transformers, aunque no se confirma soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-ASR-0.6B-SADA | 782M | no disponible | ar, fr (en en tags) | other / not-yet-decided (gated) | Hugging Face, acceso restringido |
| Qwen/Qwen3-ASR-0.6B (base) | ~600M (0.6B) | no disponible | multilingüe (según Qwen) | según Qwen | Hugging Face |
| Whisper small (OpenAI) | 244M | 30 s de audio | multilingüe | MIT | Abierto |
| Whisper medium (OpenAI) | 769M | 30 s de audio | multilingüe | MIT | Abierto |

La comparativa con Whisper es orientativa: Whisper medium tiene un tamaño de parámetros similar (769M) y licencia MIT abierta, mientras que este ajuste tiene licencia no decidida y acceso restringido, lo que limita su adopción comercial frente a alternativas abiertas.

## Limitaciones y advertencias

- Licencia no decidida ("not-yet-decided"): no se garantiza el uso comercial; es un riesgo legal importante para producción.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede complicar la automatización de descargas.
- Sesgos conocidos: no documentados; al ser un ajuste sobre un dataset específico ("SADA"), puede presentar sesgos hacia el dominio de ese corpus.
- Riesgo de alucinación en transcripción: como todo modelo ASR, puede generar texto plausible pero incorrecto en audio ruidoso o con acentos no representados.
- Limitaciones de idioma: solo se confirman árabe y francés; el soporte de inglés no está verificado.
- Contexto de audio: no se documenta la duración máxima de audio soportada.
- Documentación escasa: la model card no detalla el proceso de entrenamiento ni métricas, lo que dificulta evaluar su calidad frente al modelo base.
- Uso en producción: se recomienda validar con datos propios antes de desplegar, dado que no hay benchmarks publicados.

## Enlaces

- Hugging Face: https://huggingface.co/nasrellahkharroubi/qwen3-asr-0.6b-sada
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
