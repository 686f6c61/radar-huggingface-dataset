# flintglass/PrismSQLite-4B

## Resumen

PrismSQLite-4B es un adaptador LoRA PEFT especializado en SQLite 3.40+ entrenado por el usuario flintglass sobre el modelo base Qwen/Qwen3.5-4B. Su proposito es resolver tareas de bases de datos SQLite: generacion de consultas SQL, DDL, DML y scripts con triggers, incluyendo caracteristicas avanzadas como FTS5, JSON1, funciones de ventana, CTE recursivas, tablas STRICT y UPSERT con RETURNING. El modelo se ha afinado sobre el corpus sintetico flintglass/PrismSQLite-Hard-Corpus, con verificacion de ejecucion en bases de datos SQLite 3.40+ reales, tanto visible como oculta adversarial.

La relevancia de esta ficha radica en que el adaptador logra una mejora sustancial frente a su modelo base en tareas de SQLite ejecutadas: pasa de un 24,40% de acierto Pass@1 a un 58,00% en el conjunto hard_test de 500 tareas, con una reduccion del 45,7% en tokens de salida (de 694,6 a 377,4 de media). El repositorio ocupa 0,2 GB y se distribuye como adaptador PEFT en safetensors, con una version GGUF Q4_K_M independiente de 2,55 GB para llama.cpp y Ollama. La licencia es Apache-2.0 tanto para el adaptador como para el corpus de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con adaptador LoRA PEFT sobre Qwen/Qwen3.5-4B |
| Parametros totales | 4B (modelo base Qwen/Qwen3.5-4B); el adaptador LoRA ocupa 0,2 GB en disco |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M disponible en flintglass/PrismSQLite-4B-GGUF (2,55 GB); el adaptador PEFT se distribuye en safetensors sin cuantizar |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adapter_model.safetensors) para el adaptador PEFT; GGUF Q4_K_M para la version independiente |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (PEFT) montado sobre Qwen/Qwen3.5-4B, un transformer decoder-only denso de 4B parametros. No se especifica en la informacion disponible el rango del adaptador, los modulos objetivo ni hiperparametros de entrenamiento. El adaptador se carga con la libreria peft y se fusiona con el modelo base para inferencia local, o se sustituye por la version GGUF Q4_K_M empaquetada de forma independiente.

El entrenamiento se realizo exclusivamente sobre flintglass/PrismSQLite-Hard-Corpus, un corpus sintetico generado con google/gemma-4-26b-a4b-it y verificado mediante ejecucion real en SQLite 3.40+ sobre dos bases de datos: una visible y otra oculta adversarial. Las tareas cubren PRAGMA foreign_keys = ON, FTS5, JSON1, funciones de ventana, CTE recursivas, tablas STRICT, UPSERT ... RETURNING y triggers. La seleccion de checkpoint fue estricta sobre validacion (best_epoch=1). No se indica si se emplearon RLHF o DPO, ni el numero exacto de tokens de entrenamiento.

## Capacidades

- Generacion de SQL y DDL/DML para SQLite 3.40+ con verificacion de ejecucion.
- Soporte de FTS5 (busqueda full-text), JSON1, funciones de ventana y CTE recursivas.
- Generacion de triggers, tablas STRICT y sentencias UPSERT ... RETURNING.
- Razonamiento sobre esquemas de bases de datos y resolución de consultas complejas.
- Salida compacta: reduce los tokens medios de 694,6 a 377,4 frente al modelo base en el conjunto de evaluacion.
- Capacidad de manejar dos bases de datos simultaneas (visible y oculta) en tareas de evaluacion, lo que sugiere robustez frente a esquemas adversarios.
- No se documentan capacidades de tool calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Generacion de consultas SQLite en produccion: el modelo puede convertir preguntas en lenguaje natural o en pseudocodigo en SQL valido ejecutable en SQLite 3.40+, reduciendo la necesidad de iterar a mano con el ORM.
- Migracion de esquemas y generacion de DDL: útil para crear tablas STRICT, constraints, triggers y relaciones con claves foraneas activadas, un escenario comun al evolucionar bases de datos embebidas.
- Implementacion de busqueda full-text en aplicaciones: con soporte especifico de FTS5, el modelo genera indices virtuales y consultas MATCH con ranking, util en apps de notas, catalogos o documentacion local.
- Manipulacion de documentos JSON almacenados: las funciones JSON1 permiten construir UPDATE/INSERT que extraen y transforman campos JSON dentro de columnas SQLite sin salir del motor.
- Automatizacion de pruebas sobre bases de datos: el modelo puede generar scripts de migracion y consultas de verificacion que se ejecutan en CI/CD contra bases SQLite en memoria, aprovechando la verificacion de ejecucion con la que fue entrenado.
- Analisis de datos local en aplicaciones de escritorio o moviles: SQLite es el motor embebido mas extendido, y un modelo de 4B en Q4_K_M (2,55 GB) puede generar consultas analiticas con CTE recursivas y funciones de ventana en entornos sin GPU dedicada.
- Generacion de triggers y auditoria: el modelo conoce la sintaxis de triggers SQLite y puede producir scripts de auditoria o mantenimiento consistentes con el esquema existente.

## Benchmarks y rendimiento

Resultados del conjunto hard_test (n=500, misma configuracion para el modelo base y el afinado):

