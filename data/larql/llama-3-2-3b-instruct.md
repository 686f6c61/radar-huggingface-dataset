# larql/llama-3.2-3b-instruct

## Resumen

`larql/llama-3.2-3b-instruct` es un contenedor VINDEX3 del modelo `meta-llama/Llama-3.2-3B-Instruct` de Meta, publicado por el autor larql para su uso con la herramienta LARQL. No se trata de un ajuste fino nuevo: el repositorio reempaqueta los pesos BF16 originales sin modificar y anade una representacion ejecutable e inspeccionable de la estructura del modelo en forma de grafo. El problema que resuelve es el de poder ejecutar e inspeccionar el modelo con LARQL, incluyendo capturas e intervenciones LQL, sin depender de las librerias habituales de inferencia.

El modelo base es un transformer denso de 3.000 millones de parametros de la familia Llama 3.2 instruct, orientado a generacion de texto y conversacion. El contenedor ocupa 6,4 GB en el repositorio, compatible con el peso BF16 de un modelo de 3B. Requiere LARQL v0.7.0 o posterior y funciona en CPU y en Apple Silicon mediante `larql run --metal`, con un error maximo de log-probabilidad de 2,8e-04 en Metal y 3,2e-04 en CPU por encima de 300 tokens.

Es relevante ahora por su enfoque: en lugar de ofrecer otra variante de pesos, expone la estructura interna del modelo como grafo consultable y modificable, una linea de trabajo orientada a interpretabilidad y experimentacion controlada sobre modelos open source.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Llama 3.2 3B instruct); contenedor VINDEX3 con grafo ejecutable e inspeccionable |
| Parametros totales | 3.000 millones (heredados del modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible; el contenedor incluye los pesos BF16 originales sin modificar |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Llama 3.2 Community License (Built with Llama) |
| Formato de pesos | Contenedor VINDEX3 para LARQL; pesos BF16 del modelo base |

## Arquitectura y entrenamiento

El contenedor envuelve los pesos de `meta-llama/Llama-3.2-3B-Instruct`, encodificados desde la revision `0cb88a4f764b7a12671c53f0838cd831a0843b95`. La pieza diferencial es el formato VINDEX3: los pesos BF16 originales se conservan sin modificar y se acompanan de la estructura del modelo como grafo ejecutable e inspeccionable. LARQL puede ejecutar ese grafo en CPU o con aceleracion Metal en Apple Silicon y permite capturas e intervenciones LQL sobre el mismo.

No se han publicado en la informacion disponible detalles sobre datos de entrenamiento, volumen de tokens, composicion del dataset ni etapas de RLHF o DPO; esos datos corresponden al modelo base de Meta y no se documentan en este repositorio. Como innovacion tecnica destacable, el contenedor permite reproducir la inferencia con un error de log-probabilidad medido de 2,8e-04 sobre Metal y 3,2e-04 sobre CPU para secuencias de mas de 300 tokens, asi como editar o inspeccionar componentes internos del modelo sin salir de LARQL.

## Capacidades

- Generacion de texto y conversacion multi-turno con plantilla de chat aplicada automaticamente por `larql run` y `larql chat`.
- Captura e intervenciones LQL sobre las activaciones y la estructura del modelo.
- Ejecucion en CPU y en Apple Silicon con `larql run --metal`.
- Inspeccion del grafo interno del modelo como objeto legible y manipulable.
- Soporte de tool calling, agentes, razonamiento matemático y vision: no disponible en la informacion proporcionada para este contenedor.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento o etiquetas think: no documentado.

## Casos de uso

- Interpretabilidad y analisis mecanistico: uso de las capturas LQL y del grafo ejecutable para estudiar componentes internos del modelo (cabezas de atencion, capas) en entornos academicos o de auditoria.
- Experimentos de edicion de modelos: aplicacion de intervenciones LQL sobre activaciones concretas para medir el efecto en la generacion sin reentrenar pesos.
- Ejecucion local en portatiles Apple Silicon: uso de `larql run --metal` para generar texto con los pesos BF16 del 3B con un error de log-probabilidad acotado documentado.
- Reproduccion y verificacion de cadena de custodia: el repositorio incluye PROVENANCE.md con digests, y su origen en una revision concreta del modelo base permite replicar exactamente el estado de los pesos.
- Prototipado de asistentes conversacionales en CPU: el modelo aplica plantilla de chat de serie y puede usarse como backend para pruebas sin GPU.
- Pruebas de saneamiento y red teaming: al poder interrogar la estructura del modelo, es posible montar experimentos controlados sobre sesgos o comportamiento del base antes de desplegarlo en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de rendimiento proporcionada es el error maximo de log-probabilidad en inferencia sobre secuencias superiores a 300 tokens: 2,8e-04 en Metal y 3,2e-04 en CPU.

## Requisitos de hardware

- VRAM estimada: 6,4 GB de almacenamiento para el contenedor (pesos BF16 de 3B). En CPU no se requiere VRAM; la memoria RAM necesaria no se especifica en la informacion disponible.
- GPU: no se documentan GPU compatibles; la ejecucion soportada es en CPU y con `larql run --metal` en Apple Silicon.
- Consumer GPU: no disponible en la informacion proporcionada.
- Despliegue: LARQL v0.7.0 o posterior, como requisito explicito (`larql run hf://larql/llama-3.2-3b-instruct "..."`), `larql run --metal` y `larql chat`. Otros runners como vLLM, llama.cpp u Ollama no se documentan en el repositorio.
- Latencia y throughput: no disponibles; solo se publica el error de log-probabilidad en Metal y CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| larql/llama-3.2-3b-instruct | 3B | Contenedor VINDEX3 con pesos BF16 | No disponible | Llama 3.2 Community License | Requiere LARQL v0.7.0; grafo ejecutable e inspeccionable con capturas/intervenciones LQL |
| meta-llama/Llama-3.2-3B-Instruct | 3B | Pesos originales de Meta | No disponible | Llama 3.2 Community License | Modelo base sin modificar; librerias habituales de inferencia |
| Otros reempaquetados de Llama 3.2 3B instruct (GGUF, etc.) | 3B | GGUF u otros | No disponible | Llama 3.2 Community License | No disponibles en la informacion proporcionada |

## Limitaciones y advertencias

- Es un reempaquetado: no incluye ajustes adicionales de Meta ni mejoras de calidad sobre el modelo base.
- Requiere LARQL v0.7.0 o posterior; sin esa version el contenedor no es utilizable.
- La ejecucion soportada se limita a CPU y Apple Silicon con Metal; no se documentan integraciones con vLLM, llama.cpp, TGI u Ollama.
- Licencia Llama 3.2 Community License: el uso y redistribucion implican aceptar el acuerdo, la nota de attribucion y la Acceptable Use Policy de Meta.
- El repositorio aparece con 0 descargas y 0 likes y fue creado en diciembre de 2026; no hay evidencia de uso comunitario ni de soporte activo.
- No se detallan idiomas soportados ni longitud de contexto en la informacion del contenedor; deben consultarse en la ficha del modelo base.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion proporcionada; son los heredados del modelo base de Meta.

## Enlaces

- Hugging Face: https://huggingface.co/larql/llama-3.2-3b-instruct
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- VINDEX3: https://vindex3.org
- LARQL: https://github.com/chrishayuk/larql
- Politica de uso aceptable de Meta: USE_POLICY.md (en el repositorio)
- Licencia: LICENSE.txt (en el repositorio)
- Nota de attribucion: NOTICE.txt (en el repositorio)
- Procedencia y digests: PROVENANCE.md (en el repositorio)
