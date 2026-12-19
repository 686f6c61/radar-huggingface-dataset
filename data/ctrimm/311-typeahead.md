# ctrimm/311-typeahead

## Resumen

311-typeahead es un modelo de autocompletado (typeahead) para servicios municipales 311, desarrollado por Cory Trimm. Su funcion es sugerir el tipo oficial de solicitud ciudadana mientras la persona escribe una descripcion parcial, por ejemplo "trash not pick" o "street light ou". No es una red neuronal: combina TF-IDF de n-gramas de caracteres con regresion logistica y un mecanismo de enmascarado por ciudad en la inferencia.

El modelo se entreno con registros abiertos de 311 de Bloomington (Indiana, 43 servicios) y Louisville (Kentucky, 34 servicios), con aumento de prefijos y corrupcion de erratas. Su relevancia practica reside en que se ejecuta integramente en el navegador (model.json ocupa 2,73 MB, unos 0,91 MB comprimido con gzip) y en que, segun el autor, supero en su programa de 21 experimentos a alternativas mas complejas como MiniLM ajustado, char-CNN, CANINE, fastText y reranking con cross-encoder.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TF-IDF de n-gramas de caracteres (`char_wb`, 3-5 gramos, tf sublineal, norma L2, 80.000 caracteristicas) + regresion logistica, podada a 2.000 caracteristicas por clase (29.509 en total) |
| Parametros totales | No disponible (modelo lineal; no se expresa en parametros de red neuronal) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada a nivel de prefijo de texto, sin ventana de contexto definida) |
| Tipos de cuantizacion | No aplica; el modelo se distribuye como `model.json` (2,73 MB, ~0,91 MB gzip) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | CC BY 4.0 para pesos y documentacion; MIT para el codigo |
| Formato de pesos | `model.json`, formato `311-typeahead-tfidf-lr/v1` (especificado en TRAINING.md) |

## Arquitectura y entrenamiento

El modelo es un clasificador lineal: vectoriza el texto con TF-IDF de n-gramas de caracteres (`char_wb`, 3 a 5 gramos, frecuencia de termino sublineal, normalizacion L2, 80.000 caracteristicas) y aplica regresion logistica. Tras el entrenamiento se poda a las 2.000 caracteristicas mas relevantes por clase, quedando 29.509 caracteristicas en el modelo exportado. En la inferencia se aplica enmascarado por ciudad: la softmax se restringe a los servicios de la ciudad del residente, lo que segun el autor aporta +6,2 puntos de Recall@1.

El entrenamiento parte de 93.735 descripciones de registros abiertos de 311 de Bloomington y Louisville, aumentadas con prefijos hasta generar 558.551 ejemplos de prefijo, de los cuales aproximadamente el 20 % fueron corrompidos con erratas. Todo el texto libre de los residentes se sometio a redaccion de datos personales (PII) antes del entrenamiento y no se redistribuye. La inferencia en JavaScript replica scikit-learn con una paridad del 100 % en top-1 y top-5 sobre 5.000 prefijos reservados, con una diferencia maxima de probabilidad de 4,7e-6. Para prefijos cortos (menos de ~13 caracteres) el modelo ofrece tambien puntuaciones de "aspecto" o tema amplio, derivadas de sumar las probabilidades de servicio dentro de cada aspecto; a 3-4 caracteres, sugerir un tema supera en +18 puntos a sugerir un servicio exacto.

## Capacidades

- Autocompletado de tipos de solicitud 311 a partir de prefijos parciales de texto.
- Clasificacion de texto en servicios municipales concretos (43 en Bloomington, 34 en Louisville).
- Sugerencia de temas o aspectos amplios para entradas cortas mediante `predictAspects`.
- Enmascarado por ciudad en inferencia para restringir las sugerencias a los servicios de la jurisdiccion indicada.
- Tolerancia a erratas aprendida mediante aumento de datos con corrupcion (~20 % de los ejemplos de prefijo).
- Ejecucion local en el navegador sin dependencias (typeahead.js, ~50 lineas), sin enviar pulsaciones fuera del dispositivo.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling ni capacidades de agente.

## Casos de uso

- Formularios web de 311 en ayuntamientos: el modelo sugiere el tipo de solicitud mientras el ciudadano escribe, reduciendo la eleccion manual entre decenas de categorias y la tasa de solicitudes mal clasificadas.
- Portales de atencion ciudadana con privacidad reforzada: al ejecutarse en el navegador, las pulsaciones no salen del dispositivo, lo que encaja con requisitos de proteccion de datos en administraciones publicas.
- Aplicaciones moviles de bajo ancho de banda: el modelo pesa 2,73 MB sin comprimir (~0,91 MB gzip) y no requiere backend de inferencia, por lo que es viable en conexiones lentas o entornos sin GPU.
- Clasificacion previa de solicitudes en el back office: para textos ya completos, la salida top-5 (R@5 de 0,6311 en la evaluacion reservada) puede priorizar la revision humana de solicitudes entrantes.
- Enrutado de temas para entradas muy cortas: con `predictAspects` se puede ofrecer un menu de temas amplios cuando el ciudadano solo ha escrito 3-4 caracteres, donde la prediccion de servicio exacto tiene un techo bajo (~0,30 R@1).
- Adaptacion a nuevos municipios: el repositorio incluye TRAINING.md con el esquema de datos, redaccion de PII, particionado, aumento, barrido de poda y evaluacion para reentrenar con los registros propios de otra ciudad.
- Demostraciones y prototipos de civic-tech: la demo en Hugging Face Spaces y el codigo MIT permiten integrar el autocompletado en prototipos sin infraestructura de servidor.

