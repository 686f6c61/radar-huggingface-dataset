# esacodeorg/reco-fon

## Resumen

reco-fon es un modelo de reconocimiento automático de habla (ASR) para fon (fongbe), una lengua tonal de la familia gbe hablada principalmente en Benín, desarrollado por esacodeorg. El modelo parte de facebook/w2v-bert-2.0, un encoder de habla preentrenado con aprendizaje autosupervisado sobre más de 4,5 millones de horas de audio, y ha sido afinado con datos etiquetados en fon para la tarea de transcripción mediante una cabeza CTC.

La relevancia del modelo reside en que el fon es una lengua de bajos recursos: los sistemas ASR comerciales apenas lo cubren, y las herramientas existentes para lenguas africanas rara vez incluyen modelos dedicados con licencia abierta. reco-fon ofrece una base reutilizable para desarrolladores que necesiten transcripción de audio en fon, con un WER declarado del 16 % y un CER del 5,9 % sobre el split de test público del corpus J'aime Ma Langue Fon.

El repositorio ocupa 4,9 GB en formato safetensors, está pensado para la librería transformers y tiene acceso restringido (gated) en Hugging Face, por lo que requiere aceptar las condiciones del autor antes de descargarlo.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | W2v-BERT 2.0 (encoder de habla autosupervisado) con cabeza CTC para ASR |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; ventana de entrada dependiente del preprocesado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | fon (fongbe) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se construye sobre facebook/w2v-bert-2.0, un encoder de habla que combina representaciones de características convolucionales con bloques transformer entrenados de forma autosupervisada sobre audio multilingüe a gran escala. Sobre ese backbone, esacodeorg ha realizado un fine-tuning supervisado para reconocimiento de habla en fon, empleando una cabeza de clasificación CTC (Connectionist Temporal Classification) que permite alinear secuencias de audio y transcripciones sin necesidad de segmentación fonética previa.

No se dispone en la información proporcionada de detalles sobre el número exacto de horas de audio de entrenamiento supervisado, la composición del dataset, el uso de aumentación de datos, ni si se aplicaron técnicas de regularización específicas para lenguas tonales. Tampoco se indica si hubo alguna fase de decodificación con modelo de lenguaje externo (LM) en la evaluación; los resultados de benchmarks declarados por el autor corresponden a la evaluación con la cabeza CTC del propio modelo.

## Capacidades

- Transcripción automática de voz (speech-to-text) en fon.
- Salida a nivel de caracteres o palabras mediante decodificación CTC, con soporte de puntuación y marcas diacríticas propias del fon (el CER de 5,9 % sugiere manejo razonable de caracteres especiales y tonos).
- Procesamiento de audio en formato estándar compatible con los preprocesadores de transformers para modelos de habla.
- No dispone de capacidades de generación de texto, razonamiento, código, visión ni tool calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al fon; el backbone w2v-bert-2.0 subyacente tiene cobertura multilingüe, pero el afinamiento está orientado exclusivamente a fon.

## Casos de uso

- Transcripción de audios de servicios públicos en Benín: el modelo puede convertir grabaciones de atención ciudadana en texto para su archivado o análisis posterior, dado que cubre la lengua fon con un error de carácter bajo (5,9 % CER).
- Subtitulado y accesibilidad para contenidos en fon: permite generar subtítulos para vídeos educativos o divulgativos en fon, facilitando el acceso a población con baja alfabetización en francés.
- Digitalización de patrimonio oral: transcripción de entrevistas, cuentos y tradiciones orales en fon para su conservación en corpus digitales.
- Sistemas de voz interactivos (IVR) para zonas rurales: integrar el modelo en un pipeline de ASR + NLU ligero para atención telefónica en lengua local, aprovechando que el modelo es abierto y desplegable en infraestructura propia.
- Investigación lingüística y sociolingüística: generación de transcripciones preliminares sobre grabaciones de campo para acelerar el etiquetado manual por lingüistas.
- Evaluación de calidad de audio o monitorización de contenidos: transcripción automática de emisiones de radio comunitaria en fon para búsqueda y moderación.
- Pipeline de datos para entrenar modelos de traducción fon-francés: el ASR sirve como primer paso para construir corpus paralelos a partir de audio con transcripción en francés.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Tarea | Dataset | Métrica | Valor |
|---|---|---|---|
| Automatic Speech Recognition | J'aime Ma Langue Fon (public test split) | WER | 16 |
| Automatic Speech Recognition | J'aime Ma Langue Fon (public test split) | CER | 5,9 |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no se dispone de cifras oficiales; el repositorio ocupa 4,9 GB en safetensors, por lo que la inferencia en fp32/fp16 requiere del orden de 5-10 GB de VRAM según el lote y la longitud del audio.
- GPU recomendadas: no se indica ninguna en la información proporcionada. Por tamaño, cabría en GPUs de consumo con 8-12 GB (RTX 3060 12 GB, RTX 4070, RTX 4090) y en GPUs de datacenter (A100, H100) para lotes grandes.
- Opciones de despliegue: la librería indicada es transformers; no se mencionan compatibilidades con vLLM, TGI, llama.cpp u Ollama. Al ser un modelo de habla, llama.cpp y Ollama no son aplicables.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tarea | Idiomas | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| reco-fon (esacodeorg) | ASR | fon | cc-by-sa-4.0 | Gated en Hugging Face | WER 16 / CER 5,9 en JML-Fon |
| facebook/w2v-bert-2.0 | Backbone de habla autosupervisado | Multilingüe | No disponible en la información | Público | Modelo base; no es un ASR afinado a un idioma concreto |
| Otros modelos ASR para lenguas africanas | ASR | Diversas | No disponible | No disponible | No se dispone de datos comparativos en la información proporcionada |

No se dispone de comparativas verificadas con modelos ASR específicos de fon en la información proporcionada.

## Limitaciones y advertencias

- Restricción de licencia: cc-by-sa-4.0 exige atribución y compartir bajo la misma licencia las obras derivadas; es necesario revisar el cumplimiento antes de su integración en productos comerciales.
- Acceso gated: el repositorio requiere aceptar las condiciones del autor en Hugging Face antes de la descarga, lo que puede complicar la automatización de pipelines.
- Ámbito lingüístico estrecho: el modelo está afinado solo para fon; no debe esperarse buen rendimiento en otras lenguas gbe ni en mezclas de código.
- Riesgo de alucinación: como todo modelo ASR, puede producir transcripciones plausibles pero incorrectas en segmentos con ruido, música o hablantes no nativos; no hay datos de evaluación en condiciones adversas.
- Variabilidad dialectal: el fon tiene variantes dialectales; el rendimiento puede degradarse fuera de la distribución del corpus J'aime Ma Langue Fon.
- Sesgos: no se documentan análisis de sesgo por género, edad o acento.
- Producción: los resultados de WER/CER son declarados por el autor (verified: false) y proceden de un único split de test; se recomienda validación propia antes de usarlo en producción.
- No hay información sobre el rendimiento en tiempo real ni sobre el preprocesado específico requerido (frecuencia de muestreo, normalización), más allá de lo estándar en transformers.

## Enlaces

- Hugging Face: https://huggingface.co/esacodeorg/reco-fon
- Modelo base: https://huggingface.co/facebook/w2v-bert-2.0
- Dataset de evaluación (J'aime Ma Langue Fon): no disponible en la información proporcionada
- Paper de W2v-BERT 2.0: no disponible en la información proporcionada
- Repositorio de código: no disponible en la información proporcionada
