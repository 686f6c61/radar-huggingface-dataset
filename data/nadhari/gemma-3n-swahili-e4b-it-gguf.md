# Nadhari/gemma-3n-swahili-E4B-it-gguf

## Resumen

Nadhari/gemma-3n-swahili-E4B-it-gguf es una cuantización en formato GGUF del modelo Alfaxad/gemma-3n-swahili-e4b-text-finetuned, un ajuste fino de google/gemma-3n-E4B-it orientado a tareas de generación de texto con especial atención al suajili. Lo publica el usuario Nadhari en Hugging Face y su propósito es ofrecer una versión lista para inferencia local mediante llama.cpp u otros motores compatibles con GGUF, reduciendo la huella de memoria respecto a los pesos originales.

El modelo base pertenece a la familia Gemma 3n de Google, una arquitectura multimodal optimizada para dispositivos con recursos limitados. El ajuste fino intermedio (Alfaxad) se realizó con Unsloth y TRL, lo que según la model card acelera el entrenamiento aproximadamente 2 veces. El repositorio ocupa 7,3 GB y los metadatos del Hub indican 6.866.172.400 parámetros totales.

La relevancia actual radica en que permite desplegar un modelo de la familia Gemma 3n con ajuste específico para suajili en hardware de consumo, algo poco habitual en el ecosistema de modelos abiertos para lenguas africanas. La licencia combina MITNC-1.0 con los términos upstream de Gemma, por lo que su uso comercial queda sujeto a las condiciones de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 3n (transformer, familia E4B); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 6.866.172.400 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (niveles concretos no disponibles) |
| Idiomas soportados | en (segun metadatos; el ajuste fino apunta a suajili, pero no figura en la lista oficial) |
| Licencia | mitnc-1.0-with-upstream-terms (MITNC-1.0 + Gemma Terms of Use) |
| Formato de pesos | GGUF (repo de 7,3 GB) |

## Arquitectura y entrenamiento

El modelo deriva de google/gemma-3n-E4B-it, una arquitectura de la familia Gemma 3n diseñada por Google para inferencia eficiente en dispositivos. No se dispone en la información proporcionada de detalles sobre el número de capas, mecanismo de atención, composición del dataset de entrenamiento ni número de tokens utilizados en el ajuste fino.

El proceso de ajuste fino se realizó sobre Alfaxad/gemma-3n-swahili-e4b-text-finetuned, que a su vez parte de google/gemma-3n-E4B-it. Según la model card, el entrenamiento se llevó a cabo con Unsloth y la librería TRL de Hugging Face, lo que permitió una velocidad de entrenamiento aproximadamente 2 veces superior. No se especifican métodos de alineación como RLHF o DPO, ni hiperparámetros del ajuste. La cuantización a GGUF la realiza el autor del repositorio (Nadhari) a partir de los pesos ajustados.

## Capacidades

- Generación de texto conversacional en inglés; el ajuste fino está orientado al suajili, aunque los metadatos solo declaran inglés.
- Razonamiento y respuesta a instrucciones heredados del modelo base Gemma 3n-E4B-it.
- Soporte de conversaciones multi-turno (tag `conversational`).
- Compatibilidad con text-generation-inference y endpoints compatibles.
- Capacidades multimodales del modelo base Gemma 3n: no confirmadas en esta cuantización GGUF, que se presenta como text-only.
- Tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Generación de texto en suajili: el ajuste fino sobre Gemma 3n-E4B-it permite producir respuestas en suajili para asistentes conversacionales, aprovechando el conocimiento del modelo base y el ajuste específico del idioma.
- Despliegue local en estaciones de trabajo: al estar en formato GGUF, puede ejecutarse con llama.cpp u Ollama en equipos sin GPU dedicada de gama alta, facilitando prototipos y demos sin infraestructura en la nube.
- Procesamiento de texto en entornos con recursos limitados: el tamaño del repositorio (7,3 GB) y la familia Gemma 3n, optimizada para dispositivos, lo hacen adecuado para aplicaciones edge o portátiles.
- Integración en pipelines de text-generation-inference: los tags del repositorio indican compatibilidad con TGI y endpoints, lo que permite servirlo detrás de una API compatible con OpenAI.
- Experimentación académica con lenguas de bajos recursos: sirve como punto de partida para investigaciones sobre ajuste fino y cuantización de modelos multilingües en suajili.
- Chatbots de atención al cliente en inglés: el modelo conserva las capacidades conversacionales del base Gemma 3n-E4B-it para diálogos multi-turno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 6,87 mil millones de parámetros, una cuantización de 4 bits rondaría los 4-5 GB de VRAM, y una de 8 bits en torno a 7-8 GB (estimación orientativa, no confirmada en la información proporcionada).
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: probable en tarjetas con 8 GB o más de VRAM en cuantizaciones bajas, aunque no confirmado por el autor.
- Opciones de despliegue: llama.cpp, Ollama y motores compatibles con GGUF; también text-generation-inference según los tags del repositorio.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Nadhari/gemma-3n-swahili-E4B-it-gguf | 6,87 B | no disponible | MITNC-1.0 + Gemma Terms | GGUF | Ajuste para suajili, cuantizado |
| Alfaxad/gemma-3n-swahili-e4b-text-finetuned | no disponible | no disponible | Gemma Terms (upstream) | safetensors (presumible) | Modelo base del ajuste |
| google/gemma-3n-E4B-it | no disponible | no disponible | Gemma Terms of Use | safetensors | Modelo original de Google |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al derivar de Gemma 3n, hereda los sesgos del modelo base.
- Riesgo de alucinación: presente como en cualquier modelo generativo de su tamaño; no se han publicado evaluaciones específicas.
- Limitaciones de idioma: los metadatos solo declaran inglés, pese a que el ajuste fino apunta al suajili; el soporte real de suajili no está verificado en la información disponible.
- Restricciones de licencia: la licencia MITNC-1.0 se combina con los Gemma Terms of Use; la sección 3.2 de dichos términos aplica al uso y distribución, incluyendo la Gemma Prohibited Use Policy. El uso comercial requiere revisar ambas licencias.
- Caveats para producción: al ser una cuantización GGUF de un ajuste fino de terceros, no hay garantías de calidad ni benchmarks publicados; conviene validar el comportamiento en el dominio objetivo antes de desplegar.
- El modelo se presenta como text-only en esta cuantización, aunque el base Gemma 3n es multimodal; no se confirma soporte de visión.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Nadhari/gemma-3n-swahili-E4B-it-gguf
- Modelo base del ajuste: https://huggingface.co/Alfaxad/gemma-3n-swahili-e4b-text-finetuned
- Modelo original de Google: https://huggingface.co/google/gemma-3n-E4B-it
- Unsloth: https://github.com/unslothai/unsloth
