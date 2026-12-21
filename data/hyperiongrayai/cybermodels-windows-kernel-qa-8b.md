# HyperionGrayAI/cybermodels-windows-kernel-qa-8b

## Resumen

HyperionGrayAI/cybermodels-windows-kernel-qa-8b (v0.3) es un adaptador LoRA de tipo PEFT sobre el modelo base Qwen/Qwen3-8B, especializado en preguntas y respuestas tecnicas sobre internals de Windows y desarrollo de drivers del kernel. Lo desarrolla HyperionGrayAI dentro de su familia "Cybermodels", orientada a conocimiento de seguridad defensiva y ingenieria de sistemas. El adaptador se entrena con una tecnica que el autor denomina "GPUless native averaged MeZO + pTPU VNNI", con adaptacion rank-4 dispersa sobre `lm_head` y sin fuga de pasajes entre los splits de entrenamiento y evaluacion.

El modelo cubre temas como DRIVER_OBJECT, IRPs/IOCTLs, trazado ETW, el gestor de memoria y la planificacion de hilos. Se distribuye como adaptador PEFT (`adapter_model.safetensors` y `adapter_config.json`), indice de referencia SQLite FTS5 (`references.sqlite`), fichero de evaluacion (`eval/scores.json`), metadatos de procedencia (`release.json`) y un LoRA GGUF v3 nativo para llama.cpp (`adapter.gguf`).

Es relevante porque demuestra un flujo de ajuste fino de bajo coste (sin GPU dedicada, segun el autor) para nichos tecnicos muy concretos, con evaluacion held-out publicada y soporte de recuperacion FTS5, lo que permite medir la ganancia del adaptador frente al modelo base tanto en modo cerrado como con RAG.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen3-8B (transformer decoder-only) |
| Parametros totales | no disponible (adaptador LoRA; el modelo base Qwen3-8B tiene 8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-8B) |
| Tipos de cuantizacion | no disponible (se distribuye adaptador safetensors y LoRA GGUF v3) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT), GGUF v3 (LoRA para llama.cpp) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 4 con adaptacion dispersa sobre `lm_head`, aplicado sobre Qwen/Qwen3-8B. Segun la model card, el entrenamiento se realizo con "GPUless native averaged MeZO + pTPU VNNI", una combinacion de optimizacion zeroth-order (MeZO) con promediado nativo y aceleracion VNNI sobre pTPU, pensada para ajustar sin GPU dedicada. El autor declara ausencia de fuga de pasajes entre entrenamiento y evaluacion held-out.

El adaptador se acompania de un indice de referencia SQLite FTS5 (`references.sqlite`) que permite recuperacion de pasajes en tiempo de inferencia, y de un LoRA en formato GGUF v3 para su uso con llama.cpp. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto tecnico en ingles sobre internals de Windows y desarrollo de drivers del kernel.
- Respuesta a preguntas sobre DRIVER_OBJECT, IRPs/IOCTLs, trazado ETW, gestor de memoria y planificacion de hilos.
- Integracion con recuperacion FTS5 (RAG) sobre un indice SQLite incluido en el repositorio.
- Uso como adaptador PEFT sobre Qwen3-8B, combinable con el modelo base sin reentrenamiento completo.
- Distribucion en formato GGUF v3 LoRA para despliegue con llama.cpp.
- Enfoque estricto en seguridad defensiva e ingenieria de sistemas, segun el autor.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Asistencia a desarrolladores de drivers: el modelo responde preguntas sobre DRIVER_OBJECT, IRPs e IOCTLs, apoyandose en el indice FTS5 para citar pasajes de referencia y reducir alucinaciones en un dominio de API muy especifico.
- Analisis de trazas ETW: se puede consultar al modelo sobre eventos y proveedores ETW concretos durante tareas de diagnostico o forense defensiva, con recuperacion de documentacion indexada.
- Formacion interna de equipos de seguridad: uso como asistente de Q&A para onboarding en internals de Windows, dado su enfoque declarado en seguridad defensiva.
- Soporte a tareas de hardening: consultas sobre planificacion de hilos y gestor de memoria para revisar configuraciones y comportamiento del sistema.
- Integracion en pipelines de documentacion tecnica: generacion de borradores de notas tecnicas en ingles sobre APIs del kernel, con el adaptador cargado sobre Qwen3-8B via PEFT.
- Despliegue en entornos sin GPU: el autor enfatiza el entrenamiento "GPUless"; el LoRA GGUF v3 permite ejecutar el adaptador con llama.cpp en CPU, util para laboratorios de bajo presupuesto.
- Evaluacion reproducible de RAG: el repositorio incluye `eval/scores.json` y el indice FTS5, lo que facilita reproducir la comparativa base vs. LoRA en condiciones cerradas y con recuperacion.

