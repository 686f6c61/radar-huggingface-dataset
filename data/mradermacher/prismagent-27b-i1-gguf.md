# mradermacher/PrismAgent-27B-i1-GGUF

## Resumen

PrismAgent-27B-i1-GGUF es la version cuantizada en formato GGUF del modelo PrismAgent-27B, desarrollado originalmente por flintglass y cuantizado por mradermacher. Se trata de un modelo de lenguaje de 27.320.697.856 parametros (aproximadamente 27,3 mil millones) disenado especificamente para tareas de agentes, function calling, tool use y generacion de salida estructurada (JSON schema, text-to-SQL). El modelo base esta construido sobre la arquitectura Qwen 3.5, segun la etiqueta "qwen3_5" de la model card, y ha sido afinado mediante RLVR (Reinforcement Learning with Verifiable Rewards) y GRPO (Group Relative Policy Optimization) sobre el dataset flintglass/PrismAgent-RLVR-Dataset.

Este repositorio concreto contiene exclusivamente cuantizaciones GGUF generadas con imatrix (importance matrix), lo que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles. Las cuantizaciones van desde i1-Q2_K (11,3 GB) hasta i1-Q6_K (22,5 GB), cubriendo un rango amplio de compromisos entre calidad y requisitos de memoria. El modelo soporta siete idiomas declarados (ingles, chino, coreano, espanol, frances, aleman y japones) y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial.

