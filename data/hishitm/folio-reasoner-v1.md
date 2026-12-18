# hishitm/folio-reasoner-v1

## Resumen

Folio Reasoner v1 es un modelo especializado de razonamiento simbolico y aritmetico desarrollado por el usuario hishitm, publicado en Hugging Face con licencia MIT. No es un modelo de lenguaje generativo ni un LLM fundacional: se trata de un conjunto de clasificadores ligeros (un selector de operaciones aritmeticas basado en regresion logistica multiclase dispersa y un clasificador de implicacion logica) combinados con un motor de ejecucion determinista en JavaScript que resuelve tareas estructuradas de aritmetica, cierre de reglas y recorrido de grafos.

El modelo esta disenado para ejecutarse localmente en CPU con Node.js 18+ o en el navegador, sin dependencias de paquetes ni credenciales de API. Su ambito es deliberadamente acotado: selecciona operaciones aritmeticas a partir de una pregunta en ingles y puntua la implicacion de reglas sobre un grafo de prueba explicito. La aritmetica, el cierre de reglas, la ejecucion de pasos y las uniones de grafo se realizan en codigo, no en el modelo. No incluye pesos de ningun modelo fundacional.

Su relevancia radica en ofrecer una alternativa ligera y auditable para tareas de razonamiento estructurado con trazabilidad de evidencia (referencias a hechos y reglas de origen), orientada a entornos de inferencia local y a proyectos que necesitan calculos repetibles sin costes de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificadores lineales (softmax multiclase disperso para seleccion de operacion; regresion logistica para implicacion) sobre un motor de ejecucion determinista en JavaScript |
| Parametros totales | No disponible (2.642 caracteristicas unigram, bigram y de ultima frase en el selector; 8 caracteristicas en el clasificador de implicacion; pesos cuantizados a enteros con escala 100) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el parser integrado maneja frases cortas sujeto-propiedad y condicionales simples) |
| Tipos de cuantizacion | Cuantizacion entera de pesos a escala 100 (formato JSON propietario) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | JSON propietario (model.json), cargado con el runtime incluido (core.js) |

## Arquitectura y entrenamiento

El sistema combina componentes aprendidos con logica explicita en codigo. El selector numerico es un clasificador softmax lineal multiclase disperso sobre 2.642 caracteristicas (unigramas, bigramas y caracteristicas de la ultima frase), entrenado durante 24 epocas de SGD con orden aleatorio, semilla fija 1337, regularizacion L2 y cuantizacion entera de pesos a escala 100. El clasificador de implicacion es una regresion logistica sobre 8 caracteristicas del grafo de prueba parseado, entrenada durante 45 epocas. El grafo de prueba aporta la mayor parte de la senal de razonamiento, incluyendo soporte directo y derivado, y se exige una derivacion explicita antes de devolver un hecho.

Los datos de entrenamiento provienen de subconjuntos filtrados de SVAMP (524 ejemplos de entrenamiento, 205 reservados), GSM8K (260 de entrenamiento, 74 reservados) y RuleTaker (467 de entrenamiento, 177 reservados), mas 860 prompts de operaciones originales y variantes solo para entrenamiento. El runtime limita la inferencia a 12 rondas y 100.000 aplicaciones de reglas. No se incluyen pesos de modelos fundacionales; toda la aritmetica, el cierre de reglas y las uniones de grafo se ejecutan en codigo JavaScript.

## Capacidades

- Seleccion de operacion aritmetica a partir de una pregunta en ingles (`predict`), devolviendo operacion sugerida, puntuacion, margen y caracteristicas activadas.
- Resolucion de operaciones aritmeticas explicitas (`solve`): suma, media, mediana, conteo, minimo, maximo, multiplicacion, resta, diferencia absoluta, division, cambio porcentual y proporcion porcentual.
- Cierre de reglas con hechos y reglas estructuradas, soporte de conjuncion y negacion explicita, y devolucion de referencias de prueba (IDs de hechos y reglas de origen).
- Composicion de operaciones por ID (`run`), donde cada paso puede leer pasos anteriores y todos los IDs de origen se propagan al resultado final.
- Uniones dirigidas no ambiguas sobre grafos (`follow`) para recorridos de relaciones.
- Manejo de estados `unknown` ante hechos ausentes y bloqueo de conclusiones ante conflictos.
- Puntuacion de soporte de implicacion (no calibrada) para afirmaciones positivas.
- Ejecucion local en CPU via Node.js 18+, navegador o puente Python (que invoca Node).
- Interfaz CLI generica: cualquier lenguaje puede enviar un payload JSON a `node cli.cjs solve` por stdin y leer JSON por stdout.

## Casos de uso

