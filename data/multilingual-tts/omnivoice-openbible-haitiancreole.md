# multilingual-tts/OmniVoice-OpenBible-HaitianCreole

## Resumen

OmniVoice-OpenBible-HaitianCreole es un modelo de síntesis de voz (text-to-speech) obtenido mediante ajuste fino (fine-tuning) de k2-fsa/OmniVoice sobre el subconjunto de criollo haitiano del conjunto de datos OpenBibleTTS. Lo publica la organizacion multilingual-tts en Hugging Face y esta especializado en un unico idioma, el criollo haitiano (codigo `ht`), con 612.577.288 parametros y un repositorio de 7,4 GB en formato safetensors.

El modelo parte de la arquitectura base de OmniVoice, un TTS basado en LLM, y se ha adaptado con 10.000 pasos de entrenamiento en 4 GPU L40S. Su interes practico radica en que cubre un idioma de bajos recursos para el que existen pocos sistemas TTS abiertos, y lo hace con metricas publicadas por el autor (34 % de WER medio y 2,92 de UTMOSv2).

El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que debe considerarse un artefacto experimental o de investigacion mas que un modelo consolidado en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS basado en LLM (hereda la arquitectura de k2-fsa/OmniVoice; detalles internos no disponibles) |
| Parametros totales | 612.577.288 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | criollo haitiano (ht) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de k2-fsa/OmniVoice, un sistema de text-to-speech de tipo LLM. La model card no detalla la arquitectura interna (numero de capas, dimensiones, mecanismo de atencion ni representacion acustica), por lo que esos datos figuran como no disponibles. Tampoco se documenta la longitud de contexto ni el vocabulario del tokenizador de texto o de audio.

El entrenamiento se realizo sobre el subconjunto de criollo haitiano del dataset OpenBibleTTS (alojado en `davidguzmanr/open-bible-resources`), con 4 GPU L40S, tasa de aprendizaje 1e-5, weight decay 0,01, 500 pasos de calentamiento y 10.000 pasos totales, con 8192 tokens por lote. No se menciona el uso de RLHF, DPO ni tecnicas de alineacion adicionales. El autor remite al repositorio `McGill-NLP/adapting-llm-based-tts` para reproducir el procedimiento de adaptacion.

## Capacidades

- Sintesis de voz (text-to-speech) en criollo haitiano a partir de texto.
- Especializacion monoidioma: el modelo esta ajustado exclusivamente para `ht`, no se documenta soporte multilingue.
- No se documenta soporte de tool calling, function calling ni comportamiento de agente.
- No se documenta modo de razonamiento ni etiquetas think.
- No se documenta clonacion de voz, control de estilo, emocion ni prosodia configurable.
- No se documenta capacidad de vision, audio de entrada ni traduccion.
- El pipeline declarado en el Hub es `text-to-speech`, por lo que la entrada esperada es texto y la salida es audio.

## Casos de uso

- Locucion de contenido religioso en criollo haitiano: el modelo se entreno sobre OpenBibleTTS, por lo que es adecuado para narrar pasajes biblicos y textos liturgicos con una voz sintetica coherente, aunque la calidad medida (34 % de WER) limita su uso sin revision.
- Accesibilidad para personas con discapacidad visual: lectura en voz alta de noticias, documentos y avisos en criollo haitiano, un idioma con escasa cobertura en motores TTS comerciales.
- Avisos y comunicaciones institucionales: generacion de mensajes de salud publica, alertas meteorologicas o informacion administrativa en criollo haitiano para difusion por radio o telefonia.
- Educacion y alfabetizacion: produccion de material audio para escuelas y programas de aprendizaje de lectura en criollo haitiano, donde la disponibilidad de voces sinteticas es muy reducida.
- Investigacion en TTS de bajos recursos: el modelo sirve como punto de partida reproducible (con hiperparametros publicados) para experimentos de adaptacion de OmniVoice a otros idiomas del mismo dataset.
- Prototipado de asistentes de voz locales: integracion en un pipeline de atencion al cliente o kiosco en criollo haitiano, siempre que se acepte la tasa de error de palabra reportada y se valide con hablantes nativos.
- Generacion de audiolibros y podcast de nicho: sintesis por lotes de textos largos en criollo haitiano, con revision humana posterior para corregir errores de pronunciacion.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| WER medio | 34 % | Reportado por el autor en la model card |
| UTMOSv2 | 2,92 | Reportado por el autor en la model card |

No se han publicado resultados comparativos con otros modelos TTS en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 612.577.288 parametros, en precision completa (fp32) los pesos ocupan aproximadamente 2,45 GB; en fp16/bf16, unos 1,23 GB. A ello hay que sumar el coste del decodificador acustico y del vocoder, no documentado.
- GPU recomendadas: el entrenamiento se realizo en 4 GPU NVIDIA L40S; para inferencia no se especifica GPU minima.
- Cabe en GPU de consumo: previsiblemente si en tarjetas con 8 GB o mas de VRAM en fp16, aunque no hay confirmacion del autor.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI. El formato de pesos es safetensors, lo que sugiere despliegue con bibliotecas de Python compatibles con el codigo de OmniVoice.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|---|
| OmniVoice-OpenBible-HaitianCreole | 612.577.288 | no disponible | ht | no disponible | 34 % WER, 2,92 UTMOSv2 | Hugging Face |
| k2-fsa/OmniVoice (base) | no disponible | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otros TTS para criollo haitiano | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion directa posible es con el modelo base k2-fsa/OmniVoice, del que no se dispone de ficha tecnica en la informacion proporcionada. No se identifican alternativas comparables en la misma categoria y idioma con datos verificables.

## Limitaciones y advertencias

- Tasa de error de palabra del 34 %: es una cifra alta para produccion; implica que aproximadamente uno de cada tres fonemas o palabras se transcribe incorrectamente, lo que exige revision humana.
- Calidad subjetiva moderada: UTMOSv2 de 2,92 sobre una escala habitual de 1 a 5, lejos de calidad de locucion natural.
- Dominio limitado: el ajuste se hizo sobre un corpus biblico, por lo que el rendimiento fuera del registro religioso puede degradarse.
- Un solo idioma: no hay soporte de otros idiomas ni de cambio de idioma en una misma locucion.
- Sesgos no evaluados: no se documenta analisis de sesgos de genero, edad o acento en la voz sintetizada.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; debe consultarse antes de cualquier despliegue.
- Madurez baja: 0 descargas y 0 likes; no hay evidencia de uso en produccion ni de mantenimiento continuado.
- Sin datos de cuantizacion ni de despliegue: no se documentan versiones GGUF, ONNX ni optimizaciones de inferencia.
- Riesgo de alucinacion acustica: como todo TTS generativo, puede producir artefactos, omisiones o repeticiones en textos largos o con caracteres no vistos en entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/multilingual-tts/OmniVoice-OpenBible-HaitianCreole
- Modelo base: https://huggingface.co/k2-fsa/OmniVoice
- Dataset OpenBibleTTS: https://huggingface.co/datasets/davidguzmanr/open-bible-resources
- Repositorio de adaptacion: https://github.com/McGill-NLP/adapting-llm-based-tts
