# ai4bharat/bhili-asr-nemotron-600m

## Resumen

El modelo `ai4bharat/bhili-asr-nemotron-600m` es un sistema de reconocimiento automático del habla (ASR) desarrollado por AI4Bharat, el grupo de investigación del IIT Madras centrado en tecnologías del lenguaje para lenguas indias. Está especializado en bhili (código ISO 639-3 `bhb`), una lengua tribal del oeste de la India hablada por varios millones de personas y con recursos digitales muy escasos. El modelo se enmarca en la familia Nemotron de NVIDIA, reutilizando su arquitectura y su ecosistema de entrenamiento (NeMo).

Con aproximadamente 600 millones de parámetros, está diseñado para ser ligero y desplegable en entornos con recursos limitados, algo crítico para lenguas de bajos recursos donde el hardware disponible suele ser modesto. Soporta inferencia en modo streaming, lo que lo hace apto para transcripción en tiempo real. La licencia MIT facilita su adopción tanto en investigación como en productos comerciales, aunque el acceso está restringido y requiere aceptar condiciones en Hugging Face.

Su relevancia actual radica en la escasez de sistemas ASR de calidad para lenguas tribales indias: la mayoría de los modelos multilingües las ignoran o las cubren de forma marginal. Este modelo representa un esfuerzo deliberado por cerrar esa brecha con un artefacto pequeño, abierto y orientado a producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron (NeMo), ASR tipo encoder-decoder; detalles finos no disponibles |
| Parametros totales | ~600 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | bhili (`bhb`) |
| Licencia | MIT |
| Formato de pesos | no disponible (repo NeMo, 5,2 GB) |

## Arquitectura y entrenamiento

El modelo pertenece a la familia Nemotron de NVIDIA y se distribuye a través de la librería NeMo, lo que implica un pipeline de entrenamiento y despliegue basado en configuración YAML y checkpoints `.nemo`. La información pública disponible no detalla la composición exacta del encoder ni del decoder, el número de capas, la dimensión oculta ni el esquema de atención. La etiqueta "streaming" sugiere que la arquitectura admite procesamiento por chunks con estado, típico de los modelos ASR de NeMo orientados a baja latencia.

Respecto a los datos de entrenamiento, la model card referencia un dataset de tipo `custom`, sin especificar horas de audio, procedencia de las grabaciones ni si se aplicaron técnicas de aumento de datos o destilación desde un modelo mayor. Tampoco se documenta si hubo ajuste con RLHF o DPO (poco habitual en ASR) ni si se empleó decodificación con modelo de lenguaje externo. La ausencia de estos detalles es una limitación importante para evaluar la reproducibilidad del sistema.

## Capacidades

- Reconocimiento automático del habla para bhili, con salida de transcripción en texto.
- Modo streaming: procesamiento de audio por fragmentos con latencia reducida, apto para subtitulado en vivo.
- Especialización monolingüe: no se documenta soporte de code-switching ni de otras lenguas indias.
- Integración con el ecosistema NeMo (transcribe, inferencia por lotes, servidores ASR).
- Tamaño compacto (~600 M) que permite despliegue en GPUs de gama media.
- No se documentan capacidades de tool calling, agentes, visión, audio generation ni modo de razonamiento explícito (etiquetas think).
- Capacidades multilingües: no disponibles; el modelo está etiquetado únicamente para `bhb`.

## Casos de uso

- Transcripción de entrevistas de campo: investigadores lingüistas pueden grabar hablantes de bhili y obtener transcripciones automáticas para análisis léxico y fonético, reduciendo el trabajo manual de anotación.
- Subtitulado en directo de medios locales: el modo streaming permite generar subtítulos en emisiones de radio o televisión comunitaria en bhili con latencia baja.
- Digitalización de archivos orales: bibliotecas y ONG pueden procesar colecciones de audio histórico en bhili y hacerlas buscables mediante texto.
- Atención ciudadana en zonas rurales: integrar el ASR en líneas de atención telefónica para transcribir consultas de hablantes de bhili y derivarlas a operadores humanos.
- Accesibilidad: generar transcripciones para personas sordas en comunidades donde el bhili es la lengua vehicular, un servicio prácticamente inexistente hoy.
- Investigación en ASR de bajos recursos: servir como línea base reproducible para comparar técnicas de adaptación (fine-tuning, destilación, aumento de datos) en lenguas tribales.
- Preservación lingüística: construir corpus escritos a partir de grabaciones orales para documentación y enseñanza del bhili.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: un modelo de ~600 M parámetros en precisión FP16 ocupa aproximadamente 1,2 GB de pesos; con overhead de activaciones y buffers de audio, se estima un consumo de 2-4 GB en inferencia por lotes pequeños. Cifra orientativa, no confirmada por la model card.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM; una RTX 3060 o superior es suficiente para inferencia en tiempo real.
- Cabe en GPU de consumo: sí, previsiblemente en GTX 1660, RTX 2060, RTX 3060, RTX 4060 y superiores.
- Opciones de despliegue: NeMo Toolkit (nativo), servidores ASR de NVIDIA NeMo, exportación a ONNX/TensorRT no documentada; llama.cpp y Ollama no aplican a modelos ASR de este tipo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto/audio | Licencia | Acceso |
|---|---|---|---|---|---|
| ai4bharat/bhili-asr-nemotron-600m | ~600 M | bhili | no disponible | MIT | Restringido (gated) |
| Whisper large-v3 (OpenAI) | ~1,55 B | 99 idiomas (bhili no listado) | 30 s por ventana | MIT | Abierto |
| IndicWhisper / AI4Bharat Indic ASR | variable | lenguas indias principales | variable | variable | Abierto |
| MMS (Meta) | ~1 B | >1.100 lenguas | variable | CC-BY-NC | Abierto |

La comparativa es aproximada: Whisper y MMS cubren muchas lenguas, pero no está documentado que incluyan bhili con calidad útil, mientras que este modelo está entrenado específicamente para ella. No se dispone de métricas comparativas de WER en la información proporcionada.

## Limitaciones y advertencias

- El acceso está restringido: es necesario aceptar condiciones en Hugging Face antes de descargar los pesos.
- Entrenado únicamente para bhili; su uso con otras lenguas producirá transcripciones incorrectas.
- No se documentan los datos de entrenamiento, por lo que se desconocen sesgos de dominio (género, edad, dialecto, acento regional) y posibles problemas de representación.
- Riesgo de alucinación en pasajes de audio con ruido, silencios largos o habla solapada, habitual en ASR.
- Sin métricas publicadas de WER, no es posible garantizar un umbral de calidad en producción sin una evaluación propia.
- El bhili presenta variación dialectal notable; el modelo podría rendir de forma desigual entre comunidades.
- Aunque la licencia MIT permite uso comercial, conviene verificar las condiciones adicionales del acceso restringido en Hugging Face.
- La integración requiere el stack NeMo, lo que añade dependencias frente a alternativas basadas en transformers puro.

## Enlaces

- Hugging Face: https://huggingface.co/ai4bharat/bhili-asr-nemotron-600m
- AI4Bharat (organización): https://huggingface.co/ai4bharat
- NeMo Toolkit (NVIDIA): https://github.com/NVIDIA/NeMo
- Documentación de NeMo ASR: https://docs.nvidia.com/nemo-framework/
- No se han encontrado en la búsqueda web papers, blogs, repositorios o demos adicionales específicos de este modelo.
