# multilingual-tts/OmniVoice-OpenBible-Yoruba

## Resumen

OmniVoice-OpenBible-Yoruba es un modelo de texto a voz (TTS) derivado de k2-fsa/OmniVoice, afinado por el usuario multilingual-tts sobre el subconjunto en yoruba del conjunto de datos OpenBibleTTS. El modelo resuelve la sintesis de voz en yoruba, un idioma de bajos recursos con cobertura limitada en los sistemas TTS comerciales, partiendo de un modelo base multilingue y especializandolo mediante ajuste fino supervisado.

El ajuste se realizo con 4 GPU L40S, tasa de aprendizaje de 1e-5, decaimiento de peso de 0,01, 500 pasos de calentamiento y 10.000 pasos totales, con 8192 tokens por lote. El autor reporta un WER medio del 6 % y un UTMOSv2 de 3,11 sobre el conjunto de evaluacion. El repositorio ocupa 7,4 GB y los metadatos del Hub indican 612.577.288 parametros en los pesos.

Al tratarse de un modelo de la familia OmniVoice (TTS basado en LLM), su relevancia actual radica en demostrar que el ajuste fino de modelos TTS basados en LLM permite obtener sintesis inteligible en idiomas africanos de bajos recursos con recursos de computo moderados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS basado en LLM (familia OmniVoice; detalles internos no disponibles) |
| Parametros totales | 612.577.288 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | yoruba (yo) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de k2-fsa/OmniVoice, un sistema de texto a voz basado en LLM. La model card no detalla la arquitectura interna del modelo base (componentes de codificador de texto, decodificador acustico o vocoder), por lo que no se puede confirmar si emplea un transformer puro, un modelo hibrido o un esquema de dos etapas.

El entrenamiento consistio en un ajuste fino supervisado sobre el subconjunto en yoruba del dataset OpenBibleTTS, con 4 GPU L40S, tasa de aprendizaje 1e-5, weight decay 0,01, 500 pasos de warmup, 10.000 pasos totales y 8192 tokens por lote. No se indica en la informacion disponible si se aplicaron tecnicas de RLHF, DPO u otras optimizaciones posteriores al ajuste supervisado. El autor remite al repositorio adapting-llm-based-tts de McGill-NLP para mas detalles del procedimiento.

## Capacidades

- Sintesis de voz (texto a voz) en yoruba a partir de texto escrito.
- Generacion de audio inteligible con un WER medio reportado del 6 % en el conjunto de evaluacion.
- Calidad perceptual medida con UTMOSv2 de 3,11.
- No se documenta soporte de tool calling, function calling ni modo agente.
- No se documenta soporte multilingue adicional: el modelo esta especializado exclusivamente en yoruba.
- No se documentan capacidades de vision, audio de entrada ni modos de razonamiento extendido.

## Casos de uso

- Lectura de contenido religioso y biblico en yoruba: el modelo se entreno sobre OpenBibleTTS, por lo que es adecuado para narrar pasajes biblicos y textos devocionales en yoruba con pronunciacion consistente.
- Accesibilidad para personas con discapacidad visual: permite convertir articulos, noticias y documentacion en yoruba a audio para lectores de pantalla y aplicaciones de asistencia.
- Aprendizaje de idiomas: puede generar material de escucha en yoruba para cursos y aplicaciones educativas dirigidas a hablantes de la diaspora.
- Locucion de anuncios y avisos institucionales: sintesis de mensajes cortos para servicios publicos, transporte o salud dirigidos a comunidades yoruba-hablantes.
- Produccion de audiolibros y podcast: generacion de narracion en yoruba para contenido editorial de bajo presupuesto, aprovechando el WER del 6 % reportado.
- Integracion en asistentes de voz locales: al ser un modelo de 612 millones de parametros con pesos safetensors, puede desplegarse en infraestructura propia para prototipos de asistentes conversacionales en yoruba.
- Generacion de doblaje para videos educativos: sintesis de pistas de voz en yoruba para material formativo y divulgativo.

## Benchmarks y rendimiento

| Metrica | Resultado | Conjunto |
|---|---|---|
| WER medio | 6 % | Conjunto de evaluacion del autor (no especificado) |
| UTMOSv2 | 3,11 | Conjunto de evaluacion del autor (no especificado) |

No se han publicado en la informacion disponible resultados de benchmarks estandar adicionales (por ejemplo, MOS subjetivo, comparativas con otros sistemas TTS en yoruba) ni comparaciones numericas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 612 millones de parametros en precision completa (fp32) los pesos ocupan aproximadamente 2,45 GB; en fp16/bf16, unos 1,23 GB, a lo que habria que sumar el coste del vocoder y de los buffers de inferencia (no documentados).
- GPU recomendadas: el autor uso 4 L40S para el ajuste fino; para inferencia no se especifican GPU concretas.
- Compatibilidad con GPU de consumo: previsiblemente si en tarjetas con 8-12 GB de VRAM en fp16, aunque no esta confirmado en la documentacion disponible.
- Opciones de despliegue: no se documentan integraciones especificas con vLLM, llama.cpp, Ollama ni TGI. El formato de pesos es safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OmniVoice-OpenBible-Yoruba | 612.577.288 | no disponible | WER 6 %, UTMOSv2 3,11 | no disponible | Hugging Face |
| k2-fsa/OmniVoice (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otros TTS en yoruba | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos suficientes para comparar con alternativas concretas de la misma categoria (TTS en yoruba o TTS basados en LLM). El unico punto de referencia documentado es el modelo base k2-fsa/OmniVoice, del que no se detallan parametros ni resultados.

## Limitaciones y advertencias

- La licencia no esta disponible en la informacion proporcionada; no se puede confirmar si se permite el uso comercial. Es imprescindible verificar la licencia del modelo base k2-fsa/OmniVoice y del dataset OpenBibleTTS antes de cualquier despliegue en produccion.
- El modelo esta especializado exclusivamente en yoruba; no se garantiza un comportamiento correcto con texto en otros idiomas.
- El dominio de entrenamiento (OpenBibleTTS) es principalmente biblico, por lo que el rendimiento fuera de ese dominio (texto tecnico, nombres propios, cifras, siglas) puede degradarse respecto al WER del 6 % reportado.
- El WER y el UTMOSv2 reportados corresponden a un conjunto de evaluacion no especificado en la model card; no hay garantia de que se reproduzcan en condiciones reales de despliegue.
- No se documentan sesgos conocidos, pero un modelo entrenado sobre un corpus biblico puede reflejar el estilo y el vocabulario de ese dominio.
- Riesgo de alucinacion o de pronunciacion incorrecta en entradas fuera de distribucion no cuantificado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; se trata de un modelo muy reciente y sin validacion comunitaria.
- No se documentan requisitos de hardware ni procedimientos de inferencia, lo que dificulta su evaluacion rapida en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/multilingual-tts/OmniVoice-OpenBible-Yoruba
- Modelo base: https://huggingface.co/k2-fsa/OmniVoice
- Dataset OpenBibleTTS: https://huggingface.co/datasets/davidguzmanr/open-bible-resources
- Repositorio de referencia del procedimiento: https://github.com/McGill-NLP/adapting-llm-based-tts
