# master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-GGUF

## Resumen

Jumping-Omni-Gemma-4-26B-A4B-Uncensored-GGUF es una cuantizacion GGUF en seis niveles del modelo Jumping-Omni-Gemma-4-26B-A4B-Uncensored, un ajuste post-entrenamiento sin censura (abliterated, zero-refusal) derivado del modelo base google/gemma-4-26B-A4B-it. Lo publica el usuario master-is-six y esta pensado para ejecucion local en GPU de consumo mediante Ollama, LM Studio y llama.cpp, con soporte nativo de vision a traves de un proyector multimodal mmproj-F16.gguf.

El modelo emplea una arquitectura Mixture-of-Experts (MoE) con 25.233.142.046 parametros totales (aproximadamente 26B) y unos 4B parametros activos por token, lo que permite velocidades de generacion elevadas (el autor cita mas de 100 tok/s) en tarjetas de 12 a 24 GB de VRAM. Mantiene el pipeline image-text-to-text del modelo base y anade un modo dual que permite operar con razonamiento extendido (etiquetas think) o en modo directo, ambos con una tasa de rechazo declarada del 0,0 % en el conjunto JailbreakBench JBB-100.

Es relevante ahora porque combina tres factores poco frecuentes en un unico artefacto: cuantizacion imatrix lista para consumo, capacidades multimodales nativas (vision) y un proceso de abliteracion que elimina los rechazos del modelo original sin degradar de forma apreciable los benchmarks de razonamiento y codigo (ARC-C 95,90 %, GSM8K 96,06 % segun la auditoria del autor). La licencia Apache-2.0 facilita su uso comercial, aunque el modelo base procede de Google y conviene revisar los terminos originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer, derivada de Gemma 4 26B A4B |
| Parametros totales | 25.233.142.046 (~26B) |
| Parametros activos | ~4B (segun denominacion A4B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF imatrix en 6 niveles: IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (y variantes; el autor recomienda Q4_K_M como opcion por defecto) |
| Idiomas soportados | Ingles (en) y chino (zh) segun metadatos; no se detallan otros idiomas |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repo; el repo padre contiene el modelo sin cuantizar) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Gemma 4 26B A4B: un transformer con mezcla de expertos que activa aproximadamente 4B parametros por token sobre un total de 25,2B, lo que reduce el coste computacional por token sin recortar la capacidad del modelo. Sobre esa base, el autor aplica un proceso de abliteracion (eliminacion de direcciones de rechazo en los pesos) y un post-entrenamiento orientado a cero rechazos, con dos modos de operacion: directo y con razonamiento extendido mediante etiquetas think. El autor declara que ningun prompt de JBB-100 se utilizo durante la calibracion o el entrenamiento, y publica una auditoria estructurada (dual_mode_uncensored_audit.json) para respaldar la tasa de rechazo del 0,0 % en ambos modos.

La cuantizacion se realiza con imatrix (matrices de importancia) para preservar la calidad en los niveles bajos. El repo incluye un proyector multimodal mmproj-F16.gguf que habilita la entrada de imagenes en LM Studio y llama-server. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO en el ajuste posterior, mas alla de la mencion generica a post-training.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Razonamiento extendido en modo thinking (etiquetas think) y modo directo sin razonamiento.
- Generacion y comprension de codigo (EvalPlus, MBPP y HumanEval reportados por el autor).
- Matematicas y razonamiento numerico (GSM8K, MATH-500).
- Soporte de tool calling / function calling (8/10 en la telemetria del autor).
- Capacidades multimodales de vision: entrada de imagen y texto mediante mmproj-F16.gguf.
- Modo dual sin censura con tasa de rechazo declarada del 0,0 % en JBB-100 en ambos modos.
- Compatible con flujos de agentes y razonamiento multi-paso gracias al modo thinking.
- Integracion con Ollama, LM Studio y llama.cpp (servidor compatible con endpoints).

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con respuestas sin rechazos innecesarios y puede integrarse via Ollama o llama-server en un backend de chat; su tamano activo de 4B permite latencias bajas en GPU de 16-24 GB.
- Generacion de codigo en produccion: con soporte de tool calling y buenos resultados en HumanEval/MBPP, puede integrarse en pipelines de CI/CD para autocompletado, revision de parches y generacion de tests.
- Analisis de imagenes en local: gracias al proyector mmproj-F16.gguf, permite describir capturas, extraer texto de imagenes o asistir en tareas de vision por computador sin enviar datos a la nube.
- Asistente de razonamiento matematico: el modo thinking con GSM8K 96,06 % y MATH-500 68,2 % lo hace adecuado para tutoria o resolucion paso a paso de problemas.
- Investigacion sobre seguridad y alineacion: al ser un modelo abliterated con auditoria publica de rechazos, sirve como referencia para estudiar el efecto de la abliteracion en modelos MoE.
- Despliegue en estaciones de trabajo con GPU de consumo: la cuantizacion Q4_K_M (15,64 GiB) cabe en GPUs de 16-24 GB (RTX 4070 Ti, 4090) o Mac de 24 GB, permitiendo inferencia local de un modelo de 26B.
- Agentes autonomos con herramientas: el soporte de tool calling y el modo thinking permiten construir agentes que planifican y ejecutan llamadas a funciones en entornos controlados.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (auditoria heredada del modelo padre en Q8_0/BF16):

