# Helsinki-NLP/opus-mt-tc-big-zls-de

## Resumen
`opus-mt-tc-big-zls-de` es un modelo de traducción automática neuronal desarrollado por el grupo de Tecnología Lingüística de la Universidad de Helsinki dentro del proyecto OPUS-MT. Traduce desde siete variantes de lenguas eslavas del sur (búlgaro, croata, macedonio, serbocroata, esloveno y serbio en alfabetos cirílico y latino) hacia alemán. La arquitectura es un transformer encoder-decoder de tipo "big" procedente de Marian NMT, convertido posteriormente a PyTorch para su uso con la librería `transformers`.

Con aproximadamente 237 millones de parámetros, el modelo se publicó en 2022 como parte de la Tatoeba Translation Challenge y sigue recibiendo actualizaciones en el Hub. Su relevancia actual reside en que cubre pares lingüísticos de bajos recursos que los modelos multilingües generalistas suelen resolver peor, con pesos ligeros y licencia permisiva (Apache 2.0 o CC-BY 4.0). No es un modelo generativo conversacional: es un sistema de traducción especializado, entrenado con datos del corpus OPUS y evaluado en FLORES-101 y Tatoeba.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian NMT, variante "big") |
| Parametros totales | 237.364.351 |
| Parametros activos | No aplica (el modelo no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible en la información proporcionada (pesos en punto flotante; el modelo es compatible con cuantización genérica de PyTorch/transformers) |
| Idiomas soportados | Origen: búlgaro (bg), croata (hr), macedonio (mk), serbocroata (sh/hbs), esloveno (sl), serbio cirílico (sr_Cyrl) y latino (sr_Latn); destino: alemán (de) |
| Licencia | Apache 2.0 o CC-BY 4.0 (doble licencia declarada) |
| Formato de pesos | safetensors, PyTorch y TensorFlow (repositorio de 3,1 GB) |

## Arquitectura y entrenamiento
El modelo emplea una arquitectura transformer encoder-decoder completa, en la configuración "big" de Marian NMT, un framework de traducción automática escrito en C++. Originalmente se entrenó con Marian y después se convirtió a PyTorch para integrarse en `transformers`. El modelo se entrenó para el par multilingüe zls-de (lenguas eslavas del sur a alemán), con datos procedentes del corpus OPUS.

El entrenamiento siguió los procedimientos de la pipeline OPUS-MT-train y forma parte de la Tatoeba Translation Challenge (versión del modelo original: `opusTCv20210807_transformer-big_2022-07-26`). La información disponible no detalla el número exacto de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de optimización como RLHF o DPO; en modelos Marian de esta familia no es habitual y no se declara como tal. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades
- Traducción automática neuronal directa desde búlgaro, croata, macedonio, serbocroata, esloveno y serbio (cirílico y latino) hacia alemán.
- Generación de texto condicionada a la tarea de traducción (text-to-text generation), con token de prefijo/dirección del par lingüístico.
- Manejo de varias escrituras de origen: alfabeto cirílico (sr_Cyrl, mkd, bul) y latino (sr_Latn, hrv, slv, hbs).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni modos de pensamiento: es un modelo de traducción puro.
- No dispone de capacidades de visión, audio, código ni matemáticas más allá de lo que aparezca como texto en la entrada.
- Compatible con la librería `transformers` (pipeline `translation`) y con endpoints de Hugging Face.

## Casos de uso
- **Localización de producto a alemán**: traducción de fichas de producto, textos de catálogo y descripciones escritas en serbocroata o esloveno al alemán para mercados DACH, usando el pipeline `translation` de `transformers` en lotes de frases.
- **Subtitulación y subtitulado corporativo**: traducción de guiones y transcripciones en eslavas del sur a alemán como paso previo a la revisión humana, dado el rendimiento medido en Tatoeba (BLEU 53-56 en varios pares).
- **Soporte multilingüe en atención al cliente**: traducción automática de tickets y correos de usuarios balcánicos a alemán para equipos de soporte que operan en alemán, integrando el modelo en un servicio de inferencia por lotes.
- **Procesamiento de documentación legal y administrativa**: normalización de expedientes y contratos en croata, serbio o macedonio a alemán para revisión jurídica, con validación posterior por traductores humanos debido a los riesgos de error.
- **Curación de corpus para investigación**: generación de traducciones automáticas para ampliar datasets paralelos con dirección zls-de, usando FLORES-101 y Tatoeba como puntos de referencia de calidad.
- **Indexación y búsqueda semántica**: traducción de contenido multilingüe a un único idioma (alemán) para construir índices de búsqueda y embeddings homogéneos en una plataforma de contenidos.
- **Enriquecimiento de datos de entrenamiento**: uso del modelo como generador débil de pseudoetiquetas para entrenar o evaluar modelos de traducción más grandes en pares de bajos recursos.

## Benchmarks y rendimiento
Resultados declarados por el autor del modelo (no verificados):

| Par | Dataset | BLEU | chr-F |
|---|---|---|---|
| bul-deu | FLORES-101 devtest | 28,4 | 0,57688 |
| hrv-deu | FLORES-101 devtest | 27,4 | 0,56674 |
| mkd-deu | FLORES-101 devtest | 29,3 | 0,57688 |
| slv-deu | FLORES-101 devtest | 26,7 | 0,56258 |
| srp_Cyrl-deu | FLORES-101 devtest | 30,7 | 0,59271 |
| bul-deu | Tatoeba v2021-08-07 | 54,5 | 0,71220 |
| hbs-deu | Tatoeba v2021-08-07 | 54,8 | 0,71283 |
| hrv-deu | Tatoeba v2021-08-07 | 53,1 | 0,69448 |
| slv-deu | Tatoeba v2021-08-07 | 21,1 | 0,36339 |
| srp_Latn-deu | Tatoeba v2021-08-07 | 56,0 | 0,72489 |

No se han publicado en la información disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros de tareas generativas), ya que no aplican a un modelo especializado en traducción.

