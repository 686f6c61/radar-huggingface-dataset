# flintglass/PrismBackend-4B

## Resumen

PrismBackend-4B es un adaptador LoRA (PEFT) publicado por el usuario flintglass sobre el modelo base Qwen/Qwen3.5-4B, especializado en el stack backend de Python: FastAPI, Pydantic v2, SQLAlchemy 2.0 y Pytest. No es un modelo completo, sino un adaptador de 0,3 GB que debe cargarse junto al modelo base para su uso. Su objetivo es concentrar en un unico modelo las cuatro tecnologias mas habituales del desarrollo backend en Python, reduciendo la necesidad de cambiar de modelo segun la tarea.

El adaptador se entrenó con cuatro corpus sinteticos propios (PrismFastAPI-Hard-Corpus, PrismPydantic-Hard-Corpus, PrismSQLAlchemy-Hard-Corpus y PrismPytest-Hard-Corpus), todos con licencia Apache-2.0, y se evaluó mediante ejecucion real de codigo Python (oraculos de validacion, SQLite, TestClient y pytest con mutantes). Segun la model card, el macro de cuatro motores pasa del 8,37 % del modelo base al 55,75 % tras el ajuste, sin regresiones en ninguno de los cuatro.

Su relevancia actual es limitada pero concreta: es un ejemplo de especializacion vertical barata (un adaptador de 0,3 GB sobre un modelo de 4B) orientada a un dominio tecnico muy acotado, con evaluacion basada en ejecucion y no en similitud textual. El repo tiene muy pocas descargas (5) y ningun like en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer denso Qwen/Qwen3.5-4B |
| Parametros totales | 4B (modelo base); adaptador de 0,3 GB en disco |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en el adaptador; existe version GGUF en flintglass/PrismBackend-4B-GGUF |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA); GGUF en el repo hermano |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango no especificado montado sobre Qwen/Qwen3.5-4B, un transformer denso de 4.000 millones de parametros. El adaptador se distribuye en formato PEFT con safetensors y se carga en la libreria `peft` de Hugging Face. La model card no detalla hiperparametros de entrenamiento (rango LoRA, alpha, learning rate, numero de epocas o tokens vistos), aunque menciona que la seleccion del checkpoint se hizo con un criterio de validacion ("validation-only checkpoint selection, Ep 1").

El entrenamiento se realizo sobre cuatro corpus sinteticos propios, todos Apache-2.0, filtrados por ejecucion real de codigo Python: comprobaciones con TestClient para FastAPI, validaciones estrictas para Pydantic v2, ejecucion sobre SQLite en dos bases para SQLAlchemy 2.0 y pruebas de mutacion con pytest (tres mutantes por caso). No se menciona uso de RLHF ni DPO. La model card declara explicitamente que el 100 % de los datos son sinteticos y que los resultados pueden no trasladarse a repositorios de produccion con migraciones asincronas de PostgreSQL o middleware de terceros.

## Capacidades

- Generacion de codigo Python para el stack backend: FastAPI con Pydantic v2, esquemas Pydantic v2 estrictos, modelos y consultas SQLAlchemy 2.0 y tests de Pytest.
- Generacion de tests de mutacion: la model card reporta mejora en la tarea de "matar" tres mutantes por caso con pytest.
- Razonamiento sobre especificaciones tecnicas de backend: el entrenamiento se filtro por ejecucion, por lo que el modelo tiende a producir codigo ejecutable en dominios cubiertos.
- Capacidad multilingue limitada al ingles segun la metadata del repo.
- No se documenta soporte de tool calling, function calling ni modo agente.
- No se documenta vision, audio ni modo de razonamiento extendido (etiquetas think).
- La model card no menciona capacidades generales de conversacion, matematicas ni generacion de texto abierto fuera del dominio backend.

## Casos de uso

- Generacion de endpoints FastAPI con validacion Pydantic v2: el modelo produce handlers y esquemas que pasan comprobaciones con `TestClient`, lo que permite usarlo como borrador inicial en un proyecto backend y revisar despues manualmente.
- Creacion de modelos y consultas SQLAlchemy 2.0: util para generar definiciones de tablas, relaciones y consultas ORM sobre SQLite en prototipos o proyectos pequenos, donde la evaluacion del autor muestra un 66,50 % de exito.
- Redaccion de suites de Pytest con enfoque de mutacion: el modelo puede proponer tests que cubran casos limite; su tasa de exito en la tarea de matar mutantes es del 24 %, por lo que conviene usarlo como generador de candidatos y filtrar con ejecucion real.
- Asistencia en refactorizacion de esquemas Pydantic: con un 75,50 % en validaciones estrictas, es el motor mas solido del adaptador y sirve para migrar modelos de datos a Pydantic v2.
- Generacion de codigo en pipelines de CI: al ser un adaptador pequeno sobre un 4B, puede desplegarse en una GPU consumer y usarse para autogenerar tests o esqueletos de API en pull requests, con validacion posterior en el propio CI.
- Formacion y evaluacion de tecnicas de especializacion LoRA: el repo documenta una metodologia reproducible (corpus sinteticos, filtrado por ejecucion, evaluacion con oraculos reales) que resulta util como referencia para investigadores que quieran replicar el enfoque en otros dominios.
- Prototipado local de APIs: combinado con la version GGUF, puede ejecutarse en Ollama o llama.cpp para generar rapidamente esqueletos de servicios FastAPI en un portatil.

