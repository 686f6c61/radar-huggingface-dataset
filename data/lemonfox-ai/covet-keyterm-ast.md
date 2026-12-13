# lemonfox-ai/covet-keyterm-ast

## Resumen

Covet Keyterm AST es un modelo de clasificación de audio multietiqueta desarrollado por lemonfox-ai, pensado para el enrutamiento de palabras clave (keyterm routing) dentro del producto Covet de Lemonfox. Se trata de un clasificador basado en Audio Spectrogram Transformer (AST) que detecta la presencia de terminos concretos en fragmentos de audio, en este caso orientado al dominio veterinario y a la identificacion de marcas o productos como Simparica Trio. El modelo se publica como `ASTMultiLabelAny` y emplea una representacion de etiquetas en formato "map" con 36 claves.

La relevancia del modelo es acotada y muy especifica: no es un modelo de proposito general, sino un componente de un pipeline propietario de enrutamiento de audio. Su interes para desarrolladores e investigadores radica en que ejemplifica el uso de AST para deteccion de keyterms en audio real con clases desbalanceadas, y en que documenta de forma transparente el efecto de un ajuste fino con datos sinteticos sobre una clase rara (Simparica Trio). El checkpoint publicado corresponde al epoch 3 de `best_map36_simparica` y parte de `best_map36_anechoic`.

El repositorio ocupa 1,7 GB y se distribuye en formato safetensors bajo licencia "other", sin idiomas declarados ni descargas registradas en el momento de la consulta. No se han publicado especificaciones de tamano de parametros, contexto (no aplica a clasificacion de audio) ni datos de entrenamiento mas alla de lo indicado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Audio Spectrogram Transformer (AST), variante multietiqueta `ASTMultiLabelAny` |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificacion de audio; no disponible la ventana de audio exacta) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (terminos no detallados en la model card) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un Audio Spectrogram Transformer multietiqueta. La model card indica que se entrena continuando desde el checkpoint `best_map36_anechoic` e incorporando un paquete sintetico denominado `fal_simparica_trio`. Las etiquetas siguen un formato "map" con 36 claves, que incluyen la clase anechoic y la clase Simparica Trio. El checkpoint publicado es `best_map36_simparica`, epoch 3.

Un aspecto destacable del entrenamiento es la separacion explicita entre datos de ajuste y datos de verificacion: el autor afirma que el modelo nunca se entreno con datos reales de Covet ni con el conjunto `lemonfox-holdout`, que se reserva como verificacion. El ajuste se hizo con datos sinteticos para mejorar la deteccion de una clase con muy poco soporte. No se detalla el numero de tokens, horas de audio, composicion del dataset ni si hubo tecnicas de alineacion como RLHF o DPO; en clasificacion de audio estos ultimos no aplican de forma habitual.

## Capacidades

- Clasificacion de audio multietiqueta: predice la presencia simultanea de varias clases sobre un mapa de 36 claves.
- Deteccion de keyterms en audio: orientada a identificar terminos y marcas concretas, como Simparica Trio, en fragmentos de audio.
- Puntuacion de presencia global (`any_prob`): indica si el audio contiene alguna de las clases objetivo.
- Enrutamiento de audio: pensada para decidir a que ruta o flujo se dirige un clip dentro del pipeline Covet.
- Dominio veterinario: las clases y los datos sinteticos estan sesgados hacia este vertical.
- Soporte de tool calling, agentes, razonamiento multi-paso, vision o audio generativo: no disponible (no son capacidades de este modelo).
- Capacidades multilingues: no disponibles; el modelo no declara idiomas y opera sobre audio, no sobre texto.

## Casos de uso

- Enrutamiento de llamadas o grabaciones en atencion veterinaria: el modelo puntua la presencia de terminos clave en un clip y permite derivar la conversacion al flujo adecuado (por ejemplo, consultas sobre un producto antiparasitario concreto).
- Deteccion de menciones de marca en audio: util para auditar grabaciones de centros veterinarios y comprobar si se menciona Simparica Trio u otras claves del mapa de 36 etiquetas.
- Prefiltrado de audio antes de transcripcion: al calcular `any_prob`, se puede descartar audio irrelevante y reducir coste de ASR en pipelines de gran volumen.
- Etiquetado asistido de datasets de audio veterinario: el modelo genera etiquetas multietiqueta que un revisor humano valida, acelerando la anotacion.
- Monitorizacion de calidad de conversaciones: detectar si los agentes mencionan los terminos obligatorios en llamadas de soporte o ventas del sector.
- Componente de un sistema de busqueda por palabra clave hablada: indexar clips por las 36 claves detectadas y permitir busquedas posteriores.
- Verificacion de regresion en despliegues: usar el conjunto holdout reservado para comprobar que nuevas versiones no degradan la deteccion de clases raras.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card son los siguientes:

