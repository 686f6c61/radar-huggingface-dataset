# KhalilSid2000/darija-opus-mt-v2-s123

## Resumen

darija-opus-mt-v2-s123 es un modelo de traduccion automatica neuronal obtenido por ajuste fino (*fine-tuning*) de Helsinki-NLP/opus-mt-ar-en, el modelo Marian de traduccion arabe-ingles de OPUS-MT. El autor, KhalilSid2000, lo publica en Hugging Face bajo licencia Apache 2.0 y con 76.372.338 parametros de pesos completos. El objetivo del ajuste es adaptar el modelo base a la variedad linguistica darija (arabe marroqui), aprovechando la cercania entre el arabe estandar moderno y esta variante dialectal.

El modelo se enmarca en la familia Marian (transformer encoder-decoder, seq2seq), el estandar de facto de OPUS-MT para tareas de traduccion. Al estar entrenado con el Trainer de Transformers, la model card incluye los hiperparametros completos y la curva de entrenamiento, con metricas finales de BLEU 30,0415 y chrF 48,2601 en el conjunto de evaluacion.

Es relevante por su nicho: la darija tiene recursos escasos y modelos publicos limitados; un modelo de 76M parametros que aqui se publica con licencia permisiva, cuantificable y ejecutable en hardware modesto, se posiciona como una opcion practica para prototipos y aplicaciones de traduccion de bajo coste. No obstante, la documentacion es muy escasa y el modelo tiene solo 4 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (MarianMT, seq2seq) |
| Parametros totales | 76.372.338 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (los modelos Marian suelen tener ~512 tokens, pero no se especifica) |
| Tipos de cuantizacion | no disponible (pesos safetensors y, presumiblemente, GGUF/8-bit via herramientas, pero no declarado) |
| Idiomas soportados | no disponible declarado; orientado a darija (arabe marroqui) y arabe/ingles por herencia del base |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 9,2 GB, incluye checkpoints de entrenamiento) |

Nota sobre el tamano: el repo ocupa 9,2 GB, muy superior al peso de los 76M parametros en fp32 (~300 MB), lo que indica que contiene multiples checkpoints y estados del optimizador de las 10 epocas de entrenamiento.

## Arquitectura y entrenamiento

El modelo es un MarianMT, un transformer encoder-decoder de traduccion neuronal con atencion, ajustado sobre Helsinki-NLP/opus-mt-ar-en. El entrenamiento se realizo durante 10 epocas con un total de 12.190 pasos, batch de 32, learning rate 5e-05, optimizador AdamW (betas 0,9 y 0,999, epsilon 1e-08), planificador lineal con 609 pasos de warmup, semilla 123 y precision mixta nativa (AMP). Se trata por tanto de un ajuste de la cross-entropy de traduccion, sin REF o RLHF documentados.

La curva de entrenamiento muestra que la perdida de validacion alcanza su minimo en torno a la epoca 4-5 (1,7667-1,7809) y luego empieza a subir ligeramente (1,8767 en la epoca 10), mientras que las metricas de traduccion siguen mejorando levemente hasta BLEU 30,04 y chrF 48,26 en la ultima epoca. Esto sugiere un ligero sobreajuste con ganancias marginales en eval. No se especifica la composicion del dataset de entrenamiento ni el numero de pares usados; la model card deja el campo "Training and evaluation data" como "More information needed". El seed 123 aparece tambien en el nombre del modelo, lo que confirma que se trata de un experimento de reproducibilidad.

## Capacidades

- Traduccion automatica de texto entre darija/dialecto arabe marroqui y el idioma de destino heredado del modelo base (arabe/ingles).
- Generacion de texto seq2seq en el pipeline `text2text-generation` de Transformers.
- Inferencia de una sola pasada, sin razonamiento multi-turno ni estado conversacional.
- No dispone de tool calling, function calling ni soporte de agentes.
- No dispone de vision, audio ni capacidades multimodales.
- Capacidades multilingues no documentadas mas alla de las inherentes al ajuste sobre un base arabe-ingles.

## Casos de uso

- Traduccion de contenidos darija a arabe estandar o ingles para normalizacion de textos de redes sociales: el modelo puede usarse como paso previo en pipelines que necesitan llevar transcripciones en dialecto marroqui a un idioma con mas herramientas de NLP.
- Subtitulacion y localizacion de contenido: integrable en un pipeline de traduccion batch para subtitulos, comentarios o descripciones en darija, con coste minimo al ser un modelo de 76M parametros.
- Atencion al cliente: pre-clasificacion y traduccion automatica de mensajes de usuarios en darija para alimentar un sistema de ticketing o FAQ que trabaje en ingles.
- Investigacion en NLP de dialectos arabes: como punto de partida para experimentos de ajuste fino adicional o como linea base comparativa para datar el estado del arte en darija de bajo recurso.
- Modest fetching para e-commerce: traduccion masiva de resenas y fichas de producto en darija a idiomas de destino, mediante inferencia en CPU o GPU de consumo.
- Edge y procesado offline: al caber en equipos sin GPU dedicada, puede desplegarse en entornos con requisitos de soberania datos o privacidad donde no se envia texto a APIs externas.

