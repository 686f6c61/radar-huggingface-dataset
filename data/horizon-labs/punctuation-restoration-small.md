# Horizon-Labs/punctuation-restoration-small

## Resumen

Punctuation restoration (small) es un modelo de clasificación de tokens desarrollado por Horizon-Labs que restaura la puntuación en textos que carecen de ella. Está construido sobre `jhu-clsp/mmBERT-small`, un transformer encoder de tipo ModernBERT multilingüe, y cuenta con 140.643.846 parámetros. Su función concreta es predecir, tras cada palabra, una de las marcas `.` `,` `?` `:` `-` o ninguna, lo que lo hace directamente aplicable a transcripciones ASR, subtítulos, mensajes de chat, notas de voz y texto extraído por OCR.

El modelo cubre 88 idiomas y está diseñado para funcionar con cualquier capitalización, incluida la salida en minúsculas típica de muchos sistemas de reconocimiento de voz. Es un modelo pequeño y eficiente: el repositorio incluye pesos en safetensors, así como archivos ONNX para CPU y para navegador mediante transformers.js, con una variante cuantizada int8 de 268 MB que predice la misma etiqueta que fp32 en el 99,96 % de los tokens según la model card.

Su relevancia práctica radica en que es un reemplazo directo de modelos anteriores como `oliverguhr/fullstop-punctuation-multilang-large` y `kredor/punctuate-all`: usa el mismo esquema de etiquetas (`0 . , ? - :`) y es compatible con el paquete `deepmultilingualpunctuation`. Además, incorpora tratamiento específico para chino y japonés sin segmentación de palabras, y signos propios de otros sistemas de escritura (hindi, bengalí, árabe, griego, amárico).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT / mmBERT-small) para token-classification |
| Parametros totales | 140.643.846 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX int8 (embeddings cuantizados, 268 MB); pesos fp32 en safetensors; variante q8 para transformers.js |
| Idiomas soportados | 88 idiomas (multilingüe; incluye es, en, de, fr, it, pt, ru, zh, ja, ar, hi, entre otros) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (fp32 y quantized) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia ModernBERT, concretamente un ajuste fino de `jhu-clsp/mmBERT-small`. Se trata de un modelo de clasificación de tokens: la etiqueta de cada palabra se asigna a partir de la etiqueta de su último token, con `"0"` como etiqueta de "sin marca". Las etiquetas son seis: `.`, `,`, `?`, `:`, `-` y ninguna.

Según la model card, el entrenamiento utilizó los datasets `HuggingFaceFW/fineweb-2` y `HuggingFaceFW/fineweb`. No se detalla en la información disponible el número exacto de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO (no procede en un modelo de clasificación de tokens). La innovación técnica destacable es la cobertura multilingüe amplia (88 idiomas) con un modelo pequeño, la inclusión de artefactos ONNX para CPU y navegador, y el helper `punctuate.py` que gestiona textos largos mediante chunks con solapamiento y aplica signos específicos por escritura.

## Capacidades

- Restauración de puntuación en 88 idiomas tras cada palabra: `.`, `,`, `?`, `:`, `-` o ninguna.
- Funciona con cualquier capitalización, incluido texto todo en minúsculas (salida típica de ASR).
- Soporte específico para chino y japonés sin segmentación de palabras, escribiendo `，。？：` mediante `punctuate.py`.
- Signos adaptados por escritura: `।` (hindi, bengalí), `، ؟` (árabe), `;` para preguntas en griego, `። ፣` en amárico.
- Compatible como drop-in con el paquete `deepmultilingualpunctuation` (mismas etiquetas).
- Inferencia en CPU y en navegador mediante ONNX y transformers.js.
- Procesamiento de textos largos en chunks con solapamiento mediante el helper incluido.
- No cambia la capitalización ni las palabras: solo inserta puntuación.
- No soporta tool calling, agentes ni razonamiento multi-paso (no es un modelo generativo).

## Casos de uso

- Post-procesado de transcripciones ASR: el modelo añade puntuación a la salida en minúsculas de sistemas de reconocimiento de voz, mejorando la legibilidad de subtítulos y actas de reuniones sin necesidad de un modelo grande.
- Subtitulado automático: integrado en pipelines de generación de subtítulos (SRT/VTT), restaura puntos y comas en segmentos sin puntuar y facilita la división en frases.
- Procesamiento de notas de voz y mensajes de chat: normaliza texto dictado o transcrito en aplicaciones de mensajería, donde la puntuación suele perderse.
- Limpieza de texto extraído por OCR: añade puntuación a documentos escaneados o texto raspado de la web que ha perdido los signos originales.
- Preprocesado para TTS: insertar puntuación correcta antes de la síntesis de voz mejora la prosodia y las pausas naturales en el audio generado.
- Despliegue en navegador o edge: gracias a los archivos ONNX int8 (268 MB) y transformers.js, puede ejecutarse en el cliente sin backend, útil para herramientas de accesibilidad o edición de texto en web.
- Normalización multilingüe en pipelines de datos: aplicar puntuación consistente a corpus multilingües antes de indexación o análisis.

