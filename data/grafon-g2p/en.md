# grafon-g2p/en

## Resumen

grafon-g2p/en es un modelo especializado en conversión grafema-fonema (G2P, grapheme-to-phoneme) para inglés estadounidense, desarrollado por el proyecto grafon-g2p. Su funcion es transformar texto escrito en su representacion fonetica en alfabeto IPA, un paso intermedio critico en pipelines de sintesis de voz (TTS) y en herramientas de analisis fonetico. A diferencia de los diccionarios de pronunciacion estaticos, el modelo es contextual: resuelve ambiguedades como la pronunciacion de "read" en presente frente a pasado segun el contexto de la frase.

Tecnicamente se trata de un encoder transformer de unos 184 millones de parametros, construido mediante fine-tuning del encoder Ettin de 150M (jhu-clsp/ettin-encoder-150m) sobre la libreria grafon. El repositorio ocupa aproximadamente 0,4 GB y los pesos se distribuyen en formato safetensors. La licencia es CC-BY-4.0, lo que permite uso comercial con atribucion.

Su relevancia actual radica en que cubre una necesidad muy concreta de los sistemas TTS open source: la fonemizacion de calidad para ingles sin depender de lexicos cerrados ni de heuristicas basadas en reglas, con capacidad de generalizar a palabras fuera de vocabulario y de desambiguar homografos por contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (fine-tuning de jhu-clsp/ettin-encoder-150m) |
| Parametros totales | 184.475.184 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles estadounidense) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte del encoder Ettin de 150M parametros de JHU CLSP y se ajusta mediante la libreria grafon para la tarea de prediccion de fonemas IPA a partir de texto. La arquitectura es un encoder transformer bidireccional, adecuado para una tarea de etiquetado secuencial contextual donde cada grafema o subpalabra se mapea a un fonema condicionado por el resto de la frase. El total de parametros reportado en safetensors (184,5 M) supera ligeramente los 150M del encoder base, lo que sugiere una cabeza de salida adicional sobre el vocabulario de fonemas.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El inventario de fonemas de salida esta explicitamente definido en la model card (`abdefhijklmnopstuvwzæðŋɐɑɔəɚɛɜɡɪɹɾʃʊʌʒʔˈˌː̩θᵻ`), lo que incluye simbolos de estres primario y secundario, longitud vocálica y variantes alofonicas como la flap alveolar (ɾ). Los caracteres fuera del alfabeto latino definido se preservan tal cual en la salida, lo que facilita el manejo de numeros, siglas y puntuacion en pipelines de produccion.

## Capacidades

