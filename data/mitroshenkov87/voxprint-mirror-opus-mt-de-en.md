# Mitroshenkov87/voxprint-mirror-opus-mt-de-en

## Resumen

voxprint-mirror-opus-mt-de-en es un espejo de respaldo sin modificaciones del modelo Helsinki-NLP/opus-mt-de-en, publicado por el usuario Mitroshenkov87 para la aplicacion Voxprint, una herramienta de clonacion de voz y construccion de audiolibros. No se trata de un modelo nuevo ni de un fine-tuning: los pesos son identicos byte a byte a los del repositorio original en el commit 1a922f3b32a8e809e17a47d4b32142d8105924e5, y solo difiere la model card.

El modelo subyacente es un sistema de traduccion automatica neuronal aleman-ingles desarrollado por el grupo Language Technology Research de la Universidad de Helsinki (Helsinki-NLP), entrenado sobre datos OPUS. Emplea una arquitectura transformer-align con preprocesamiento basado en normalizacion y SentencePiece. Es un modelo compacto, orientado a traduccion de un solo par de idiomas, y su relevancia aqui es practica: sirve como fuente de descarga alternativa para la traduccion offline dentro de la aplicacion Voxprint.

El repositorio ocupa aproximadamente 0,3 GB e incluye unicamente los ficheros que necesita la aplicacion (config, tokenizer, source.spm/target.spm, vocab.json y pytorch_model.bin), omitiendo las copias de pesos en TensorFlow, Rust y Flax del original. La licencia es Apache-2.0, la misma del modelo de origen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer-align (seq2seq) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en pytorch_model.bin, sin variantes GGUF publicadas) |
| Idiomas soportados | aleman (origen) a ingles (destino) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (pytorch_model.bin); tokenizer SentencePiece (source.spm, target.spm) y vocab.json |

## Arquitectura y entrenamiento

El modelo es un transformer-align, una variante de arquitectura transformer encoder-decoder para traduccion automatica, con preprocesamiento de normalizacion y tokenizacion SentencePiece. Esta especializado en el par aleman-ingles y no es multilingue ni generalista. El entrenamiento se realizo sobre el corpus OPUS, segun la model card original, y los pesos corresponden a la version opus-2020-02-26.

No se dispone de informacion en la documentacion proporcionada sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, ni sobre si se aplicaron tecnicas de RLHF o DPO (habitualmente no se usan en este tipo de modelos de traduccion). Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. El espejo no introduce cambios en el modelo: solo replica los ficheros necesarios para la inferencia en la aplicacion Voxprint.

## Capacidades

- Traduccion de texto de aleman a ingles, unico par de idiomas soportado.
- Traduccion de frases y parrafos con normalizacion previa y tokenizacion SentencePiece.
- Uso offline dentro de una aplicacion de escritorio (Voxprint), como fuente de descarga de respaldo.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingues mas alla del par de-en.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Traduccion offline en la aplicacion Voxprint: el modelo actua como fuente de descarga alternativa para traducir textos alemanes a ingles dentro de la app de audiolibros, sin depender de servicios en la nube.
- Traduccion de documentacion tecnica de aleman a ingles: adecuado para textos de dominio general gracias a su entrenamiento sobre OPUS, aunque sin garantias en terminologia muy especializada.
- Preprocesamiento de subtitulos y guiones: permite convertir guiones o subtitulos en aleman a ingles antes de la sintesis de voz en un pipeline de audiolibros.
- Traduccion por lotes de articulos de noticias: los resultados en newstest (BLEU entre 26,8 y 43,7) indican un rendimiento razonable en dominio periodistico.
- Traduccion de correspondencia y textos administrativos sencillos: util para flujos internos donde se requiere una traduccion rapida y local sin coste de API.
- Base para experimentacion o fine-tuning posterior: al ser un modelo compacto y con licencia Apache-2.0, puede servir como punto de partida para adaptaciones a dominios concretos.
- Integracion en pipelines de CI/CD de documentacion bilingue: se puede invocar localmente para generar versiones en ingles de documentos en aleman de forma reproducible.

## Benchmarks y rendimiento

Resultados publicados en la model card original (modelo opus-2020-02-26):

