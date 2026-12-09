# Mitroshenkov87/voxprint-mirror-opus-mt-en-ru

## Resumen

`voxprint-mirror-opus-mt-en-ru` es un espejo (mirror) sin modificaciones del modelo de traduccion automatica `Helsinki-NLP/opus-mt-en-ru`, publicado por el usuario Mitroshenkov87 como fuente de descarga alternativa para la aplicacion Voxprint, una herramienta de construccion de audiolibros con clonacion de voz. El modelo original pertenece a la familia Opus-MT del grupo de investigacion en tecnologia del lenguaje de la Universidad de Helsinki (Helsinki-NLP), entrenada sobre datos del corpus OPUS. No aporta ninguna mejora ni ajuste fino: los pesos son byte a byte identicos al commit `bb09c99d180016eac6819df3dae68edb1690fdee` del repositorio original.

La tarea del modelo es la traduccion automatica de ingles a ruso, con una arquitectura transformer-align (seq2seq con atencion) y preprocesamiento basado en normalizacion y tokenizacion SentencePiece. Se distribuye en formato PyTorch (`pytorch_model.bin`) con un tamano de repositorio de 0,3 GB, lo que corresponde a un modelo compacto de aproximadamente 77 millones de parametros, coherente con el resto de la familia Opus-MT.

Su relevancia practica es acotada: no es un modelo de proposito general ni compite con los LLM actuales, sino una pieza de infraestructura para traduccion offline de frases cortas dentro de una aplicacion de escritorio. Resulta util para desarrolladores que necesiten un traductor en-ru ligero, con licencia Apache-2.0 y ejecutable en CPU, pero no debe confundirse con un modelo conversacional ni con una version mejorada del original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer-align (seq2seq encoder-decoder con atencion) |
| Parametros totales | no disponible (estimado ~77 M por el tamano del repo, no confirmado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en `pytorch_model.bin`, sin variantes GGUF publicadas) |
| Idiomas soportados | ingles (origen) y ruso (destino) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`pytorch_model.bin`); el espejo excluye las copias TensorFlow, Rust y Flax del original |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura transformer-align de la familia Opus-MT: un encoder-decoder transformer con atencion, preprocesamiento de normalizacion de texto y tokenizacion SentencePiece con modelos `source.spm` y `target.spm` separados. El entrenamiento se realizo sobre el corpus OPUS, una agregacion de corpus paralelos de dominio publico, siguiendo la metodologia descrita por Tiedemann y Thottingal en *OPUS-MT - Building open translation services for the World* (EAMT 2020). No se documenta en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de ajuste fino adicionales mas alla del entrenamiento supervisado estandar.

El espejo no introduce ningun cambio tecnico: replica configuracion, tokenizador, vocabulario y pesos del commit fijado. Los pesos originales corresponden a la release `opus-2020-02-11`. No hay innovaciones destacables como decodificacion especulativa, atencion lineal o modos de razonamiento; es un modelo seq2seq clasico orientado a latencia baja y despliegue sencillo.

## Capacidades

- Traduccion de texto de ingles a ruso, orientada a frases y parrafos cortos o medios.
- Preprocesamiento con normalizacion y SentencePiece, adecuado para texto general de noticias y web.
- Ejecucion en CPU y GPU sin requisitos especiales, al ser un modelo de ~77 M de parametros.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues mas alla del par en-ru.
- No dispone de modo thinking, vision ni audio.
- No es un modelo generativo de proposito general: no debe usarse para chat, codigo o matematicas.

## Casos de uso

- Traduccion offline dentro de aplicaciones de escritorio: integrado como dependencia local en Voxprint para traducir guiones o textos de audiolibros del ingles al ruso sin conexion, gracias a su tamano reducido y su licencia permisiva.
- Subtitulado automatizado de videos en ingles hacia ruso: el modelo procesa cada segmento de subtitulo de forma independiente y con baja latencia, lo que encaja con pipelines por segmento.
- Pre-traduccion en flujos de postedicion humana: genera un borrador en ruso que un revisor corrige, reduciendo el coste frente a traducir desde cero, especialmente en dominios de noticias donde el BLEU del modelo es mas alto.
- Traduccion de documentacion tecnica y articulos: util para equipos que necesitan versiones rusas de contenido web o README, siempre con revision posterior por las limitaciones de calidad en dominios especializados.
- Prototipado rapido de sistemas de traduccion: sirve como baseline ligero en experimentos de NLP o como componente de comparacion frente a modelos neuronales mas grandes.
- Traduccion en dispositivos con recursos limitados: al caber en CPU y requerir poca memoria, puede desplegarse en portatiles, Raspberry Pi o entornos sin GPU para traduccion de formularios y mensajes cortos.