| Modelo | All-SQLite Pass@1 | Hygiene | Visible Pass | Hidden Pass | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| Qwen3.8-27B | 67,00% | 100,0% | 67,6% | 67,0% | 452,4 |
| PrismSQLite-4B (4B denso) | 58,00% | 100,0% | 58,2% | 58,0% | 377,4 |
| Gemma-4-31B-IT | 57,80% | 100,0% | 58,6% | 57,8% | 568,1 |
| GPT-OSS-120B | 52,20% | 100,0% | 52,4% | 52,2% | 699,3 |
| Qwen3.6-35B-A3B | 51,20% | 100,0% | 51,6% | 51,2% | 612,0 |
| DeepSeek-V3.2 | 48,40% | 100,0% | 49,2% | 48,4% | 642,9 |
| Qwen/Qwen3.5-4B (base identico) | 24,40% | 100,0% | 24,4% | 24,4% | 694,6 |

Cifras clave del afinado frente al base: +33,60 puntos en All-SQLite Pass@1, y una reduccion del 45,7% en tokens medios de salida. No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks generalistas en la informacion disponible; las cifras anteriores son especificas de tareas SQLite ejecutadas.

## Requisitos de hardware

- VRAM estimada: el adaptador LoRA es de 0,2 GB en safetensors; con el modelo base Qwen/Qwen3.5-4B de 4B parametros en bf16 se necesitan aproximadamente 8-9 GB de VRAM, y en FP16 similar. Con cuantizacion GGUF Q4_K_M (2,55 GB) se puede ejecutar en aproximadamente 3-4 GB de VRAM.
- GPU recomendadas: RTX 4090, RTX 3090, A100 o H100 para el modelo base en precision completa; para la version Q4_K_M funciona en GPUs consumer de gama media (RTX 3060 12 GB, RTX 4060 Ti 16 GB) o incluso en CPU con suficiente RAM.
- Cabe en GPU consumer: si, especialmente en la variante GGUF Q4_K_M; el modelo completo en bf16 entra en GPUs consumer con 8 GB o mas de VRAM (con margen ajustado en tarjetas de 8 GB).
- Opciones de despliegue: llama.cpp y Ollama para la version GGUF; vLLM, TGI y transformers con peft para el adaptador PEFT o su version fusionada; tambien es posible fusionar el adaptador con el modelo base mediante merge_and_unload antes de servir.
- Latencia y throughput: no disponibles. Un modelo denso de 4B en Q4_K_M suele ofrecer decenas de tokens por segundo en GPUs consumer y varios tokens por segundo en CPU, pero no hay mediciones publicadas en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Pass@1 SQLite (hard_test) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| PrismSQLite-4B | 4B denso + LoRA | SQLite 3.40+ ejecutado | 58,00% | Apache-2.0 | Adaptador PEFT en HF y GGUF Q4_K_M |
| Qwen/Qwen3.5-4B (base) | 4B denso | Generalista | 24,40% | Apache-2.0 (segun modelo base) | Peso base en HF |
| Qwen3.8-27B | 27B | Generalista cite benchmark | 67,00% | No disponible | No disponible |
| Gemma-4-31B-IT | 31B | Generalista cite benchmark | 57,80% | No disponible | No disponible |
| GPT-OSS-120B | 120B (MoE) | Generalista cite benchmark | 52,20% | No disponible | No disponible |

La comparativa muestra que PrismSQLite-4B supera a modelos generalistas de mucho mayor tamano (GPT-OSS-120B, Qwen3.6-35B-A3B, DeepSeek-V3.2) en la tarea especifica de SQLite, a costa de estar especializado unicamente en dominios SQLite. No dispone de benchmarks generalistas publicados para compararlo fuera de este dominio.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo se ha entrenado exclusivamente con un corpus sintetico generado por google/gemma-4-26b-a4b-it; puede heredar sesgos y patrones del generador, y mostrar un estilo de SQL uniforme que no cubra todos los casos reales.
- Riesgo de alucinacion: aunque las tareas fueron verificadas por ejecucion, el modelo puede generar sintaxis SQLite plausible pero erronea en dialectos no vistos durante el entrenamiento, o inventar funciones inexistentes.
- Contexto e idioma: no se dispone de datos sobre la longitud de contexto ni sobre los idiomas soportados; no hay garantia de buen rendimiento fuera de SQLite/ingles.
- Alcance: los benchmarks se basan en tareas SQLite 3.40+ en memoria sin extensiones C cargables ni adjuntos externos; el rendimiento real con extensiones nativas, bases de datos grandes o restricciones de disco puede diferir.
- Licencia: Apache-2.0 permite uso comercial, pero conviene revisar la licencia del modelo base Qwen/Qwen3.5-4B, que no consta en la informacion disponible.
- Produccion: al ser un adaptador LoRA, requiere cargar el modelo base; si se fusiona, el peso resultante ocupa aproximadamente lo que el modelo base completo. La version GGUF Q4_K_M es la opcion practica para despliegue en llama.cpp/Ollama.
- Numero de descargas y likes cero en la fecha de creacion: el repositorio es muy reciente y no tiene validacion externa de la comunidad; se recomienda probar con datos propios antes de llevarlo a produccion.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/flintglass/PrismSQLite-4B
- Variante GGUF Q4_K_M: https://huggingface.co/flintglass/PrismSQLite-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismSQLite-Hard-Corpus
- Perfil del autor: https://huggingface.co/flintglass
