# multilingual-tts/OmniVoice-OpenBible-Marathi

## Resumen

OmniVoice-OpenBible-Marathi es un modelo de síntesis de voz (text-to-speech) ajustado a partir de k2-fsa/OmniVoice y especializado en el idioma maratí (código `mr`). Lo publica el usuario multilingual-tts en Hugging Face y está orientado a la conversión de texto a voz en maratí, un idioma indoario hablado principalmente en el estado indio de Maharashtra.

El ajuste se realizó sobre el subconjunto en maratí del dataset OpenBibleTTS, un corpus de audio bíblico paralelo, empleando 4 GPU L40S, una tasa de aprendizaje de 1e-5, weight decay de 0.01, 500 pasos de warmup y 10 000 pasos totales con 8192 tokens por lote. El autor reporta un WER medio del 10,6 % y un UTMOSv2 de 2,69, métricas que permiten valorar la inteligibilidad y la calidad percibida del audio generado.

Es relevante como ejemplo de adaptación de un modelo TTS basado en LLM a un idioma de recursos limitados mediante fine-tuning ligero, y porque el repositorio incluye pesos en safetensors con más de 612 millones de parámetros, lo que facilita su despliegue en pipelines de síntesis de voz personalizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS basado en LLM (modelo base OmniVoice, k2-fsa) |
| Parametros totales | 612.577.288 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | maratí (`mr`) |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 7,4 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del modelo base k2-fsa/OmniVoice, un sistema de text-to-speech de tipo LLM. No se ha publicado en la información disponible el detalle interno de la arquitectura (tipo de transformer, mecanismo de atención, códec de audio o vocoder asociado), por lo que esos extremos deben consultarse en la documentación de OmniVoice.

El entrenamiento consistió en un fine-tuning supervisado sobre el subconjunto maratí de OpenBibleTTS con 4 GPU L40S, learning rate de 1e-5, weight decay de 0.01, 500 pasos de warmup, 10 000 pasos totales y 8192 tokens por lote. No se indica en la información disponible si hubo etapas de RLHF, DPO u otras optimizaciones posteriores. El código y la metodología de adaptación se enlazan al repositorio adapting-llm-based-tts de McGill-NLP.

## Capacidades

- Síntesis de voz (text-to-speech) en maratí a partir de texto de entrada.
- Generación de audio con calidad percibida moderada según UTMOSv2 (2,69) e inteligibilidad medida por WER (10,6 %).
- Especialización en el dominio del corpus de entrenamiento (lectura bíblica en maratí), lo que puede favorecer la prosodia y el vocabulario de ese registro.
- No se documentan capacidades de clonación de voz, control de emoción, tool calling, agentes ni razonamiento multi-paso en la información disponible.
- Capacidad multilingüe: no disponible; el modelo está etiquetado únicamente para `mr`.

## Casos de uso

- Lectura automatizada de textos religiosos en maratí: el modelo se ha ajustado sobre OpenBibleTTS, por lo que es adecuado para narrar pasajes bíblicos o textos litúrgicos con prosodia cercana a la del corpus de entrenamiento.
- Audiolibros y contenido educativo en maratí: permite convertir artículos, apuntes o materiales didácticos en audio para estudiantes y usuarios con discapacidad visual.
- Accesibilidad web y de aplicaciones: integración en servicios que lean en voz alta contenido en maratí para usuarios mayores o con dificultades de lectura.
- Asistentes de voz regionales: como componente TTS en asistentes o interfaces conversacionales dirigidos al mercado de Maharashtra.
- Generación de avisos y anuncios institucionales: locuciones en maratí para radios comunitarias, transporte público o sistemas de megafonía.
- Investigación en TTS de bajos recursos: el modelo sirve como punto de partida para experimentos de adaptación a otros idiomas o dominios mediante fine-tuning ligero, replicando la metodología del autor.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto de evaluacion |
|---|---|---|
| WER medio | 10,6 % | Subconjunto maratí de OpenBibleTTS |
| UTMOSv2 | 2,69 | Subconjunto maratí de OpenBibleTTS |

No se han publicado resultados adicionales de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 612 millones de parámetros en safetensors, la inferencia en precisión completa requiere del orden de 2,5 GB solo para pesos, más memoria para el códec de audio y el estado de decodificación.
- GPU recomendadas: no disponible; el entrenamiento se realizó con 4 GPU NVIDIA L40S.
- Compatibilidad con GPU de consumo: probable en tarjetas con 8-16 GB de VRAM si se dispone de cuantización o carga en precisión reducida, aunque no se documenta en la información disponible.
- Opciones de despliegue: no disponible; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OmniVoice-OpenBible-Marathi | 612.577.288 | no disponible | maratí | no disponible | Hugging Face |
| k2-fsa/OmniVoice (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otros modelos TTS en maratí | no disponible | no disponible | maratí | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al entrenarse sobre un corpus bíblico, el modelo puede presentar sesgo de dominio hacia ese registro y vocabulario.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero el TTS puede producir pronunciaciones incorrectas o artefactos en palabras fuera del dominio de entrenamiento.
- Limitaciones de contexto o idioma: el modelo está etiquetado solo para maratí; no se garantiza su funcionamiento en otros idiomas ni en variantes dialectales.
- Restricciones de licencia: la licencia no está disponible en la información proporcionada, por lo que no puede confirmarse el uso comercial sin consultar el repositorio.
- Caveats para producción: el número de descargas y likes es 0, lo que sugiere un modelo recién publicado y sin validación comunitaria; el WER del 10,6 % y el UTMOSv2 de 2,69 indican calidad moderada, no apta para aplicaciones que exijan fidelidad máxima sin revisión humana.
- El repositorio ocupa 7,4 GB, lo que implica requisitos de almacenamiento considerables para su descarga y despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/multilingual-tts/OmniVoice-OpenBible-Marathi
- Modelo base OmniVoice: https://huggingface.co/k2-fsa/OmniVoice
- Dataset OpenBibleTTS: https://huggingface.co/datasets/davidguzmanr/open-bible-resources
- Repositorio de metodología de adaptación: https://github.com/McGill-NLP/adapting-llm-based-tts
