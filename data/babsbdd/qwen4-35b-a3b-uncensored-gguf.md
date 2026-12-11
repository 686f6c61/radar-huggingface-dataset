# babsbdd/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF es una cuantizacion en formato GGUF del modelo Qwen4-35B-A3B-Uncensored, publicada por el usuario babsbdd. Se trata de una version "uncensored" (con los mecanismos de rechazo relajados o eliminados) del modelo Qwen4-35B-A3B, un transformer de tipo Mixture of Experts (MoE) desarrollado originalmente por el equipo Qwen de Alibaba. El modelo base de esta cuantizacion es kitaniai/Qwen4-35B-A3B-Uncensored, y este repositorio contiene el archivo Q4_K_M de 36,08 GB listo para usarse con llama.cpp.

La relevancia de esta ficha radica en que ofrece una via para ejecutar localmente un modelo MoE de gran tamano con un presupuesto de memoria contenido, gracias a la cuantizacion Q4_K_M. El modelo conserva la arquitectura MoE del original (35B de parametros nominales con aproximadamente 3B activos por token), lo que permite un throughput alto en hardware de consumo. La cuantizacion ha sido validada por el autor cargandola en una build concreta de llama.cpp y generando texto coherente.

No obstante, la informacion disponible es muy limitada: no se publican datos de benchmarks, no se detalla la composicion del dataset de entrenamiento, no se especifican los idiomas soportados y la model card se centra casi exclusivamente en instrucciones de ejecucion y en una validacion cualitativa del proceso de cuantizacion. Todo lo que no consta en la informacion proporcionada se indica explicitamente como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) |
| Parametros totales | 56.376.690.560 (56,4B segun safetensors); 35B nominales segun el nombre del modelo |
| Parametros activos | Aproximadamente 3B (segun el sufijo A3B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado en este repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada de Qwen/Qwen4-35B-A3B) |
| Formato de pesos | GGUF (llama.cpp); el repo companion ofrece pesos Transformers |

Nota: existe una discrepancia entre el nombre comercial (35B) y el recuento real de parametros en safetensors (56,4B). Esta discrepancia es habitual en modelos MoE, donde el nombre puede referirse a una denominacion comercial o a una variante distinta del checkpoint. Se recomienda verificar el config.json del modelo base antes de dimensionar el hardware.

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna mas alla de que se trata de un modelo Qwen4 con estructura MoE (el sufijo A3B indica aproximadamente 3B de parametros activos por token sobre un total nominal de 35B). No se especifica el numero de expertos, la estrategia de routing, el tipo de atencion (full, sliding window o lineal) ni si incorpora innovaciones como decodificacion especulativa o atencion lineal.

Tampoco se dispone de datos sobre el entrenamiento: no se indica el numero de tokens, la composicion del dataset, ni si se aplicaron fases de RLHF, DPO u otras tecnicas de alineacion. La model card unicamente menciona que el modelo base fue editado para reducir los rechazos (version "uncensored") y que esta cuantizacion GGUF fue validada cargandola en una build concreta de llama.cpp, generando texto coherente y superando cuatro comprobaciones estrictas. En la validacion con 48 prompts reservados y thinking desactivado, el checkpoint original de Transformers coincidio con palabras clave de rechazo en 47 prompts, el checkpoint editado en 27 y este GGUF en 28, lo que sugiere que la edicion del modelo base reduce sustancialmente los rechazos y que la cuantizacion preserva ese comportamiento.

## Capacidades

- Generacion de texto conversacional multi-turno, segun la etiqueta "conversational" del repositorio.
- Razonamiento y generacion de codigo: el modelo devolvio JSON valido dentro de un bloque de codigo en las pruebas de validacion del autor.
- Soporte de modo de razonamiento (thinking): la model card menciona la opcion `--reasoning off` en llama.cpp, lo que implica que el modelo base incorpora etiquetas think y un modo de razonamiento activable.
- Generacion de dialogo ficticio: la validacion reporta que fallo el formato solicitado de cuatro lineas en una prueba de dialogo ficticio, por lo que el cumplimiento estricto de formatos no esta garantizado.
- Capacidades multilingues: no disponible.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Generacion de texto local en estaciones de trabajo: el archivo Q4_K_M de 36,08 GB puede cargarse con llama.cpp usando `-ngl all`, lo que permite ejecutar el modelo en una unica GPU de 48 GB o en configuraciones con offload parcial a CPU, sin depender de servicios en la nube.
- Prototipado de aplicaciones conversacionales: al estar etiquetado como "conversational" y ser compatible con endpoints, puede usarse como backend de un chatbot multi-turno durante el desarrollo, aunque la longitud de contexto no esta documentada y debe medirse empiricamente.
- Generacion de codigo y estructuras JSON: la validacion confirma que produce JSON valido dentro de bloques de codigo, lo que lo hace util para tareas de extraccion de datos estructurados y generacion de configuraciones en pipelines internos.
- Investigacion sobre alineacion y rechazos: la version uncensored y los datos de validacion (47 vs. 27 vs. 28 coincidencias con palabras clave de rechazo) lo convierten en un objeto de estudio para analizar como la edicion de pesos y la cuantizacion afectan a los comportamientos de negativa.
- Experimentacion con modelos MoE en hardware de consumo: con aproximadamente 3B de parametros activos, el throughput por token es bajo en computo, lo que permite iterar rapidamente en una RTX 4090 o similar con offload parcial, siempre que se acepte la latencia de memoria.
- Despliegue en entornos sin conectividad: al ser un GGUF autonomo, puede distribuirse en entornos air-gapped para generacion de texto y resumen de documentos internos, sujeto a la licencia Apache 2.0.
- Fine-tuning o destilacion sobre el modelo base: el repo companion con pesos Transformers permite partir del checkpoint editado para ajustes posteriores, aunque esta cuantizacion GGUF no es apta para entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica evaluacion reportada es cualitativa: carga correcta del archivo Q4_K_M de 36,08 GB en llama.cpp, generacion de texto coherente, JSON valido en bloque de codigo y fallo en el formato de cuatro lineas para dialogo ficticio. La comparacion de rechazos (47/48 en el original, 27/48 en el editado, 28/48 en este GGUF) es una metrica proxy, no un benchmark de capacidad.