## Benchmarks y rendimiento

Los unicos datos disponibles son las metricas de evaluacion decladas por el autor en la model card. No hay comparativa con otros modelos en la informacion proporcionada.

| Metrica | Valor (epoca 10) |
|---|---|
| BLEU | 30,0415 |
| chrF | 48,2601 |
| Validation loss | 1,8767 |

Evolucion relevante: BLEU pasa de 21,92 (epoca 1) a 30,04 (epoca 10); chrF de 40,64 a 48,26. El mejor BLEU de la serie se alcanza en la epoca 5 (30,3197), y el mejor chrF en la epoca 10 (48,2601). No se indica el conjunto de evaluacion ni el par de idiomas exacto evaluado. No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 76,37M parametros, ~300 MB en fp32, ~150 MB en fp16/bf16 y ~80-100 MB en int8; el checkpoint publicado en safetensors es pequeño, pero el repo completo ocupa 9,2 GB por los checkpoints de entrenamiento (no todos necesarios en inferencia).
- GPU recomendadas: cualquier GPU con >= 2 GB de VRAM sirve; modelo sobradamente pequeno para RTX 3050, RTX 4090, A100, H100. No requiere GPU de datacenter.
- Consumer GPU: si, cabe en cualquier GPU de consumo, incluso en iGPU y CPU modernas. Inferencia en CPU viable para uso batch.
- Opciones de despliegue: Transformers con pipeline `text2text-generation`, servidores de inferencia compatibles con Transformers (por ejemplo, TGI en el soporte que tiene para seq2seq), exportacion a ONNX Runtime, y cuantizacion con herramientas estandar. GGUF no declarado en la model card.
- Latencia y throughput: no disponibles en la informacion proporcionada; por tamano, cabria esperar latencias de milisegundos por frase en GPU de consumo, pero no se han publicado medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| darija-opus-mt-v2-s123 | 76,37M | no disponible | Apache 2.0 | Hugging Face (KhalilSid2000) |
| Helsinki-NLP/opus-mt-ar-en | no disponible en la info | no disponible | CC-BY 4.0 (segun modelo base publico; no verificado en esta ficha) | Hugging Face |
| Otros modelos de darija disponibles | no disponible | no disponible | no disponible | no disponible |

Como alternativa directa de la misma familia, el propio modelo base Helsinki-NLP/opus-mt-ar-en es el comparativo natural: el ajuste sobre darija cambia el comportamiento hacia el dialecto, pero no hay datos de evaluacion del base en la informacion proporcionada para cuantificar la mejora. No se han identificado en la informacion disponible otros modelos comparables de darija en Hugging Face.

## Limitaciones y advertencias

- Documentacion practicamente inexistente: la model card pide explicitamente revisar y completar la informacion; no se documenta el dataset, el par de idiomas exacto de eval ni los usuarios previstos.
- El campo de idiomas del Hub aparece como "no disponibles", y la intencion de traducir desde/hacia darija no se acompana de evaluacion especifica en darija (las metricas de eval no indican el par de idiomas).
- Riesgo de alucinacion propio de modelos de traduccion de bajo recurso: pueden inventar contenido o degradarse ante texto fuera de dominio, siglas, nombres propios o mezcla de idiomas (codigo-switching), muy comun en darija.
- El ajuste muestra signos de sobreajuste (val loss minimo en epoca 4-5 y subida posterior), lo que sugiere que en datos fuera de distribucion el rendimiento puede caer por debajo de las metricas declaradas.
- Longitud de contexto no documentada: textos largos pueden requerir troceo, y la calidad en documentos extensos no esta garantizada.
- Licencia Apache 2.0: permite uso comercial y binarios, siempre con las atribuciones y avisos del modelo base y del autor. No se documentan restricciones adicionales, pero el modelo base podria tener sus propios terminos.
- Muy baja adopcion (4 descargas, 0 likes) y creado en diciembre de 2026: sin evidencia comunitaria de calidad ni soporte.
- No incluye salvaguardas de contenido; uso en produccion debe combinarse con filtros propios.

## Enlaces

- [Modelo en Hugging Face: KhalilSid2000/darija-opus-mt-v2-s123](https://huggingface.co/KhalilSid2000/darija-opus-mt-v2-s123)
- [Modelo base: Helsinki-NLP/opus-mt-ar-en](https://huggingface.co/Helsinki-NLP/opus-mt-ar-en)
- Paper de Marian: no disponible en la busqueda web proporcionada.
