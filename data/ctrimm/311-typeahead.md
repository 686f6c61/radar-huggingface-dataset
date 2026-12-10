# ctrimm/311-typeahead

## Resumen

311 Typeahead es un modelo de autocompletado para servicios municipales 311: dado un prefijo de texto que un residente empieza a escribir ("trash not pick", "street light ou"), sugiere el tipo de solicitud oficial correcto antes de que termine de teclear. Lo desarrolla Cory Trimm (usuario ctrimm) y se publica bajo licencia CC BY 4.0 para los pesos y MIT para el codigo.

No es un transformer: es un clasificador TF-IDF de n-gramas de caracteres (`char_wb`, 3-5 gramos, tf sublineal, norma L2, 80.000 caracteres) combinado con regresion logistica, podado a las 2.000 caracteristicas mas relevantes por clase (29.509 caracteristicas finales). Se entrena sobre registros abiertos 311 de Bloomington (Indiana, 43 servicios) y Louisville (Kentucky, 34 servicios), con aumentacion de prefijos y enmascaramiento por ciudad en inferencia.

Su relevancia esta en el enfoque: en un programa de 21 experimentos, este modelo deliberadamente simple supero a un MiniLM afinado, una char-CNN, CANINE, fastText y reranking con cross-encoder. Ademas, la inferencia completa corre en el navegador (modelo de 2,73 MB, ~0,91 MB comprimido con gzip) sin que ninguna pulsacion salga del dispositivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TF-IDF de n-gramas de caracteres (`char_wb`, 3-5 gramos) + regresion logistica |
| Parametros totales | no disponible (modelo basado en caracteristicas, 29.509 caracteristicas tras poda) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de prefijos, no generativo) |
| Tipos de cuantizacion | no aplica; exportacion en JSON (`model.json`, 2,73 MB, ~0,91 MB gzip) |
| Idiomas soportados | ingles (en) |
| Licencia | CC BY 4.0 (pesos y documentacion); MIT (codigo) |
| Formato de pesos | JSON (`311-typeahead-tfidf-lr/v1`), con `typeahead.js` para inferencia |

## Arquitectura y entrenamiento

El modelo vectoriza el texto de entrada como n-gramas de caracteres a nivel de palabra (`char_wb`, entre 3 y 5 gramos) con frecuencia de termino sublineal y normalizacion L2, limitado a 80.000 caracteristicas. Sobre esa representacion entrena una regresion logistica multiclase, que despues se poda a las 2.000 caracteristicas mas relevantes por clase, quedando 29.509 caracteristicas en el modelo exportado. En inferencia aplica enmascaramiento por ciudad: la softmax se restringe a los servicios de la ciudad del residente.

Los datos de entrenamiento son registros abiertos 311 de Bloomington (43 servicios) y Louisville (34 servicios), aumentados con prefijos: 558.551 ejemplos de prefijo derivados de 93.735 descripciones, con aproximadamente un 20% corrompidos con errores tipograficos. Todo el texto libre de residentes se anonimizo (redaccion de PII) antes del entrenamiento. El autor documenta que el enmascaramiento por ciudad aporto +6,2 puntos de Recall@1 por si solo, y que por debajo de unos 13 caracteres tecleados conviene sugerir un tema amplio (aspecto) en lugar de un servicio exacto: a 3-4 caracteres, la sugerencia por aspecto supera en +18 puntos a la de servicio exacto. La inferencia en JavaScript replica scikit-learn con una paridad del 100% en top-1 y top-5 sobre 5.000 prefijos reservados, con una diferencia maxima de probabilidad de 4,7e-6.

## Capacidades

- Clasificacion de texto para autocompletado: sugiere tipos de solicitud 311 a partir de prefijos parciales.
- Sugerencia por aspecto (tema amplio) para entradas muy cortas, sumando probabilidades de servicio dentro de cada aspecto.
- Enmascaramiento por ciudad: restringe las predicciones a los servicios de la ciudad indicada en inferencia.
- Tolerancia a errores tipograficos (entrenado con ~20% de prefijos corrompidos).
- Inferencia local en navegador sin dependencias (`typeahead.js`, ~50 lineas) y sin enviar pulsaciones al servidor.
- No soporta tool calling, agentes, vision, audio ni generacion de texto; es exclusivamente un clasificador.

## Casos de uso

