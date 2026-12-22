# flintglass/PrismBackend-4B-GGUF

## Resumen

PrismBackend-4B-GGUF es la distribucion cuantizada en formato GGUF (Q4_K_M) de PrismBackend-4B, un modelo denso de 4.205.751.296 parametros desarrollado por flintglass y ajustado a partir de Qwen/Qwen3.5-4B. Se presenta como un especialista de backend Python que cubre de forma unificada cuatro motores: FastAPI con Pydantic v2, esquemas estrictos de Pydantic v2, SQLAlchemy 2.0 (ORM sobre SQLite) y pruebas de mutacion con Pytest.

El modelo resuelve un nicho muy concreto: generar codigo de backend Python que pase validacion por ejecucion real, no solo por coincidencia textual. Para ello se entreno y evaluo con corpus sinteticos filtrados mediante ejecucion en vivo (TestClient, validaciones Pydantic, SQLite y pytest con eliminacion de mutantes), lo que explica las mejoras reportadas frente al modelo base en esas cuatro tareas.

Su relevancia practica radica en que es un build GGUF autonomo, ejecutable con llama.cpp u Ollama, con licencia Apache-2.0 y un tamano de repositorio de 2,7 GB, lo que permite desplegarlo en hardware modesto para tareas acotadas de generacion de codigo backend. No obstante, el propio autor advierte de que los datos son 100 % sinteticos y que los resultados en repositorios de produccion con PostgreSQL asincrono o middleware de terceros pueden diferir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen/Qwen3.5-4B) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); no se detallan otras variantes en la informacion disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama) |
| Modelo base | Qwen/Qwen3.5-4B |
| Tamano del repositorio | 2,7 GB |
| Pipeline | No disponible |
| Descargas | 132 |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer denso de 4B parametros, y se distribuye como un build GGUF fusionado y cuantizado en Q4_K_M. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni el uso de tecnicas como RLHF o DPO; la model card no las detalla.

La innovacion principal es el metodo de ajuste y seleccion de checkpoint: el autor indica que la seleccion se realizo con criterio de validacion por ejecucion (checkpoint selection "validation-only", Ep 1) sobre cuatro corpus sinteticos Apache-2.0 (PrismFastAPI-Hard-Corpus, PrismPydantic-Hard-Corpus, PrismSQLAlchemy-Hard-Corpus y PrismPytest-Hard-Corpus). El filtrado de datos se hizo mediante oraculos de ejecucion real de Python: TestClient para FastAPI, validaciones en vivo de Pydantic v2, ejecucion dual de bases de datos SQLite para SQLAlchemy 2.0 y pytest con eliminacion de tres mutantes. No se mencionan tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de codigo Python para backend, con enfasis en FastAPI, Pydantic v2, SQLAlchemy 2.0 y pruebas con Pytest.
- Generacion de esquemas y validaciones estrictas de Pydantic v2 (12 validaciones en vivo en el benchmark).
- Implementacion de rutas y manejadores FastAPI verificables con TestClient (10 comprobaciones HTTP en vivo).
- Modelado ORM con SQLAlchemy 2.0 sobre SQLite, incluyendo ejecucion dual de bases de datos.
- Generacion de pruebas de mutacion con Pytest capaces de eliminar tres mutantes.
- Capacidad conversacional (tag `conversational` en el Hub).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento extendido (etiquetas think) en la informacion disponible.

## Casos de uso

- Generacion de endpoints FastAPI: el modelo produce manejadores y rutas verificables con TestClient, lo que permite integrarlo en un flujo de generacion de APIs REST donde cada propuesta se valida ejecutando las pruebas HTTP antes de aceptarla.
- Creacion de modelos y esquemas Pydantic v2: util para generar clases de validacion estrictas con tipos, restricciones y serializacion, aprovechando que el modelo fue entrenado con 12 validaciones en vivo por muestra.
- Definicion de modelos y consultas SQLAlchemy 2.0: el modelo puede generar clases ORM, relaciones y consultas sobre SQLite, adecuado para prototipado de capas de persistencia en proyectos pequenos o medianos.
- Generacion de pruebas unitarias y de mutacion con Pytest: el modelo escribe tests capaces de detectar mutantes, lo que sirve para aumentar la cobertura en modulos de backend existentes.
- Asistente de refactorizacion de codigo backend: al estar especializado en el stack FastAPI/Pydantic/SQLAlchemy/Pytest, puede proponer reescrituras de modulos concretos y validarlas ejecutando la suite de pruebas.
- Generacion de codigo en pipelines de CI/CD: el build GGUF se puede invocar desde llama.cpp u Ollama en un paso de integracion que genere o complete codigo y ejecute los oraculos de validacion antes de abrir un pull request.
- Prototipado local sin GPU dedicada: al ser un GGUF Q4_K_M de 2,7 GB, permite generar codigo backend en equipos con recursos limitados, ideal para entornos de desarrollo o formacion.

