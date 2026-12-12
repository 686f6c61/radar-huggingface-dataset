# atorsvn/Netrunner-Supra2.5-65M-Agent

## Resumen

Netrunner-Supra2.5-65M-Agent es un modelo de lenguaje de 67,03 millones de parámetros (67.028.096 según los pesos en safetensors) desarrollado por el usuario atorsvn, especializado en el uso de herramientas (tool calling) dentro de un entorno de shell POSIX ejecutado en WebAssembly. Se trata de un ajuste fino del modelo base SupraLabs/Supra2.5-Pro-Instruct, una arquitectura Qwen3ForCausalLM de 65M de parámetros con una ventana de contexto de tan solo 512 tokens.

El modelo resuelve un problema muy concreto: operar de forma autónoma el sandbox NETRUNNER // SHELL 2077 (JadeBox v0.1.0), un entorno POSIX en WebAssembly que corre íntegramente en el navegador del cliente. Para ello emite llamadas a herramientas en formato JSON estructurado, interpreta las respuestas del entorno y encadena varios pasos de razonamiento con recuperación ante errores (por ejemplo, exit 127 en awk).

Su relevancia actual reside en la combinación de un tamaño mínimo (apto para ejecución en el navegador mediante un binario ASML Q6_K de 79 MiB) con un entrenamiento verificado en ejecución real: tanto el dataset de SFT como las rollouts de RLVR se validaron ejecutando cada llamada dentro del sandbox. La licencia es Apache 2.0 y está publicado únicamente en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3ForCausalLM) |
| Parametros totales | 67.028.096 (67,03M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (prompts limitados a 480 tokens) |
| Tipos de cuantizacion | bfloat16 (safetensors), Q6_K (ASML v3), Q4_K_M (GGUF) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bfloat16), GGUF (Q4_K_M), ASML v3 binario (Q6_K) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de tipo Qwen3ForCausalLM con 65M de parámetros, ampliado a 67,03M tras el ajuste fino. El vocabulario incluye tokens especiales de un solo token para las etiquetas think, tool_call y tool_response, lo que reduce la sobrecarga de tokens en el diálogo agente-herramienta. La configuración declarada incluye eos_token_id en [0, 2] y rope_theta de 10000.0.

El entrenamiento se realizó en dos etapas. La primera consistió en un SFT de parámetros completos en bfloat16 (lr=5e-5, pérdida solo sobre tokens objetivo incluyendo el token de fin), con un dataset de 6.128 pasos de entrenamiento y 617 pasos de evaluación reservados, generado ejecutando el 100% de las tareas en un sandbox POSIX real (comandos neofetch, icebreak, hex, rot13, fortune, recuperación de errores awk con exit 127, y búsqueda web offline con save_to y policy_denied). Los prompts se reconstruían por pasos mediante agent_io.js para mantenerse estrictamente por debajo de 480 tokens. El SFT convergió a val_loss = 0.0079. La segunda etapa aplicó RLVR online con rechazo positivo (positive-only rejection-sampling fine-tuning): se muestrearon rollouts sobre tareas parafraseadas fuera de distribución, se ejecutaron en vivo dentro del sandbox real y solo se conservaron los ganadores verificados, con anclaje KL (beta=0.05, lr=1.5e-5). Se probó también una variante intermedia con GRPO de grupo pequeño que rindió peor y no fue la publicada.

## Capacidades

- Generación de texto y razonamiento de agente en pasos múltiples dentro de un bucle de herramientas.
- Tool calling / function calling en JSON estructurado, con ejecución real de comandos de shell POSIX.
- Encadenamiento controlado de llamadas: contador explícito "Calls in a row: 0|1|2" para limitar la recursión.
- Recuperación ante errores: maneja códigos de salida como exit 127 y respuestas policy_denied.
- Búsqueda y recuperación web offline (web_search / web_fetch) con guardado de resultados (save_to).
- Modo de razonamiento con etiquetas think de un solo token.
- Capacidades multilingües: limitadas al inglés (language: en).
- No dispone de visión, audio ni otras modalidades.

## Casos de uso

