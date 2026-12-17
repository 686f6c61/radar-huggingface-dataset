# imradhe/cl2-disfluency-restoration-models

## Resumen

`imradhe/cl2-disfluency-restoration-models` es un conjunto de modelos de clasificación de tokens (token classification) derivados de `google-bert/bert-base-uncased`, ajustados sobre el corpus Switchboard para la tarea de restauración de disfluencias del habla. El autor es el usuario `imradhe` de Hugging Face, y el repositorio se publica bajo licencia "other" con acceso restringido (gated), lo que exige aceptar condiciones antes de la descarga.

La tarea de restauración de disfluencias consiste en detectar y etiquetar fenómenos propios del habla espontánea transcrita —repeticiones, reinicios, palabras parciales y muletillas— para poder limpiar o normalizar transcripciones antes de su uso en pipelines posteriores de NLP. Al tratarse de un ajuste fino de BERT base (unos 110 millones de parámetros, encoder transformer con 12 capas), el modelo es ligero, rápido en inferencia y encaja en GPU de consumo, lo que lo hace adecuado para procesar grandes volúmenes de transcripciones en preprocesado.

El repositorio ocupa 0,9 GB y contiene pesos en formato safetensors. No se dispone de información pública sobre el número exacto de variantes incluidas, la composición detallada del dataset de ajuste ni métricas de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT base, 12 capas) |
| Parametros totales | ~110 millones (heredados de bert-base-uncased) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (límite estándar de bert-base-uncased) |
| Tipos de cuantizacion | no disponible (pesos safetensors; cuantización no documentada) |
| Idiomas soportados | inglés (en) |
| Licencia | other (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased`, un encoder transformer bidireccional de 12 capas y 768 dimensiones de ocultación, y se ajusta para token classification, es decir, asigna una etiqueta a cada token de la secuencia de entrada. La cabecera de clasificación se entrena para distinguir tokens que forman parte de disfluencias (repeticiones, reinicios, palabras truncadas) de los que forman parte del contenido fluido.

El ajuste se realiza sobre el corpus Switchboard, un conjunto de transcripciones de conversaciones telefónicas en inglés estadounidense ampliamente utilizado en investigación sobre habla espontánea. No se ha publicado información sobre el número de tokens de entrenamiento, la composición exacta del dataset, hiperparámetros, ni si se emplearon técnicas de regularización o validación cruzada. Tampoco consta el uso de RLHF, DPO ni otras técnicas de alineación, algo esperable en un modelo discriminativo de clasificación de tokens.

## Capacidades

- Clasificación de tokens a nivel de palabra o subpalabra para detectar disfluencias en transcripciones de habla espontánea.
- Identificación de fenómenos típicos del habla disfluente: repeticiones, reinicios, palabras parciales y muletillas.
- Procesamiento de texto en inglés, en el dominio específico de transcripciones conversacionales (Switchboard).
- Salida compatible con el pipeline `token-classification` de Hugging Face Transformers.
- No soporta tool calling, razonamiento multi-paso, agentes, visión, audio ni modo de pensamiento; es un modelo puramente discriminativo.
- Capacidad multilingüe: no, solo inglés.

## Casos de uso

- Limpieza de transcripciones de habla espontánea: el modelo etiqueta cada token como fluido o disfluente, permitiendo eliminar o marcar repeticiones y reinicios antes de alimentar un sistema de resumen o traducción.
- Preprocesado para sistemas ASR: integrar el modelo tras un reconocedor de voz para normalizar la salida y reducir el ruido textual en aplicaciones de dictado o subtitulado.
- Análisis lingüístico de corpus conversacionales: cuantificar la tasa de disfluencias por hablante o por dominio en estudios de psicolingüística o sociolingüística.
- Entrenamiento de modelos de restauración de texto: generar datos etiquetados para entrenar modelos generativos que reescriban transcripciones disfluentes a texto fluido.
- Sistemas de atención al cliente basados en voz: limpiar transcripciones de llamadas antes de aplicar análisis de sentimiento o extracción de entidades.
- Evaluación de calidad de transcripciones: detectar automáticamente segmentos con alta densidad de disfluencias para revisión humana en pipelines de anotación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-1 GB en fp32 para los ~110 millones de parámetros, y menos de 0,5 GB en fp16 o int8.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; modelos como RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo está sobredimensionado para estas últimas.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en CPU para lotes pequeños.
- Opciones de despliegue: Hugging Face Transformers (pipeline `token-classification`), ONNX Runtime, TorchScript; no consta soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo.
- Latencia y throughput estimados: no disponibles; para un encoder de este tamaño en GPU moderna se espera del orden de milisegundos por secuencia de 512 tokens, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| imradhe/cl2-disfluency-restoration-models | ~110 M | 512 | Token classification (disfluencias) | other (gated) | Hugging Face, acceso restringido |
| google-bert/bert-base-uncased | ~110 M | 512 | Modelo base (MLM) | Apache 2.0 | Hugging Face, abierto |
| disfluency detection basados en BERT (varios autores) | ~110 M | 512 | Token classification | variable | Hugging Face, variable |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse sobre Switchboard (inglés estadounidense conversacional telefónico), el modelo puede generalizar mal a otros dominios, acentos o registros.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí puede producir etiquetados erróneos en tokens ambiguos o en fronteras de disfluencia.
- Limitaciones de contexto e idioma: ventana máxima de 512 tokens y solo inglés; transcripciones más largas deben segmentarse.
- Restricciones de licencia: licencia "other" y acceso gated; es necesario revisar las condiciones del autor antes de cualquier uso comercial o redistribución.
- Caveat para producción: no hay métricas publicadas de precisión, recall ni F1, por lo que se recomienda validar el modelo en el dominio objetivo antes de desplegarlo.
- El repositorio ocupa 0,9 GB, lo que sugiere la presencia de múltiples variantes o checkpoints; no se documenta cuál usar en cada caso.

## Enlaces

- Hugging Face: https://huggingface.co/imradhe/cl2-disfluency-restoration-models
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
