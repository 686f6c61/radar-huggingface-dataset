# Helsinki-NLP/opus-mt-tc-big-itc-he

## Resumen

opus-mt-tc-big-itc-he es un modelo de traduccion automatica neuronal desarrollado por el grupo de investigacion de tecnologia del lenguaje de la Universidad de Helsinki dentro del proyecto OPUS-MT. Traduce desde ocho lenguas italicas o iberorromances (catalan, espanol, frances, gallego, italiano, portugues, rumano y ladino en alfabeto latino) hacia el hebreo moderno (heb).

Pertenece a la variante "big" de la familia OPUS-MT-tc, un transformer encoder-decoder entrenado con el framework Marian NMT y convertido a PyTorch para su uso con la libreria transformers de Hugging Face. Con 239 millones de parametros, el modelo ofrece una alternativa abierta y ligera frente a sistemas de traduccion propietarios para el par de direcciones romance-latino a hebreo, con licencia Apache 2.0 o CC-BY 4.0.

Su relevancia actual radica en la cobertura, poco frecuente en modelos abiertos, de la direccion hacia hebreo desde lenguas como el catalan o el gallego, algo que los grandes modelos de traduccion multilingues generalistas no suelen optimizar. El repositorio ocupa 2,5 GB y se distribuye en formato safetensors y binario para transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian NMT, variante big) |
| Parametros totales | 239.000.251 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos originales en punto flotante; compatible con cuantizacion generica de transformers al no incluir GGUF oficial) |
| Idiomas soportados | Origen: ca, es, fr, gl, it, pt, ro, lad (latino); destino: he (hebreo) |
| Licencia | Apache 2.0 y CC-BY 4.0 (doble licencia segun la model card) |
| Formato de pesos | safetensors, PyTorch (bin) y TensorFlow (tf) |
| Fecha de publicacion | 2022-08-03 (subida a Hugging Face: 2022-08-12) |
| Tamano del repositorio | 2,5 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura MarianNMT, implementada originalmente en C++ y convertida posteriormente a PyTorch y TensorFlow para su uso con transformers. Se trata de un transformer encoder-decoder denso de la configuracion "big" del proyecto OPUS-MT-tc, con un total de 239 millones de parametros. La direccion de traduccion se controla mediante etiquetas de idioma de destino incrustadas en la entrada, lo que permite que un unico checkpoint cubra las siete combinaciones romance/hebreo declaradas.

Los datos de entrenamiento provienen del corpus paralelo OPUS (opus.nlpl.eu) y las tuberias de preparacion siguen los procedimientos de OPUS-MT-train bajo el marco Tatoeba Translation Challenge (version opusTCv20210807). La model card indica que el entrenamiento corresponde a la instantanea opusTCv20210807_transformer-big_2022-08-03. No se detalla el numero exacto de tokens, la composicion del dataset ni si hubo ajuste con RLHF o DPO; el modelo es un sistema NMT supervisado puro, sin etapa de alineacion por preferencias. Tampoco se publica la longitud de contexto de entrada.

## Capacidades

- Traduccion texto a texto desde catalan, espanol, frances, gallego, italiano, portugues, rumano y ladino (latino) hacia hebreo.
- Control de idioma de destino mediante etiqueta en la entrada (la model card menciona un mecanismo de etiquetas de idioma valido para el destino).
- Procesamiento por lotes de oraciones o parrafos cortos, tarea estandar de MarianNMT.
- Compatibilidad con la libreria transformers mediante `MarianMTModel` y con los marcos PyTorch y TensorFlow.
- No soporta tool calling, razonamiento multi-paso, agentes, vision, audio ni modo de pensamiento (thinking); es un modelo estrictamente de traduccion.
- No se ha disenado para generacion libre ni para dialogos multi-turno.

## Casos de uso

- Traduccion de articulos y noticias del espanol o el frances al hebreo en medios digitales, aprovechando un modelo abierto con 239 millones de parametros y licencia Apache 2.0 para integrarlo en flujos editoriales sin costes de licencia.
- Localizacion de documentacion de producto y software desde catalan, gallego o portugues al hebreo, con procesamiento por lotes via transformers en pipelines de integracion continua.
- Traduccion de contenidos legales o administrativos en organizaciones multilingues que publiquen en romance y necesiten version hebrea rapida.
- Servicio de traduccion automatica en aplicaciones moviles o web con restricciones de recursos, dado que 239 millones de parametros caben en GPUs de consumo en cuantizacion de 8 y 16 bits.
- Investigacion en traduccion automatica para lenguas de bajos recursos: el modelo sirve como línea base publicada con BLEU y chr-F en FLORES-101 y Tatoeba para comparar nuevas tecnicas.
- Traduccion de corpus de investigacion (FLORES, Tatoeba) hacia hebreo dentro de evaluaciones comparativas de sistemas NMT abiertos.
- Pretraduccion asistida para traductores humanos: el borrador generado por el modelo acelera la revision en idiomas como el ladino o el gallego, donde los recursos comerciales son escasos.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en FLORES-101 devtest y Tatoeba test (v2021-08-07), tarea de traduccion hacia hebreo:

