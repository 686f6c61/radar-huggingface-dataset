# Helsinki-NLP/opus-mt-ase-es

## Resumen

opus-mt-ase-es es un modelo de traduccion automatica neuronal del proyecto OPUS-MT, desarrollado por el grupo Helsinki-NLP (Universidad de Helsinki). Traduce desde el codigo de idioma `ase` (lengua de signos americana en la clasificacion ISO 639-3) hacia espanol (`es`). El modelo se enmarca en la coleccion OPUS-MT, una familia de modelos de traduccion entrenados con datos paralelos de la coleccion OPUS.

La arquitectura es un transformer de tipo encoder-decoder con alineamiento (transformer-align), entrenado con datos del corpus OPUS y preprocesamiento basado en normalizacion y tokenizacion SentencePiece. El repositorio ocupa 0.9 GB y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

Es relevante para investigadores y desarrolladores que trabajan en traduccion automatica de bajo recurso y en accesibilidad: la combinacion `ase`-`es` es un par poco habitual, y este modelo proporciona una base preentrenada que puede integrarse con transformers o fine-tunearse con datos propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (transformer-align), Marian |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos originales en formato PyTorch/TensorFlow; compatible con cuantizacion via conversion a GGUF/ONNX) |
| Idiomas soportados | `ase` (origen), `es` (destino) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch y TensorFlow (libreria transformers); pesos originales en el ZIP `opus-2020-01-20.zip` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Marian para traduccion automatica neuronal, un transformer encoder-decoder con mecanismo de atencion y alineamiento. El preprocesamiento combina normalizacion de texto y tokenizacion subpalabra con SentencePiece, lo que permite manejar vocabularios abiertos y reducir el problema de palabras fuera de vocabulario.

El entrenamiento se realizo sobre el corpus paralelo `ase-es` de la coleccion OPUS, con el pipeline de entrenamiento de OPUS-MT. No se dispone de informacion detallada sobre el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Los pesos originales corresponden a la version `opus-2020-01-20`.

## Capacidades

- Traduccion automatica de texto de `ase` a espanol.
- Generacion de texto condicionada a una secuencia de entrada (text2text-generation).
- Compatible con el pipeline `translation` de la libreria transformers.
- Integrable en flujos de traduccion por lotes o en tiempo real mediante la API de transformers.
- Soporte para inferencia en PyTorch y TensorFlow.
- No soporta tool calling, agentes, vision, audio ni razonamiento multi-paso.

## Casos de uso

- Traduccion de transcripciones de lengua de signos: si se dispone de una transcripcion textual de `ase`, el modelo puede traducirla a espanol para generar subtitulos o documentos accesibles.
- Investigacion en traduccion de bajo recurso: el modelo sirve como linea base preentrenada para experimentos con pares linguisticos con escasos datos paralelos.
- Fine-tuning con datos propios: al ser ligero y con licencia Apache 2.0, puede adaptarse con corpus especializados (por ejemplo, terminologia medica o juridica) mediante entrenamiento adicional.
- Integracion en pipelines de accesibilidad: puede combinarse con sistemas de reconocimiento de lengua de signos para producir texto en espanol en tiempo real.
- Evaluacion comparativa de modelos OPUS-MT: util como referencia para comparar calidad con otros modelos del proyecto o con modelos mas grandes.
- Despliegue en entornos con recursos limitados: el tamano del repositorio (0.9 GB) permite ejecutarlo en CPU o GPU de gama media sin infraestructura dedicada.

## Benchmarks y rendimiento

| Conjunto de prueba | BLEU | chr-F |
|---|---|---|
| JW300.ase.es | 31.7 | 0.498 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; por el tamano del repositorio (0.9 GB), la inferencia en precision completa requiere aproximadamente 1-2 GB de VRAM.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en CPU sin problema.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (por ejemplo, GTX 1060 en adelante) y en CPU.
- Opciones de despliegue: transformers (PyTorch/TensorFlow), conversion a ONNX o GGUF para llama.cpp/ollama mediante herramientas externas; tambien compatible con servidores de inferencia que soporten el pipeline de traduccion de transformers.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Helsinki-NLP/opus-mt-ase-es | Transformer encoder-decoder | no disponible | Apache 2.0 | Hugging Face |
| Otros modelos OPUS-MT para pares de bajo recurso | Transformer encoder-decoder | no disponible | Apache 2.0 | Hugging Face |
| Modelos NMT multilingues genericos (por ejemplo, M2M-100 o NLLB) | Transformer | hasta 1024 tokens (NLLB) | MIT / CC-BY-NC (segun modelo) | Hugging Face |

No se dispone de datos comparativos de rendimiento para estos modelos en el par `ase-es` en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo traduce unicamente de `ase` a `es`; no soporta la direccion inversa ni otros idiomas.
- La calidad de traduccion depende de la calidad y cantidad de datos paralelos disponibles para `ase`; el BLEU de 31.7 en JW300 indica un rendimiento moderado.
- Riesgo de alucinacion en entradas fuera de dominio o con ruido.
- No se dispone de informacion sobre sesgos especificos del modelo.
- Aunque la licencia Apache 2.0 permite uso comercial, el modelo se distribuye sin garantias y se recomienda evaluacion en el dominio objetivo antes de produccion.
- La longitud maxima de contexto no esta documentada; entradas muy largas pueden degradar la calidad.

## Enlaces

- [Hugging Face: Helsinki-NLP/opus-mt-ase-es](https://huggingface.co/Helsinki-NLP/opus-mt-ase-es)
- [README del modelo en OPUS-MT-train](https://github.com/Helsinki-NLP/OPUS-MT-train/blob/master/models/ase-es/README.md)
- [Pesos originales](https://object.pouta.csc.fi/OPUS-MT-models/ase-es/opus-2020-01-20.zip)
- [Traducciones del conjunto de prueba](https://object.pouta.csc.fi/OPUS-MT-models/ase-es/opus-2020-01-20.test.txt)
- [Puntuaciones de evaluacion](https://object.pouta.csc.fi/OPUS-MT-models/ase-es/opus-2020-01-20.eval.txt)
- [Articulo: Democratizing neural machine translation with OPUS-MT](https://doi.org/10.1007/s10579-023-09704-w)
