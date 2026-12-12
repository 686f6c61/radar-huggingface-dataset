# flintglass/Gemma-4-26B-A4B-PrismCite-GGUF

## Resumen

Flintglass Gemma-4-26B-A4B-PrismCite-GGUF es la distribucion en formato GGUF del modelo ajustado `flintglass/Gemma-4-26B-A4B-PrismCite`, un fine-tuning de `google/gemma-4-26b-a4b-it` orientado especificamente a generacion aumentada por recuperacion (RAG) con citacion verificable. Lo desarrolla Flintglass Labs y se publica bajo licencia Apache-2.0, lo que permite uso comercial sin restricciones adicionales. El repositorio contiene cuantizaciones Q4_K_M y Q5_K_M verificadas con llama.cpp, pensadas para despliegue en local o en entornos con GPU de gama media.

El modelo parte de una arquitectura MoE de 26B parametros totales con aproximadamente 4B activos por token (de ahi el sufijo A4B), y el ajuste se ha realizado sobre el corpus `flintglass/PrismCite-Hard-Corpus`, un conjunto de escenarios multi-documento de dominios empresariales. El objetivo declarado es que el modelo responda exclusivamente a partir del contexto recuperado, cite las fuentes con precision, se abstenga cuando la evidencia es insuficiente y resuelva conflictos entre documentos, emitiendo la respuesta en JSON valido.

Su relevancia actual reside en que ataca uno de los fallos mas persistentes de los pipelines RAG en produccion: la citacion fantasma y la respuesta no fundamentada. Segun los datos de la model card, el ajuste eleva el rendimiento compuesto en el benchmark propietario PrismCite-Hard del 54,75% al 98,32% respecto al modelo base sin tocar, con una reduccion del 51,4% en tokens generados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), derivada de Gemma 4 26B-A4B |
| Parametros totales | 25.233.142.046 (25,2B) |
| Parametros activos | ~4B (segun nomenclatura A4B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M (GGUF); pesos BF16 completos en el repo base |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); safetensors BF16 en el modelo base |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Gemma 4 26B-A4B instruct de Google, un transformer con capas de mezcla de expertos en el que solo se activa una fraccion de los parametros por token (del orden de 4B de los 25,2B totales). Esta configuracion reduce el coste computacional de inferencia manteniendo una capacidad de representacion propia de un modelo de mayor tamano. El ajuste se realizo mediante merge de pesos sobre el checkpoint instruct y se evaluo en BF16 antes de generar las cuantizaciones GGUF.

El entrenamiento se llevo a cabo sobre el dataset `flintglass/PrismCite-Hard-Corpus`, compuesto por escenarios RAG multi-documento de dominios empresariales. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO; esa informacion no esta disponible. La innovacion principal no es arquitectonica sino de comportamiento: el ajuste fuerza un formato de salida JSON con citas explicitas, abstencion calibrada ante evidencia insuficiente y resolucion de conflictos entre fuentes. Las evaluaciones se realizaron con decodificacion greedy (temperature=0.0) y thinking desactivado (etiquetas think deshabilitadas).

## Capacidades

- Generacion de texto fundamentada en contexto recuperado, con citas explicitas a los documentos de entrada.
- Modo de abstencion: el modelo declara que no puede responder cuando el contexto no contiene evidencia suficiente.
- Resolucion de conflictos entre documentos: detecta y reporta contradicciones entre fuentes.
- Salida estructurada en JSON valido, apta para consumo programatico en pipelines.
- Generacion de citas con formato verificable (Citation F1 del 99,37% en el benchmark del autor).
- Razonamiento multi-documento sobre contextos largos con varios fragmentos.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Capacidades de vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Asistentes de atencion al cliente sobre base documental: el modelo responde citando los articulos de ayuda recuperados y se abstiene cuando la consulta queda fuera de la documentacion, lo que reduce respuestas inventadas en produccion.
- Busqueda empresarial con respuestas citadas: integrado en un pipeline RAG sobre wikis internas, devuelve JSON con la respuesta y las referencias, permitiendo que la interfaz enlace directamente a la fuente.
- Cumplimiento normativo y auditoria documental: dada su capacidad de resolver conflictos entre documentos (Conflict F1 del 95,56%), es adecuado para detectar contradicciones entre politicas internas o versiones de un mismo reglamento.
- Analisis de contratos y documentacion legal: el modo de abstencion y la citacion estricta encajan en flujos donde una respuesta sin respaldo es peor que ninguna respuesta.
- Generacion de informes tecnicos con trazabilidad: el formato JSON valido (100% en el benchmark) facilita la integracion en sistemas que renderizan informes con notas al pie automaticas.
- Despliegue en local con llama.cpp: las cuantizaciones Q4_K_M y Q5_K_M permiten ejecutar el modelo en estaciones de trabajo sin infraestructura de GPU dedicada, manteniendo el comportamiento de citacion del modelo completo.
- Evaluacion y monitorizacion de pipelines RAG: el modelo puede actuar como juez o generador de referencia en pruebas de regresion de calidad de recuperacion, dado su comportamiento determinista con decodificacion greedy.

