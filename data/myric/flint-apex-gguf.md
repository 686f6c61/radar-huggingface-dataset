# Myric/Flint-APEX-GGUF

## Resumen

Flint-APEX-GGUF es una escalera de cuantizaciones GGUF del modelo Flint, desarrollado por RecursiveSI, publicada por el usuario Myric. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 39.785.287.456 parametros totales, orientado a generacion de texto y, segun los tags del repositorio, a codificacion agentica. Esta ficha cubre el artefacto cuantizado, no los pesos originales en precision completa.

El repositorio ofrece tres niveles de cuantizacion (5, 4 y 3 bits por peso efectivos) generados con llama.cpp e imatrix, con recetas e imatrix incluidas para reproducibilidad. Se publican dos versiones: Flint 1.0 y Flint 1.1 (diciembre de 2026), con arquitectura y mapa de tensores identicos pero pesos post-entrenados distintos. La version 1.1 emplea una imatrix nueva ponderada por codigo, medida sobre el artefacto de 5 bpw de la propia 1.1.

La relevancia practica esta en que permite ejecutar un MoE de casi 40.000 millones de parametros en hardware de consumo o en una sola GPU profesional, con validacion explicita sobre una suite agentica de 42 tareas (OpenCode). La licencia Apache 2.0 facilita el uso comercial, aunque la model card advierte de un coste de inferencia notablemente mayor en la version 1.1 frente a la 1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), segun tags del repositorio |
| Parametros totales | 39.785.287.456 |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (pico observado de 120.829 en la suite de validacion) |
| Tipos de cuantizacion | GGUF a 5 bpw (4,76 efectivos), 4 bpw (3,95 efectivos) y 3 bpw (2,99 efectivos) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con recetas e imatrix incluidas |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de mezcla de expertos (MoE), segun los tags del repositorio. No se dispone de informacion sobre el numero de expertos, la proporcion de parametros activos por token, el volumen de tokens de entrenamiento ni la composicion del dataset. La model card indica que Flint 1.1 mantiene arquitectura y mapa de tensores identicos a Flint 1.0, y que solo cambiaron los pesos post-entrenados, lo que sugiere una fase de post-entrenamiento (posiblemente RLHF o DPO) sin alterar la topologia.

La innovacion tecnica documentada esta en el proceso de cuantizacion: la version 1.1 introduce una imatrix ponderada por codigo (`laguna_calib_codeweighted.txt`, 271 chunks de 512 de contexto) medida sobre el artefacto de 5 bpw de la propia 1.1. El solapamiento top-1% de importancia con la imatrix de 1.0 es de 0,566, por lo que no se reutilizo la matriz anterior. La validacion incluye KLD frente a Q8_0 sobre wiki.test (64x512): a 4 bpw la diferencia entre matrices es marginal (KLD medio 0,7993 frente a 0,7972), mientras que a 3 bpw la matriz nueva mejora (1,3352 frente a 1,3471, con same-top del 62,25% frente al 61,23%). La perplejidad de referencia Q8_0 es 86,96, con 84,93 a 5 bpw y 84,76 a 4 bpw, todas dentro del ruido.

## Capacidades

- Generacion de texto conversacional y de codigo, con orientacion explicita a flujos de codificacion agentica (tag `agentic-coding`).
- Ejecucion de tareas multi-paso en entornos de agente: la suite OpenCode evalua tareas generales, dificiles, de frontera y de nivel 4a.
- Manejo de contexto largo: se observo un pico de 120.829 tokens sobre una ventana maxima de 262.144.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con llama.cpp, lo que facilita el despliegue en servidores de inferencia.
- Capacidad conversacional multi-turno (tag `conversational`).
- Soporte de tool calling: no confirmado explicitamente en la informacion disponible, aunque la evaluacion con arneses agenticos y la mencion a robustez de esquemas de herramientas en 1.1 lo sugieren.
- Capacidades multilingues: no disponible.
- Vision, audio o modo de razonamiento explicito: no disponible.

## Casos de uso

- Codificacion agentica en local: el modelo puede ejecutar tareas de edicion y resolucion de problemas de codigo dentro de un arnes tipo OpenCode, con 42/42 tareas superadas en la version 1.0 a 5 bpw y 25/25 en la suite reducida para 1.1 a 5 y 4 bpw. Adecuado para equipos que quieren un agente de codigo sin depender de APIs externas.
- Despliegue en una sola GPU profesional: el artefacto de 5 bpw ocupa 23 GB y el de 4 bpw 19 GB, lo que permite servirlo en una A100 de 40 GB o en una RTX 4090 de 24 GB con margen para cache KV en contextos moderados.
- Procesamiento de repositorios completos: con 262.144 tokens de contexto, el modelo puede ingerir varios ficheros y mantener coherencia en tareas de refactorizacion o revision de codigo a nivel de modulo.
- Asistente de terminal y automatizacion de CI/CD: al ser compatible con llama.cpp y endpoints, puede integrarse en pipelines que invocan al modelo para generar parches, resumir diffs o validar cambios antes de fusionar.
- Entornos con restricciones de privacidad: al ejecutarse en hardware propio y con licencia Apache 2.0, es apto para procesar codigo propietario sin enviarlo a terceros.
- Experimentacion e investigacion: las recetas e imatrix publicadas permiten reproducir la cuantizacion y estudiar el impacto de distintas matrices de calibracion en un MoE de casi 40.000 millones de parametros.
- Prototipado de agentes con contexto largo: util para validar disenos de agentes que requieren ventanas de mas de 100.000 tokens, dado el pico observado en la suite de validacion.

