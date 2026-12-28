# Helsinki-NLP/opus-mt-synthetic-en-mk

## Resumen

`Helsinki-NLP/opus-mt-synthetic-en-mk` es un modelo de traduccion automatica neuronal (NMT) del par ingles-macedonio, desarrollado por el grupo Helsinki-NLP (Universidad de Helsinki) dentro del proyecto OPUS-MT. Es el modelo de referencia ("baseline") de su variante sintetica para el articulo "Scaling Low-Resource MT via Synthetic Data Generation with LLMs" (arXiv:2505.14423), que estudia como generar datos de entrenamiento con LLMs mejora la traduccion en lenguas con pocos recursos.

El modelo emplea una arquitectura transformer-base de tipo encoder-decoder implementada en la libreria Marian, con un repositorio de 0,3 GB, lo que corresponde a un modelo de decenas de millones de parametros clasico de OPUS-MT (el autor no publica el conteo exacto). Su entrenamiento se basa en datos sinteticos generados traduciendo hacia adelante el corpus Europarl ingles con GPT-4o, complementando los recursos paralelos tradicionales para el par en-mk.

Su relevancia actual reside en dos planos: por un lado, actua como evidencia empirica de que los datos sinteticos de un LLM de gran tamano pueden elevar la calidad de un traductor de bajo perfil computacional; por otro, sirve como punto de partida reproducible y ligero (inferencia en CPU o GPU consumer) para investigaciones sobre aumento de datos y evaluacion en lenguas de recursos limitados como el macedonio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian, variante transformer-base) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de traduccion frase a frase; sin ventana publicada) |
| Tipos de cuantizacion | no disponible (pesos PyTorch; no se distribuyen variantes GGUF) |
| Idiomas soportados | ingles (en) y macedonio (mk) |
| Licencia | Apache-2.0 (principal) o CC-BY-4.0, a eleccion del usuario (SPDX: Apache-2.0 OR CC-BY-4.0) |
| Formato de pesos | PyTorch (transformers, clase `MarianMTModel`) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder-decoder de arquitectura Marian, la base de la familia OPUS-MT, que se enmarca dentro de los modelos de tipo transformer-base. El par de lenguas es en-mk (y, segun la model card, ingles <-> macedonio). Los datos de entrenamiento incluyen traducciones sinteticas generadas a partir de Europarl en ingles mediante GPT-4o, con el objetivo de ampliar el volumen de datos paralelos disponibles para una lengua de recursos limitados.

La innovacion metodologica no reside en la arquitectura (un transformer-base estandar) sino en el pipeline de datos: el articulo evalua la calidad del corpus sintetico con metricas automaticas (COMET y ChrF) y evaluaciones humanas, y muestra que su uso en el entrenamiento downstream produce ganancias significativas. No se indica en la informacion disponible si se aplico RLHF, DPO u otra fase de alineacion, ni el numero exacto de tokens de entrenamiento.

## Capacidades

- Traduccion automatica ingles -> macedonio y macedonio -> ingles.
- Generacion de texto traducido a nivel de frase, entrenada sobre datos sinteticos de Europarl (dominio parlamentario y general).
- Salida directa de texto traducido sin modo de razonamiento ni etiquetas think.
- No se documenta soporte de tool calling, function calling ni comportamiento de agente.
- No se documenta soporte de vision, audio ni multimodalidad.
- Capacidad multilinguistica limitada estrictamente al par en-mk.

## Casos de uso

- Traduccion de contenido institucional y parlamentario: al estar entrenado sobre Europarl, el modelo es adecuado para traducir textos diplomaticos, actas y comunicados en el par en-mk con el estilo del dominio de entrenamiento.
- Localizacion de documentacion tecnica: la inferencia a nivel de frase con MarianMT permite procesar parrafos de manuales y fichas de producto en lotes, con un coste computacional minimo en CPU o GPU consumer.
- Investigacion sobre aumento de datos: el modelo sirve como baseline reproducible para comparar el efecto de datos sinteticos generados por distintos LLM en experimentos de MT de bajo recurso.
- Traduccion asistida para ONG y organismos publicos en Macedonia del Norte: el tamano de 0,3 GB permite desplegar el modelo en infraestructura modesta (un portatil con CPU) para traducciones de ingles a macedonio en entornos con recursos limitados.
- Generacion de subtitulos o transcripciones bilingues: al traducir frase a frase, se puede integrar en pipelines que traducen segmentos de subtitulos en un flujo batch.
- Construccion de corpus paralelos sinteticos: el propio modelo puede usarse para generar datos en la direccion inversa (mk->en) como complemento en pipelines de aumento de datos para entrenar modelos mayores.

