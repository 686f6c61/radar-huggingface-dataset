# marcuskeenton/inference-api-functional-tests

## Resumen

`marcuskeenton/inference-api-functional-tests` no es un modelo de aprendizaje automatico, sino un repositorio que contiene una suite de tests funcionales en Python (pytest) para verificar el comportamiento de APIs de inferencia que envuelven pipelines de Hugging Face. El autor, marcuskeenton, lo publica como material de referencia para equipos que despliegan endpoints tipo `POST /predict` con FastAPI o Flask y necesitan comprobar que el contrato HTTP se cumple de forma estable.

El repositorio aborda un problema concreto de ingenieria: la mayoria de incidentes en servicios de modelos alojados no provienen de los pesos, sino de la capa que los envuelve (truncamiento silencioso de entradas, cambios de nombre en campos de respuesta, errores 500 en lotes con cadenas vacias). La suite organiza las comprobaciones en cuatro capas: contrato (esquema JSON), reglas de entrada, reglas de salida y casos dorados.

Es relevante para desarrolladores que mantienen servicios de inferencia en produccion, porque ofrece un patron reproducible y ligero (se ejecuta en CPU en menos de un minuto para un clasificador pequeno) que se puede integrar en CI sin dependencias pesadas. No incluye pesos, tokenizador ni pipeline de inferencia: es exclusivamente codigo de test.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo; es una suite de tests en Python) |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | no disponible (los tests y la documentacion estan en ingles) |
| Licencia | MIT |
| Formato de pesos | no disponible (no contiene pesos; incluye codigo Python y un SVG) |

## Arquitectura y entrenamiento

No aplica: el repositorio no contiene un modelo entrenado. Su contenido es una suite de tests funcionales escrita en Python que utiliza `pytest`, `requests` y `jsonschema`. La estructura sigue el patron de testing funcional clasico: se envia una entrada al servicio, se compara la salida real con la esperada y no se depende de la implementacion interna.

La suite se organiza en cuatro capas documentadas en la model card. La capa 1 valida el contrato mediante un esquema JSON que exige `predictions` como array de objetos con `label` (enum `positive`, `negative`, `neutral`) y `score` (numero entre 0 y 1). La capa 2 comprueba reglas de entrada en los limites del contrato (lista vacia, cadena vacia, lote maximo de 32, lote de 33, longitud maxima de 2000 caracteres, 2001 caracteres, tipo incorrecto). La capa 3 verifica propiedades invariantes de la salida (una prediccion por entrada, mismo orden, determinismo entre llamadas identicas). La capa 4 contiene alrededor de diez casos dorados con sentencias inequivocas para detectar errores de cableado como un mapa de etiquetas invertido.

El servicio de ejemplo sobre el que se disenan los tests es un endpoint de analisis de sentimiento con contrato `POST /predict`: peticion `{ "inputs": ["text one", "text two"] }` con 1 a 32 cadenas de 1 a 2000 caracteres, y respuesta `{ "predictions": [ { "label": "positive", "score": 0.97 }, ... ] }`. El autor indica que la estructura se puede trasladar a otros servicios cambiando etiquetas y limites.

## Capacidades

- Validacion de contrato HTTP: comprueba codigo de estado, `content-type` y esquema JSON de la respuesta.
- Pruebas de limites de entrada: lista vacia, cadena vacia, lote maximo, lote por encima del maximo, longitud maxima, longitud por encima del maximo y tipo incorrecto.
- Deteccion de truncamiento silencioso: el caso de 2001 caracteres debe devolver 422, nunca una prediccion truncada.
- Verificacion de reglas de salida: una prediccion por entrada, orden preservado, determinismo entre llamadas identicas y (opcionalmente) suma de puntuaciones igual a 1 con tolerancia.
- Casos dorados: alrededor de diez entradas con polaridad inequivoca para detectar errores de mapeo de etiquetas.
- Integracion en CI: las capas 1 a 3 se ejecutan en cada pull request contra un contenedor construido desde la rama; el autor indica que terminan en menos de un minuto en CPU para un clasificador pequeno.
- No cubre: latencia, throughput, metricas de precision, autenticacion ni rate limiting (el autor lo declara explicitamente como fuera de alcance).

