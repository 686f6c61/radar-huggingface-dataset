# flintglass/PrismBackend-9B-GGUF

## Resumen

PrismBackend-9B-GGUF es la distribucion cuantizada en formato GGUF (Q4_K_M) del modelo flintglass/PrismBackend-9B, un ajuste fino de Qwen/Qwen3.5-9B (modelo denso de 9B parametros) especializado en desarrollo backend en Python. Lo desarrolla el usuario flintglass y se publica bajo licencia Apache 2.0. Su objetivo es resolver tareas concretas del stack backend moderno: APIs con FastAPI, validacion de esquemas con Pydantic v2, ORM con SQLAlchemy 2.0 y pruebas de mutacion con Pytest.

La relevancia del modelo radica en que su entrenamiento y evaluacion se han filtrado mediante ejecucion real de codigo Python (oraculos de ejecucion con TestClient, validaciones Pydantic, SQLite y pytest), no solo mediante coincidencia textual. Segun la model card, el ajuste eleva la tasa de exito macro en cuatro motores de backend del 16,37 % al 58,38 % respecto al modelo base, con una reduccion del 39 % en tokens consumidos. Esta version GGUF permite ejecutarlo con llama.cpp u Ollama en hardware de consumo.

El modelo tiene 8.953.803.264 parametros, un repositorio de 5,7 GB en cuantizacion Q4_K_M y esta orientado exclusivamente al idioma ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen/Qwen3.5-9B) |
| Parametros totales | 8.953.803.264 |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer denso de aproximadamente 9.000 millones de parametros, y se ajusta de forma supervisada sobre cuatro corpus sinteticos propios: flintglass/PrismFastAPI-Hard-Corpus, flintglass/PrismPydantic-Hard-Corpus, flintglass/PrismSQLAlchemy-Hard-Corpus y flintglass/PrismPytest-Hard-Corpus, todos bajo licencia Apache 2.0. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion principal es el filtrado por ejecucion real: las muestras se seleccionan y evaluan mediante oraculos de ejecucion en Python (TestClient para FastAPI, validaciones estrictas de Pydantic v2, ejecucion SQLite para SQLAlchemy 2.0 y ejecucion de pytest con eliminacion de mutantes). La model card indica que la seleccion de checkpoint se hizo con criterio de validacion en la epoca 1, y que el ajuste no provoca regresiones en ninguno de los cuatro motores evaluados. La cuantizacion Q4_K_M reduce el peso a 5,7 GB para inferencia en CPU o GPU de consumo.

## Capacidades

- Generacion de codigo Python para backend: endpoints FastAPI, modelos Pydantic v2, modelos y consultas SQLAlchemy 2.0 y tests de Pytest.
- Razonamiento sobre especificaciones tecnicas y validacion de esquemas.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos del modelo.
- Capacidades especiales: especializacion verificada por ejecucion en cuatro motores de backend Python; no se mencionan modos de pensamiento, vision ni audio.

## Casos de uso

- Generacion de endpoints FastAPI: el modelo produce rutas, dependencias y manejadores de errores que se validan con TestClient; segun la model card alcanza un 66,50 % de exito en 200 pruebas held-out, frente al 23,50 % del base.
- Definicion de esquemas Pydantic v2 estrictos: util para generar modelos de validacion de entrada y salida con restricciones tipadas; obtiene un 75,00 % en 200 validaciones en vivo.
- Modelado ORM con SQLAlchemy 2.0: genera clases declarativas, relaciones y consultas ejecutables sobre SQLite; alcanza un 61,50 % en 200 pruebas con doble base de datos.
- Generacion de tests de Pytest con pruebas de mutacion: crea suites capaces de matar mutantes; obtiene un 30,50 % en 200 pruebas con tres mutantes.
- Asistente de refactorizacion de codigo backend: al estar ajustado sobre especificaciones y ejecucion real, es adecuado para tareas de reescritura de modulos Python con validacion automatica posterior.
- Integracion en pipelines de CI/CD: la cuantizacion Q4_K_M y el soporte de Ollama permiten desplegarlo en entornos de integracion para revisar o generar codigo backend con bajo coste de infraestructura.
- Prototipado local de servicios REST: ejecutable en portatiles o estaciones de trabajo con GPU de consumo, sin depender de APIs externas.