- Calculo de metricas financieras basicas en pipelines internos: el modelo permite componer operaciones como beneficio (resta de ventas y costes) y margen (proporcion sobre ventas) mediante `run`, propagando los IDs de origen para auditoria. Es adecuado porque la aritmetica se ejecuta en codigo determinista y cada resultado conserva trazabilidad de las fuentes.
- Verificacion de politicas y elegibilidad: con hechos y reglas estructuradas, el sistema realiza cierre de reglas (por ejemplo, "verificado implica activo, activo implica elegible") y devuelve la profundidad de derivacion y las referencias de prueba. Resulta util en flujos donde se necesita una explicacion auditable de la conclusion.
- Enrutamiento de ordenes o entidades sobre grafos de relaciones: `follow` resuelve recorridos como cliente-ciudad a partir de aristas dirigidas, util para consultas de trazabilidad en bases de datos relacionales pequenas.
- Clasificacion de operaciones en interfaces de calculo: `predict` sugiere la operacion aritmetica adecuada para una pregunta en ingles, permitiendo construir asistentes de calculo que luego invocan `solve` con la operacion confirmada.
- Procesamiento de preguntas de tipo SVAMP/GSM8K en entornos educativos o de investigacion: el modelo selecciona el operador de problemas aritmeticos de un solo paso, aunque el usuario debe aportar los operandos, ya que predecir el operador no resuelve el problema completo.
- Validacion de reglas en sistemas expertos ligeros: el clasificador de implicacion puntua el soporte de una afirmacion sobre un grafo de prueba, util como capa de revision en motores de reglas donde se requiere marcar conclusiones conflictivas o ambiguas.
- Integracion en navegador para calculadoras o validadores client-side: al copiar `core.js` y `model.json` a un sitio web, el modelo se ejecuta sin backend ni costes de inferencia, adecuado para herramientas de calculo y comprobacion de reglas en el cliente.

## Benchmarks y rendimiento

Los resultados publicados corresponden a subconjuntos filtrados y no son puntuaciones completas de benchmark ni precision de respuesta final.

| Fuente | Entrenamiento | Reservado | Resultado |
|---|---:|---:|---|
| SVAMP | 524 | 205 | 164 operaciones correctas (80,0 %) |
| GSM8K | 260 | 74 | 31 operaciones finales correctas (41,9 %) |
| RuleTaker | 467 | 177 | 153 clasificaciones binarias correctas (86,4 %) |
| Prompts de operaciones originales y variantes | 860 | — | Solo entrenamiento |

Notas: SVAMP usa ecuaciones de un solo operador; GSM8K usa solo el ultimo calculo anotado cuando contiene un operador; el texto pasado al clasificador contiene unicamente el problema; ambas tareas usan un vocabulario de 13 clases que incluye operaciones extra y una clase "other".

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo se ejecuta en CPU. Los pesos son un JSON cuantizado a enteros con escala 100 y el runtime es JavaScript.
- GPU recomendadas: no aplica; no requiere GPU.
- Cabe en cualquier consumer GPU o incluso en CPU sin aceleracion dedicada, al ejecutarse con Node.js 18+ o en navegador.
- Opciones de despliegue: Node.js 18+ (via `require('folio-reasoner')` o `node cli.cjs`), navegador (copiando `core.js` y `model.json`), puente Python (`from folio_reasoner import reason`), o cualquier lenguaje que envie JSON por stdin al CLI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (clasificadores ligeros de razonamiento simbolico con motor determinista en JavaScript).

## Limitaciones y advertencias

- Modelo especializado: no puede generar ensayos, parsear PDFs arbitrarios, inferir numeros ausentes ni actuar como LLM conversacional general.
- El usuario debe aportar los operandos, hechos o grafo; predecir el operador no resuelve un problema de palabras.
- El parser integrado es solo en ingles y tiene cobertura limitada de nombres, plurales, pronombres y relaciones; se recomienda usar hechos y reglas estructurados para resultados fiables.
- Las puntuaciones del selector pueden ser sobreconfiadas fuera del dominio de entrenamiento; la puntuacion de soporte de implicacion no esta calibrada.
- Se debe leer el campo `status` antes de usar `answer`; hechos ausentes producen `unknown` y conflictos bloquean conclusiones.
- La inferencia esta acotada a 12 rondas y 100.000 aplicaciones de reglas.
- La aritmetica usa punto flotante de JavaScript, redondeo y etiquetas de unidad, lo que resulta inadecuado para contabilidad de alto riesgo o algebra dimensional; el llamador debe rechazar entradas invalidas o inesperadas.
- Resultados de benchmark corresponden a subconjuntos filtrados y no representan precision de respuesta final ni puntuaciones completas de benchmark.
- Licencia MIT: permite uso comercial, pero el modelo no incluye pesos de modelos fundacionales y su ambito funcional es reducido.

## Enlaces

- Hugging Face: https://huggingface.co/hishitm/folio-reasoner-v1
- Dataset SVAMP: https://huggingface.co/datasets/ChilleD/SVAMP
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset RuleTaker: https://huggingface.co/datasets/tasksource/ruletaker
