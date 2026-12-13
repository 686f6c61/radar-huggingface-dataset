# karwin7664/G4-MeroMero-31B-FITQ-3.25bpw

## Resumen

G4-MeroMero-31B-FITQ-3.25bpw es un checkpoint cuantizado del modelo de texto zerofata/G4-MeroMero-31B, publicado por el usuario karwin7664. La cuantizacion emplea el formato FITQ 1.0 (Fewest-Instruction Trellis Quantization), un esquema de compresion con estructura de trellis que produce archivos deterministas y neutrales respecto al hardware. El resultado ocupa 15,36 GB en disco con una tasa efectiva de 3,25 bits por peso, lo que permite ejecutar un modelo de aproximadamente 32.680 millones de parametros en configuraciones de 24 GiB de VRAM combinando GPU y offload a CPU/RAM.

El modelo base pertenece a la familia G4 (presumiblemente derivada de Gemma, segun la nomenclatura y los tags), con un tamano de 31B parametros y una ventana de contexto objetivo de 128k tokens. Esta version cuantizada esta pensada para despliegue en hardware de consumo o en GPUs de gama profesional con memoria limitada, manteniendo la licencia Apache 2.0 del modelo original.

La relevancia de esta ficha radica en que ilustra el ecosistema emergente de formatos de cuantizacion alternativos a GGUF/AWQ/GPTQ, con enfasis en la portabilidad entre arquitecturas CUDA (Volta, Ampere, Ada, Hopper, Blackwell) y Apple Metal, y en la reproducibilidad mediante verificacion de integridad SHA-256.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base G4, presumiblemente derivado de Gemma); detalles no disponibles |
| Parametros totales | 32.680 millones (aproximado, segun la model card: "32.68B model") |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 128.000 tokens (128k, objetivo de la cuantizacion) |
| Tipos de cuantizacion | FITQ 1.0 (trellis quantization) a 3,25 bpw; KV cache en q8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | .fitq (formato propietario FITQ 1.0, hardware-neutral) |

## Arquitectura y entrenamiento

El checkpoint es una conversion cuantizada del modelo zerofata/G4-MeroMero-31B, del que no se proporcionan detalles de arquitectura interna, datos de entrenamiento, numero de tokens ni procesos de alineacion (RLHF/DPO). La nomenclatura "G4" y el tamano de 31B sugieren una arquitectura transformer densa de la familia Gemma, pero esta informacion no se confirma en la model card disponible.