## Benchmarks y rendimiento

Resultados publicados en la model card original (modelo `opus-mt-en-ru`):

| Testset | BLEU | chr-F |
|---|---|---|
| newstest2012.en.ru | 31,1 | 0,581 |
| newstest2013.en.ru | 23,5 | 0,513 |
| newstest2015-enru.en.ru | 27,5 | 0,564 |
| newstest2016-enru.en.ru | 26,4 | 0,548 |
| newstest2017-enru.en.ru | 29,1 | 0,572 |
| newstest2018-enru.en.ru | 25,4 | 0,554 |
| newstest2019-enru.en.ru | 27,1 | 0,533 |
| Tatoeba.en.ru | 48,4 | 0,669 |

No se han publicado en la informacion disponible resultados de benchmarks comparativos frente a otros modelos en-ru (por ejemplo, NLLB o M2M-100) para este espejo concreto.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en FP32; el repositorio completo ocupa 0,3 GB y el modelo en memoria ronda los 300 MB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; no requiere A100 ni H100. Funciona en GTX 1050, RTX 3060 o superiores sin aprovechar su capacidad.
- Cabe en cualquier GPU de consumo e incluso en CPU; es viable en Raspberry Pi 4 o portatiles de gama baja.
- Opciones de despliegue: Hugging Face Transformers con PyTorch, Marian (framework nativo del modelo), CTranslate2 para inferencia optimizada, y potencialmente conversion a ONNX. No hay pesos GGUF publicados, por lo que llama.cpp y Ollama no estan soportados de serie.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera latencia de decenas de milisegundos por frase en CPU moderna, pero no hay cifras confirmadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| voxprint-mirror-opus-mt-en-ru (este) | ~77 M (estimado) | no disponible | en-ru | Apache-2.0 | Traduccion dedicada |
| Helsinki-NLP/opus-mt-en-ru (original) | ~77 M (estimado) | no disponible | en-ru | Apache-2.0 | Traduccion dedicada, identico en pesos |
| facebook/nllb-200-distilled-600M | 600 M | 512 tokens | 200 idiomas | CC-BY-NC-4.0 | Traduccion multilingue, no comercial |
| facebook/m2m100_418M | 418 M | 1024 tokens | 100 idiomas | MIT | Traduccion multilingue |

Frente a NLLB o M2M-100, este modelo es mucho mas pequeno y rapido, pero solo cubre un par de idiomas y carece de la calidad de los modelos multilingues modernos en dominios dificiles. Su ventaja es la licencia Apache-2.0 sin restricciones comerciales y su huella minima.

## Limitaciones y advertencias

- Es un espejo no oficial: aunque los pesos son identicos al original, el mantenimiento y las actualizaciones dependen de un tercero, no de Helsinki-NLP.
- Modelo de 2020: su calidad esta por debajo de los traductores neuronales actuales, especialmente en textos largos, jerga, dominios especializados y lenguaje informal.
- Riesgo de alucinacion y errores de traduccion en frases ambiguas, nombres propios y terminologia tecnica; requiere revision humana en produccion.
- No soporta contexto largo; la longitud maxima no esta documentada y el modelo esta pensado para segmentos cortos.
- Solo traduce en-ru; no admite otros pares ni deteccion automatica de idioma.
- Sesgos potenciales heredados del corpus OPUS, con posible infrarrepresentacion de ciertos dominios y variedades del ruso.
- Licencia Apache-2.0 permite uso comercial y modificacion, pero exige mantener el aviso de licencia y la atribucion a los autores originales.
- El espejo omite las copias TensorFlow, Rust y Flax; si se necesita otro runtime distinto de PyTorch, hay que acudir al repositorio original.

## Enlaces

- Repositorio del espejo: https://huggingface.co/Mitroshenkov87/voxprint-mirror-opus-mt-en-ru
- Modelo original: https://huggingface.co/Helsinki-NLP/opus-mt-en-ru
- Repositorio Voxprint: https://github.com/Mitroshenkov87/voxprint-audiobook-builder
- README de entrenamiento en-ru: https://github.com/Helsinki-NLP/OPUS-MT-train/blob/master/models/en-ru/README.md
- Pesos originales: https://object.pouta.csc.fi/OPUS-MT-models/en-ru/opus-2020-02-11.zip
- Traducciones de test: https://object.pouta.csc.fi/OPUS-MT-models/en-ru/opus-2020-02-11.test.txt
- Puntuaciones de test: https://object.pouta.csc.fi/OPUS-MT-models/en-ru/opus-2020-02-11.eval.txt
- Paper OPUS-MT (EAMT 2020): https://aclanthology.org/2020.eamt-1.10/
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