| Testset | BLEU | chr-F |
|---|---|---|
| newssyscomb2009.de.en | 29,4 | 0,557 |
| news-test2008.de.en | 27,8 | 0,548 |
| newstest2009.de.en | 26,8 | 0,543 |
| newstest2010.de.en | 30,2 | 0,584 |
| newstest2011.de.en | 27,4 | 0,556 |
| newstest2012.de.en | 29,1 | 0,569 |
| newstest2013.de.en | 32,1 | 0,583 |
| newstest2014-deen.de.en | 34,0 | 0,600 |
| newstest2015-ende.de.en | 34,2 | 0,599 |
| newstest2016-ende.de.en | 40,4 | 0,649 |
| newstest2017-ende.de.en | 35,7 | 0,610 |
| newstest2018-ende.de.en | 43,7 | 0,667 |
| newstest2019-deen.de.en | 40,1 | 0,642 |
| Tatoeba.de.en | 55,4 | 0,707 |

No se han publicado en la informacion disponible resultados de benchmarks comparativos adicionales (MMLU, HumanEval, GSM8K u otros), ya que no son aplicables a un modelo especializado en traduccion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del repositorio (0,3 GB) y la naturaleza compacta del modelo, es probable que quepa en GPU consumer con pocos GB de VRAM, aunque no se confirma en la documentacion.
- GPU recomendadas: no disponible. Al ser un modelo pequeno de traduccion, cualquier GPU moderna (incluidas RTX de gama media) deberia ser suficiente, pero no hay datos oficiales.
- Cabe en GPU consumer: probablemente si, dado el tamano del repositorio, aunque no se especifica.
- Opciones de despliegue: el modelo es compatible con PyTorch y con la libreria transformers (pipeline translation); no se publican variantes GGUF ni configuraciones para llama.cpp, Ollama, vLLM o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| voxprint-mirror-opus-mt-de-en | no disponible | no disponible | de a en | Apache-2.0 | Hugging Face (espejo) |
| Helsinki-NLP/opus-mt-de-en | no disponible | no disponible | de a en | Apache-2.0 | Hugging Face (original) |
| Helsinki-NLP/opus-mt-en-de | no disponible | no disponible | en a de | Apache-2.0 | Hugging Face |
| Modelos NMT multilingues (p. ej. M2M-100, NLLB) | no disponible en esta ficha | no disponible | multiples | variable | Hugging Face |

La comparativa directa con modelos multilingues como M2M-100 o NLLB no puede completarse con datos de la informacion proporcionada; se indica como no disponible. La diferencia principal frente al original Helsinki-NLP/opus-mt-de-en es unicamente la model card y la seleccion de ficheros incluidos.

## Limitaciones y advertencias

- Es un espejo, no un modelo nuevo: no aporta mejoras ni cambios respecto al original; cualquier limitacion del original aplica igual.
- Solo traduce de aleman a ingles; no soporta otros pares de idiomas ni traduccion inversa.
- Riesgo de alucinacion y de traducciones incorrectas en dominios especializados (medico, legal, tecnico) no cubiertos por los datos OPUS.
- Sesgos potenciales heredados de los datos de entrenamiento OPUS, cuya composicion no se detalla en la informacion disponible.
- No se documentan limitaciones de longitud de contexto; se desconoce el maximo de tokens de entrada.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda mantener la atribucion a Helsinki-NLP y a los autores originales.
- El espejo no esta afiliado a los autores originales; para produccion se recomienda usar el repositorio original siempre que sea posible.
- Solo se incluyen los ficheros necesarios para la aplicacion Voxprint; faltan las copias en TensorFlow, Rust y Flax, por lo que no sirve para flujos que requieran esos formatos.

## Enlaces

- Repositorio del espejo: https://huggingface.co/Mitroshenkov87/voxprint-mirror-opus-mt-de-en
- Repositorio original: https://huggingface.co/Helsinki-NLP/opus-mt-de-en
- README del modelo original de-en: https://github.com/Helsinki-NLP/OPUS-MT-train/blob/master/models/de-en/README.md
- Pesos originales: https://object.pouta.csc.fi/OPUS-MT-models/de-en/opus-2020-02-26.zip
- Traducciones del test set: https://object.pouta.csc.fi/OPUS-MT-models/de-en/opus-2020-02-26.test.txt
- Puntuaciones del test set: https://object.pouta.csc.fi/OPUS-MT-models/de-en/opus-2020-02-26.eval.txt
- Aplicacion Voxprint: https://github.com/Mitroshenkov87/voxprint-audiobook-builder
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Paper OPUS-MT (Tiedemann y Thottingal, EAMT 2020): no se proporciona enlace directo en la informacion disponible
