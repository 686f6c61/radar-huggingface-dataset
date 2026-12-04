# ctwctwctwctw/ja-person-ner-deberta

## Resumen

ja-person-ner-deberta es un modelo de reconocimiento de entidades nombradas (NER) especializado en la deteccion de nombres de persona en texto japones, disenado para su uso en pipelines de enmascaramiento de informacion personal identificable (PII). Lo desarrolla el usuario independiente ctwctwctwctw y se distribuye bajo licencia CC BY-SA 4.0. Resuelve un problema concreto: los modelos NER japoneses genericos detectan bien los nombres en kanji, pero fallan con nombres en katakana o marcan como personas prestamos linguisticos como サーバー o プロジェクト.

El modelo parte de ku-nlp/deberta-v3-base-japanese, un transformer encoder DeBERTa-v3 de 159.872.259 parametros, y se ha afinado para token-classification con foco en nombres en katakana con baja tasa de falsos positivos. Se entrena exclusivamente con datos sinteticos y publicos, sin datos personales reales en el conjunto de entrenamiento.

Su relevancia actual reside en que se entrega con codigo de inferencia (`tagger.py`), un reconocedor para Microsoft Presidio y un pipeline completo de evaluacion y reentrenamiento, lo que lo hace directamente desplegable en tareas de anonimizacion y cumplimiento normativo. No es un modelo generativo: su unica funcion es etiquetar spans de nombres de persona.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v3 (transformer encoder), fine-tune de ku-nlp/deberta-v3-base-japanese |
| Parametros totales | 159.872.259 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors fp32; el repo incluye un modelo base fp32 para reentrenar) |
| Idiomas soportados | japones (ja) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder DeBERTa-v3 afinado para token-classification (etiquetado BIO de spans de persona). El entrenamiento se realizo sobre 24.5k frases durante 3 epocas, con learning rate 3e-5, label smoothing 0.05, batch efectivo de 16 y precision fp32. Los pesos publicados son un "model soup": el promedio de los ultimos cinco checkpoints, lo que segun el autor reduce la sensibilidad al umbral de decision. El entrenamiento completo llevo unos 77 minutos en un portatil Apple M-series.

Los datos de entrenamiento son integramente sinteticos y publicos: nombres de JMnedict renderizados en todos los sistemas de escritura (kanji, hiragana, katakana, katakana de ancho medio y romaji), 34k prestamos en katakana de JMdict, entidades no-persona del dataset NER de Wikipedia de Stockmark, 50 palabras ambiguas usadas tanto como nombre como palabra comun, y "negativos espejados" (patrones de frase que suelen contener un nombre pero con un no-nombre en esa posicion). Aproximadamente el 25-30% de las frases no contienen ningun nombre. Cerca de la mitad de los nombres van seguidos de un honorifico, que nunca forma parte del span.

La innovacion practica principal no esta en la arquitectura sino en el post-procesado que acompana al modelo en `tagger.py`: normalizacion NFKC con mapeo de offsets al texto original, recorte de honorificos (様, さん, 氏) y puntuacion, correccion de spans que cortan una palabra katakana por la mitad y descarte de spans que contienen digitos (hashes, IDs).

## Capacidades

- Deteccion de nombres de persona en kanji, hiragana, katakana, katakana de ancho medio y romaji.
- Clasificacion de spans con puntuacion de confianza y umbral configurable (por defecto 0.8).
- Integracion con Microsoft Presidio mediante un reconocedor especifico para japones.
- Lista de permitidos (allowlist) para terminos que nunca deben enmascararse, con normalizacion NFKC e insensible a mayusculas.
- No enmascara codigo, SQL, logs, URLs ni IDs (los spans con digitos se descartan).
- Pipeline incluido para evaluar y reentrenar el modelo con texto propio (`eval.py`, `mine.py`, `absorb_review.py`, `train.py`, `gen_data.py`, `soup.py`).
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es exclusivamente un etiquetador de tokens.

## Casos de uso