La relevancia de este modelo radica en su especializacion: frente a modelos generalistas del mismo tamano, PrismAgent-27B esta optimizado para generar llamadas a funciones correctas, producir JSON valido conforme a esquemas y resolver consultas text-to-SQL, capacidades criticas en pipelines de agentes automatizados. La version GGUF con imatrix de mradermacher hace accesible este perfil de modelo a entornos sin GPUs de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen 3.5 (etiqueta "qwen3_5"), afinado con RLVR/GRPO |
| Parametros totales | 27.320.697.856 (~27,3 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-Q2_K, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (todas con imatrix) |
| Idiomas soportados | en, zh, ko, es, fr, de, ja, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base PrismAgent-27B emplea una arquitectura transformer derivada de Qwen 3.5, segun la etiqueta presente en la model card. El entrenamiento combina un ajuste fino supervisado con tecnicas de aprendizaje por refuerzo verificable: RLVR (Reinforcement Learning with Verifiable Rewards) y GRPO (Group Relative Policy Optimization), aplicadas sobre el dataset flintglass/PrismAgent-RLVR-Dataset. Este enfoque de RL con recompensas verificables es especialmente adecuado para tareas donde la correccion de la salida es comprobable automaticamente, como la validez de un JSON frente a un esquema, la ejecucion correcta de una consulta SQL o el exito de una llamada a funcion.

La model card del repositorio cuantizado no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases adicionales de DPO o RLHF clasico. Tampoco se especifican innovaciones arquitectonicas mas alla de la base Qwen 3.5 ni detalles sobre atencion o decodificacion. Las cuantizaciones de este repositorio se generaron con imatrix (importance matrix), un metodo que pondera la cuantizacion segun la importancia de los pesos para la perplejidad, lo que tipicamente mejora la calidad respecto a cuantizaciones estaticas del mismo tamano.

## Capacidades

- Generacion de texto conversacional multi-turno en siete idiomas declarados (en, zh, ko, es, fr, de, ja).
- Function calling y tool use: generacion de llamadas a funciones con argumentos estructurados.
- Salida estructurada conforme a JSON schema, orientada a integraciones con APIs y validadores.
- Text-to-SQL: traduccion de lenguaje natural a consultas SQL.
- Generacion de codigo, segun la etiqueta "code" de la model card.
- Razonamiento agentico multi-paso, derivado del entrenamiento con RLVR/GRPO.
- Capacidades multilingues declaradas, incluyendo espanol.
- No se declara soporte de vision, audio ni modo de razonamiento extendido (thinking) en la informacion disponible.

## Casos de uso

- Agentes de automatizacion con tool calling: el modelo puede generar llamadas a funciones con argumentos validos para orquestar APIs externas, lo que lo hace adecuado como cerebro de un agente que consulta servicios, bases de datos o sistemas internos.
- Generacion de JSON estructurado en pipelines de datos: util para extraer informacion de texto libre y emitir objetos conformes a un esquema, integrándose en procesos ETL o de enriquecimiento de datos con validacion automatica.
- Text-to-SQL en herramientas de analitica: el modelo traduce preguntas en lenguaje natural a consultas SQL, permitiendo a usuarios no tecnicos interrogar bases de datos relacionales a traves de una interfaz conversacional.
- Asistentes de codigo integrados en IDE: gracias a sus capacidades de generacion de codigo y salida estructurada, puede sugerir fragmentos, completar funciones o generar tests en un entorno de desarrollo.
- Atencion al cliente automatizada multilingue: el soporte declarado de espanol, frances, aleman, chino, coreano y japones permite desplegar un asistente que atienda a usuarios en varios idiomas desde un unico modelo.
- Despliegue en hardware de consumo: las cuantizaciones GGUF con imatrix permiten ejecutar el modelo en estaciones de trabajo con GPU consumer o incluso en CPU, habilitando prototipado local de agentes sin infraestructura de datacenter.
- Automatizacion de flujos con salida verificable: el entrenamiento con RLVR encaja en escenarios donde la correccion de la respuesta se comprueba programaticamente (validacion de esquemas, ejecucion de SQL, tests), reduciendo la necesidad de revision humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: i1-Q2_K ~11,3 GB; i1-IQ3_S ~12,9 GB; i1-Q4_K_M ~17,1 GB; i1-Q5_K_M ~19,7 GB; i1-Q6_K ~22,5 GB. A estas cifras hay que anadir el espacio para el contexto KV cache, que crece con la longitud de contexto configurada.
- GPU recomendadas: para cuantizaciones Q4_K_M o superiores, GPUs con 24 GB de VRAM (RTX 3090, RTX 4090) o superiores (A100 40/80 GB, H100) permiten cargar el modelo completo con margen para contexto. Para cuantizaciones Q2/Q3, GPUs de 12-16 GB pueden ser suficientes con contexto reducido.
- Cabe en GPU consumer: si, en RTX 3090/4090 (24 GB) con cuantizaciones Q4_K_M o Q5_K_M; en GPUs de 16 GB con cuantizaciones Q3 o IQ3; en GPUs de 12 GB con Q2_K o IQ2 (no incluidas en este repo, disponibles en la version estatica).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF. Para el modelo base en safetensors, vLLM o TGI.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| PrismAgent-27B (este) | ~27,3 B | no disponible | Agentes, tool use, JSON schema, text-to-SQL | Apache 2.0 | GGUF (i1) y safetensors |
| Qwen 2.5 32B Instruct | ~32,5 B | 128K (segun version) | Generalista, codigo, multilingue | Apache 2.0 | safetensors, GGUF |
| Gemma 2 27B IT | ~27 B | 8K | Generalista, conversacional | Gemma license | safetensors, GGUF |
| Mistral Small 24B Instruct | ~24 B | 32K (segun version) | Generalista, function calling | Apache 2.0 | safetensors, GGUF |

La comparativa se basa en categorias de tamano similares; no se dispone de datos de rendimiento comparativo para PrismAgent-27B en la informacion proporcionada, por lo que la eleccion frente a alternativas debe validarse con evaluaciones propias en las tareas objetivo.

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks que permitan verificar el rendimiento real frente a las alternativas; la calidad debe validarse empiricamente.
- La longitud de contexto no esta documentada en la informacion disponible, lo que impide planificar cargas de contexto largo con garantias.
- Riesgo de alucinacion inherente a los modelos de lenguaje; en tareas de text-to-SQL o generacion de JSON conviene validar la salida con ejecutores o validadores de esquema antes de usarla en produccion.
- Las cuantizaciones de baja precision (Q2_K, Q3) degradan la calidad respecto al modelo original; para tareas sensibles a la precision (SQL, JSON estricto) se recomienda Q4_K_M o superior.
- Aunque la licencia Apache 2.0 permite uso comercial, el modelo base y el dataset de entrenamiento pueden tener sus propias condiciones; conviene revisar la model card del modelo base flintglass/PrismAgent-27B.
- El soporte multilingue esta declarado pero no cuantificado con benchmarks; el rendimiento en espanol u otros idiomas puede ser inferior al del ingles.
- El repositorio contiene unicamente cuantizaciones GGUF; para usar el modelo con vLLM o TGI es necesario acudir al modelo base en safetensors.
- No se documentan sesgos conocidos especificos en la informacion disponible.

## Enlaces

- Repositorio Hugging Face (cuantizaciones GGUF): https://huggingface.co/mradermacher/PrismAgent-27B-i1-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismAgent-27B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismAgent-RLVR-Dataset
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/PrismAgent-27B-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#PrismAgent-27B-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
