# mradermacher/ailang-gemma-4-12b-GGUF

## Resumen

ailang-gemma-4-12b-GGUF es la version cuantizada en formato GGUF del modelo Sunholo/ailang-gemma-4-12b, un ajuste fino de la familia Gemma 4 de 12 mil millones de parametros orientado a programacion funcional, verificacion formal y flujos de trabajo con agentes. El trabajo de cuantizacion lo firma mradermacher, un autor habitual en el ecosistema GGUF, y se distribuye bajo licencia Apache 2.0. El modelo base incorpora el tag `ailang`, que hace referencia a un lenguaje funcional con soporte de verificación mediante Z3, y el ajuste se ha realizado con LoRA sobre el checkpoint original.

El interés de esta ficha radica en que ofrece un modelo de 11.907.350.576 parametros (unos 11,9 mil millones) listo para ejecutarse en llama.cpp y derivados, con un abanico de cuantizaciones que va desde Q2_K (4,9 GB) hasta Q8_0 (12,8 GB). Eso permite desplegarlo en hardware de consumo, algo imposible con los pesos en precisión completa, que ocupan decenas de gigabytes.

La informacion publicada es deliberadamente escasa: la model card del cuantizador se limita a listar los ficheros generados y a remitir a la documentacion del modelo base. No hay datos de contexto, composicion del dataset de entrenamiento, benchmarks ni idiomas declarados mas alla del ingles. Esta ficha refleja esa limitacion y marca como "no disponible" todo aquello que no consta en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 4; detalles no disponibles) |
| Parametros totales | 11.907.350.576 (11,9 B) |
| Parametros activos | no disponible (no es MoE segun los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en (segun la model card del modelo base) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es Sunholo/ailang-gemma-4-12b, un ajuste fino de la familia Gemma 4 de aproximadamente 12 mil millones de parametros. Segun los tags del repositorio, el ajuste se realizo mediante LoRA sobre el checkpoint original y esta especializado en `code`, `functional-programming`, `formal-verification`, `z3` y `agent`. Esto sugiere un entrenamiento orientado a tareas de programacion funcional y verificacion formal de programas, presumiblemente con asistencia de un solver SMT (Z3) como parte del pipeline de generacion o validacion de datos. No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La innovacion tecnica mas destacable del repositorio que nos ocupa no esta en el modelo, sino en el proceso de cuantizacion: mradermacher publica cuantizaciones estaticas (sin imatrix) generadas con llama.cpp, con la advertencia explicita de que las versiones ponderadas por importancia podrian no estar disponibles. Las cuantizaciones IQ4_XS y Q4_K_M son las recomendadas por tamano y calidad para uso general. El modelo base conserva la arquitectura transformer decoder-only de Gemma 4, aunque la model card no detalla numero de capas, dimensiones ocultas ni atencion (GQA, sliding window, etc.).

## Capacidades

- Generacion de texto y codigo en el dominio de programacion funcional, con especial enfasis en lenguajes con tipos algebraicos y pattern matching.
- Razonamiento orientado a verificacion formal: el tag `z3` sugiere capacidad para producir especificaciones o aserciones verificables con un solver SMT.
- Soporte de flujos de agente (`agent`): el modelo esta etiquetado para uso en pipelines con multiples pasos, aunque no se documenta tool calling explicito.
- Conversacion multi-turno (`conversational` en los tags).
- Capacidades multilingues limitadas al ingles segun la model card; no se declaran otros idiomas.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido (etiquetas think) en la informacion disponible.

## Casos de uso

- Asistente de programacion funcional: el modelo puede generar funciones en lenguajes como Haskell, OCaml o similares, y proponer tipos y firmas coherentes gracias a su ajuste especifico en programacion funcional.
- Generacion de especificaciones formales: util para redactar precondiciones, postcondiciones e invariantes en un lenguaje intermedio verificable con Z3, integrado en un pipeline de CI que rechace parches no verificables.
- Agente de refactorizacion: dentro de un bucle de agente, el modelo puede proponer transformaciones de codigo y comprobar su correccion con un solver antes de aplicar el cambio.
- Tutorizacion de verificacion formal: explicar paso a paso por que una asercion es valida o no, con contexto conversacional multi-turno.
- Prototipado local en portatiles: con la cuantizacion Q4_K_M (7,5 GB) el modelo cabe en GPUs de consumo de 8-12 GB, lo que permite experimentar sin infraestructura cloud.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse en local con llama.cpp, el codigo del cliente no sale de la maquina, algo relevante para auditorias de codigo propietario.
- Generacion de tests basados en propiedades: el modelo puede producir propiedades QuickCheck o Hypothesis a partir de una firma de funcion, aprovechando su sesgo hacia programacion funcional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos mas overhead de contexto): Q2_K ~5 GB, Q3_K_M ~6,5 GB, IQ4_XS ~7 GB, Q4_K_M ~8 GB, Q5_K_M ~9 GB, Q6_K ~10,5 GB, Q8_0 ~13,5 GB.
- GPU recomendadas: RTX 3060 12 GB o RTX 4060 Ti 16 GB para Q4_K_M y Q5_K_M; RTX 4090 24 GB para Q8_0 con contexto amplio; A100 40/80 GB o H100 para despliegues concurrentes con vLLM o TGI (aunque estos ultimos no consumen GGUF de forma nativa).
- Cabe en GPU de consumo: si, desde una RTX 3060 12 GB con Q4_K_M; las cuantizaciones Q2_K y Q3_K_S caben incluso en GPUs de 6-8 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python y servidores compatibles con la API de OpenAI (el repo esta marcado como `endpoints_compatible`). Para vLLM o TGI seria necesario usar el modelo base en safetensors, no estos GGUF.
- Latencia y throughput: no disponibles; dependen del hardware y del backend. Como referencia orientativa, un modelo de 12 B en Q4_K_M sobre una RTX 4090 suele moverse en decenas de tokens por segundo, pero no hay medicion publicada para este modelo concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ailang-gemma-4-12b-GGUF (este) | 11,9 B | no disponible | Apache 2.0 | GGUF | Especializado en programacion funcional y Z3 |
| Gemma 4 12B (base) | ~12 B | no disponible | Gemma license | safetensors, GGUF | Modelo generalista del que deriva |
| Qwen2.5-Coder-14B | 14 B | 128 K (segun su model card) | Apache 2.0 | safetensors, GGUF | Alternativa generalista de codigo, sin sesgo a verificacion formal |
| CodeLlama-13B | 13 B | 16 K | Llama 2 license | safetensors, GGUF | Referencia clasica de codigo, sin soporte de agentes ni Z3 |

