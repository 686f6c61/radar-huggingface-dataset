# Helsinki-NLP/opus-mt-bem-es

## Resumen
`Helsinki-NLP/opus-mt-bem-es` es un modelo de traduccion automatica neuronal del proyecto OPUS-MT, desarrollado por el grupo de investigacion de la Universidad de Helsinki (Helsinki-NLP). Traduce textos del bemba (`bem`), lengua bantue hablada principalmente en Zambia, al castellano (`es`). Forma parte de la familia OPUS-MT de modelos Marian, orientada a cubrir pares de lenguas con pocos recursos mediante entrenamiento sobre corpus paralelos de OPUS.

El modelo emplea una arquitectura transformer-align con preprocesamiento de normalizacion y tokenizacion SentencePiece. Se distribuye bajo licencia Apache 2.0 en formato compatible con `transformers`, aunque el repositorio ocupa aproximadamente 0.9 GB e incluye pesos en PyTorch y TensorFlow.

Su relevancia reside en ser una de las pocas alternativas publicadas y abiertas para el par bem-es, util para traduccion de codigo abierto en escenarios humanitarios, editoriales o linguisticos con lenguas de bajos recursos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer-align (Marian) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos originales en punto flotante; sin GGUF publicado por el autor) |
| Idiomas soportados | bemba (origen) y castellano (destino) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch y TensorFlow (compatible con `transformers`); pesos originales en `opus-2020-01-15.zip` |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura Marian transformer-align, un transformer encoder-decoder con atencion align implementada en la libreria Marian. El preprocesamiento combina normalizacion de texto y tokenizacion SentencePiece, segun indica la model card. No se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO.

Los datos de entrenamiento proceden del corpus paralelo OPUS, en concreto del par de lenguas bem-es. Los pesos originales se publicaron el 15 de enero de 2020 (`opus-2020-01-15.zip`), aunque el repositorio en Hugging Face se creo el 2 de marzo de 2022. No se detallan innovaciones tecnicas adicionales mas alla del flujo estandar de OPUS-MT: normalizacion previa, SentencePiece y modelo Marian.

## Capacidades
- Traduccion de texto del bemba al castellano en la direccion unica bem -> es.
- Traduccion sentence-level, adecuada para parrafos y frases cortas.
- Integrable mediante la libreria `transformers` con la tuberia `translation`.
- Compatible con endpoints de Hugging Face (`endpoints_compatible` en los tags).
- No soporta tool calling, agentes, vision, audio ni razonamiento multi-paso.
- Capacidad multilingue limitada al par especifico de idiomas entrenado.
- No se documentan modos especiales como thinking o cadena de pensamiento.

## Casos de uso
- Traduccion de documentacion humanitaria y sanitaria: el modelo traduce frases del bemba al castellano en portales de cooperacion y salud publica donde escasean traductores.
- Localizacion editorial de contenidos culturales: revistas, cuentos y material educativo en bemba pueden convertirse a castellano como borrador para revision humana.
- Investigacion linguistica y linguistica computacional: permite explorar alineaciones, errores y cobertura lexica del par bem-es sin entrenar un modelo desde cero.
- Sistemas de subtitulado o transcripcion con fines academicos: se puede integrar en un pipeline de ASR en bemba seguido de traduccion automatica al castellano.
- Aplicaciones de atencion ciudadana: organismos que reciban comunicaciones en bemba pueden obtener una traduccion preliminar al castellano para clasificacion y respuesta.
- Traduccion asistida para traductores profesionales: se usa como sistema de sugerencias o pre-traduccion en herramientas CAT que admitan modelos Marian.

## Benchmarks y rendimiento

| Testset | BLEU | chr-F |
|---|---|---|
| JW300.bem.es | 22.8 | 0.403 |

No se han publicado resultados de otros benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la ficha; el repositorio ocupa unos 0.9 GB en disco. Un modelo Marian de este tipo suele ejecutarse en CPU o GPU con menos de 2 GB de memoria en precision FP32, pero no se confirma cifra oficial.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es candidata (GTX 1650, RTX 3060, T4, A100, H100). No se dispone de mediciones oficiales.
- Cabe en GPU de consumo: previsiblemente si en GPUs de gama media y alta; sin medicion confirmada.
- Opciones de despliegue: `transformers` (pipeline `translation`), servidores Hugging Face Inference Endpoints por compatibilidad de tags, y despliegue en contenedores con Marian/transformers. No se publican versiones GGUF, Ollama ni cuantizadas oficiales.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Direccion | Arquitectura | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Helsinki-NLP/opus-mt-bem-es | bem -> es | Transformer-align (Marian) | no disponible | Apache 2.0 | Hugging Face |
| Helsinki-NLP/opus-mt-bem-en | bem -> en | Transformer-align (Marian) | no disponible | Apache 2.0 | Hugging Face (misma familia) |
| Helsinki-NLP/opus-mt-bem-fr | bem -> fr | Transformer-align (Marian) | no disponible | Apache 2.0 | Hugging Face (misma familia) |
| Modelos multilingues NLLB | multi -> multi | Transformer denso | no disponible en esta ficha | CC-BY-NC 4.0 (segun modelo) | Hugging Face |

No se han publicado datos comparativos de rendimiento en la informacion disponible. La comparacion se limita a disponibilidad y licencia.

## Limitaciones y advertencias
- Riesgo de alucinacion y errores propios de un modelo NMT de bajos recursos con BLEU 22.8 en JW300: adecuado como borrador, no como traduccion final sin revision.
- Sesgos derivados de los corpus OPUS, con dominio predominantemente religioso en JW300.
- Contexto y longitud maxima no documentados; frases largas pueden degradar la calidad.
- Rendimiento limitado a la direccion bem -> es; no traduce castellano a bemba ni otros idiomas.
- Idiomas soportados solo declarados por la model card; no se listan codigos ISO adicionales.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar condiciones del corpus de entrenamiento.
- No se ofrecen garantias de calidad en dominios tecnicos, legales o medicos.
- Repositorio sin cuantizaciones oficiales ni versiones GGUF en la informacion disponible.
- Modelo de 2020; no se indica actualizacion posterior de pesos.

## Enlaces
- Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-bem-es
- README OPUS-MT bem-es: https://github.com/Helsinki-NLP/OPUS-MT-train/blob/master/models/bem-es/README.md
- Pesos originales: https://object.pouta.csc.fi/OPUS-MT-models/bem-es/opus-2020-01-15.zip
- Traducciones de test: https://object.pouta.csc.fi/OPUS-MT-models/bem-es/opus-2020-01-15.test.txt
- Metricas de test: https://object.pouta.csc.fi/OPUS-MT-models/bem-es/opus-2020-01-15.eval.txt
- Paper OPUS-MT: https://doi.org/10.1007/s10579-023-09704-w
