# Mitroshenkov87/voxprint-mirror-opus-mt-en-de

## Resumen

voxprint-mirror-opus-mt-en-de es un espejo de respaldo sin modificar del modelo de traduccion automatica Helsinki-NLP/opus-mt-en-de, publicado por el usuario Mitroshenkov87. No se trata de un modelo nuevo ni de un fine-tuning: los pesos son byte a byte identicos al commit `6183067f769a302e3861815543b9f312c71b0ca4` del repositorio original, y solo difiere la model card. Su proposito es servir como fuente de descarga alternativa para la aplicacion Voxprint, una herramienta de construccion de audiolibros con clonacion de voz que necesita traduccion offline.

El modelo subyacente es un sistema de traduccion neuronal ingles-aleman desarrollado por el Language Technology Research Group de la Universidad de Helsinki (Helsinki-NLP), entrenado sobre datos del corpus OPUS. Emplea la arquitectura Marian, una familia de modelos seq2seq encoder-decoder optimizada para traduccion automatica, con preprocesado basado en normalizacion y tokenizacion SentencePiece. El repositorio ocupa 0,3 GB e incluye unicamente los ficheros necesarios para la aplicacion: configuracion, tokenizer, modelos SentencePiece de origen y destino, vocabulario y pesos en formato PyTorch.

La relevancia de esta ficha es practica: documenta un espejo de conveniencia, no una innovacion tecnica. Cualquier evaluacion de capacidades, rendimiento o limitaciones debe remitirse al modelo original Helsinki-NLP/opus-mt-en-de, del que este repositorio es una copia fiel. La licencia CC-BY-4.0 exige atribucion a Helsinki-NLP y a la Universidad de Helsinki.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder seq2seq) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos distribuidos en `pytorch_model.bin`) |
| Idiomas soportados | ingles (origen) y aleman (destino) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (`pytorch_model.bin`); se excluyen las copias TensorFlow, Rust y Flax del original |

## Arquitectura y entrenamiento

El modelo es un Marian seq2seq, una arquitectura transformer encoder-decoder disenada especificamente para traduccion automatica y popularizada por el proyecto OPUS-MT. El preprocesado combina normalizacion de texto con tokenizacion SentencePiece, con modelos `.spm` separados para origen y destino. Los pesos originales corresponden a la version `opus-2020-02-26` del catalogo OPUS-MT.

El entrenamiento se realizo sobre el corpus OPUS, una agregacion de corpus paralelos publicos, segun la metodologia descrita en Tiedemann y Thottingal (EAMT 2020). La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; en el contexto de OPUS-MT de 2020, el paradigma habitual es entrenamiento supervisado sobre pares paralelos, sin alineamiento por preferencias. Este repositorio concreto no anade entrenamiento alguno: es una copia de pesos.

## Capacidades

- Traduccion de texto ingles a aleman, uso directo como modelo de traduccion automatica.
- Generacion text-to-text, segun la model card original.
- Preprocesado integrado con SentencePiece para ambos idiomas.
- No soporta tool calling ni function calling (no documentado).
- No soporta agentes ni razonamiento multi-paso (no documentado).
- Cobertura bilingue limitada exclusivamente a ingles-aleman; no es un modelo multilingue general.
- No dispone de modo thinking, vision ni audio.
- Uso previsto en la aplicacion Voxprint como motor de traduccion offline para la construccion de audiolibros.

## Casos de uso

- Traduccion offline en aplicaciones de escritorio: Voxprint lo integra como fuente de descarga de respaldo para traducir textos ingleses a aleman sin conexion, aprovechando que el paquete completo ocupa solo 0,3 GB.
- Traduccion de documentacion tecnica: adecuado para volcar manuales o README en ingles a aleman en pipelines batch, con la ventaja de que el modelo es pequeno y se ejecuta en CPU.
- Localizacion de subtitulos y guiones: la aplicacion de audiolibros lo usa para traducir guiones antes de la sintesis de voz, un escenario de frases cortas y registro neutro donde un Marian rinde de forma aceptable.
- Pre-traduccion asistida por humano: util como primera pasada en flujos de postedicion, dado su bajo coste computacional frente a modelos generativos grandes.
- Investigacion en traduccion automatica: sirve como linea base clasica de OPUS-MT para comparar con sistemas neuronales mas recientes en el par ingles-aleman.
- Entornos con recursos limitados: al ser un modelo compacto y con pesos PyTorch, puede desplegarse en servidores modestos o contenedores sin GPU para traduccion de volumen moderado.
- Replicacion reproducible: el pin del commit y el manifiesto SHA-256 permiten verificar la integridad de los pesos en entornos de investigacion.