| Direccion | Dataset | BLEU | chr-F |
|---|---|---|---|
| cat-heb | FLORES-101 devtest | 23,0 | 0,52457 |
| fra-heb | FLORES-101 devtest | 23,2 | 0,52953 |
| glg-heb | FLORES-101 devtest | 20,8 | 0,50918 |
| ita-heb | FLORES-101 devtest | 18,3 | 0,49007 |
| por-heb | FLORES-101 devtest | 24,4 | 0,53906 |
| ron-heb | FLORES-101 devtest | 22,1 | 0,52103 |
| spa-heb | FLORES-101 devtest | 16,5 | 0,47646 |
| fra-heb | Tatoeba | 39,6 | 0,60539 |
| ita-heb | Tatoeba | 40,0 | 0,60264 |
| por-heb | Tatoeba | 44,4 | 0,63087 |
| spa-heb | Tatoeba | 44,5 | 0,63883 |

No se aportan resultados de modelos comparables en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aunque la model card no publica cifras, con 239 millones de parametros se estiman aproximadamente 1 GB en FP32, 500 MB en FP16/BF16 y unos 250 MB en cuantizacion de 8 bits, sin contar memoria de activaciones ni buffers de decodificacion.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM (por ejemplo, RTX 3060, RTX 4090, T4, A10, A100, H100); cabe incluso en CPUs de servidor con throughput moderado.
- GPU de consumo: si, cabe holgadamente en tarjetas de consumo como RTX 3050, RTX 4060 o superiores en FP16 o 8 bits.
- Opciones de despliegue: transformers (MarianMTModel), TGI y frameworks compatibles con modelos seq2seq; no se distribuye GGUF oficial, por lo que llama.cpp u Ollama requeririan convertir y validar el modelo con soporte Marian (no documentado en la informacion disponible).
- Latencia y throughput: no disponible en la model card.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la informacion proporcionada. Como referencia estructural cabe senalar que OPUS-MT mantiene un sistema por par de idiomas con distinto tamano (tiny, base, big), pero no se han facilitado cifras de parametros, contexto ni rendimiento de esos modelos en esta ficha. Las alternativas multilingues generalistas (por ejemplo, NLLB o mBART) no tienen aqui resultados verificables que permitan comparar.

| Modelo | Parametros | Contexto | BLEU hacia hebreo | Licencia |
|---|---|---|---|---|
| opus-mt-tc-big-itc-he | 239 M | no disponible | 16,5-24,4 (FLORES, segun origen) | Apache 2.0 / CC-BY 4.0 |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos: el modelo puede reproducir estereotipos presentes en los corpus OPUS y no se han realizado auditorias de sesgo documentadas.
- Riesgo de alucinacion: en NMT supervisado las alucinaciones suelen manifestarse como omisiones, repeticiones o inserciones injustificadas; no hay analisis publicado para este checkpoint.
- Limitaciones de idioma: solo traduce hacia hebreo; no soporta la direccion inversa hebreo a romance. El ladino se incluye como origen probablemente con muy pocos datos, lo que puede degradar la calidad.
- Contexto: no se documenta la longitud maxima de entrada; los modelos Marian suelen procesar oraciones o fragmentos cortos, no documentos completos.
- Licencia: doble licencia Apache 2.0 y CC-BY 4.0; el uso comercial es posible, pero conviene identificar que permiso se aplica segun los terminos de la model card y de la distribucion original.
- Produccion: no se han publicado curvas de latencia ni tasas de error humano; el checkpoint emplea etiquetas de idioma de destino en la entrada que deben aplicarse correctamente al procesar peticiones mixtas.
- Descargas y likes muy bajos en el Hub (49 descargas, 0 likes en el momento de la ficha), sin evidencia amplia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-itc-he
- Proyecto OPUS-MT (GitHub): https://github.com/Helsinki-NLP/Opus-MT
- Repositorio OPUS-MT-train: https://github.com/Helsinki-NLP/OPUS-MT-train
- Tatoeba Translation Challenge: https://github.com/Helsinki-NLP/Tatoeba-Challenge
- README de la familia itc-heb: https://github.com/Helsinki-NLP/Tatoeba-Challenge/tree/master/models/itc-heb/README.md
- Framework Marian NMT: https://marian-nmt.github.io/
- Documentacion de Marian en transformers: https://huggingface.co/docs/transformers/model_doc/marian
- Corpus OPUS: https://opus.nlpl.eu/
- Modelo original (zip): https://object.pouta.csc.fi/Tatoeba-MT-models/itc-heb/opusTCv20210807_transformer-big_2022-08-03.zip
