# Helsinki-NLP/opus-mt-synthetic-en-uk

## Resumen

`Helsinki-NLP/opus-mt-synthetic-en-uk` es un modelo de traducción automática neuronal (NMT) de la familia OPUS-MT, desarrollado por el grupo Helsinki-NLP (Universidad de Helsinki), para el par de idiomas inglés-ucraniano. Se trata de la línea base sintética del artículo "Scaling Low-Resource MT via Synthetic Data Generation with LLMs" (2025), cuyo objetivo es demostrar que los datos de traducción generados por LLM pueden complementar los corpus tradicionales en idiomas con recursos limitados.

El modelo emplea una arquitectura transformer-base de tipo encoder-decoder (Marian), con un tamaño de repositorio de 0,3 GB. Su entrenamiento se realizó a partir de traducciones sintéticas del corpus English Europarl generadas con GPT-4o. En la evaluación sobre FLORES+ obtiene ChrF 51,71 y COMET 78,89 para el par inglés-ucraniano.

Es relevante ahora porque ejemplifica una estrategia reproducible para mejorar la cobertura de pares de baja disponibilidad mediante aumentación de datos, y porque su licencia dual (Apache 2.0 o CC-BY 4.0) permite uso comercial y académico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian, transformer-base) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Inglés (en), ucraniano (uk) |
| Licencia | Apache 2.0 o CC-BY 4.0 (dual, SPDX: Apache-2.0 OR CC-BY-4.0) |
| Formato de pesos | PyTorch (safetensors/PyTorch bin de Hugging Face Transformers) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Marian, un transformer encoder-decoder "base" implementado en la librería Transformers mediante `MarianMTModel` y `MarianTokenizer`. No hay innovaciones arquitectónicas específicas: se trata de una línea base estándar de la familia OPUS-MT.

Los datos de entrenamiento son traducciones sintéticas generadas por GPT-4o a partir del corpus English Europarl (forward translation del inglés al ucraniano). No se indica el número de tokens de entrenamiento ni la composición completa del dataset, ni si se aplicó RLHF o DPO. La evaluación reportada se realizó sobre FLORES+ con métricas automáticas ChrF y COMET, además de evaluaciones humanas según la model card.

## Capacidades

- Traducción automática inglés a ucraniano (y el sentido inverso indicado en la model card como inglés ↔ ucraniano, aunque la generación usada en los ejemplos es en→uk).
- Traducción por lotes mediante `MarianMTModel.generate` con tokenización truncada y con padding.
- Procesamiento de líneas y frases cortas; no se documentan capacidades de documentos largos.
- Soporte multilingüe limitado a los dos idiomas del par (en, uk).
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni modo "thinking".
- Uso como componente en pipelines de traducción o como base para fine-tuning (tag dataset/multilingual en el repo).

## Casos de uso

- Localización de contenido inglés-ucraniano: traducir cadenas de interfaz, documentación y correos mediante la API de Transformers con inferencia en lote por lotes de frases cortas.
- Aumentación de datos para entrenar sistemas de NMT: usar este modelo como generador de líneas base o como referencia para comparar traducciones sintéticas frente a traducciones humanas.
- Investigación en MT de bajos recursos: replicar el protocolo del artículo con Europarl y FLORES+ para analizar el impacto de datos sintéticos generados por LLM.
- Evaluación comparativa rápida: servir de línea base (transformer-base) frente a modelos más grandes o a modelos multilingües para el par en-uk en pruebas de ChrF/COMET.
- Pipelines de preprocesado multilingüe: generar traducciones alineadas para enriquecer corpus de entrenamiento o evaluación en proyectos de moderación de contenido ucraniano.
- Prototipado de aplicaciones de traducción sobre GPU de consumo: con pesos de 0,3 GB y arquitectura base, la inferencia es viable en GPU de gama media como RTX 3060/4080 y en CPU con latencia mayor.
- Servicio interno de traducción de baja latencia: desplegar el modelo con la API de Transformers o servidores compatibles con Hugging Face sobre una única GPU.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre FLORES+ (por par de idiomas, no específicos de modelo comparativo):

| Par de idiomas | ChrF | COMET |
|---|---|---|
| Inglés ↔ Vasco | 53,00 | 81,51 |
| Inglés ↔ Gaélico escocés | 51,10 | 78,04 |
| Inglés ↔ Islandés | 49,91 | 80,16 |
| Inglés ↔ Georgiano | 49,49 | 80,72 |
| Inglés ↔ Macedonio | 57,72 | 82,24 |
| Inglés ↔ Somalí | 45,10 | 78,15 |
| Inglés ↔ Ucraniano | 51,71 | 78,89 |

No se han publicado resultados de benchmarks comparativos adicionales (por ejemplo MMLU, HumanEval o GSM8K) en la información disponible; el modelo es exclusivamente de traducción.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia, el tamaño del repositorio es de 0,3 GB, por lo que los pesos en precisión completa caben holgadamente en tarjetas de 4-8 GB.
- GPU recomendadas: no especificadas por el autor. Para transformer-base caben GPU de consumo como RTX 3060, RTX 4070/4080; GPU de servidor como A100, H100 o L4 no son necesarias pero son compatibles.
- Cabe en consumer GPU: sí, presumiblemente en tarjetas con al menos 4 GB de VRAM, aunque el dato no está confirmado en la información.
- Opciones de despliegue: Hugging Face Transformers (`MarianMTModel`), y presumiblemente vLLM, TGI y llama.cpp/GGUF si existen conversiones; no se listan soportes explícitos en la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Helsinki-NLP/opus-mt-synthetic-en-uk | no disponible (transformer-base) | no disponible | Apache 2.0 / CC-BY 4.0 | Hugging Face (274 descargas, 2 likes) | Línea base sintética en-uk |
| Otros OPUS-MT en-uk de Helsinki-NLP | no disponible | no disponible | Apache 2.0 / CC-BY 4.0 | Hugging Face | No detallados en la información |
| Modelos NMT multilingües tipo NLLB | no disponible | no disponible | no disponible | no disponible | No comparados explícitamente en la información |

No se dispone de comparaciones numéricas con modelos alternativos en la información proporcionada; los únicos datos son los resultados FLORES+ entre pares de idiomas del mismo estudio.

## Limitaciones y advertencias

- Sesgo de dominio: los datos sintéticos provienen de Europarl, por lo que el estilo y vocabulario son parlamentarios y pueden no generalizar bien a otros dominios (técnico, coloquial, sanitario).
- Riesgo de alucinación y errores de traducción propagados por GPT-4o en el proceso de generación de datos.
- Cobertura limitada al par inglés-ucraniano; no es un modelo multilingüe general.
- La model card indica "English ↔ Ukrainian", pero los ejemplos de uso muestran solo traducción en→uk; no está confirmada la bidireccionalidad completa.
- Licencia dual Apache 2.0 / CC-BY 4.0: usar bajo CC-BY implica atribución obligatoria; bajo Apache 2.0 hay menos requisitos de atribución.
- No se proporcionan datos de contexto máximo, cuantización, latencia ni composición exacta del dataset de entrenamiento, lo que dificulta la evaluación en producción.
- Solo 274 descargas y 2 likes en el repositorio: adopción muy baja, sin comunidad extensa que reporte incidencias.

## Enlaces

- Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-synthetic-en-uk
- Paper: https://arxiv.org/abs/2505.14423
- Dataset referenciado: https://huggingface.co/datasets/openlanguagedata/flores_plus (referencia en tags; URL tomada del identificador del dataset)
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia CC-BY 4.0: https://creativecommons.org/licenses/by/4.0/
