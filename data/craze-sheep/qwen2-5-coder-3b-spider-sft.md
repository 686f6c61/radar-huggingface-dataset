# craze-sheep/Qwen2.5-Coder-3B-Spider-SFT

## Resumen

Qwen2.5-Coder-3B-Spider-SFT es un ajuste fino supervisado (SFT) del modelo Qwen/Qwen2.5-Coder-3B-Instruct, desarrollado por el usuario independiente craze-sheep. Su proposito concreto es la generacion de consultas SQL a partir de lenguaje natural (text-to-SQL), entrenado especificamente sobre el conjunto de datos Spider. El modelo hereda la arquitectura transformer decoder-only de la familia Qwen2.5-Coder, con 3.000 millones de parametros, y se distribuye bajo licencia Apache 2.0.

El modelo resuelve el problema de traducir preguntas en ingles y un esquema de base de datos a una consulta SQL ejecutable, con un enfasis practico en bases de datos SQLite. Es relevante para desarrolladores que necesitan un componente ligero y desplegable en hardware modesto para tareas de generacion de SQL, aunque sus resultados en benchmarks mas dificiles como BIRD muestran limitaciones claras respecto a modelos de mayor tamano.

Se trata de un ajuste LoRA (QLoRA-SFT) con rango 16 y alpha 32, entrenado sobre 3.782 ejemplos del conjunto de entrenamiento de Spider y aproximadamente 1,27 millones de tokens. No se documentan innovaciones arquitectonicas propias; el valor esta en la especializacion del ajuste sobre una tarea concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-Coder-3B-Instruct) |
| Parametros totales | 3.000 millones (aproximado, heredado del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base; no confirmada en la informacion) |
| Tipos de cuantizacion | no disponible (el autor entreno y publica en FP16; no se documentan GGUF ni otras) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato estandar de transformers; no confirmado explicitamente) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-3B-Instruct, un transformer decoder-only de 3.000 millones de parametros de la familia Qwen2.5. Sobre esa base se aplico un ajuste fino supervisado con QLoRA, con rango de LoRA r=16 y alpha=32, en precision FP16 y decodificacion greedy. El conjunto de entrenamiento es el split de entrenamiento de Spider para text-to-SQL, compuesto por 3.782 ejemplos, con un total de 1.265.165 tokens de entrenamiento.

No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineacion adicionales mas alla del SFT. Tampoco se detalla la composicion exacta del dataset mas alla de su procedencia (Spider) ni si se aplicaron tecnicas de aumento de datos o filtrado. La innovacion tecnica es, por tanto, la especializacion del ajuste sobre una tarea y un benchmark concretos, no cambios arquitectonicos.

## Capacidades

- Generacion de consultas SQL a partir de lenguaje natural y un esquema de base de datos (text-to-SQL).
- Orientado a SQL ejecutable en SQLite, segun el ejemplo de uso y el ejecutor empleado en la evaluacion.
- Generacion de texto y codigo heredada del modelo base Qwen2.5-Coder-3B-Instruct.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada para este ajuste concreto (el modelo base podria tenerlo, pero no se confirma aqui).
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma (en).
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Generacion de SQL en asistentes de analitica: el modelo traduce preguntas en ingles y un esquema de tablas a una consulta SQLite ejecutable, util para integrarlo en herramientas de BI o notebooks donde el usuario formula preguntas en lenguaje natural.
- Automatizacion de consultas en pipelines de datos: dado un esquema conocido, puede generar consultas para extraer subconjuntos de datos en tareas ETL o scripts de reporting, con la ventaja de su tamano reducido para ejecucion en entornos con recursos limitados.
- Prototipado rapido de interfaces de consulta: sirve para construir demos de text-to-SQL sobre bases SQLite sin depender de APIs externas, gracias a su licencia Apache 2.0 y su tamano de 3B.
- Educacion y formacion en SQL: el modelo puede generar consultas de ejemplo a partir de descripciones, util en entornos docentes para ilustrar como se traduce una pregunta a SQL.
- Evaluacion de tecnicas de ajuste fino: al ser un ajuste LoRA documentado (r=16, alpha=32) sobre Spider, sirve como referencia reproducible para investigadores que comparan estrategias de SFT en text-to-SQL.
- Componente en sistemas de agentes con tool calling: podria emplearse como submodulo que genera SQL dentro de un agente mayor, aunque la informacion no confirma soporte nativo de function calling en este ajuste.
- Generacion de codigo auxiliar: al heredar capacidades de Qwen2.5-Coder-3B-Instruct, puede usarse para tareas de codigo generales, aunque su especializacion principal es SQL.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---:|
| Spider Dev (1.034 preguntas) | Execution Accuracy | 0,772 |
| Spider Dev (1.034 preguntas) | Exact Match | 0,697 |
| BIRD Dev (1.020 preguntas) | Execution Accuracy | 0,2441 |
| BIRD Holdout (514 preguntas) | Execution Accuracy | 0,1323 |

La evaluacion de BIRD emplea un ejecutor SQLite con timeout de subproceso de 30 segundos por consulta, segun la model card. No se proporcionan comparaciones directas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16, aproximadamente 6 GB solo para pesos (3B parametros x 2 bytes), mas overhead de activaciones y cache KV; en cuantizacion de 8 bits rondaria 3-4 GB y en 4 bits unos 2 GB (estimaciones generales, no confirmadas en la informacion).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para FP16 (por ejemplo RTX 3060/4060 Ti, RTX 4070); A100 o H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 6-8 GB o mas en cuantizaciones bajas, aunque no se documenta soporte GGUF en la informacion.
- Opciones de despliegue: transformers (segun el ejemplo de la model card); vLLM, llama.cpp, Ollama o TGI no se confirman en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-Coder-3B-Spider-SFT | ~3B | no disponible | Text-to-SQL (Spider) | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-3B-Instruct (base) | ~3B | no disponible | Codigo general | Apache 2.0 | Hugging Face |
| Alternativas text-to-SQL de 3B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de resultados comparativos con otros modelos text-to-SQL, por lo que la comparacion cuantitativa no esta disponible.

## Limitaciones y advertencias

- Rendimiento limitado en benchmarks mas complejos: la Execution Accuracy en BIRD Dev (0,2441) y BIRD Holdout (0,1323) es baja, lo que sugiere poca generalizacion fuera de Spider.
- Especializacion estrecha: entrenado solo con Spider (3.782 ejemplos) y orientado a SQLite; puede fallar en dialectos SQL distintos o esquemas muy diferentes.
- Idioma: solo se declara soporte de ingles, lo que limita su uso con preguntas en castellano u otros idiomas.
- Riesgo de alucinacion: como todo modelo generativo, puede producir SQL sintacticamente valido pero semanticamente incorrecto o referenciar columnas inexistentes.
- Sesgos: no se documentan sesgos conocidos, pero al derivar de un modelo base entrenado con datos web, puede heredar sesgos de ese corpus.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen2.5-Coder-3B-Instruct.
- Falta de documentacion: no se detalla el contexto maximo, los formatos de cuantizacion ni el soporte de tool calling en este ajuste concreto.
- Fecha de creacion futura en los metadatos (2026-12-04), lo que puede indicar datos inconsistentes en la ficha de Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/craze-sheep/Qwen2.5-Coder-3B-Spider-SFT
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
- Benchmark Spider: no disponible en la informacion proporcionada
- Benchmark BIRD: no disponible en la informacion proporcionada
- Paper o blog del autor: no disponible
