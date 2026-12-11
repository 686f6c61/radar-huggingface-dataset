# Mozilla/form-autofill-head

## Resumen

`Mozilla/form-autofill-head` es la cabeza de fusión del clasificador triple de autocompletado de formularios que Mozilla integra en Firefox. No es un modelo linguistico autonomo: es un cabezal MLP que consume embeddings ya calculados por el encoder `Mozilla/form-autofill-embed` y produce una distribucion de probabilidad sobre 66 clases, que corresponden a los tipos de campo que el navegador puede rellenar automaticamente (nombre, correo, direccion, tarjeta, etc.).

La entrada es un vector float32 de 1920 dimensiones construido por concatenacion de cinco senales: el embedding del campo actual, el del campo anterior, el del siguiente y las diferencias `e_cur − e_prev` y `e_cur − e_next`. Esa concatenacion da al cabezal informacion de contexto local (campos vecinos del mismo formulario) sin necesidad de un segundo transformer. La arquitectura es un MLP de dos capas: `Linear(1920→384) → GELU → Linear(384→66)`.

Su relevancia practica es doble. Por un lado, documenta un caso real de despliegue en produccion con cuantizacion int8 (q8) que reduce el par encoder+cabeza de 16,77 MB a 14,59 MB (−13,0 %) sin perdida medible de precision: 91,34 % frente a 91,37 % en exactitud ML-only sobre 288 formularios y 4.050 campos. Por otro, es un ejemplo limpio de contrato de versionado entre dos repositorios acoplados, con la rama `main` sirviendo q8 y la etiqueta `v1.0.0` sirviendo fp32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP de dos capas (`Linear(1920→384) → GELU → Linear(384→66)`) como cabeza de fusión sobre un encoder BERT externo |
| Parametros totales | no disponible (el repo ocupa 0.0 GB; el fichero fp32 pesa 2,91 MB y el int8 0,73 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; la entrada es un vector fijo de 1920 dimensiones derivado de 5 embeddings |
| Tipos de cuantizacion | int8 per-channel con `reduce_range` (q8, fichero `onnx/model_quantized.onnx`); fp32 (`onnx/model.onnx`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model.onnx` fp32, `model_quantized.onnx` int8); `transformers.js_config.dtype = "q8"` |

## Arquitectura y entrenamiento

El cabezal no contiene atencion ni recurrencia. Recibe un vector `fused` de forma `[batch, 1920]` que el pipeline construye concatenando `e_cur`, `e_prev`, `e_next`, `e_cur−e_prev` y `e_cur−e_next`, donde cada `e_*` es un embedding de 384 dimensiones producido por el encoder BERT de `Mozilla/form-autofill-embed`. La salida son `logits` de forma `[batch, 66]`, que se interpretan como la distribucion sobre los 66 tipos de campo reconocidos por el autocompletado de Firefox.

El modelo no se ha reentrenado para la version q8: los pesos son identicos a los de `v1.0.0`, y el cambio es exclusivamente de formato de servicio. La cuantizacion es per-channel con `reduce_range`, lo que limita el rango de los enteros para evitar saturaciones en las activaciones. El fichero fp32 se conserva como referencia byte a byte. No hay informacion publica sobre el volumen de datos de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO; el cabezal se entrena presumiblemente de forma supervisada sobre etiquetas de campos de formularios reales, pero ese detalle no se documenta en la model card.

## Capacidades

- Clasificacion de campos de formulario en 66 clases de tipo de dato (nombre, apellidos, correo, telefono, direccion, codigo postal, datos de tarjeta, credenciales, etc.).
- Explotacion de contexto local: al incorporar los embeddings de los campos anterior y siguiente, desambigua campos cuyo tipo depende de los vecinos (por ejemplo, distinguir un campo de "ciudad" de uno de "provincia" segun el orden del formulario).
- Inferencia en el navegador mediante `transformers.js` sobre ONNX Runtime Web, sin salida a servidor.
- Ejecucion en CPU con el fichero int8 de 0,73 MB, apta para el hilo principal de una extension.
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es exclusivamente un clasificador.
- Multilingue: no documentado; el comportamiento depende del encoder, no del cabezal.

## Casos de uso

- Autocompletado de formularios en Firefox: el cabezal recibe los embeddings del encoder y devuelve la clase de campo para que el navegador ofrezca el dato guardado correcto. Es su uso nativo y el unico documentado por Mozilla.
- Extensiones de navegador de terceros: cualquier extension que quiera clasificar campos de formulario en local puede reutilizar el par encoder+cabeza bajo Apache 2.0, con 14,59 MB de descarga total y sin llamadas de red.
- Relleno de formularios en aplicaciones web internas: integrado en un pipeline ONNX Runtime Web, permite etiquetar campos de formularios de RR. HH., facturacion o registro sin enviar datos personales a un backend.
- Procesado por lotes de formularios capturados: dado un corpus de formularios ya vectorizados con el encoder, la cabeza clasifica cada campo en una sola pasada de MLP, con coste despreciable frente al encoder.
- Pruebas de regresion de autocompletado: la diferencia maxima de logits entre fp32 y q8 (0,108) y los 13 desacuerdos de argmax sobre 35.711 filas sirven como umbral de referencia para validar cambios en el pipeline.
- Referencia de cuantizacion para equipos de ML: el par de ficheros y la tabla de precision fp32 frente a q8 son un caso reproducible de cuantizacion int8 sin perdida medible en un clasificador de produccion.
- Clasificacion de campos en herramientas de accesibilidad: etiquetar automaticamente los campos de un formulario para generar descripciones o navegacion asistida por teclado.

## Benchmarks y rendimiento

Medido en Firefox sobre 288 formularios y 4.050 campos con verdad de referencia, comparando cabeza fp32 (`v1.0.0`) frente a cabeza q8 (`main`) con todo lo demas fijo:

| Metrica | fp32 (`v1.0.0`) | q8 (`main`) |
|---|---|---|
| Exactitud ML-only | 91,37 % (3.271/3.580) | 91,34 % (3.270/3.580) |
| Exactitud global | 88,96 % | 88,94 % |
| Predicciones modificadas | — | 4 de 4.050 |
| McNemar exacto (3 pares discordantes) | — | p = 1,00 |
| Desacuerdos de argmax (barrido offline, 35.711 filas) | — | 13 (0,036 %) |
| Diferencia maxima de logits | — | 0,108 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; no aplican a un clasificador de 66 clases.

## Requisitos de hardware

- VRAM: no aplica; el modelo esta pensado para ejecutarse en CPU dentro del navegador. El fichero int8 ocupa 0,73 MB y el fp32 2,91 MB.
- GPU: no requiere ninguna. Puede ejecutarse en ONNX Runtime Web con aceleracion WebGPU si el navegador la expone, pero no es un requisito.
- Consumer GPU: irrelevante por tamano; cabe en cualquier dispositivo, incluidos moviles y equipos de gama baja.
- Despliegue: `transformers.js` (resuelve `onnx/model_quantized.onnx` por `dtype: "q8"`), ONNX Runtime Web o cualquier runtime ONNX. No esta pensado para vLLM, TGI ni llama.cpp, que no soportan este tipo de cabezal.
- Latencia y throughput: no disponibles de forma numerica. El coste dominante es el encoder BERT, no esta cabeza; el MLP de dos capas anade un coste marginal.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de cabezales de clasificacion de campos de formulario para autocompletado en navegador.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el encoder `Mozilla/form-autofill-embed` en la version correspondiente no produce resultados utiles.
- Acoplamiento de versiones: `extensions.formautofill.useml.modelVersion` fija una unica cadena de revision para encoder y cabeza; mezclar `v1.0.0` con `main` puede romper la resolucion. Fijar `v1.0.0` para fp32 y `main` para q8.
- El limite de 66 clases es fijo; tipos de campo no contemplados se mapearan a la clase mas cercana o a la clase de rechazo, con riesgo de error.
- La exactitud global (88,94 %) es inferior a la ML-only (91,34 %): parte del error proviene del pipeline completo, no del cabezal.
- No hay informacion publica sobre sesgos por idioma, region o tipo de formulario; la cobertura de los 288 formularios de evaluacion puede no representar formularios de dominios especializados.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si de clasificacion erronea con alta confianza en campos ambiguos.
- Licencia Apache 2.0 permite uso comercial y modificacion con atribucion; no se documentan restricciones adicionales.
- El repo figura con 0.0 GB de tamano y 91 descargas: es un artefacto de infraestructura, no un modelo de proposito general; no debe evaluarse con criterios de LLM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mozilla/form-autofill-head
- Encoder asociado: https://huggingface.co/Mozilla/form-autofill-embed
- Mozilla (organizacion): https://www.mozilla.org/
- Firefox: https://www.firefox.com/