## Benchmarks y rendimiento

Resultados del autor sobre 600 escenarios PrismCite-Hard (5 dominios empresariales no vistos), decodificacion greedy, thinking desactivado. Medidos en BF16 sin cuantizar:

| Modelo | Composite | Citation F1 | Abstain Acc | Conflict F1 | Phantom Cite | Answerable Acc | Valid JSON | Avg Tokens |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| google/gemma-4-26b-a4b-it (base) | 54,75% | 62,11% | 95,24% | 0,00% | 38,33% | 63,50% | 65,00% | 271,4 |
| flintglass/Gemma-4-26B-A4B-PrismCite | 98,32% | 99,37% | 100,00% | 95,56% | 1,67% | 100,00% | 100,00% | 131,8 |
| Delta vs base | +43,57 pts | +37,26 pts | +4,76 pts | +95,56 pts | -36,66 pts | +36,50 pts | +35,00 pts | -139,6 (-51,4%) |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras anteriores proceden de un benchmark propietario del autor y deben interpretarse con cautela.

## Requisitos de hardware

- VRAM estimada para Q4_K_M: aproximadamente 15-17 GB, suficiente para una RTX 4090 (24 GB) o una RTX 4080 Super (16 GB) con contexto moderado.
- VRAM estimada para Q5_K_M: aproximadamente 18-20 GB, requiere GPU de 24 GB o descarga parcial a RAM.
- Pesos BF16 completos: en torno a 50 GB, requieren A100 80 GB, H100 o configuracion multi-GPU.
- Cabe en GPU de consumo: si, en RTX 4090 y, con margen ajustado, en RTX 4080 Super; tambien en configuraciones CPU+GPU con llama.cpp.
- Opciones de despliegue: llama.cpp (verificado por el autor con llama-cli), Ollama, LM Studio y cualquier runtime compatible con GGUF. Para BF16, vLLM o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada. El modelo base es MoE con ~4B activos, lo que en la practica reduce el coste por token frente a un denso de 25B.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Flintglass Gemma-4-26B-A4B-PrismCite | 25,2B (MoE, ~4B activos) | no disponible | RAG con citacion y abstencion | Apache-2.0 | GGUF y BF16 en HF |
| google/gemma-4-26b-a4b-it (base) | 25,2B (MoE, ~4B activos) | no disponible | Instruct generalista | Gemma license | HF |
| Alternativas especializadas en citacion RAG | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks estandar ni de modelos comparables de la misma categoria en la informacion proporcionada, por lo que la comparativa se limita al modelo base del que deriva.

## Limitaciones y advertencias

- Solo soporta ingles; no se ha validado su comportamiento en castellano ni en otros idiomas.
- Las metricas proceden de un benchmark propietario del autor (PrismCite-Hard) con escenarios posiblemente proximos al dataset de entrenamiento; no hay validacion independiente.
- Riesgo de sobreajuste al formato JSON y al estilo de citacion del corpus de entrenamiento, con posible degradacion en dominios muy alejados.
- El rendimiento en tareas generales (codigo, matematicas, conversacion abierta) no se ha evaluado y puede haberse visto afectado por el ajuste.
- Riesgo de alucinacion persiste fuera del modo RAG: el ajuste esta orientado a generacion fundamentada, no elimina el problema en uso libre.
- La cuantizacion Q4_K_M solo paso una prueba de humo con llama-cli; no hay evaluacion cuantitativa del impacto de la cuantizacion en las metricas.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Gemma de Google si se redistribuye.
- No hay informacion sobre sesgos, datos de entrenamiento detallados ni evaluaciones de seguridad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismCite-GGUF
- Modelo base ajustado (BF16): https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismCite
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismCite-Hard-Corpus
- Modelo original de Google: https://huggingface.co/google/gemma-4-26b-a4b-it