## Benchmarks y rendimiento

La model card publica resultados de evaluacion en FLORES+ para el par ingles <-> macedonio: ChrF 57,72 y COMET 82,24. Es el mejor resultado del par dentro de la tabla presentada por el articulo, por delante de pares con mas recursos.

| Par de idiomas | ChrF | COMET |
|---|---|---|
| Ingles <-> macedonio | 57,72 | 82,24 |
| Ingles <-> ucraniano | 51,71 | 78,89 |
| Ingles <-> georgiano | 49,49 | 80,72 |
| Ingles <-> islandes | 49,91 | 80,16 |
| Ingles <-> somali | 45,10 | 78,15 |
| Ingles <-> gaélico escoces | 51,10 | 78,04 |
| Ingles <-> vasco | 53,00 | 81,51 |

No se documentan resultados de MMLU, HumanEval, GSM8K ni benchmarks de generacion: el modelo solo se evalua en tareas de traduccion (ChrF y COMET).

## Requisitos de hardware

- El repositorio ocupa 0,3 GB en pesos PyTorch, por lo que la inferencia cabe con holgura en CPU y en cualquier GPU consumer (por ejemplo, RTX 3060, RTX 4090) sin cuantizacion adicional.
- No se publican variantes GGUF ni cuantizadas de este modelo concreto; si se requiere, tendria que convertirse manualmente.
- Opciones de despliegue: inferencia directa con `transformers` (`MarianMTModel` y `MarianTokenizer`) segun el ejemplo de la model card; compatible con frameworks de traduccion basados en transformers como OpenNMT o Marian.
- No se proporcionan datos de latencia ni throughput.
- Recomendacion generica: al ser un transformer-base de decenas de millones de parametros, la inferencia se ejecuta en CPU en tiempos de segundos por lote y en GPU en el orden de milisegundos por frase, aunque estas cifras no estan publicadas por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Rendimiento documentado |
|---|---|---|---|---|---|
| `Helsinki-NLP/opus-mt-synthetic-en-mk` | no disponible | no disponible | en, mk | Apache-2.0 o CC-BY-4.0 | ChrF 57,72 / COMET 82,24 en FLORES+ |
| Modelos OPUS-MT estandar en-mk (misma familia) | no disponible | no disponible | en, mk | Apache-2.0 o CC-BY-4.0 | no disponible en la informacion proporcionada |
| Modelos de traduccion LLM (por ejemplo, GPT-4o como generador de datos) | no disponible | no disponible | multilingues | propietaria | se usan en el articulo como generador de datos sinteticos, no como baseline comparable |

No se dispone en la informacion proporcionada de comparativas numericas frente a otros modelos OPUS-MT para el mismo par, por lo que las cifras de la tabla anterior no permiten una comparacion directa con alternativas concretas.

## Limitaciones y advertencias

- Sesgos: el entrenamiento usa Europarl generado con GPT-4o, por lo que el modelo hereda posibles sesgos del corpus parlamentario y del LLM generador.
- Riesgo de alucinacion y errores de traduccion: al estar entrenado con datos sinteticos, puede reproducir artefactos del modelo generador; no se publican tasas de error.
- Longitud de contexto no documentada: la traduccion es frase a frase, sin ventana larga, por lo que textos largos deben segmentarse.
- Restriccion de idiomas: solo en y mk; no es un modelo multilingue general.
- Licencia: Apache-2.0 o CC-BY-4.0 (dual); ambas permiten uso comercial, pero CC-BY-4.0 exige atribucion.
- Caveat de produccion: las metricas publicadas corresponden a FLORES+, un conjunto de evaluacion estandar; no hay datos de rendimiento en dominios fuera de Europarl.
- El ejemplo de salida de la model card muestra frases en georgiano en lugar de macedonio, lo que sugiere que el snippet ilustrativo puede ser un copia-pega de otro par; debe verificarse el comportamiento real antes de integrarlo.
- No se distribuyen pesos cuantizados ni formatos GGUF; requiere transformacion manual para despliegue en motores que no usen transformers.

## Enlaces

- Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-synthetic-en-mk
- Articulo base: https://arxiv.org/abs/2505.14423
- Dataset de evaluacion: https://huggingface.co/datasets/openlanguagedata/flores_plus
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia CC-BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Repositorio OPUS-MT: no disponible en la informacion proporcionada