La comparativa es aproximada: no hay benchmarks publicados de este modelo que permitan una comparacion cuantitativa con las alternativas. La ventaja diferencial de ailang-gemma-4-12b es su especializacion en programacion funcional y verificacion formal, un nicho que los modelos generalistas de codigo no cubren con la misma profundidad.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al derivar de Gemma 4 hereda los sesgos del modelo base, no evaluados en esta ficha.
- Riesgo de alucinacion: alto en tareas de verificacion formal si el modelo genera aserciones que parecen validas pero no lo son; se recomienda validar siempre con un solver real antes de confiar en la salida.
- Limitaciones de contexto e idioma: solo se declara ingles; el contexto maximo no consta en la informacion disponible y debe consultarse en la model card del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base Gemma 4, que puede imponer condiciones adicionales sobre el uso derivado.
- Caveat de produccion: las cuantizaciones Q2_K y Q3_K_M degradan la calidad de forma notable; para uso serio se recomienda Q4_K_M o superior. Las cuantizaciones ponderadas por imatrix no estan garantizadas.
- El modelo esta pensado para un dominio muy concreto; su rendimiento en tareas generales de codigo (web, sistemas) puede ser inferior al de modelos generalistas del mismo tamano.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/ailang-gemma-4-12b-GGUF
- Modelo base: https://huggingface.co/Sunholo/ailang-gemma-4-12b
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#ailang-gemma-4-12b-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