## Benchmarks y rendimiento

Datos de evaluacion held-out publicados por el autor (sin fuga de pasajes entre train y test):

| Condicion | Tokens | Base Top-1 | LoRA Top-1 | Base NLL | LoRA NLL |
|---|---:|---:|---:|---:|---:|
| Solo pregunta (`test-closed`) | 519 | 62.81% | 63.58% | 2.439 | 2.432 |
| Con recuperacion FTS5 (`test-rag`) | 1211 | 94.80% | 95.05% | 0.491 | 0.414 |

La mejora del adaptador es moderada en Top-1 (menos de 1 punto porcentual en ambas condiciones) y mas apreciable en NLL con recuperacion (0.491 a 0.414). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base Qwen3-8B y de la cuantizacion elegida (el aviso del repositorio indica que no se infiera tamano de pesos ni VRAM a partir del recuento de parametros).
- GPU recomendadas: no disponible. El autor enfatiza un flujo de entrenamiento "GPUless" con pTPU VNNI, pero no detalla requisitos de inferencia.
- Cabe en consumer GPU: no disponible; el adaptador es ligero (LoRA rank-4), pero el modelo base de 8B condiciona el requisito.
- Opciones de despliegue: PEFT sobre Qwen3-8B (libreria `peft`), llama.cpp mediante el LoRA GGUF v3 incluido (`adapter.gguf`), y recuperacion FTS5 con el `references.sqlite` incluido.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HyperionGrayAI/cybermodels-windows-kernel-qa-8b | Adaptador LoRA sobre 8B | no disponible | Q&A de internals de Windows y kernel (defensivo) | apache-2.0 | Hugging Face (PEFT + GGUF LoRA) |
| Qwen/Qwen3-8B (base) | 8B | no disponible en esta ficha | Proposito general, multilingue | no disponible en esta ficha | Hugging Face |
| Otros adaptadores de seguridad defensiva | no disponible | no disponible | no disponible | no disponible | no disponible |

El unico comparable directo documentado es el propio modelo base Qwen/Qwen3-8B, frente al cual el adaptador mejora ligeramente Top-1 y reduce NLL en la evaluacion held-out del autor. No se dispone de datos de otros modelos especializados en internals de Windows para una comparativa cuantitativa.

## Limitaciones y advertencias

- Idioma: el modelo esta declarado solo en ingles (`en`); no hay soporte documentado de castellano.
- Dominio muy restringido: cubre exclusivamente internals de Windows y desarrollo de drivers en el marco de seguridad defensiva; fuera de ese ambito su utilidad no esta evaluada.
- Riesgo de alucinacion: aunque el autor reporta evaluacion held-out y uso de FTS5, no se documentan tasas de alucinacion especificas; en dominios de API del kernel conviene verificar respuestas contra documentacion oficial.
- Ganancia modesta: la mejora del LoRA sobre el modelo base es inferior a 1 punto porcentual en Top-1 en ambas condiciones evaluadas; el grueso del rendimiento proviene del modelo base y de la recuperacion FTS5.
- Restricciones de licencia: el adaptador se publica bajo apache-2.0, pero el uso comercial debe verificar tambien la licencia del modelo base Qwen/Qwen3-8B, no detallada en la informacion disponible.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion independiente.
- El aviso del repositorio advierte de que el recuento de parametros no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.
- No se documentan capacidades de tool calling, agentes ni modo de razonamiento; no asumir su disponibilidad en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HyperionGrayAI/cybermodels-windows-kernel-qa-8b
- Dataset del equipo: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-team
- Dataset de la version v0.3: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-v0.3
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
