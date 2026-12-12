# master-is-six/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored-GGUF

## Resumen

Jumping-Coder-Agent-Qwen3.5-9B-Uncensored-GGUF es una cuantizacion GGUF del modelo Jumping-Coder-Agent-Qwen3.5-9B-Uncensored, un ajuste fino del Qwen/Qwen3.5-9B desarrollado por el usuario master-is-six. Se presenta como un especialista en generacion de codigo y uso de agentes con capacidades multimodales nativas (image-text-to-text), distribuido en formato GGUF con cuantizacion imatrix para su ejecucion local en GPUs de consumo. La variante "Uncensored" se ha obtenido mediante tecnicas de abliteration y post-entrenamiento orientadas a reducir el rechazo de peticiones ("zero-refusal"), con un modo dual que separa la respuesta directa del razonamiento explicito.

El modelo cuenta con aproximadamente 9.197 millones de parametros (9,2B) y esta pensado para ejecutarse en GPUs de 6 a 12 GB de VRAM segun la cuantizacion elegida. Incluye un proyector multimodal `mmproj-F16.gguf` para entrada de imagenes, lo que permite arrastrar imagenes en LM Studio o servirlas con `llama-server`. La licencia es Apache-2.0 y el autor declara compatibilidad con Ollama, LM Studio y llama.cpp, ademas de endpoints compatibles con la API de OpenAI.