## Benchmarks y rendimiento

Evaluacion en holdout privado (no publicado): 13.099 descripciones reservadas y 77.890 prefijos, particionados por descripcion unica. Modelo exportado con enmascarado por ciudad:

| Longitud de prefijo | Recall@1 | n |
|---|---:|---:|
| 3-4 caracteres | 0,2408 | 13.318 |
| 5-7 caracteres | 0,2695 | 13.065 |
| 8-12 caracteres | 0,3160 | 12.924 |
| 13-20 caracteres | 0,3684 | 13.197 |
| 21-35 caracteres | 0,5044 | 13.316 |
| 21+ caracteres | 0,7086 | 12.070 |
| Global | 0,3973 (R@3 0,5550; R@5 0,6311) | 77.890 |

Otros datos reportados: Recall@1 global por ciudad de 0,4274 en Bloomington y 0,3794 en Louisville; Recall@1 de aspecto de 0,5235 global y 0,4030 a 3-4 caracteres; el modelo completo sin podar obtiene 0,4032 frente a 0,3973 del podado. El autor indica que en un programa de 21 experimentos este modelo supero a un MiniLM ajustado, un char-CNN, CANINE, fastText y reranking con cross-encoder, aunque no se publican las cifras de esas comparaciones.

## Requisitos de hardware

- VRAM: no requiere GPU; la inferencia es CPU pura en el navegador o en servidor.
- GPU recomendadas: no aplica.
- Cabe en cualquier dispositivo con navegador: el artefacto es `model.json` de 2,73 MB (~0,91 MB gzip) y `typeahead.js` de ~50 lineas sin dependencias.
- Opciones de despliegue: JavaScript en cliente (integracion directa via `loadModel`, `predict`, `predictAspects`); en servidor puede replicarse con scikit-learn, ya que la paridad con la implementacion JS es del 100 % en top-1 y top-5.
- Latencia y throughput: no se publican cifras de latencia ni de peticiones por segundo; el autor indica que la puntuacion se hace localmente en cada pulsacion de tecla.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento frente a 311-typeahead | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| 311-typeahead | TF-IDF char n-gram + regresion logistica | No aplica (modelo lineal) | No disponible | Referencia (R@1 global 0,3973) | CC BY 4.0 (pesos) / MIT (codigo) | Hugging Face + GitHub |
| MiniLM ajustado | Transformer encoder | No disponible en la informacion | No disponible | Inferior segun el autor (sin cifras publicadas) | No disponible | No disponible |
| char-CNN | Red neuronal convolucional sobre caracteres | No disponible en la informacion | No disponible | Inferior segun el autor (sin cifras publicadas) | No disponible | No disponible |
| CANINE | Transformer encoder sobre caracteres | No disponible en la informacion | No disponible | Inferior segun el autor (sin cifras publicadas) | No disponible | No disponible |
| fastText | Clasificador de texto con bolsas de n-gramas | No disponible en la informacion | No disponible | Inferior segun el autor (sin cifras publicadas) | No disponible | No disponible |

## Limitaciones y advertencias

- Evaluacion con prefijos sinteticos: las metricas provienen de truncar descripciones reservadas, no de registros reales de pulsaciones de teclado.
- Texto escrito por personal o por operadores telefonicos: muchas descripciones de entrenamiento no fueron tecleadas por residentes, lo que puede sesgar la distribucion hacia un estilo administrativo.
- Solo dos ciudades y solo ingles: el modelo no conoce los servicios de otras jurisdicciones; es necesario reentrenar con registros propios.
- La ciudad debe conocerse en inferencia para aplicar el enmascarado; sin ese dato el comportamiento cambia.
- Techo duro en prefijos cortos: alrededor de 0,30 de Recall@1 a 3-4 caracteres, porque prefijos identicos tienen etiquetas verdaderas distintas.
- No se publican textos de residentes ni del holdout; el texto de entrenamiento se redacto para eliminar PII y no se redistribuye.
- Licencia: pesos y documentacion bajo CC BY 4.0 (uso comercial permitido con atribucion) y codigo bajo MIT; es necesario citar el trabajo segun CITATION.cff.
- No es un modelo generativo ni conversacional: no admite tool calling, agentes, vision ni razonamiento multi-paso.
- No se han publicado cifras de latencia, throughput ni de los experimentos comparativos con MiniLM, char-CNN, CANINE, fastText y cross-encoder.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ctrimm/311-typeahead
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/ctrimm/311-typeahead-demo
- Codigo, demo y guia de entrenamiento: https://github.com/ctrimm/311-typeahead-demo
- Pagina del proyecto: https://corytrimm.com/311-typeahead/