## Requisitos de hardware

- VRAM estimada: el archivo Q4_K_M ocupa 36,08 GB, por lo que se necesitan al menos 36-38 GB de VRAM para cargarlo completamente en GPU con llama.cpp (`-ngl all`). Con offload parcial a CPU, el requisito de VRAM baja a costa de latencia.
- GPU recomendadas: A100 80 GB, H100 80 GB, RTX A6000 48 GB, L40S 48 GB o RTX 6000 Ada 48 GB para carga completa. En GPUs de 24 GB (RTX 4090, RTX 3090) es necesario dividir capas entre GPU y CPU.
- Cabe en consumer GPU: no de forma completa en GPUs de 24 GB; si con offload parcial. En GPUs de 48 GB cabe holgadamente.
- Opciones de despliegue: llama.cpp (libreria declarada), con `llama-cli` y `llama-server`; el repo es compatible con endpoints OpenAI. No se mencionan vLLM, TGI ni Ollama en la informacion disponible, aunque al ser GGUF podria convertirse a Ollama.
- Latencia y throughput: no disponibles. Al tratarse de un MoE con aproximadamente 3B activos, se espera un throughput por token superior al de un denso de 35B, pero el cuello de botella sera el ancho de banda de memoria al cargar los expertos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-GGUF (este) | 56,4B totales / ~3B activos | no disponible | Apache 2.0 | GGUF Q4_K_M | Hugging Face, 0 descargas |
| kitaniai/Qwen4-35B-A3B-Uncensored | no disponible | no disponible | Apache 2.0 | Transformers (safetensors) | Hugging Face (repo companion) |
| Qwen/Qwen4-35B-A3B | no disponible | no disponible | Apache 2.0 | Transformers | Hugging Face (modelo base original) |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la informacion proporcionada, por lo que la comparacion se limita a parametros, licencia y formato. No se han identificado alternativas de otros fabricantes con datos verificables en esta busqueda.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay datos de MMLU, HumanEval, GSM8K ni de ninguna otra evaluacion estandar, por lo que el rendimiento real en tareas concretas es desconocido y debe medirse antes de usarlo en produccion.
- Modelo "uncensored": la edicion del modelo base reduce los rechazos (de 47/48 a 27-28/48 en la prueba proxy), lo que implica un mayor riesgo de generar contenido inapropiado, ofensivo o danino. No es adecuado para aplicaciones de cara al publico sin filtros adicionales.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser un modelo de lenguaje generativo, el riesgo existe y no hay datos que lo cuantifiquen.
- Longitud de contexto desconocida: no se especifica la ventana de contexto, lo que impide planificar casos de uso con documentos largos o conversaciones extensas.
- Idiomas no especificados: no se confirma el soporte de castellano ni de otros idiomas; debe validarse empiricamente.
- Formato estricto no garantizado: la validacion reporta fallo en el formato de cuatro lineas para dialogo ficticio, lo que sugiere que el seguimiento de instrucciones de formato puede ser irregular.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias y la responsabilidad sobre el contenido generado recae en el usuario. La licencia se hereda del modelo base Qwen, por lo que conviene revisar los terminos originales de Qwen.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el mismo dia (2026-12-11), lo que indica que no ha sido validado por la comunidad.
- Requiere una build de llama.cpp con soporte para Qwen4: la model card referencia un commit concreto (59b7165), por lo que versiones antiguas pueden no cargar el modelo.
- Discrepancia de parametros: el nombre indica 35B pero safetensors reporta 56,4B; conviene verificar el checkpoint antes de dimensionar infraestructura.

## Enlaces

- Repositorio Hugging Face de esta cuantizacion: https://huggingface.co/babsbdd/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base de la cuantizacion: https://huggingface.co/kitaniai/Qwen4-35B-A3B-Uncensored
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pagina del modelo en Kitani: https://kitani.ai/models/qwen/qwen4-35b-a3b-uncensored
- Kitani (plataforma): https://kitani.ai/
- Discord de Kitani: https://discord.gg/kitani
- X de Kitani: https://x.com/kitaniai
- llama.cpp (commit referenciado): https://github.com/ggml-org/llama.cpp/commit/59b716523f1ba73be12a9f0f51eb4c072b7fa523
