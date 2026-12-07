# manasdutta04/indictrans2-en-indic-dist-200M-ct2

## Resumen

IndicTrans2 en-indic distilled 200M en formato CTranslate2 es una conversión del modelo de traducción automática de AI4Bharat, empaquetado por manasdutta04 para inferencia eficiente en CPU. El modelo original traduce entre inglés y las 22 lenguas programadas de la India, y esta versión concreta cubre la dirección inglés a lenguas índicas. La conversión aplica cuantización int8 sobre los pesos, reduciendo el artefacto a 211 MB y permitiendo latencias de 0,1 a 0,2 segundos por frase en la CPU de un portátil.

El modelo base es un transformer pre-norm de 18 capas de encoder y 18 de decoder, con vocabularios separados para origen y destino y embeddings a escala. IndicTrans2 fue publicado por AI4Bharat en Transactions on Machine Learning Research en 2023 y se distribuye bajo licencia MIT, que esta conversión conserva. La relevancia de este artefacto es práctica: elimina la dependencia de GPU y de frameworks pesados para despliegues de traducción en producción o en entornos con recursos limitados.

Esta ficha describe una conversión de formato, no un modelo nuevo. No se han publicado resultados de benchmarks propios para esta versión CTranslate2, y la información disponible sobre idiomas, cuantizaciones adicionales o datos de entrenamiento es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer pre-norm, 18 capas encoder + 18 capas decoder, layer norm sobre embeddings, embeddings a escala, posiciones sinusoidales con offset de 2, vocabularios origen y destino separados |
| Parametros totales | 200M (modelo distilled) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (8 bits), unico formato incluido en el repo |
| Idiomas soportados | Ingles y las 22 lenguas programadas de la India (direccion en-indic) |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (`model.bin`, `config.json`, `source_vocabulary.json`, `target_vocabulary.json`) y SentencePiece (`model.SRC`, `model.TGT`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer encoder-decoder pre-norm con 18 capas en cada bloque, layer norm aplicada sobre los embeddings, embeddings escalados y codificación posicional sinusoidal con un offset de 2. Los vocabularios de origen y destino son independientes, lo que permite optimizar el reparto de tokens por dirección de traducción. La conversión a CTranslate2 se realizó mapeando directamente la especificación del checkpoint de Hugging Face sobre el esquema Transformer de CTranslate2, leyendo los pesos con el cargador weights-only de PyTorch y cuantizando a int8.

El modelo base es la variante distilled de IndicTrans2 para inglés a lenguas índicas, entrenada por AI4Bharat. No se dispone en la información proporcionada del número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El pipeline de uso requiere el preprocesado de IndicProcessor: las lenguas índicas en escrituras brahmicas se transliteran a devanagari antes de la tokenización y se convierten de vuelta tras la decodificación, y se anteponen etiquetas de idioma FLORES (por ejemplo `eng_Latn`, `ben_Beng`) a los tokens de SentencePiece.

## Capacidades

- Traducción automática de inglés a las 22 lenguas programadas de la India (hindi, bengalí, tamil, telugu, maratí, guyaratí, kannada, malayalam, panyabí, urdu, asamés, odia, sánscrito, nepalí, konkani, maithili, bodo, dogri, cachemir, manipurí, santali y sindhi).
- Traducción de una sola dirección: el artefacto está etiquetado como en-indic, por lo que no cubre índic-inglés.
- Inferencia en CPU con latencias de 0,1 a 0,2 segundos por frase según el autor.
- Decodificación por beam search configurable (el ejemplo de la model card usa `beam_size=2`).
- No dispone de soporte de tool calling, agentes, visión, audio ni modo de razonamiento; es un modelo especializado exclusivamente en traducción.
- Capacidad multilingüe limitada a inglés y lenguas índicas; no se documentan otras lenguas.

## Casos de uso

- Traducción de documentación técnica al hindi y otras lenguas índicas: el modelo acepta frases con etiquetas FLORES y puede procesar lotes mediante `translate_batch`, lo que permite traducir guías y manuales en pipelines por lotes sin GPU.
- Localización de interfaces y contenido web: con 0,1 a 0,2 segundos por frase en CPU, es viable traducir cadenas de UI y textos de producto en servidores sin acelerador, integrando el preprocesado de IndicProcessor en el flujo de publicación.
- Atención al cliente multilingüe en la India: traducir mensajes de usuarios en lenguas índicas a inglés para su revisión por agentes o sistemas de clasificación, aprovechando la cobertura de las 22 lenguas programadas.
- Traducción en dispositivos con recursos limitados: el artefacto de 211 MB en int8 cabe en portátiles y servidores modestos, útil para aplicaciones de escritorio o entornos edge sin conectividad fiable.
- Procesamiento de contenido periodístico y editorial: traducción de resúmenes y noticias del inglés a lenguas regionales para medios digitales, con revisión humana posterior.
- Investigación en traducción automática de bajos recursos: el modelo sirve como línea base distilled y cuantizada para comparar calidad y latencia frente a variantes completas o a otros formatos de despliegue.
- Generación de subtítulos y transcripciones traducidas: traducción por frases de guiones o transcripciones en inglés a lenguas índicas dentro de herramientas de accesibilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta una estimación de latencia (0,1 a 0,2 segundos por frase en CPU de portátil) y no incluye métricas de calidad como BLEU, chrF o COMET para esta conversión.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el caso principal; el modelo está pensado para CPU. En GPU, el artefacto int8 de 211 MB requiere menos de 1 GB de memoria.
- GPU recomendadas: no se especifican; cualquier GPU con soporte de CTranslate2 puede ejecutarlo, aunque el diseño apunta a CPU.
- Cabe en cualquier GPU de consumo e incluso en CPU de portátil; no requiere acelerador.
- Opciones de despliegue: CTranslate2 (librería Python o servidor integrado), con SentencePiece para la tokenización. No se proporcionan artefactos para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 0,1 a 0,2 segundos por frase en CPU de portátil con `compute_type="int8"`; el throughput agregado no está documentado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este modelo (IndicTrans2 distilled 200M, CTranslate2 int8) | 200M | no disponible | MIT | CTranslate2 int8 | En-indic, inferencia en CPU, 211 MB |
| ai4bharat/indictrans2-en-indic-dist-200M (original) | 200M | no disponible | MIT | PyTorch / Hugging Face | Requiere framework completo; sin cuantizar |
| IndicTrans2 en-indic 1B (variante completa de AI4Bharat) | 1B | no disponible | MIT | PyTorch / Hugging Face | Mayor calidad esperada a costa de más recursos; datos de benchmarks no disponibles en esta ficha |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Solo traduce de inglés a lenguas índicas; no cubre la dirección inversa ni pares entre lenguas índicas.
- Requiere el preprocesado de IndicProcessor (transliteración a devanagari y etiquetas FLORES); usarlo sin ese pipeline produce traducciones incorrectas.
- Riesgo de alucinación y de errores en terminología especializada, habitual en modelos de traducción de 200M parámetros; se recomienda revisión humana en dominios técnicos o legales.
- No se documentan sesgos específicos ni evaluación de calidad para esta conversión; la cuantización int8 puede degradar ligeramente la calidad frente al checkpoint original, aunque no se aportan métricas.
- La licencia MIT permite uso comercial, pero conviene citar el trabajo original de Gala et al. (2023) según indica la model card.
- El repositorio no tiene descargas ni likes y fue creado recientemente; no hay evidencia de validación comunitaria de la conversión.
- No se especifican límites de longitud de contexto ni comportamiento con frases muy largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/manasdutta04/indictrans2-en-indic-dist-200M-ct2
- Modelo base: https://huggingface.co/ai4bharat/indictrans2-en-indic-dist-200M
- Repositorio de IndicTrans2: https://github.com/AI4Bharat/IndicTrans2
- CTranslate2: https://github.com/OpenNMT/CTranslate2
- Paper de referencia: Gala et al., "IndicTrans2: Towards High-Quality and Accessible Machine Translation Models for all 22 Scheduled Indian Languages", Transactions on Machine Learning Research, 2023.
