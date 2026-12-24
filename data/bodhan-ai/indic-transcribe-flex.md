# bodhan-ai/indic-transcribe-flex

## Resumen

Indic-transcribe-flex es un modelo de reconocimiento automático del habla (ASR) desarrollado por bodhan-ai, ajustado a partir de nvidia/canary-1b-v2, orientado a lenguas índicas y a escenarios de code-switching y code-mixing (alternancia y mezcla de idiomas dentro de una misma emisión). Con aproximadamente 1.222 millones de parámetros, cubre 27 códigos de idioma que incluyen hindi, bengalí, tamil, telugu, maratí, urdu, nepalí, sánscrito y lenguas minoritarias como bodo, dogri, konkani, maithili, manipuri, santali, sindhi, bhoshpuri, haryanvi, bagheli y bhili, además del inglés.

El modelo se distribuye en formato safetensors bajo la librería NeMo, con código personalizado (`custom_code`), y su acceso está restringido en Hugging Face (requiere aceptar condiciones). Su relevancia actual radica en que aborda uno de los problemas prácticos más difíciles del ASR multilingüe: transcribir habla real donde los hablantes alternan entre inglés y lenguas índicas, romanizan palabras o mezclan registros, algo frecuente en contenidos de redes sociales, atención al cliente y medios del sur de Asia.

La ficha se basa exclusivamente en los metadatos disponibles del repositorio; no se ha publicado información detallada sobre datos de entrenamiento, benchmarks ni requisitos de hardware en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (familia Canary, NeMo ASR) |
| Parametros totales | 1.222.553.584 (~1,22 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, as, bn, brx, doi, gu, hi, kn, ks, kok, mai, ml, mni, mr, ne, or, pa, sa, sat, sd, ta, te, ur, bho, hne, bgc, bhb (27 códigos) |
| Licencia | other (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | safetensors (librería NeMo, con custom_code) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura FastConformer de la familia Canary, un encoder conformer con subsampling agresivo para procesar audio de forma eficiente, combinado con un decoder de tipo Transformer para la generación de transcripciones. El modelo base es nvidia/canary-1b-v2, sobre el que bodhan-ai ha realizado un ajuste fino orientado a lenguas índicas, code-switching, code-mixing, romanización, transliteración e identificación de idioma, según las etiquetas del repositorio.

No se dispone de información sobre el número de horas de audio utilizadas, la composición del dataset de ajuste, ni si se aplicaron técnicas de RLHF, DPO o decodificación especulativa. El repositorio incluye código personalizado (`custom_code`), lo que implica que la carga del modelo requiere confiar en código remoto del autor.

## Capacidades

- Reconocimiento automático del habla (ASR) en 27 códigos de idioma, con foco en lenguas índicas.
- Manejo de code-switching y code-mixing: transcripción de emisiones donde se alternan inglés y lenguas índicas dentro de una misma frase.
- Soporte de romanización y transliteración, es decir, salida o procesamiento de texto índico en alfabeto latino.
- Identificación de idioma (language-identification) a nivel de emisión o segmento.
- Procesamiento de audio como entrada y texto como salida (pipeline `automatic-speech-recognition`).
- Capacidad multilingüe amplia en el subcontinente indio, incluyendo lenguas con pocos recursos.
- No se ha documentado soporte de tool calling, agentes, visión, audio generativo ni modo de razonamiento explícito.

## Casos de uso

- Subtitulado de contenido audiovisual multilingüe: transcripción de vídeos y pódcasts del sur de Asia donde los hablantes mezclan hindi, inglés y lenguas regionales, aprovechando el soporte de code-switching del modelo.
- Atención al cliente en centros de contacto: transcripción de llamadas de soporte en las que el cliente alterna entre inglés y su lengua materna, con identificación de idioma para enrutar la conversación.
- Generación de actas y notas de reuniones: conversión de audio de reuniones corporativas en India a texto editable, incluyendo segmentos romanizados.
- Accesibilidad y documentación de lenguas minoritarias: transcripción de grabaciones en bodo, santali, konkani, maithili o manipuri para preservación lingüística y archivo digital.
- Análisis de medios y redes sociales: procesamiento de audio de plataformas donde predomina el habla coloquial con mezcla de idiomas y transliteración informal.
- Sistemas de búsqueda sobre audio: indexación de archivos de audio mediante transcripciones para recuperación posterior por palabras clave.
- Evaluación de calidad de grabaciones: uso de la identificación de idioma y la salida de transcripción para detectar segmentos problemáticos en pipelines de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con ~1,22 mil millones de parámetros, una estimación razonable en fp16 se sitúa en torno a 2,5-3 GB de pesos más overhead de activaciones, pero no hay datos confirmados.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada, aunque el tamaño de parámetros sugiere que podría caber en GPUs consumer de gama media-alta; no hay datos oficiales.
- Opciones de despliegue: librería NeMo (requerida por el formato y el `custom_code`); no se ha documentado compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bodhan-ai/indic-transcribe-flex | ~1,22 mil millones | no disponible | 27 códigos (índicos + en) | other (gated) | Hugging Face, acceso restringido |
| nvidia/canary-1b-v2 (modelo base) | ~1,22 mil millones | no disponible | multilingüe (no detallado) | no disponible | Hugging Face |
| Whisper large-v3 (OpenAI) | ~1,55 mil millones | no disponible | ~99 idiomas | MIT | Abierto |
| AI4Bharat IndicWhisper / IndicASR | no disponible | no disponible | lenguas índicas | no disponible | Hugging Face |

La comparativa se limita a parámetros, idiomas y licencia porque no hay datos de benchmarks ni de contexto para ninguno de los modelos en la información proporcionada.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de la descarga.
- Licencia "other": no se especifican los términos exactos de uso comercial; es imprescindible revisar el acuerdo antes de desplegar en producción.
- Requiere `custom_code`: la carga del modelo implica ejecutar código remoto del autor, lo que añade riesgos de seguridad y de reproducibilidad.
- Dependencia de NeMo: no hay evidencia de soporte en otros runtimes de inferencia, lo que limita las opciones de despliegue.
- Riesgo de alucinación en ASR: como todo modelo de transcripción, puede generar texto inexistente en segmentos con ruido, música o habla solapada.
- Sesgos potenciales: el ajuste se centra en lenguas índicas; el rendimiento en otras lenguas o acentos no está documentado.
- Cobertura desigual: lenguas con pocos recursos (bodo, santali, konkani, manipuri) probablemente tienen menor precisión que hindi o inglés, aunque no hay métricas publicadas.
- Sin datos de benchmarks: no es posible comparar objetivamente su precisión con Whisper o el modelo base Canary.
- Longitud de contexto no documentada: se desconoce la duración máxima de audio procesable en una sola pasada.

## Enlaces

- Hugging Face: https://huggingface.co/bodhan-ai/indic-transcribe-flex
- Modelo base: https://huggingface.co/nvidia/canary-1b-v2
- Repositorio NeMo (librería requerida): https://github.com/NVIDIA/NeMo
- No se han encontrado otros enlaces (papers, blogs, demos) en la información proporcionada.