La innovacion tecnica destacable es el propio formato FITQ 1.0: un esquema de cuantizacion con estructura de trellis que genera checkpoints deterministas y neutrales respecto al hardware. Segun la especificacion, el mismo archivo .fitq se ejecuta sin reconversion en runtimes CUDA sm_70, sm_80, sm_86, sm_89, sm_90, sm_100, sm_120 y Apple Metal. La conversion se realizo en una maquina EPYC2 con 3x Tesla V100 (sm_70) usando el fork publico fitq-Volta, derivado de Morrowmake/fitq. La verificacion de integridad (`fitq verify PASS`) garantiza la reproducibilidad bit a bit mediante SHA-256.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, tag conversational).
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base, aunque no se detallan en la model card.
- Ventana de contexto de 128k tokens, adecuada para documentos largos y conversaciones extensas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (thinking mode, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Procesamiento de documentos largos: con 128k tokens de contexto, el modelo puede resumir o extraer informacion de contratos, informes o articulos extensos en una sola pasada, sin necesidad de chunking.
- Asistente conversacional en hardware de consumo: gracias a los 15,36 GB del checkpoint y al modo de offload GPU+CPU, puede desplegarse en estaciones de trabajo con 24 GiB de VRAM (por ejemplo, RTX 3090/4090) para chatbots locales.
- Generacion de codigo en entornos con recursos limitados: el modelo puede integrarse en asistentes de IDE o pipelines de revision de codigo cuando no se dispone de GPUs de datacenter.
- Prototipado de agentes y automatizacion: util para experimentar con flujos multi-paso y orquestacion de herramientas en un entorno controlado, aunque el soporte de tool calling debe validarse empiricamente.
- Investigacion en cuantizacion: el checkpoint sirve como caso de estudio para evaluar el impacto de FITQ 1.0 a 3,25 bpw frente a otros esquemas (GGUF Q4, AWQ, GPTQ) en tareas de razonamiento y generacion.
- Despliegue en Apple Silicon: al ser hardware-neutral y compatible con Metal, puede ejecutarse en Macs con memoria unificada de 24 GB o superior para tareas de generacion de texto offline.
- Evaluacion de reproducibilidad: la verificacion SHA-256 y el caracter determinista del formato lo hacen adecuado para entornos que requieren auditoria de pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni comparaciones de perplexidad respecto al modelo base.

## Requisitos de hardware

- VRAM estimada: 24 GiB como presupuesto objetivo, con KV cache en q8 (11,25 GiB por tarjeta para 131.072 tokens y 1 usuario).
- El modelo completo (32,68B parametros + KV) no cabe integramente en 24 GiB: la propia model card indica que incluso a 2 bits se necesitarian >= 25,35 GiB por tarjeta, por lo que se requiere modo de offload hibrido GPU+CPU/RAM.
- GPUs recomendadas por compatibilidad de runtime: Volta (V100), Ampere (RTX 30, A100), Ada (RTX 40), Hopper (H100), Blackwell (RTX 50).
- Cabe en GPU de consumo (RTX 3090/4090 de 24 GB) solo con offload a RAM del sistema; se recomienda al menos 32-64 GB de RAM.
- Opciones de despliegue: runtime FITQ (libreria `fitq`, fork fitq-Volta), compatible con CUDA y Apple Metal. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| G4-MeroMero-31B-FITQ-3.25bpw | ~32,68B | 128k | FITQ 1.0 (3,25 bpw) | Apache 2.0 | Hugging Face (0 descargas) |
| zerofata/G4-MeroMero-31B (base) | ~31B | no disponible | pesos completos | Apache 2.0 | Hugging Face |
| Alternativas GGUF/AWQ de tamano similar | no disponible | no disponible | GGUF/AWQ/GPTQ | variable | no disponible |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas. La comparativa se limita a parametros y formato.

## Limitaciones y advertencias

- Modelo con 0 descargas y 0 likes en el momento de la ficha: sin validacion comunitaria ni evidencia empirica de calidad.
- La cuantizacion a 3,25 bpw puede degradar el rendimiento en tareas de razonamiento matematico y codigo complejo respecto al modelo base; no se han publicado evaluaciones que lo confirmen o descarten.
- El modo de offload GPU+CPU/RAM implica latencia mayor y throughput reducido frente a una ejecucion totalmente en GPU.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan mitigaciones especificas.
- Sesgos conocidos: no disponibles (no se documenta la composicion del dataset de entrenamiento).
- Idiomas soportados: no disponibles; se desconoce el rendimiento en castellano.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se heredan los terminos del modelo base; conviene revisar la model card upstream.
- Dependencia de un runtime poco extendido (FITQ) y de un fork no oficial (fitq-Volta), lo que puede limitar el soporte y la mantenibilidad en produccion.
- La fecha de publicacion indicada (2026-12-13) es futura respecto a la mayoria de referencias del ecosistema; verificar la vigencia de los artefactos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/G4-MeroMero-31B-FITQ-3.25bpw
- Modelo base: https://huggingface.co/zerofata/G4-MeroMero-31B
- Especificacion FITQ 1.0: https://github.com/Morrowmake/fitq/blob/main/FORMAT.md
- Repositorio FITQ: https://github.com/Morrowmake/fitq
- Fork Volta de FITQ: https://github.com/wjsghk7664/fitq-Volta
- Archivo de sumas SHA-256: https://huggingface.co/karwin7664/G4-MeroMero-31B-FITQ-3.25bpw/blob/main/SHA256SUMS.txt