- Autocompletado en portales 311: integrar `typeahead.js` y `model.json` en el formulario web municipal para sugerir el tipo de solicitud mientras el residente escribe, con toda la inferencia en el cliente.
- Sugerencia por tema en entradas cortas: usar `predictAspects` cuando el usuario solo ha tecleado 3-4 caracteres, mostrando categorias amplias en lugar de servicios exactos.
- Reduccion de clasificaciones erroneas: el enmascaramiento por ciudad evita que un residente de Louisville reciba un servicio que solo existe en Bloomington.
- Despliegue en ayuntamientos con recursos limitados: al ser un JSON de 2,73 MB y no requerir GPU ni servidor de inferencia, se puede servir como fichero estatico.
- Base para reentrenamiento local: el repositorio incluye `TRAINING.md` con el esquema de datos, la anonimizacion, el particionado, la aumentacion, el barrido de poda y la evaluacion para entrenar con los registros de otra ciudad.
- Prototipado de civic-tech: el espacio de demo en Hugging Face permite evaluar el comportamiento con prefijos reales antes de integrarlo.
- Investigacion sobre clasificacion de texto corto: referencia de que un modelo TF-IDF + regresion logistica puede superar a alternativas neuronales en esta tarea concreta.

## Benchmarks y rendimiento

Resultados en el holdout privado (13.099 descripciones, 77.890 prefijos, particionado por descripcion unica), modelo exportado con enmascaramiento por ciudad:

| Longitud del prefijo | Recall@1 | n |
|---|---:|---:|
| 3-4 caracteres | 0,2408 | 13.318 |
| 5-7 caracteres | 0,2695 | 13.065 |
| 8-12 caracteres | 0,3160 | 12.924 |
| 13-20 caracteres | 0,3684 | 13.197 |
| 21-35 caracteres | 0,5044 | 13.316 |
| 21+ caracteres | 0,7086 | 12.070 |
| **Global** | **0,3973** (R@3 0,5550; R@5 0,6311) | 77.890 |

Por ciudad, Recall@1 global: Bloomington 0,4274; Louisville 0,3794. Recall@1 por aspecto: 0,5235 global y 0,4030 a 3-4 caracteres. El modelo completo sin podar alcanza 0,4032.

## Requisitos de hardware

- VRAM: no aplica; no requiere GPU.
- Inferencia en navegador: `model.json` (2,73 MB, ~0,91 MB gzip) mas `typeahead.js` (~50 lineas, sin dependencias).
- CPU: cualquier dispositivo capaz de ejecutar JavaScript moderno; el coste por pulsacion es el de una multiplicacion dispersa sobre 29.509 caracteristicas.
- Despliegue: fichero estatico servido por HTTP (CDN, hosting estatico) o empaquetado en la propia aplicacion web.
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor indica unicamente que puntua cada pulsacion localmente.
- Alternativa en servidor: el modelo se puede reproducir con scikit-learn usando el mismo pipeline, aunque no se documenta un endpoint de inferencia listo para produccion.

## Comparativa con modelos similares

La model card cita los modelos evaluados en el programa de 21 experimentos, pero no publica sus cifras individuales, por lo que la comparacion numerica no esta disponible.

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| 311 Typeahead | TF-IDF + regresion logistica | no disponible (29.509 caracteristicas) | no aplica | R@1 global 0,3973 | CC BY 4.0 / MIT | Hugging Face + GitHub |
| MiniLM afinado | Transformer | no disponible | no disponible | superado por 311 Typeahead (sin cifra publicada) | no disponible | no disponible |
| CANINE | Transformer sin tokenizador | no disponible | no disponible | superado por 311 Typeahead (sin cifra publicada) | no disponible | no disponible |
| fastText | Bolsa de n-gramas + embedding | no disponible | no disponible | superado por 311 Typeahead (sin cifra publicada) | no disponible | no disponible |

## Limitaciones y advertencias

- Evaluacion con prefijos sinteticos: son truncamientos de descripciones reservadas, no registros reales de pulsaciones.
- Texto escrito por personal o teleoperadores: muchas descripciones de entrenamiento no las tecleo un residente, lo que puede sesgar la distribucion.
- Solo dos ciudades y solo ingles: no conoce los servicios de otras ciudades; hay que reentrenar con registros propios.
- La ciudad debe conocerse en inferencia para aplicar el enmascaramiento.
- Techo duro en prefijos cortos (~0,30 de Recall@1 a 3-4 caracteres) porque prefijos identicos tienen etiquetas verdaderas distintas.
- No se publica texto de residentes ni del holdout; el texto de entrenamiento se anonimizo antes de usarse y no se redistribuye.
- No es un modelo generativo: no responde preguntas, no razona y no admite tool calling.
- Licencia: los pesos son CC BY 4.0, lo que exige atribucion; el codigo es MIT. Verificar la compatibilidad con el uso comercial previsto y citar el trabajo segun `CITATION.cff`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ctrimm/311-typeahead
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/ctrimm/311-typeahead-demo
- Codigo, demo y guia de entrenamiento: https://github.com/ctrimm/311-typeahead-demo