## Benchmarks y rendimiento

La model card reporta F1 de puntuación (micro-promediado sobre las cinco marcas, promediado entre idiomas). Cada modelo recibe la misma entrada: el párrafo con `. , ? : ; ! -` eliminados, una vez con capitalización original y otra en minúsculas.

| Modelo | Licencia | Idiomas | FLORES 12 EU (cased) | FLORES 12 EU (lower) | FLORES 88 (cased) | FLORES 88 (lower) | TED 25 (cased) | TED 25 (lower) | Europarl 12 (cased) | Europarl 12 (lower) |
|---|---|---|---|---|---|---|---|---|---|---|
| Este modelo (140M) | Apache-2.0 | 88 | 0.920 | 0.883 | 0.842 | 0.796 | 0.786 | 0.706 | 0.878 | 0.830 |
| punctuation-restoration-base (307M) | Apache-2.0 | 88 | 0.922 | 0.891 | 0.847 | 0.804 | 0.795 | no disponible | no disponible | no disponible |

No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K (no aplicables a este tipo de modelo).

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el modelo fp32 ocupa aproximadamente 0,56 GB en pesos (140M parámetros), y la variante ONNX int8 unos 268 MB.
- GPU recomendadas: cualquier GPU moderna es suficiente; no requiere A100 ni H100. Una RTX 4090 o incluso GPUs de gama baja lo ejecutan con holgura.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con al menos 1-2 GB de VRAM libre; también funciona en CPU.
- Opciones de despliegue: transformers (pipeline `token-classification`), ONNX Runtime, transformers.js en navegador, y como drop-in de `deepmultilingualpunctuation`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible (no son el objetivo de este modelo).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | Contexto | Rendimiento (FLORES 12 EU cased) |
|---|---|---|---|---|---|
| Este modelo (small) | 140M | 88 | Apache-2.0 | no disponible | 0.920 |
| punctuation-restoration-base | 307M | 88 | Apache-2.0 | no disponible | 0.922 |
| oliverguhr/fullstop-punctuation-multilang-large | no disponible | multilingüe | no disponible | no disponible | no disponible (entrenado en Europarl) |
| kredor/punctuate-all | no disponible | 12 | no disponible | no disponible | no disponible (entrenado en Europarl) |

El modelo base (307M) ofrece una mejora marginal en FLORES (0.922 frente a 0.920 cased; 0.891 frente a 0.883 lower) y en TED (0.795 frente a 0.786), a costa de duplicar el tamaño. Los modelos fullstop y punctuate-all fueron entrenados en Europarl, por lo que su columna Europarl es in-domain y no comparable directamente.

## Limitaciones y advertencias

- Solo restaura puntuación: no modifica la capitalización ni las palabras. Para texto en minúsculas que también requiera mayúsculas, el autor recomienda `multilingual-punctuation-truecase-small`.
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento; su uso está acotado a token-classification.
- Riesgo de alucinación limitado al ámbito de la puntuación: puede insertar marcas incorrectas o omitirlas en textos ambiguos, especialmente en estilos conversacionales o con errores ASR.
- Rendimiento inferior en estilo hablado (TED: 0.786 cased, 0.706 lower) frente a texto de noticias (FLORES: 0.920 cased), lo que conviene tener en cuenta en transcripciones.
- La longitud de contexto no está documentada; el helper `punctuate.py` resuelve textos largos mediante chunks con solapamiento, pero el límite nativo del encoder no se especifica.
- Licencia Apache-2.0: permite uso comercial, pero se recomienda revisar los términos de los datasets de entrenamiento (`fineweb-2`, `fineweb`) para cumplimiento.
- La compatibilidad con `deepmultilingualpunctuation` requiere transformers 4.x, ya que ese paquete pasa `grouped_entities`, eliminado en transformers 5.
- No se han publicado datos de sesgos específicos en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Horizon-Labs/punctuation-restoration-small
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Versión base (307M): https://huggingface.co/Horizon-Labs/punctuation-restoration-base
- Modelo truecase: https://huggingface.co/Horizon-Labs/multilingual-punctuation-truecase-small
- Demo en navegador: https://huggingface.co/spaces/Horizon-Labs/punctuation-restoration
- Paquete deepmultilingualpunctuation: https://github.com/oliverguhr/deepmultilingualpunctuation
- Modelo de referencia de etiquetas: https://huggingface.co/oliverguhr/fullstop-punctuation-multilang-large
- Modelo de referencia de etiquetas: https://huggingface.co/kredor/punctuate-all
- Dataset fineweb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset fineweb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