## Casos de uso

- Verificacion de contrato en CI: ejecutar las capas 1 a 3 en cada pull request contra un contenedor construido desde la rama, de modo que cualquier cambio en el esquema de respuesta (por ejemplo, renombrar `label` a `labels`) rompa el build antes de llegar a produccion.
- Deteccion de regresiones por actualizacion de tokenizador: la prueba de longitud maxima y la de longitud por encima del maximo detectan truncamiento silencioso introducido por una actualizacion de la libreria de tokenizacion, un fallo que de otro modo tardaria semanas en identificarse.
- Validacion de manejo de lotes: las pruebas de lote maximo (32) y lote por encima del maximo (33) verifican que el servicio responde con 200 y 32 predicciones o con 422/413 respectivamente, evitando que una cadena vacia en un lote provoque un 500 que afecte a todo el lote.
- Smoke test tras despliegue: los casos dorados permiten comprobar en segundos que el servicio desplegado devuelve etiquetas coherentes, detectando errores de cableado como un mapa de etiquetas invertido que produciria respuestas bien formadas pero incorrectas.
- Plantilla para nuevos servicios de inferencia: la estructura de cuatro capas y el contrato de ejemplo se pueden adaptar a otros endpoints (clasificacion multietiqueta, extraccion de entidades, embeddings) cambiando etiquetas y limites, sin reescribir la logica de test.
- Pruebas de determinismo en clasificacion: la comprobacion de que dos llamadas identicas devuelven la misma respuesta obliga a desactivar el muestreo en tareas de clasificacion, lo que evita tests inestables en capas posteriores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo menciona que las capas 1 a 3 se ejecutan en menos de un minuto en CPU para un clasificador pequeno, sin cifras de latencia ni throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica al repositorio en si; la suite se ejecuta en CPU para un clasificador pequeno segun el autor.
- GPU recomendadas: no aplica; no se requiere GPU para ejecutar los tests.
- Cabe en consumer GPU: no aplica.
- Opciones de despliegue: el servicio bajo prueba se puede servir con FastAPI o Flask (el ejemplo usa `uvicorn app:app --port 8080`); la suite se ejecuta con `pytest -q tests/`.
- Dependencias de ejecucion: `pip install pytest requests jsonschema`.
- Latencia y throughput: no disponibles; el autor excluye explicitamente estas metricas del alcance de la suite.

## Comparativa con modelos similares

No disponible. No es un modelo de aprendizaje automatico, por lo que no hay comparacion directa con modelos de la misma categoria. Como referencia de herramientas de test de APIs se podrian citar frameworks genericos como schemathesis o dredd, pero la informacion proporcionada no incluye comparaciones con ellos.

## Limitaciones y advertencias

- No evalua calidad del modelo: precision, deriva (drift) y sesgo requieren ejecuciones de evaluacion propias, tal como indica el autor.
- No cubre latencia, throughput, autenticacion ni rate limiting; el autor los declara fuera de alcance y los situa en el gateway o en pruebas de carga.
- Los tests estan disenados para un contrato concreto (clasificacion de sentimiento con etiquetas `positive`, `negative`, `neutral`); es necesario adaptar etiquetas y limites a cada servicio.
- Los casos dorados son un smoke test, no una evaluacion: el autor evita frases ambiguas porque su variacion de puntuacion es informacion, no fallo.
- El repositorio no contiene pesos ni pipeline de inferencia; no se puede usar como modelo.
- No se especifican idiomas soportados; la documentacion y los ejemplos estan en ingles.
- La licencia MIT permite uso comercial y modificacion, pero conviene revisar el texto completo de la licencia en el repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el 2026-12-08; no hay evidencia de mantenimiento posterior.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/marcuskeenton/inference-api-functional-tests
- Imagen de las cuatro capas de comprobaciones: https://huggingface.co/marcuskeenton/inference-api-functional-tests/resolve/main/predict-checks.svg
- Articulo de referencia sobre testing funcional citado en la model card: https://keploy.io/blog/community/functional-testing-an-in-depth-overview