## Benchmarks y rendimiento

La model card publica resultados de evaluacion en vivo sobre 800 pruebas held-out (200 por motor), comparando el modelo ajustado con el base Qwen/Qwen3.5-9B:

| Motor Python Backend | n | Base (Qwen/Qwen3.5-9B) | PrismBackend-9B | Delta |
|---|---:|---:|---:|---:|
| FastAPI + Pydantic v2 (TestClient, 10 comprobaciones HTTP) | 200 | 23,50 % | 66,50 % | +43,00 pts |
| Pydantic v2 Strict Schemas (12 validaciones en vivo) | 200 | 21,50 % | 75,00 % | +53,50 pts |
| SQLAlchemy 2.0 ORM (SQLite en vivo, doble base de datos) | 200 | 12,50 % | 61,50 % | +49,00 pts |
| Pytest Mutation Testing (pytest en vivo + 3 mutantes) | 200 | 8,00 % | 30,50 % | +22,50 pts |
| Macro de los 4 motores | 800 | 16,37 % | 58,38 % | +42,01 pts |

La model card tambien reporta una reduccion de tokens de 940,1 a 573,9 (+39,0 % de eficiencia) y cero regresiones en los cuatro motores. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,7 GB en Q4_K_M, segun el tamano del repositorio; con overhead de contexto y KV cache, el consumo real sera superior.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, el modelo cabe en GPU de consumo con 8 GB o mas de VRAM.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8 GB de VRAM en cuantizacion Q4_K_M.
- Opciones de despliegue: llama.cpp y Ollama (la model card muestra el comando `ollama run hf.co/flintglass/PrismBackend-9B-GGUF:Q4_K_M`); vLLM y TGI no se mencionan en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento backend Python | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismBackend-9B-GGUF | 8.953.803.264 (denso) | no disponible | Macro 58,38 % en 4 motores (ejecucion en vivo) | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.5-9B (base) | 9B (denso) | no disponible | Macro 16,37 % en la misma evaluacion | no disponible en la informacion | Hugging Face |
| Alternativas de 9B especializadas en backend Python | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: la model card advierte que los benchmarks se basan en especificaciones sinteticas de modulo unico; repositorios de produccion con migraciones asincronas a PostgreSQL o middleware de terceros pueden comportarse de forma distinta.
- Limitaciones de contexto o idioma: el modelo solo declara soporte de ingles; la longitud de contexto no esta documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de la licencia del modelo base Qwen/Qwen3.5-9B, no detalladas en la informacion disponible.
- Caveats de produccion: el rendimiento en Pytest Mutation Testing es bajo (30,50 %), por lo que no es fiable como generador autonomo de suites de pruebas sin revision humana; la evaluacion se realizo sobre datos sinteticos y no sobre codigo real de produccion; el modelo tiene solo 28 descargas y 0 likes, por lo que su validacion comunitaria es practicamente inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/flintglass/PrismBackend-9B-GGUF
- Modelo base sin cuantizar: https://huggingface.co/flintglass/PrismBackend-9B
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset FastAPI: https://huggingface.co/datasets/flintglass/PrismFastAPI-Hard-Corpus
- Dataset Pydantic: https://huggingface.co/datasets/flintglass/PrismPydantic-Hard-Corpus
- Dataset SQLAlchemy: https://huggingface.co/datasets/flintglass/PrismSQLAlchemy-Hard-Corpus
- Dataset Pytest: https://huggingface.co/datasets/flintglass/PrismPytest-Hard-Corpus