## Benchmarks y rendimiento

Los resultados publicados en la model card corresponden a una evaluacion unificada con ejecucion real de Python, comparando el modelo base Qwen/Qwen3.5-4B con el modelo entrenado:

| Motor de backend Python | n (held-out) | Base (Qwen/Qwen3.5-4B) | PrismBackend-4B (entrenado) | Delta |
|---|---:|---:|---:|---:|
| FastAPI + Pydantic v2 (TestClient, 10 comprobaciones HTTP en vivo) | 200 | 17,50 % | 57,00 % | +39,50 pts |
| Esquemas estrictos Pydantic v2 (12 validaciones en vivo) | 200 | 11,50 % | 75,50 % | +64,00 pts |
| SQLAlchemy 2.0 ORM (ejecucion dual SQLite en vivo) | 200 | 1,50 % | 66,50 % | +65,00 pts |
| Pytest Mutation Testing (pytest en vivo + eliminacion de 3 mutantes) | 200 | 3,00 % | 24,00 % | +21,00 pts |
| Macro de los 4 motores | 800 | 8,37 % | 55,75 % | +47,38 pts |

Ademas, la model card reporta una mejora de eficiencia de tokens de 934,0 a 575,0 (reduccion del 38,4 %) y cero regresiones en los cuatro motores evaluados. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el build Q4_K_M ocupa aproximadamente 2,7 GB en disco; con overhead de contexto y runtime, se puede ejecutar en GPUs con 4-6 GB de VRAM.
- GPU recomendadas: no se especifican en la informacion disponible; por tamano, cabe en GPUs de consumo como RTX 3060, RTX 4060, RTX 4070 o superiores, y en GPUs de datacenter como A100 o H100 sin necesidad de ellas.
- Cabe en GPU de consumo: si, al ser un modelo de 4B en Q4_K_M.
- Opciones de despliegue: llama.cpp, Ollama (comando documentado: `ollama run hf.co/flintglass/PrismBackend-4B-GGUF:Q4_K_M`), y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismBackend-4B-GGUF | 4,2B denso | No disponible | Macro 55,75 % en 4 motores Python backend (ejecucion real) | Apache-2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.5-4B (base) | 4B denso | No disponible | Macro 8,37 % en los mismos 4 motores | No disponible en esta ficha | Hugging Face |
| Alternativas genericas de 4B para codigo | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparacion con datos en la informacion proporcionada es frente a su modelo base Qwen/Qwen3.5-4B, donde PrismBackend-4B mejora el macro de 8,37 % a 55,75 %. No se dispone de datos de otros modelos comparables de la misma categoria.

## Limitaciones y advertencias

- Datos 100 % sinteticos: el entrenamiento y la evaluacion usan corpus sinteticos Apache-2.0 filtrados por ejecucion; el propio autor advierte de que repositorios de produccion con PostgreSQL asincrono, migraciones o middleware de terceros pueden comportarse de forma distinta a los benchmarks de modulo unico.
- Rendimiento bajo en pruebas de mutacion: el mejor resultado en Pytest Mutation Testing es del 24,00 %, muy por debajo de los otros motores (57-75,5 %), por lo que no es fiable para generar pruebas de mutacion complejas.
- Solo idioma ingles: el modelo esta etiquetado unicamente como `en`; no hay soporte multilingue documentado.
- Longitud de contexto no documentada: no se indica la ventana de contexto, lo que dificulta planificar tareas sobre ficheros grandes.
- Riesgo de alucinacion: como todo modelo generativo de codigo, puede producir APIs, metodos o imports inexistentes; la validacion por ejecucion es imprescindible en produccion.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las obligaciones de atribucion y las condiciones del modelo base Qwen/Qwen3.5-4B, cuyos terminos no se detallan en la informacion disponible.
- Sin datos de sesgos: no se documentan sesgos conocidos en la model card.
- Descargas muy bajas (132) y sin likes: el modelo es reciente y poco validado por la comunidad, lo que reduce la evidencia externa sobre su comportamiento.

## Enlaces

- Hugging Face: https://huggingface.co/flintglass/PrismBackend-4B-GGUF
- Modelo base no cuantizado: https://huggingface.co/flintglass/PrismBackend-4B
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset FastAPI: https://huggingface.co/datasets/flintglass/PrismFastAPI-Hard-Corpus
- Dataset Pydantic: https://huggingface.co/datasets/flintglass/PrismPydantic-Hard-Corpus
- Dataset SQLAlchemy: https://huggingface.co/datasets/flintglass/PrismSQLAlchemy-Hard-Corpus
- Dataset Pytest: https://huggingface.co/datasets/flintglass/PrismPytest-Hard-Corpus