## Benchmarks y rendimiento

Resultados publicados en la model card original (metricas BLEU y chr-F sobre test sets estandar de traduccion ingles-aleman):

| Test set | BLEU | chr-F |
|---|---|---|
| newssyscomb2009.en.de | 23,5 | 0,540 |
| news-test2008.en.de | 23,5 | 0,529 |
| newstest2009.en.de | 22,3 | 0,530 |
| newstest2010.en.de | 24,9 | 0,544 |
| newstest2011.en.de | 22,5 | 0,524 |
| newstest2012.en.de | 23,0 | 0,525 |
| newstest2013.en.de | 26,9 | 0,553 |
| newstest2015-ende.en.de | 31,1 | 0,594 |
| newstest2016-ende.en.de | 37,0 | 0,636 |
| newstest2017-ende.en.de | 29,9 | 0,586 |
| newstest2018-ende.en.de | 45,2 | 0,690 |
| newstest2019-ende.en.de | 40,9 | 0,654 |
| Tatoeba.en.de | 47,3 | 0,664 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con un repositorio de 0,3 GB, la inferencia en FP32 requiere del orden de 1 GB o menos de memoria, y menos aun en CPU.
- GPU recomendadas: no requiere GPU; cualquier GPU consumer (por ejemplo, GTX 1060 o superior) puede ejecutarlo con holgura.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer y tambien en CPU.
- Opciones de despliegue: transformers con `AutoModelForSeq2SeqLM` y `AutoTokenizer`; el ecosistema Marian admite tambien despliegue via CTranslate2 y servidores de traduccion compatibles con OPUS-MT. No se documentan integraciones especificas con vLLM, llama.cpp u Ollama para este repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| voxprint-mirror-opus-mt-en-de | no disponible (repo de 0,3 GB) | no disponible | Marian seq2seq en-de | CC-BY-4.0 | Espejo en HF |
| Helsinki-NLP/opus-mt-en-de | no disponible (mismo modelo) | no disponible | Marian seq2seq en-de | CC-BY-4.0 | Original en HF |
| Modelos NMT generativos multilingues (tipo NLLB o M2M-100) | no disponible en la informacion | no disponible | seq2seq multilingue | varian | HF |

La comparativa directa con alternativas concretas no esta disponible en la informacion proporcionada; el unico equivalente exacto es el modelo original del que este repositorio es copia.

## Limitaciones y advertencias

- No es un modelo nuevo: cualquier limitacion del original Helsinki-NLP/opus-mt-en-de aplica integramente.
- Riesgo de alucinacion y errores de traduccion en dominios especializados (terminologia juridica, medica o tecnica muy especifica).
- Sesgos heredados de los corpus OPUS, que pueden reflejar estereotipos historicos y actuales, tal como advierte la model card original.
- Cobertura limitada al par ingles-aleman; no traduce otros idiomas ni realiza deteccion automatica de idioma.
- Licencia CC-BY-4.0: el uso comercial esta permitido, pero exige atribucion a Helsinki-NLP y a la Universidad de Helsinki, nombrar el modelo original, enlazarlo e indicar cambios (en este espejo no hay cambios en los pesos).
- El espejo solo incluye los ficheros que necesita la aplicacion Voxprint; faltan las copias TensorFlow, Rust y Flax, por lo que no es un reemplazo completo del repositorio original para todos los frameworks.
- No esta afiliado a los autores originales; la integridad debe verificarse contra el manifiesto SHA-256 del repositorio Voxprint.

## Enlaces

- Repositorio espejo en Hugging Face: https://huggingface.co/Mitroshenkov87/voxprint-mirror-opus-mt-en-de
- Modelo original: https://huggingface.co/Helsinki-NLP/opus-mt-en-de
- Repositorio Voxprint: https://github.com/Mitroshenkov87/voxprint-audiobook-builder
- Repositorio OPUS-MT-train: https://github.com/Helsinki-NLP/OPUS-MT-train
- README del par en-de en OPUS-MT-train: https://github.com/Helsinki-NLP/OPUS-MT-train/blob/master/models/en-de/README.md
- Proyecto OPUS-MT: https://github.com/Helsinki-NLP/Opus-MT
- Pesos originales: https://object.pouta.csc.fi/OPUS-MT-models/en-de/opus-2020-02-26.zip
- Traducciones del test set: https://object.pouta.csc.fi/OPUS-MT-models/en-de/opus-2020-02-26.test.txt
- Metricas de evaluacion: https://object.pouta.csc.fi/OPUS-MT-models/en-de/opus-2020-02-26.eval.txt
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