## Requisitos de hardware
- **VRAM estimada para inferencia**: con 237 millones de parámetros, en punto flotante de 16 bits (fp16/bf16) los pesos ocupan en torno a 0,5 GB; en fp32, aproximadamente 0,9 GB. Sumando activaciones y caché, la inferencia cabe con holgura en tarjetas con 2-4 GB de VRAM.
- **GPU recomendadas**: cualquier GPU consumer moderna es suficiente; no requiere A100, H100 ni tarjetas de centro de datos. Se puede ejecutar en CPU sin problemas para cargas por lotes moderadas.
- **Cabe en GPU consumer**: sí, en todas las generaciones actuales (RTX 3060/4060/4090 y superiores), así como en GPUs integradas o Apple Silicon con MPS.
- **Opciones de despliegue**: `transformers` (pipeline `translation`), Hugging Face Inference Endpoints, servidores con Marian NMT (el formato original está en el zip de Tatoeba-MT) y ONNX tras conversión no documentada en la información disponible.
- **Latencia y throughput estimados**: no disponibles en la información proporcionada; al tratarse de un modelo de 237 millones de parámetros, el throughput en GPU debería ser alto, pero no se documentan cifras.

## Comparativa con modelos similares
No se dispone de información sobre modelos comparables en los datos proporcionados. A modo orientativo, dentro del propio proyecto OPUS-MT existen variantes "big" y no "big" por par lingüístico, pero no se ofrecen sus métricas en la información disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| opus-mt-tc-big-zls-de | 237.364.351 | No disponible | Apache 2.0 / CC-BY 4.0 | Hugging Face |
| Alternativas de la misma familia OPUS-MT | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- **Datos de entrenamiento públicos sin filtrar**: el autor advierte de que el modelo se entrenó con datasets públicos variados que pueden contener contenido perturbador, ofensivo o que propague sesgos históricos y actuales.
- **Riesgo de alucinación y errores de traducción**: en un modelo seq2seq de este tamano son habituales las omisiones, repeticiones y traducciones incorrectas de terminología especializada; en esloveno a alemán el BLEU en Tatoeba es notablemente bajo (21,1).
- **Alcance lingüístico estricto**: solo traduce de las lenguas eslavas del sur listadas al alemán; no funciona en la dirección inversa ni hacia otros destinos.
- **Sin control de calidad integrado**: no dispone de mecanismos de razonamiento, verificación o búsqueda que compensen errores; se recomienda revisión humana en documentos legales, médicos o con impacto regulatorio.
- **Licencia dual**: se declara Apache 2.0 o CC-BY 4.0; conviene revisar cuál de las dos aplicar en uso comercial y mantener la atribución correspondiente.
- **Uso en producción**: el repositorio ocupa 3,1 GB por incluir pesos en múltiples formatos; si se despliega en producción se puede descargar solo el formato necesario para reducir el espacio en disco.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-zls-de
- Proyecto OPUS-MT: https://github.com/Helsinki-NLP/Opus-MT
- Framework Marian NMT: https://marian-nmt.github.io/
- Pipeline de entrenamiento OPUS-MT-train: https://github.com/Helsinki-NLP/OPUS-MT-train
- Corpus OPUS: https://opus.nlpl.eu/
- Tatoeba Translation Challenge: https://github.com/Helsinki-NLP/Tatoeba-Challenge
- README de OPUS-MT para zls-deu: https://github.com/Helsinki-NLP/Tatoeba-Challenge/tree/master/models/zls-deu/README.md
- Documentación de Marian en transformers: https://huggingface.co/docs/transformers/model_doc/marian