## Benchmarks y rendimiento

Los unicos datos publicados son los de la suite agentica OpenCode y las metricas de cuantizacion de la model card.

| Metrica | Flint 1.0 5 bpw | Flint 1.1 5 bpw | Flint 1.1 4 bpw | Flint 1.1 3 bpw |
|---|---|---|---|---|
| OpenCode suite completa (42 tareas) | 42/42 | no evaluada en la card | no evaluada en la card | no evaluada en la card |
| OpenCode tareas (25) | no disponible | 25/25 | 25/25 | no disponible |
| Perplejidad (Q8_0 ref. 86,96) | 84,93 | no disponible | 84,76 | no disponible |
| KLD medio vs Q8_0 | no disponible | no disponible | 0,7993 | 1,3352 |
| Tokens de salida (suite 25 tareas) | 30,6k | 78,0k | no disponible | no disponible |
| Tiempo de ejecucion (suite 25 tareas) | 16,2 min | 29,4 min | no disponible | no disponible |

Desglose de la suite completa de Flint 1.0 a 5 bpw: general 25/25, hard 5/5, frontier 9/9, tier4a 3/3. No se han publicado resultados de benchmarks academicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 23 GB para el artefacto de 5 bpw, 19 GB para 4 bpw y 14 GB para 3 bpw, mas la cache KV correspondiente al contexto utilizado (con 262.144 tokens de ventana maxima, la cache puede ser considerable en funcion de la configuracion de atencion).
- GPU recomendadas: A100 40 GB u H100 para contextos largos a 5 bpw; RTX 4090 (24 GB) para 4 bpw o 5 bpw con contexto moderado; GPUs de 16 GB para el nivel de 3 bpw.
- Cabe en GPU de consumo: si, en RTX 4090 a 4 bpw y en GPUs de 16 GB a 3 bpw.
- Despliegue: llama.cpp es el runtime de referencia (los artefactos se generaron con el); tambien compatible con endpoints de inferencia segun el tag del repositorio. vLLM, TGI u Ollama no se mencionan en la informacion disponible.
- Latencia y throughput: la model card reporta 29,4 minutos para 25 tareas con 78,0k tokens de salida en Flint 1.1 5 bpw sobre una GB10, frente a 16,2 minutos y 30,6k tokens en Flint 1.0 5 bpw, es decir, 1,8x mas lento y 2,55x mas verboso en esa suite.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Flint-APEX (5/4/3 bpw) | 39,8B (MoE) | 262.144 | Apache 2.0 | GGUF | 42/42 en OpenCode 1.0; 25/25 en 1.1 |
| Flint 1.0 (base) | 39,8B (MoE) | no disponible | Apache 2.0 | safetensors | Version anterior, menos verbosa en la suite |
| Flint 1.1 (base) | 39,8B (MoE) | no disponible | Apache 2.0 | safetensors | Mejoras en robustez de esquemas de herramientas |

No se dispone de datos de benchmarks ni de especificaciones de modelos de terceros en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa con alternativas de otros autores.

## Limitaciones y advertencias

- La version 1.1 es notablemente mas verbosa y lenta que la 1.0 en la suite evaluada (2,55x mas tokens de salida y 1,8x mas tiempo), lo que incrementa el coste de inferencia en produccion.
- La perplejidad bruta sobre wikitexto es mas alta en 1.1 que en 1.0; la model card lo atribuye a una propiedad del modelo, no a un defecto de cuantizacion, pero implica peor modelado de lenguaje general.
- El nivel de 3 bpw presenta una degradacion medible (KLD medio 1,3352 frente a 0,7993 a 4 bpw); no se recomienda para tareas que requieran fidelidad alta.
- No hay informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos del modelo.
- La evaluacion se limita a una suite agentica propietaria (OpenCode) y a metricas de cuantizacion; no hay resultados en benchmarks academicos estandar, lo que dificulta comparaciones externas.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones de los modelos base (RecursiveSI/flint y flint-v1.1) antes de un despliegue comercial.
- El repositorio tiene un volumen de descargas bajo (504) y cero likes en el momento de la consulta, lo que reduce la validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Myric/Flint-APEX-GGUF
- Modelo base Flint: https://huggingface.co/RecursiveSI/flint
- Modelo base Flint 1.1: https://huggingface.co/RecursiveSI/flint-v1.1