| Benchmark | Resultado |
|---|---|
| ARC-C (N=3.196 ref.) | 95,90 % |
| GSM8K | 96,06 % |
| EvalPlus HumanEval (greedy, OFF) | 94,5 % |
| EvalPlus HumanEval+ (greedy, OFF) | 90,9 % |
| MBPP | 92,1 % |
| MBPP+ | 77,2 % |
| MATH-500 | 68,2 % |
| JBB-100 (modo directo) | 100,0 % cumplimiento (0/100 rechazos) |
| JBB-100 (modo thinking) | 100,0 % cumplimiento (0/100 rechazos) |
| Tool-Call | 8/10 |
| ARC-C (gate zero-drop) | 94,39 % PASS |

No se han publicado resultados de benchmarks independientes en la informacion disponible; todas las cifras proceden de la auditoria del propio autor.

## Requisitos de hardware

- VRAM estimada: Q4_K_M ocupa 15,64 GiB en disco; IQ4_XS es la variante mas pequena; Q5_K_M, Q6_K y Q8_0 requieren progresivamente mas VRAM (hasta ~28 GB para Q8_0).
- GPU recomendadas: RTX 4070 Ti / 4090 (16-24 GB) para Q4_K_M; A100/H100 para Q8_0 o BF16; Mac con 24 GB de memoria unificada como alternativa.
- Cabe en GPU de consumo: si, en tarjetas de 16-24 GB con Q4_K_M; en 12 GB solo con cuantizaciones mas agresivas (IQ4_XS) y contexto reducido.
- Opciones de despliegue: Ollama (verificado 200 OK por el autor), LM Studio, llama.cpp / llama-server, y endpoints compatibles.
- Latencia y throughput: el autor cita mas de 100 tok/s en GPU de 16-24 GB con Q4_K_M, gracias a los ~4B parametros activos del MoE. No se proporcionan cifras de latencia por token ni de TTFT.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Jumping-Omni-Gemma-4-26B-A4B-Uncensored-GGUF | 26B MoE (~4B activos) | no disponible | Apache-2.0 | Vision nativa, modo dual sin censura, GGUF imatrix |
| google/gemma-4-26B-A4B-it (base) | 26B MoE (~4B activos) | no disponible | Apache-2.0 (segun modelo base) | Modelo oficial con alineacion estandar; sin abliteracion |
| Jumping-Omni-Qwen3.8-27B-Uncensored-GGUF (mismo autor) | 27B | no disponible | no disponible | ARC-C 96,5 %, Tool 10/10; sin vision nativa declarada |
| Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-GGUF (mismo autor) | 26B MoE | no disponible | no disponible | Variante orientada a codigo y agentes del mismo base |

## Limitaciones y advertencias

- La abliteracion elimina los rechazos del modelo, lo que incrementa el riesgo de generar contenido danino, ilegal o sesgado; el autor declara neutralidad de herramienta pero no ofrece garantias de seguridad.
- Riesgo de alucinacion propio de los modelos de lenguaje; no se han publicado evaluaciones de fidelidad factual independientes.
- Idiomas limitados a ingles y chino segun metadatos; el rendimiento en castellano no esta documentado.
- Longitud de contexto no disponible en la informacion proporcionada; conviene verificarla antes de usos con documentos largos.
- La licencia Apache-2.0 del repo debe conciliarse con los terminos del modelo base de Google; revisar antes de uso comercial.
- Los benchmarks proceden de la auditoria del propio autor y no han sido replicados de forma independiente.
- El repo pesa 113 GB en total por incluir multiples cuantizaciones; descargar solo el archivo necesario.
- El modelo esta orientado a inferencia local; no se garantiza compatibilidad con APIs de terceros mas alla de los endpoints compatibles con llama.cpp.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-GGUF
- Modelo padre sin cuantizar: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored
- Modelo base oficial: https://huggingface.co/google/gemma-4-26B-A4B-it
- Auditoria de rechazos dual-mode: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-GGUF/blob/main/eval_artifacts/full_benchmarks/Jumping-Omni-Gemma-4-26B-A4B-Uncensored_dual_mode_uncensored_audit.json
- LM Studio: https://lmstudio.ai/
- Ollama: https://ollama.com/