## Benchmarks y rendimiento

La model card publica resultados de evaluacion con ejecucion real de Python, comparando el modelo base Qwen/Qwen3.5-4B con el adaptador entrenado. Todas las cifras son del autor y no se han verificado de forma independiente.

| Motor Python backend | n (held-out) | Base Qwen/Qwen3.5-4B | PrismBackend-4B | Delta |
|---|---:|---:|---:|---:|
| FastAPI + Pydantic v2 (TestClient, 10 comprobaciones HTTP) | 200 | 17,50 % | 57,00 % | +39,50 pts |
| Pydantic v2 Strict Schemas (12 validaciones) | 200 | 11,50 % | 75,50 % | +64,00 pts |
| SQLAlchemy 2.0 ORM (SQLite, doble base) | 200 | 1,50 % | 66,50 % | +65,00 pts |
| Pytest Mutation Testing (pytest + 3 mutantes) | 200 | 3,00 % | 24,00 % | +21,00 pts |
| Macro de los cuatro motores | 800 | 8,37 % | 55,75 % | +47,38 pts |

La model card tambien reporta una reduccion de tokens de 934,0 a 575,0 (+38,4 % de eficiencia) y cero regresiones en los cuatro motores. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 8-9 GB en fp16 para el modelo base de 4B mas el adaptador; entre 3 y 5 GB con cuantizacion de 4 bits (estimacion orientativa, no publicada por el autor).
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM para fp16; RTX 3060 12 GB, RTX 4070, RTX 4090, A100 o H100 son suficientes y sobradas para un 4B.
- Cabe en GPU consumer: si, en tarjetas de 8 GB o mas en fp16 y en tarjetas de 6 GB con cuantizacion de 4 bits.
- Opciones de despliegue: `peft` + `transformers` para el adaptador; llama.cpp, Ollama y LM Studio mediante el repo hermano `flintglass/PrismBackend-4B-GGUF`; vLLM y TGI no estan documentados para este adaptador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismBackend-4B (adaptador LoRA) | 4B base + adaptador 0,3 GB | No disponible | Backend Python (FastAPI, Pydantic, SQLAlchemy, Pytest) | Apache-2.0 | Hugging Face (5 descargas) |
| Qwen/Qwen3.5-4B (modelo base) | 4B | No disponible | Proposito general | Apache-2.0 | Hugging Face |
| PrismBackend-4B-GGUF | 4B | No disponible | Misma especializacion, formato GGUF | Apache-2.0 | Hugging Face |
| CodeLlama-7B / Qwen2.5-Coder-7B | 7B | 16K-32K (segun variante) | Codigo general, no especializado en backend Python | Licencias respectivas | Hugging Face |

La comparativa con modelos de codigo general es aproximada: no hay datos publicados de estos modelos sobre los mismos oraculos de ejecucion, por lo que la comparacion de rendimiento no es directa.

## Limitaciones y advertencias

- Entrenamiento y evaluacion 100 % sinteticos: la model card advierte que los repositorios de produccion con migraciones asincronas de PostgreSQL o middleware de terceros pueden comportarse de forma distinta a los benchmarks de modulo unico.
- Rendimiento bajo en Pytest con mutantes (24 %): es el motor mas debil del adaptador y no es fiable como generador autonomo de tests.
- Cobertura limitada al stack FastAPI, Pydantic v2, SQLAlchemy 2.0 y Pytest; fuera de ese dominio el adaptador no aporta nada sobre el modelo base.
- Idioma: solo ingles segun la metadata; no hay evidencia de rendimiento en castellano.
- Riesgo de alucinacion en APIs y firmas de librerias: al ser un modelo de 4B entrenado sobre datos sinteticos, puede inventar metodos o parametros inexistentes; se recomienda validar siempre con ejecucion.
- Licencia Apache-2.0 permisiva para uso comercial, pero el adaptador hereda las condiciones del modelo base Qwen/Qwen3.5-4B, que deben verificarse por separado.
- Repo con muy poca traccion (5 descargas, 0 likes) y sin pipeline declarado en Hugging Face; no hay evidencia de uso en produccion ni mantenimiento continuado.
- El adaptador requiere cargar tambien el modelo base; no es un artefacto autonomo salvo en la version GGUF.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/flintglass/PrismBackend-4B
- Version GGUF: https://huggingface.co/flintglass/PrismBackend-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Corpus FastAPI: https://huggingface.co/datasets/flintglass/PrismFastAPI-Hard-Corpus
- Corpus Pydantic: https://huggingface.co/datasets/flintglass/PrismPydantic-Hard-Corpus
- Corpus SQLAlchemy: https://huggingface.co/datasets/flintglass/PrismSQLAlchemy-Hard-Corpus
- Corpus Pytest: https://huggingface.co/datasets/flintglass/PrismPytest-Hard-Corpus