- Agente de shell en el navegador: el modelo opera el sandbox NETRUNNER // SHELL 2077 íntegramente en WebAssembly en el cliente, sin backend, gracias a su binario Q6_K de 79 MiB y su arranque en unos 76 ms en Chromium.
- Demostración educativa de tool use: sirve para mostrar a estudiantes cómo un LLM emite JSON de llamadas a herramientas, interpreta respuestas y corrige errores dentro de un bucle agente, con contexto de 512 tokens suficiente para tareas acotadas.
- Automatización de tareas de terminal reproducibles: ejecución de comandos como neofetch, hex o rot13 en un entorno aislado, adecuado para scripts de validación y pruebas de integración ligeras.
- Recuperación de información offline: uso de web_search y web_fetch con save_to para consultar una Wikipedia offline y persistir resultados, útil en escenarios sin conectividad.
- Evaluación de pipelines RLVR: el modelo y su receta (rechazo positivo con verificación en vivo) sirven como referencia para investigar ajuste por refuerzo en modelos pequeños con feedback ejecutable.
- Prototipado de asistentes de terminal de bajos recursos: al caber en GGUF Q4_K_M de 51 MiB, permite desplegar un agente de shell en dispositivos con recursos muy limitados mediante llama.cpp u Ollama.
- Pruebas de robustez ante errores: su entrenamiento con exit 127 y policy_denied lo hace útil para validar la gestión de fallos en agentes que operan entornos restringidos.

## Benchmarks y rendimiento

Resultados publicados por el autor, evaluados en ejecución real dentro del sandbox:

| Etapa | 24 tareas OOD parafraseadas (ejec. real) | JSON válido OOD | 80 pasos con estado reservados (ejec. real) | Cumplimiento "Calls in a row: 2" | Violaciones awk |
|---|---|---|---|---|---|
| Etapa 1: SFT completo | 75,0% | 95,8% | 97,5% | 100,0% | 0 |
| Etapa 2A: GRPO de grupo pequeño | 70,8% | 83,3% | 97,5% | 100,0% | 0 |
| Etapa 2B: RLVR online positivo (publicada) | 100,0% (+25,0%) | 100,0% (+4,2%) | 97,5% | 100,0% | 0 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en bfloat16 (67M de parámetros); aproximadamente 79 MiB en Q6_K y 51 MiB en Q4_K_M.
- GPU recomendadas: cualquier GPU consumer moderna es sobradamente suficiente; el modelo está pensado para ejecutarse en CPU o incluso en el navegador vía WebAssembly.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) y en muchos dispositivos integrados.
- Opciones de despliegue: transformers (safetensors bfloat16), llama.cpp y Ollama (GGUF Q4_K_M), y el runtime inference.wasm con ASML v3 Q6_K (relaxed-simd / simd128) para ejecución en navegador.
- Latencia y throughput: arranque del binario WASM en aproximadamente 76 ms en Chromium; no se han publicado cifras de throughput o latencia por token.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de la misma categoría (agentes de shell de ~65M parámetros) en la documentación proporcionada. Como referencia de tamaño, el modelo base SupraLabs/Supra2.5-Pro-Instruct comparte arquitectura y parámetros (65M, contexto 512), pero no es un agente ajustado para tool use.

| Modelo | Parámetros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| Netrunner-Supra2.5-65M-Agent | 67,03M | 512 | Agente de shell con tool calling verificado | apache-2.0 |
| SupraLabs/Supra2.5-Pro-Instruct (base) | 65M | 512 | Instruct general | no disponible |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Ventana de contexto muy reducida (512 tokens), con prompts limitados a 480 tokens; no apto para conversaciones largas ni documentos extensos.
- Entrenado exclusivamente en inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Especializado en un único entorno (NETRUNNER // SHELL 2077 / JadeBox v0.1.0); su generalización a otras herramientas o shells no está validada.
- Riesgo de alucinación en comandos y en JSON de llamadas si se usan temperaturas altas; el autor recomienda decodificación greedy o temperature 0,0–0,2, top_k 5 y repetition_penalty <= 1,05, sin prohibición de n-gramas, ya que penalizaciones altas de repetición rompen el JSON.
- El modelo no debe interpretarse como un asistente general: su fortaleza es el bucle agente acotado, no el razonamiento abierto.
- Licencia Apache 2.0, que permite uso comercial, pero sin garantías del autor sobre el comportamiento en producción.
- No se han publicado evaluaciones de sesgos ni de seguridad en la información disponible.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/atorsvn/Netrunner-Supra2.5-65M-Agent
- Modelo base: https://huggingface.co/SupraLabs/Supra2.5-Pro-Instruct
- Organización SupraLabs: https://huggingface.co/SupraLabs
- Demo en vivo (Space): https://huggingface.co/spaces/atorsvn/netrunner-shell-2077
- Runtime JadeBox v0.1.0: https://github.com/jade-digital-human/jadebox
