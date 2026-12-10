# marcuskeenton/mock-inference-api-server

## Resumen

`marcuskeenton/mock-inference-api-server` no es un modelo de IA, sino un repositorio que contiene un servidor de API simulado (mock) escrito en FastAPI, de aproximadamente 50 líneas, que imita el comportamiento de un endpoint de inferencia de clasificación de texto. Lo publica el usuario marcuskeenton con el objetivo de permitir que los equipos prueben el código cliente de sus integraciones (reintentos, timeouts, parseo de respuestas, batching) sin llamar a un modelo real, sin gastar tokens y sin depender de arranques en frío de endpoints escalados a cero.

El mock responde a `POST /models/sentiment` con una carga fija y realista de clasificación binaria (POSITIVE/NEGATIVE con scores 0.9731/0.0269) y ofrece modos de fallo activables mediante cadenas especiales en la entrada: `__loading__` devuelve un 503 con `estimated_time`, `__ratelimit__` devuelve un 429 con cabecera `Retry-After`, `__slow__` introduce una latencia de 8 segundos y `__garbage__` devuelve un cuerpo JSON truncado con estado 200. Esto permite ejercitar rutas de error y de recuperación de forma determinista.

Es relevante para desarrolladores que mantienen clientes de APIs de inferencia en pipelines de CI/CD, porque separa las pruebas de contrato del comportamiento del modelo real y elimina la no determinismo de los scores entre versiones. No incluye pesos, arquitectura ni datos de entrenamiento: es infraestructura de pruebas, no un modelo entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo; servidor FastAPI/uvicorn) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio contiene `mock_inference.py`, `fixtures/` y `tests/test_client.py`) |

## Arquitectura y entrenamiento

No aplica en el sentido habitual: el repositorio no contiene un modelo entrenado. La implementación es una aplicación FastAPI servida con uvicorn (`uvicorn mock_inference:app --port 8001`) que expone un endpoint `POST /models/sentiment` y devuelve respuestas predefinidas desde ficheros JSON en `fixtures/`, uno por escenario. No hay datos de entrenamiento, tokens procesados, RLHF ni DPO.

La innovación técnica, en el contexto de ingeniería de pruebas, es el diseño de modos de fallo activados por contenido de la entrada, lo que permite probar reintentos, timeouts y parseo de cuerpos malformados sin cambiar configuración entre tests. El cliente lee la URL desde la variable de entorno `INFERENCE_URL`, de modo que en producción apunta al endpoint real y en tests al mock, sin que ninguna rama del código cliente distinga entre ambos.

## Capacidades

- Servir respuestas de clasificación de sentimiento con formato fijo: `[[{"label": "POSITIVE", "score": 0.9731}, {"label": "NEGATIVE", "score": 0.0269}]]`.
- Simular error 503 con cuerpo `{"error": "Model is currently loading", "estimated_time": 20.0}` al recibir `__loading__`.
- Simular error 429 con cabecera `Retry-After: 2` al recibir `__ratelimit__`.
- Simular latencia de 8 segundos antes de una respuesta normal al recibir `__slow__`.
- Simular cuerpo JSON truncado con estado 200 al recibir `__garbage__`.
- Ejecutar pruebas de cliente con pytest contra `tests/test_client.py`, que cubre reintentos en 503 y 429, timeouts y cuerpos malformados.
- No ofrece generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni capacidades multilingües: es un servidor de pruebas, no un modelo.

## Casos de uso

- Pruebas de contrato en CI/CD: el pipeline arranca el mock con `uvicorn mock_inference:app --port 8001` y ejecuta `pytest tests/` para verificar que el cliente envía el payload correcto y parsea la respuesta esperada, sin consumir cuota ni tokens.
- Validación de lógica de reintentos: enviando entradas con `__loading__` o `__ratelimit__` se comprueba que el cliente respeta `Retry-After` y aplica backoff exponencial ante 503 y 429 de forma determinista.
- Pruebas de timeout: la entrada `__slow__` fuerza 8 segundos de espera, lo que permite verificar que el cliente aborta correctamente cuando su timeout configurado es inferior a esa latencia.
- Robustez ante respuestas corruptas: `__garbage__` devuelve un 200 con JSON truncado, escenario ideal para comprobar que el parser lanza una excepción controlada en lugar de propagar un fallo silencioso.
- Desarrollo local sin conexión: un desarrollador puede levantar el mock en su máquina y trabajar en el cliente de inferencia sin acceso a red, credenciales ni endpoint remoto.
- Pruebas de batching y de payloads: al aceptar `{"inputs": "..."}`, se puede validar que el cliente agrupa correctamente las peticiones y construye el cuerpo JSON esperado antes de enviarlo.
- Extensión a otras tareas: el autor invita a contribuir con fixtures para token classification y summarization, de modo que el mismo patrón sirva para validar clientes de otras tareas de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no reporta latencia, throughput ni métricas de calidad, y al no contener un modelo no procede comparación de rendimiento de inferencia.

## Requisitos de hardware

- VRAM: no aplica; no hay pesos ni inferencia de modelo.
- CPU: suficiente para ejecutar FastAPI y uvicorn; el mock es un proceso ligero de unas 50 líneas.
- GPU: no necesaria.
- Cabe en cualquier máquina de desarrollo, contenedor CI o instancia mínima de cloud.
- Despliegue: `pip install fastapi uvicorn` y `uvicorn mock_inference:app --port 8001`; el cliente consume la URL desde `INFERENCE_URL`.
- Latencia: las respuestas son inmediatas salvo el escenario `__slow__`, que introduce 8 segundos de forma deliberada; no se documentan cifras de throughput.

## Comparativa con modelos similares

No procede una comparativa con modelos de IA, ya que este repositorio no es un modelo. Como alternativas de la misma categoría (herramientas de simulación de APIs para pruebas) podrían citarse soluciones genéricas de mocking de servicios, pero no se dispone de datos en la información proporcionada para establecer una comparación con cifras. Se indica, por tanto, no disponible.

## Limitaciones y advertencias

- No es un modelo: no genera texto ni clasifica contenido real; solo devuelve respuestas fijas.
- El propio autor advierte de que el mock prueba que el cliente maneja las respuestas listadas, pero no que el endpoint real siga devolviendo esa forma; recomienda recapturar una respuesta real cada pocas semanas y compararla con el fixture, además de una llamada nocturna al endpoint real.
- Las respuestas son deterministas por diseño, lo que no refleja la variabilidad real de scores entre versiones del modelo.
- La licencia no está declarada en la información disponible, por lo que el uso comercial y la redistribución quedan sin marco explícito y deben consultarse con el autor.
- Los escenarios de fallo solo cubren 503, 429, latencia y JSON truncado; no cubre otros códigos de error, autenticación ni límites de tamaño de payload.
- Solo implementa el endpoint `/models/sentiment`; otras tareas (token classification, summarization) aún no tienen fixtures.
- No dispone de descargas ni likes, y su fecha de creación y actualización (diciembre de 2026) indica un proyecto muy reciente y sin validación comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/marcuskeenton/mock-inference-api-server
- Explicativo sobre qué es un mock API server y en qué se diferencia de stubs y virtualización de servicios: https://keploy.io/blog/community/mock-server