| Metrica | Valor |
|---|---|
| Holdout `fe0ec972_simparica_trio.wav`: any_prob antes | 0,972 |
| Holdout `fe0ec972_simparica_trio.wav`: any_prob despues | 0,9556 |
| Holdout: probabilidad clase Simparica Trio antes | 0,066 |
| Holdout: probabilidad clase Simparica Trio despues | 0,318 |
| Holdout: clase Simparica Trio seleccionada antes | no |
| Holdout: clase Simparica Trio seleccionada despues | si |
| Covet 4-clip route_any | 4/4 |
| Val (focused synth) any@0,575 | P=0,859, R=0,901, F1=0,880 |
| Val Simparica Trio (soporte 38) | P=0,1496, R=1,0, F1=0,2603 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los datos anteriores son metricas internas del autor sobre conjuntos propios y sinteticos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 1,7 GB, por lo que el checkpoint en safetensors cabe en GPUs de consumo con holgura, aunque no se detalla el numero de parametros.
- GPU recomendadas: no disponibles de forma oficial. Por el tamano del repositorio, una RTX 3060 o superior deberia ser suficiente para inferencia en fp32/fp16, pero es una estimacion no confirmada por el autor.
- Cabe en GPU de consumo: probablemente si, dado el tamano del repo; sin datos oficiales de VRAM.
- Opciones de despliegue: transformers (libreria declarada), con posibilidad de exportar a otros runtimes; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son adecuados para este tipo de modelo de clasificacion de audio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Covet Keyterm AST (este modelo) | no disponible | no aplica | Clasificacion de audio multietiqueta veterinaria | other | Hugging Face |
| AST original (Audio Spectrogram Transformer) | ~87 M (referencia publica) | no aplica | Clasificacion de audio (AudioSet) | BSD-3 / MIT segun variante | Hugging Face / repos publicos |
| PANNs (CNN14) | ~81 M (referencia publica) | no aplica | Etiquetado de audio | Apache 2.0 | GitHub / Hugging Face |
| BEATs | ~90 M (referencia publica) | no aplica | Clasificacion de audio auto-supervisada | MIT | GitHub / Hugging Face |

Nota: los datos de parametros de los modelos comparables son referencias publicas de sus versiones base y no se han verificado contra este repositorio. No se dispone de comparaciones de rendimiento directas entre Covet Keyterm AST y estos modelos sobre el mismo conjunto de evaluacion.

## Limitaciones y advertencias

- Modelo de nicho: entrenado para el pipeline Covet y el dominio veterinario; no es un clasificador de audio general.
- Desbalanceo severo: la clase Simparica Trio tiene una precision muy baja (0,1496) pese a recall 1,0, lo que implica muchos falsos positivos en esa clase.
- Entrenamiento con datos sinteticos: el ajuste se hizo con el paquete `fal_simparica_trio`; el rendimiento sobre audio real puede diferir.
- Sin datos reales de Covet en entrenamiento: el autor indica que el modelo nunca vio datos reales del producto ni el holdout, lo que limita la evidencia de generalizacion.
- Idiomas no declarados: no se especifica cobertura linguistica del audio.
- Licencia "other": no se detallan los terminos; es necesario contactar con el autor antes de cualquier uso comercial.
- Riesgo de alucinacion: en clasificacion, se traduce en falsos positivos, especialmente en clases con poco soporte.
- Sin benchmarks publicos estandar: la evaluacion se limita a conjuntos internos y sinteticos, lo que dificulta la comparacion objetiva.
- Madurez: 0 descargas y 0 likes en el momento de la consulta; sin evidencia de uso en produccion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lemonfox-ai/covet-keyterm-ast
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales asociados a este modelo.
