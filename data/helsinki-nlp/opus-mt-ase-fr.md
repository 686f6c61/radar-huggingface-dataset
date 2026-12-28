# Helsinki-NLP/opus-mt-ase-fr

## Resumen

OPUS-MT `opus-mt-ase-fr` es un modelo de traduccion automatica neuronal desarrollado por el grupo de investigacion Helsinki-NLP (Universidad de Helsinki) dentro del proyecto OPUS-MT. Traduce del codigo de idioma `ase` (lengua de signos americana, American Sign Language) al frances (`fr`). El modelo se publica como un checkpoint de tipo transformer-align entrenado con datos del corpus OPUS y preprocesado mediante normalizacion y SentencePiece.

Forma parte de la familia OPUS-MT, una coleccion abierta de modelos de traduccion entrenados con Marian NMT y publicados con licencia Apache 2.0. Su relevancia practica reside en que cubre un par de lenguas poco representado en sistemas comerciales, con un checkpoint pequeno (repositorio de 0,9 GB) y facil de desplegar en entornos con recursos limitados mediante la libreria `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (seq2seq, variante transformer-align), framework Marian NMT |
| Parametros totales | no disponible |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos FP32; conversiones a otros formatos no documentadas en la model card) |
| Idiomas soportados | origen: `ase` (lengua de signos americana); destino: `fr` (frances) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch / TensorFlow (tags `transformers`, `pytorch`, `tf`); pesos originales en ZIP (`opus-2020-01-20.zip`) |

## Arquitectura y entrenamiento

El modelo es un transformer seq2seq de la familia Marian NMT, entrenado con la configuracion denominada `transformer-align` dentro del pipeline OPUS-MT. El preprocesado combina normalizacion de texto y segmentacion subword mediante SentencePiece. El corpus de entrenamiento procede de la coleccion OPUS; la model card indica el dataset `opus` como fuente generica, sin detallar el numero exacto de pares de frases ni la composicion del conjunto.

No se documentan en la informacion disponible detalles sobre tecnicas de alineacion adicionales, RLHF ni DPO. Los pesos originales corresponden a la version `opus-2020-01-20`, con un conjunto de evaluacion y puntuaciones publicados en el repositorio de modelos OPUS-MT.

## Capacidades

- Traduccion de texto del codigo `ase` (lengua de signos americana) al frances.
- Generacion de texto seq2seq con la tarea `translation` de `transformers`.
- Compatible con la interfaz `text2text-generation` y con endpoints de inferencia (`endpoints_compatible`).
- Capacidad multilingue limitada estrictamente al par `ase` -> `fr`; no es un modelo multilingue generico.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio.

## Casos de uso

- Traduccion de transcripciones de lengua de signos al frances: el modelo puede recibir texto transcrito procedente de sistemas de reconocimiento de signos y producir texto en frances para documentacion o interfaces accesibles.
- Subtitulacion y accesibilidad audiovisual: integracion en pipelines que generan subtitulos en frances a partir de transcripciones de signos.
- Prototipos de investigacion en lenguas de signos: punto de partida para experimentos de traduccion automatica sobre corpus OPUS, con un checkpoint ligero y licencia permisiva.
- Traduccion por lotes de corpus de evaluacion: procesamiento offline de conjuntos JW300 y similares para estudios comparativos.
- Sistemas de comunicacion asistida en entornos controlados: ayuda en la generacion de respuestas en frances a partir de transcripciones, con revision humana obligatoria.
- Integracion en servicios via `transformers` y servidores de inferencia: despliegue sencillo para aplicaciones de traduccion de bajo volumen con recursos modestos.

## Benchmarks y rendimiento

| Test set | BLEU | chr-F |
|---|---|---|
| JW300.ase.fr | 37.8 | 0.553 |

El resto de benchmarks y comparativas no estan disponibles en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio de 0,9 GB sugiere un checkpoint manejable en GPU de consumo, pero el numero de parametros no se especifica en la model card.
- GPUs recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: probable por el tamano del repositorio, pero no confirmada en la documentacion.
- Opciones de despliegue: `transformers` (PyTorch y TensorFlow), pipelines de traduccion y endpoints compatibles; no se documenta soporte especifico para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Origen -> destino | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Helsinki-NLP/opus-mt-ase-fr | ase -> fr | no disponible | Apache 2.0 | Hugging Face |
| Helsinki-NLP/opus-mt-ase-es | ase -> es | no disponible | Apache 2.0 | Hugging Face |
| Otros modelos OPUS-MT de la familia | pares multiples | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El par `ase` -> `fr` es de recursos limitados; la calidad puede variar considerablemente fuera del dominio JW300.
- La model card no especifica la naturaleza exacta del corpus `ase` (transcripciones frente a anotaciones), por lo que la calidad sobre entradas reales de usuarios puede ser inferior a la de los conjuntos de evaluacion.
- Riesgo de alucinacion presente como en cualquier modelo seq2seq de traduccion; no se documentan mecanismos de control.
- Licencia Apache 2.0 permisiva, apta para uso comercial con atribucion y cumplimiento de sus condiciones.
- No se documenta longitud de contexto ni limitaciones explicitas de idioma; conviene validar el comportamiento con frases largas.
- Modelo publicado en 2022 y no actualizado; puede quedar por detras de sistemas de traduccion mas recientes.

## Enlaces

- Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-ase-fr
- Repositorio de entrenamiento OPUS-MT: https://github.com/Helsinki-NLP/OPUS-MT-train/blob/master/models/ase-fr/README.md
- Pesos originales: https://object.pouta.csc.fi/OPUS-MT-models/ase-fr/opus-2020-01-20.zip
- Traducciones de test: https://object.pouta.csc.fi/OPUS-MT-models/ase-fr/opus-2020-01-20.test.txt
- Puntuaciones de test: https://object.pouta.csc.fi/OPUS-MT-models/ase-fr/opus-2020-01-20.eval.txt
- Paper de OPUS-MT: https://doi.org/10.1007/s10579-023-09704-w