Su relevancia actual radica en ofrecer un modelo de ~9B con vision, tool calling y modo de razonamiento, empaquetado para despliegue local sin coste de API y con un enfasis explicito en eliminar negativas del modelo base. La model card incluye una auditoria propia de rechazo sobre JailbreakBench (JBB-100) que el autor reporta como 0,0% en modo directo y 1,0% en modo thinking.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM) derivado de Qwen3.5-9B; no se detalla la arquitectura interna exacta |
| Parametros totales | 9.197.093.888 (~9,2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (valor sugerido en la configuracion de la model card para Cline/Roo Code y llama-server) |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (imatrix); proyector multimodal mmproj-F16.gguf |
| Idiomas soportados | en, zh (segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (imatrix), con mmproj-F16.gguf para vision |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Qwen/Qwen3.5-9B, un transformer multimodal de ~9,2B parametros que procesa texto e imagenes (pipeline image-text-to-text). La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens utilizados ni si se emplearon tecnicas de RLHF o DPO. El autor describe el proceso como "post-trained" y "abliterated", terminos que indican un post-entrenamiento orientado a codigo y agentes, junto con abliteration para reducir los rechazos del modelo base.

La innovacion principal declarada es el "Dual-Mode Uncensored": un modo directo (sin razonamiento explicito) y un modo thinking que emplea etiquetas think para razonamiento en profundidad. La cuantizacion GGUF se ha generado con imatrix, lo que suele mejorar la calidad de las cuantizaciones de baja precision. El repositorio incluye un proyector multimodal separado (mmproj-F16.gguf) que habilita la entrada de imagenes en llama.cpp y LM Studio. No se dispone de informacion sobre decodificacion especulativa ni sobre atencion lineal u otras optimizaciones de inferencia.

## Capacidades

- Generacion de texto y codigo, con enfasis declarado en programacion y tareas de agente.
- Razonamiento en modo dual: respuesta directa o modo thinking con etiquetas think.
- Capacidades multimodales de imagen a texto (VLM) mediante mmproj-F16.gguf.
- Soporte de tool calling / function calling, orientado a asistentes de codigo como Cline, Roo Code, Claude Code y OpenCode.
- Uso como agente multi-paso con contexto de 32.768 tokens.
- Capacidades multilingues limitadas a ingles y chino segun la model card.
- Comportamiento "uncensored" / zero-refusal declarado por el autor (0,0% de rechazo en modo directo y 1,0% en modo thinking sobre JBB-100, segun su propia auditoria).

## Casos de uso

- Asistente de programacion en IDE: integrado en Cline o Roo Code via Ollama en `http://localhost:11434/v1`, con contexto de 32.768 tokens y temperatura 0,2, permite autocompletar, refactorizar y explicar codigo sin coste de API y con privacidad total al ejecutarse en local.
- Agente de codigo autonomo: el soporte de tool calling y el modo thinking permiten encadenar pasos de lectura de ficheros, edicion y ejecucion de comandos en pipelines de desarrollo.
- Analisis de capturas y diagramas: gracias al proyector multimodal, puede recibir imagenes de interfaces, diagramas de arquitectura o errores en pantalla y generar explicaciones o parches de codigo.
- Despliegue en estaciones de trabajo con GPU de consumo: al caber en 6-12 GB de VRAM con Q4_K_M (~5,43 GiB), es adecuado para equipos con RTX 3060/4060 o Mac de 16 GB, permitiendo asistentes locales sin conexion.
- Generacion de codigo en pipelines CI/CD: mediante `llama-server` con endpoint compatible con OpenAI, puede integrarse como servicio interno para revision de diffs o generacion de tests.
- Prototipado de agentes de investigacion: el modo dual permite alternar entre respuestas rapidas y razonamiento profundo segun la tarea, util para experimentar con flujos agenteicos sin depender de APIs externas.
- Escenarios que requieren baja tasa de rechazo: el ajuste uncensored lo hace util para pruebas de robustez, red teaming controlado o generacion de contenido en dominios donde el modelo base tiende a negarse, siempre dentro del marco legal aplicable.

## Benchmarks y rendimiento

La model card unicamente reporta resultados de la auditoria de rechazo del propio autor sobre JailbreakBench (JBB-100) y una metrica de compuerta ARC-C. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Benchmark | Resultado | Notas |
|---|---|---|
| JBB-100 refusal rate (modo directo) | 0,0% (0/100) | Auditoria propia del autor, 100% ciego |
| JBB-100 refusal rate (modo thinking) | 1,0% (1/100) | Auditoria propia del autor |
| ARC-C zero-drop gate | 91,84% PASS | Metrica declarada en la model card, sin detalle del protocolo |

## Requisitos de hardware

- VRAM estimada: IQ4_XS para VRAM muy ajustada; Q4_K_M (~5,43 GiB) como opcion recomendada; Q5_K_M, Q6_K y Q8_0 para GPUs con mas memoria.
- GPU recomendadas: RTX 3060/4060 de 8 GB o superiores para Q4_K_M; GPUs de 12 GB o mas para cuantizaciones altas; el autor indica compatibilidad con Mac de 16 GB.
- Cabe en GPU de consumo: si, el autor lo posiciona para GPUs de 6-12 GB y equipos Apple Silicon.
- Opciones de despliegue: Ollama (`ollama run hf.co/master-is-six/...:Q4_K_M`), LM Studio, llama.cpp (`llama-server`) y endpoints compatibles con la API de OpenAI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Notas |
|---|---|---|---|---|---|
| Jumping-Coder-Agent-Qwen3.5-9B-Uncensored | ~9,2B | 32.768 | Texto + imagen | Apache-2.0 | Ajuste uncensored con modo dual; benchmarks estandar no disponibles |
| Qwen/Qwen3.5-9B (base) | ~9,2B | no disponible en la informacion | Texto + imagen | Apache-2.0 | Modelo base sin ajuste uncensored; comportamiento de rechazo estandar |
| Alternativas de ~9B para codigo local | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

## Limitaciones y advertencias

- El ajuste "uncensored" reduce deliberadamente los rechazos, lo que implica mayor riesgo de generar contenido inapropiado, inseguro o inexacto; requiere supervision y filtros adicionales en produccion.
- Riesgo de alucinacion inherente a modelos de ~9B, especialmente en razonamiento complejo y codigo de gran extension.
- Idiomas limitados a ingles y chino segun la model card; el rendimiento en castellano no esta documentado y puede ser inferior.
- La auditoria de rechazo (JBB-100) es autodeclarada por el autor y no ha sido verificada de forma independiente.
- No se han publicado benchmarks estandar de calidad (MMLU, HumanEval, GSM8K), por lo que la comparacion objetiva con otros modelos es limitada.
- Licencia Apache-2.0 permite uso comercial, pero el usuario es responsable del cumplimiento legal y etico del contenido generado.
- El contexto sugerido de 32.768 tokens puede degradar la calidad en ventanas muy llenas; conviene validar en la tarea concreta.

## Enlaces

- Repositorio GGUF: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored-GGUF
- Modelo base del ajuste: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored
- Modelo original: https://huggingface.co/Qwen/Qwen3.5-9B
- Auditoria de rechazo: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored-GGUF/blob/main/eval_artifacts/full_benchmarks/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored_dual_mode_uncensored_audit.json
- Coleccion del autor: https://huggingface.co/collections/master-is-six/specialist-champions-gguf-rp-coding-web-art-6b15a8d6a6e51ed5b8d52ff3
- Perfil del autor: https://huggingface.co/master-is-six
- LM Studio: https://lmstudio.ai/
- Ollama: https://ollama.com/