- Anonimizacion de PII en atencion al cliente: integrado como reconocedor de Presidio, permite enmascarar nombres de clientes en transcripciones y tickets antes de almacenarlos o enviarlos a sistemas externos.
- Cumplimiento de proteccion de datos en documentacion interna: procesamiento por lotes de documentos japoneses para sustituir nombres de persona por tokens genericos antes de compartirlos con terceros.
- Preprocesado de datasets para entrenamiento de modelos: limpieza de nombres reales en corpus japoneses recopilados de la web, reduciendo el riesgo de memorizacion de datos personales.
- Enmascaramiento en logs de aplicaciones: el descarte de spans con digitos y la no deteccion en URLs y codigo lo hacen adecuado para sanear trazas y mensajes de error sin romper identificadores tecnicos.
- Redaccion de informes medicos o legales: deteccion de nombres de pacientes o partes en textos japoneses con escritura mixta, donde los modelos genericos fallan con nombres en katakana.
- Moderacion de contenido y foros: sustitucion de nombres de usuario o personas mencionadas en comentarios antes de la publicacion o del analisis agregado.
- Construccion de un pipeline de desidentificacion a medida: el codigo de minado y reentrenamiento incluido permite adaptar el modelo al dominio concreto de la organizacion manteniendo los datos reales en local.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre conjuntos de test sinteticos con separacion por hash (los nombres y palabras de test no aparecen en entrenamiento), umbral 0.8:

| Metrica | tsmatz/xlm-roberta-ner-japanese (referencia) | ja-person-ner-deberta |
|---|---|---|
| Recall en nombres katakana | ~0.83 | 0.966 |
| Falsos positivos en frases sin nombre | ~8% | 1.43% |

- Recall en nombres kanji y romaji: 1.000.
- Recall en nombres hiragana: 0.994.
- Frases NER de Wikipedia de Stockmark sin nombres: 0.8% de falsos positivos.
- Umbral 0.9: recall 0.960, falsos positivos 1.1%.
- Umbral 0.5: recall 0.976, falsos positivos 1.9%.
- El autor advierte que son benchmarks sinteticos y recomienda medir sobre texto propio antes de confiar en ellos.

## Requisitos de hardware

- VRAM estimada: un modelo de 160M de parametros en fp32 ocupa aproximadamente 640 MB de pesos; en fp16 unos 320 MB. La VRAM total depende del tamano de lote y de la longitud de secuencia, pero es holgada en cualquier GPU moderna.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; una RTX 3060, RTX 4090, A100 o H100 funcionan sin problema. El modelo tambien se ejecuta en CPU y en Apple MPS (el autor lo entreno en un portatil M-series).
- Cabe en cualquier GPU de consumo actual e incluso en equipos sin GPU dedicada.
- Opciones de despliegue: el codigo incluido usa PyTorch con seleccion automatica de CUDA, MPS o CPU. Al ser un modelo de transformers estandar, es compatible con pipelines de Hugging Face, TGI y ONNX Runtime; no se menciona soporte especifico para vLLM o llama.cpp (no aplica a un encoder de clasificacion).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Recall katakana | Falsos positivos | Licencia |
|---|---|---|---|---|---|
| ja-person-ner-deberta | 159.872.259 | no disponible | 0.966 | 1.43% | CC BY-SA 4.0 |
| tsmatz/xlm-roberta-ner-japanese | no disponible | no disponible | ~0.83 | ~8% | no disponible |
| Modelos NER japoneses genericos (p. ej. basados en Stockmark) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion directa disponible en la model card se limita al checkpoint de referencia tsmatz/xlm-roberta-ner-japanese. El autor indica ademas que un DeBERTa-v3 japones supero a mezclas de checkpoints y ensembles de XLM-R (0.953 de recall y 1.98% de falsos positivos en sus pruebas internas). No hay datos publicados para el resto de alternativas.

## Limitaciones y advertencias

- Un prestamo linguistico con forma de nombre aislado puede marcarse como persona: por ejemplo, una celda CSV suelta o una lista separada por ・.
- Un no-nombre en una posicion donde la gramatica espera una persona puede generar falsos positivos.
- Los benchmarks son sinteticos; el rendimiento real puede diferir y debe medirse sobre el texto de destino.
- No debe usarse un umbral de 0.99 o superior: el label smoothing limita las probabilidades cerca de 0.98 y casi nada se detectaria.
- El modelo solo cubre japones; no es multilingue.
- La licencia CC BY-SA 4.0 impone compartir-al-igual las obras derivadas, lo que puede ser restrictivo para uso comercial propietario.
- Un modelo afinado con texto privado puede memorizar partes de ese texto; el autor recomienda no publicar modelos reentrenados con datos reales.
- No es un modelo generativo: no debe esperarse razonamiento, codigo ni conversacion.
- El modelo se publico con fecha de creacion 2026-12-03 y cuenta con muy pocas descargas (17) y ningun like, por lo que su validacion externa es practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ctwctwctwctw/ja-person-ner-deberta
- Modelo base: https://huggingface.co/ku-nlp/deberta-v3-base-japanese
- Modelo de referencia: https://huggingface.co/tsmatz/xlm-roberta-ner-japanese
- Microsoft Presidio: https://github.com/microsoft/presidio