- Conversion grafema-fonema contextual para ingles estadounidense con salida en IPA.
- Desambiguacion de homografos segun contexto oracional (por ejemplo, "read" presente frente a pasado).
- Generalizacion a palabras fuera de vocabulario, al no depender de un lexico cerrado.
- Manejo de simbolos de estres primario y secundario y de marcas de longitud.
- Preservacion literal de caracteres no alfabeticos (digitos, signos, apostrofes tipograficos).
- Integracion sencilla via API de Python de la libreria grafon (`Phonemizer.from_pretrained`).
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Sintesis de voz (TTS) en produccion: el modelo actua como front-end de fonemizacion antes del acoustic model o del vocoder, proporcionando la secuencia IPA que alimenta el sintetizador. Su naturaleza contextual mejora la naturalidad en frases con homografos.
- Normalizacion de texto para pipelines de voz: al preservar caracteres no alfabeticos, puede colocarse tras un modulo de normalizacion y antes del sintetizador sin romper numeros o puntuacion.
- Generacion de lexicos de pronunciacion: se puede ejecutar sobre grandes corpus de texto para producir diccionarios IPA de forma automatica, utiles para entrenar otros sistemas o para auditoria linguistica.
- Herramientas de aprendizaje de ingles: aplicaciones de pronunciacion asistida que muestran la transcripcion IPA de una frase introducida por el usuario, con desambiguacion contextual.
- Investigacion fonetica y linguistica de corpus: transcripcion masiva de textos a IPA para estudios de frecuencia fonemica, analisis de alineamiento o evaluacion de modelos de voz.
- Evaluacion y benchmarking de TTS: uso como referencia de fonemizacion para medir la calidad de otros G2P y aislar errores de pronunciacion en sistemas de sintesis.
- Preprocesamiento de datasets de habla: generacion de etiquetas foneticas para corpus de entrenamiento de modelos acusticos o de reconocimiento de voz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,75 GB solo para pesos (184,5 M parametros a 4 bytes), mas activaciones y overhead del runtime; en la practica cabe holgadamente en cualquier GPU consumer.
- VRAM estimada en fp16/bf16: alrededor de 0,4 GB para pesos.
- GPU recomendadas: cualquier GPU moderna es suficiente; una RTX 3060, RTX 4090, A100 o H100 ejecutaran el modelo con latencia muy baja, si bien el modelo esta sobredimensionado para el hardware de gama alta.
- Cabe en GPU consumer: si, en practicamente todas las GPU con al menos 2 GB de VRAM, e incluso en CPU para cargas por lotes.
- Opciones de despliegue: la libreria nativa grafon (PyTorch); al ser un encoder transformer estandar podria exportarse a ONNX o TorchScript para servir via FastAPI o Triton, aunque no se documenta soporte oficial para vLLM, llama.cpp, Ollama o TGI (orientados a modelos generativos).
- Latencia y throughput: no disponibles de forma oficial; por el tamano del modelo se espera procesamiento de miles de frases por segundo en GPU y de cientos en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| grafon-g2p/en | 184,5 M | no disponible | G2P contextual neural (IPA, ingles) | CC-BY-4.0 | Hugging Face |
| espeak-ng | no aplica (basado en reglas) | no aplica | G2P por reglas, multilingue | GPL-3.0 | Repositorio y paquetes del sistema |
| CMUdict | no aplica (lexico) | no aplica | Diccionario de pronunciacion | BSD-like | Dominio publico / repositorios |
| G2P neurales tipo Phonemizer/DeepPhonemizer | variable | no disponible | G2P secuencial neuronal | variable | Hugging Face / GitHub |

La ventaja principal frente a espeak-ng y CMUdict es la desambiguacion contextual y la cobertura de palabras fuera de vocabulario; la desventaja es que solo cubre ingles y carece de la cobertura multilingue de espeak-ng. No se dispone de datos de rendimiento comparativo publicados.

## Limitaciones y advertencias

- Solo soporta ingles estadounidense; no es multilingue y no debe usarse para otras lenguas sin reentrenamiento.
- No hay datos publicados de evaluacion (WER fonetico, PER) que permitan estimar su precision real frente a alternativas.
- Riesgo de alucinacion fonetica en palabras raras, nombres propios o extranjerismos, donde el modelo puede generar transcripciones plausibles pero incorrectas.
- El inventario de fonemas es limitado y especifico del ingles; sonidos de otras lenguas no estan representados.
- La longitud de contexto no esta documentada, por lo que frases muy largas podrian truncarse o degradar la coherencia contextual.
- La licencia CC-BY-4.0 permite uso comercial pero exige atribucion; conviene revisar los terminos del modelo base Ettin y de la libreria grafon.
- El modelo tiene un numero muy bajo de descargas y likes, lo que indica poca validacion por parte de la comunidad; debe evaluarse en el dominio concreto antes de llevarlo a produccion.
- No es un modelo generativo ni conversacional: no soporta tool calling, agentes ni razonamiento multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/grafon-g2p/en
- Modelo base Ettin encoder 150M: https://huggingface.co/jhu-clsp/ettin-encoder-150m
- Libreria grafon (repositorio): https://github.com/thewh1teagle/grafon
