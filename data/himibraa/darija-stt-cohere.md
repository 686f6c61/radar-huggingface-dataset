# himibraa/darija-stt-cohere

## Resumen

`himibraa/darija-stt-cohere` es un adaptador LoRA de reconocimiento automático del habla (ASR) para dialecto argelino (darija, código `arq`) con soporte de code-switching árabe-francés. Lo publica el usuario `himibraa` sobre el modelo base `CohereLabs/cohere-transcribe-2.0`, ajustando el encoder-decoder de Cohere mediante PEFT para transcribir habla coloquial argelina, un dominio escasamente cubierto por los sistemas ASR multilingües genéricos.

El repositorio es muy ligero (0,1 GB), coherente con un adaptador LoRA en lugar de pesos completos, y se distribuye en formato `safetensors` bajo licencia CC-BY-4.0. El acceso está restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargarlo. El modelo no registra descargas ni likes en el momento de la consulta, lo que indica un proyecto incipiente o de investigación.

Su relevancia radica en atacar un caso real de ASR de bajo recurso: la darija argelina mezcla árabe dialectal con préstamos y frases en francés, y los ASR estándar entrenados en árabe estándar (MSA) y francés fallan con frecuencia en ese registro mixto. Un adaptador LoRA permite especializar un modelo base grande con coste de entrenamiento y de almacenamiento reducidos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre el modelo base `CohereLabs/cohere-transcribe-2.0` (arquitectura del base: no disponible en la información proporcionada) |
| Parámetros totales | No disponible (adaptador LoRA; el tamaño del repo es de 0,1 GB) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | `ar` (árabe), `arq` (darija argelina), `fr` (francés) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | `safetensors` (adaptador LoRA, librería PEFT) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA (Low-Rank Adaptation) entrenado con la librería PEFT sobre `CohereLabs/cohere-transcribe-2.0`. No se publican en la información disponible detalles sobre el número de capas adaptadas, el rango (`r`), el `alpha`, la tasa de aprendizaje ni el número de pasos de entrenamiento. Tampoco se especifica si el adaptador se aplica únicamente al encoder, al decoder o a ambos.

El modelo está orientado a ASR con code-switching árabe-francés en el dialecto argelino. No se dispone de datos sobre el corpus de entrenamiento (horas de audio, procedencia, si hubo aumento de datos, etiquetado manual o sintético) ni sobre técnicas de regularización o validación. La referencia `arxiv:2411.13424` aparece en los tags del repositorio, pero no se describe en la información proporcionada qué papel cumple (posiblemente el paper del modelo base o del conjunto de datos empleado).

## Capacidades

- Reconocimiento automático del habla (ASR) en darija argelina (`arq`).
- Transcripción con code-switching árabe-francés, es decir, manejo de enunciados que alternan palabras o frases en árabe dialectal y en francés.
- Soporte declarado de árabe (`ar`) y francés (`fr`) además de `arq`, aunque el grado real de cobertura de cada idioma no está documentado.
- Integración con el pipeline `automatic-speech-recognition` de Hugging Face.
- No se documentan capacidades de traducción, diarización de hablantes, puntuación automática, marcas de tiempo ni tool calling.

## Casos de uso

- Transcripción de atención al cliente en call centers argelinos: el modelo puede convertir llamadas en las que el cliente alterna darija y francés en texto, un escenario habitual en banca, telecomunicaciones y comercio en Argelia.
- Subtitulado de contenido audiovisual local: series, vídeos de YouTube y podcasts argelinos que mezclan árabe dialectal con expresiones francesas, donde los ASR entrenados solo en MSA producen transcripciones deficientes.
- Generación de actas y notas de reuniones en empresas argelinas: grabaciones internas con terminología técnica en francés y conversación coloquial en darija.
- Sistemas de voz a texto para aplicaciones móviles de mensajería o dictado en Argelia, aprovechando que el adaptador es ligero y puede desplegarse junto al modelo base en servidores modestos.
- Análisis de opinión y minería de audio en redes sociales: transcripción de vídeos cortos y audios de usuarios argelinos para estudios de mercado o monitorización de marca.
- Accesibilidad para personas con discapacidad auditiva: generación de transcripciones en tiempo casi real de intervenciones públicas o clases grabadas en darija.
- Investigación lingüística y creación de corpus: transcripción de entrevistas para estudios sociolingüísticos sobre code-switching árabe-francés, con revisión humana posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El adaptador ocupa 0,1 GB, pero la inferencia requiere cargar el modelo base `CohereLabs/cohere-transcribe-2.0`, cuyos requisitos de memoria no se detallan en la información proporcionada.
- GPU recomendadas: no disponible. Dependerá del tamaño del modelo base; en general, un ASR de tipo encoder-decoder de tamaño medio puede ejecutarse en GPUs de gama media, pero no hay datos concretos.
- Cabe en GPU de consumo: no se puede confirmar sin conocer el tamaño del modelo base.
- Opciones de despliegue: el adaptador es compatible con el ecosistema PEFT y con el pipeline `automatic-speech-recognition` de Hugging Face. No se documenta compatibilidad con llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas ASR | Licencia | Disponibilidad |
|---|---|---|---|---|
| `himibraa/darija-stt-cohere` | Adaptador LoRA sobre Cohere Transcribe 2.0 | `ar`, `arq`, `fr` | CC-BY-4.0 | Gated en Hugging Face |
| `CohereLabs/cohere-transcribe-2.0` (base) | Modelo ASR completo | No disponible en la información proporcionada | No disponible | Público en Hugging Face |
| Whisper large-v3 (OpenAI) | Modelo ASR completo | Multilingüe, incluye `ar` y `fr`, sin `arq` específico | MIT | Público en Hugging Face |

No se dispone de datos comparativos de rendimiento (WER) entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos: al ser un adaptador entrenado sobre un dialecto concreto (darija argelina), su rendimiento fuera de ese registro o en otras variantes del árabe (marroquí, tunecino, MSA) no está documentado y probablemente sea inferior.
- Riesgo de alucinación: en ASR, el riesgo se traduce en transcripciones inventadas o correcciones espurias cuando el audio es ruidoso o el dialecto se aleja del dominio de entrenamiento. No hay evaluación publicada que cuantifique este riesgo.
- Contexto e idioma: no se especifica la longitud máxima de audio soportada ni el comportamiento en audios largos; la cobertura de `ar` y `fr` está declarada pero no medida.
- Licencia: CC-BY-4.0 permite uso comercial con atribución, pero el acceso al repositorio está restringido (gated), por lo que es necesario aceptar condiciones adicionales en Hugging Face antes de la descarga.
- Producción: no hay benchmarks, ni datos de entrenamiento, ni evaluación de robustez frente a ruido, acentos o solapamiento de hablantes. No se recomienda su uso en producción sin una validación propia con datos del dominio objetivo.
- Dependencia del modelo base: cualquier limitación o cambio de licencia en `CohereLabs/cohere-transcribe-2.0` afecta directamente a este adaptador.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que no ha sido validado por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/himibraa/darija-stt-cohere
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Referencia arXiv en los tags: https://arxiv.org/abs/2411.13424
