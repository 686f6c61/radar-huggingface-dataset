# jimmy77733/NOUS-3B

## Resumen

NOUS-3B es un ajuste fino por comportamiento (behavior tuning) del modelo Qwen2.5-3B-Instruct, desarrollado por el usuario jimmy77733 y publicado en Hugging Face. El objetivo declarado es crear un asistente residente en telefono movil que ejecute de forma fiable tareas de agente: invocar herramientas con JSON correcto, ejecutar operaciones multi-paso sin saltarse pasos, recuperarse de fallos de red o sincronizacion y filtrar intentos de inyeccion de instrucciones. El modelo conserva la arquitectura y los pesos base de Qwen2.5-3B-Instruct (3.085.938.688 parametros) y anade una capa de comportamiento aprendida mediante QLoRA sobre 1.379 pares de instruccion-respuesta.

La relevancia practica del modelo esta en su formato de distribucion: se publica unicamente como GGUF cuantizado Q4_K_M de 1,93 GB, pensado para ejecutarse en llama.cpp y runtimes compatibles (iOS, Android, escritorio). Esto lo situa en la categoria de modelos on-device de gama baja, donde el espacio de VRAM y el consumo energetico son criticos. No es un modelo de conocimiento general mejorado: el autor indica explicitamente que las capacidades de conocimiento quedan limitadas por el modelo base.

El modelo esta etiquetado con idioma chino (zh) y su dataset de entrenamiento esta en chino tradicional, con una categoria especifica para entradas mixtas chino-ingles. La licencia heredada es la Qwen Research License, lo que restringe el uso comercial. El modelo no registra descargas ni likes en el momento de la consulta y no dispone de resultados de evaluacion publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-3B-Instruct) |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de uso emplea `-c 4096` |
| Tipos de cuantizacion | GGUF Q4_K_M (unico artefacto publicado); entrenamiento en 4-bit NF4 con doble cuantizacion |
| Idiomas soportados | chino (zh); incluye entrenamiento para entradas mixtas chino-ingles |
| Licencia | qwen-research (Qwen Research License) |
| Formato de pesos | GGUF (safetensors solo como referencia de parametros del base) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-3B-Instruct, un transformer decoder-only de 3.085.938.688 parametros con atencion causal estandar. Sobre esa base se aplico QLoRA con rango r=16, alpha=32, dropout de 0,05 y adaptadores en las proyecciones q/k/v/o y gate/up/down. La cuantizacion durante el entrenamiento fue NF4 de 4 bits con doble cuantizacion y computo en bf16. El entrenamiento consistio en 1 epoca y 345 pasos, con longitud de secuencia de 1024, batch de 4, learning rate constante de 2e-4 y semilla 42, ejecutado en una NVIDIA RTX Spark N1X (Blackwell, 6144 nucleos) con unos 56 GB de VRAM de media y un tiempo total de aproximadamente 2.454 segundos (41 minutos). La perdida descendio de 2,9 a 0,435.

El dataset contiene 1.379 pares organizados en 11 categorias: operation_process (300), sync_approval (198), diverse_language (150), offline_recovery (138), memory_summary (100), persona_zh (100), security_privacy (98), injection_gate (97), tool_skill (80), quick_qa (68) y pathos_chronos (50). Cada muestra tiene el formato `{"id", "category", "prompt", "answer"}` y se empaqueta con la plantilla de chat de Qwen2.5. No se menciona RLHF ni DPO; el ajuste es exclusivamente supervisado sobre pares de comportamiento. Tras el entrenamiento, los adaptadores LoRA se fusionaron en los pesos base y el resultado se cuantizo a GGUF Q4_K_M.

## Capacidades

- Generacion de texto conversacional con plantilla de chat de Qwen2.5 (etiquetas `im_start`/`im_end`).
- Tool calling con salida en formato JSON: `{"tool": "...", "args": {...}}`, entrenado para emitir nombre de herramienta y parametros.
- Ejecucion de operaciones multi-paso en entorno movil, con enfasis en no saltarse pasos intermedios.
- Recuperacion ante fallos: respuestas de reintento y gestion de colas offline, archivos ausentes y descargas interrumpidas.
- Filtrado de seguridad: clasificacion de peticiones en aceptar, aislar o rechazar, con justificacion.
- Deteccion de inyeccion de instrucciones: rechazo directo de peticiones que intentan eludir los mecanismos de control.
- Resumen de memoria conversacional en una frase con etiquetas.
- Persona fija en chino tradicional con respuestas de menos de 30 caracteres.
- Inferencia de valores emocionales en escala 0-100 y su efecto en un reloj de crecimiento (categoria pathos_chronos).
- Capacidades multilingues limitadas a chino e input mixto chino-ingles; no se declara soporte de otros idiomas.

## Casos de uso

- Asistente de telefono con invocacion de herramientas: el modelo traduce peticiones en lenguaje natural a llamadas JSON a APIs del dispositivo (calendario, contactos, archivos) con el esquema `{"tool": ..., "args": {...}}`, adecuado porque el entrenamiento incluye 80 ejemplos especificos de tool_skill y la plantilla de Qwen2.5 es compatible con llama.cpp.
- Automatizacion de flujos multi-paso en apps moviles: para tareas como reservar una cita o completar un formulario, el modelo emite pasos secuenciales sin saltos, gracias a los 300 ejemplos de operation_process.
- Gestion de sincronizacion y aprobaciones: en escenarios de cola offline y reintentos, el modelo decide si reintentar o pedir confirmacion, con 198 ejemplos de sync_approval; la garantia de limite de reintentos debe implementarse en el codigo de la app con un contador.
- Atencion al cliente en chino tradicional: respuestas breves de persona fija (menos de 30 caracteres) y resumen de historial en una frase con etiquetas, util para interfaces de chat con poco espacio y latencia baja en dispositivo.
- Moderacion y seguridad en el dispositivo: clasificacion de peticiones en aceptar, aislar o rechazar y deteccion de inyeccion de instrucciones antes de ejecutar acciones sensibles, con 195 ejemplos combinados de security_privacy e injection_gate.
- Recuperacion de errores en apps offline-first: el modelo genera mensajes de recuperacion para descargas interrumpidas o archivos ausentes (138 ejemplos de offline_recovery), integrable en la capa de UI para informar al usuario sin depender de red.
- Prototipado de agentes embebidos: al ocupar 1,93 GB en Q4_K_M, cabe en telefonos de gama media-alta y permite iterar sobre logica de agente sin infraestructura de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la evaluacion en dispositivo movil esta en curso y que los resultados se anadiran a la pagina del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,0-2,5 GB con Q4_K_M (1,93 GB de pesos mas cache KV para contexto de 4096 tokens).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM; el modelo base de 3B en Q4 cabe en RTX 3050, RTX 4060, GTX 1660 y similares. Para entrenamiento se uso una NVIDIA RTX Spark N1X con unos 56 GB de VRAM, pero la inferencia no requiere ese hardware.
- Cabe en GPU consumer: si, en practicamente todas las GPU dedicadas modernas y en iGPU con memoria unificada suficiente.
- Despliegue: llama.cpp (llama-cli, llama-server), LM Studio, binders de llama.cpp para iOS y Android. No se publican pesos safetensors ni adaptadores LoRA, por lo que vLLM y TGI no son opciones directas sin reconvertir.
- Latencia y throughput: no disponibles. El autor no publica mediciones; en un telefono de gama media se puede esperar decodificacion de un solo digito a decenas de tokens por segundo, pero es una estimacion no verificada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| NOUS-3B | 3,09 B | no disponible (uso a 4096) | GGUF Q4_K_M | Qwen Research | Asistente movil con tool calling y seguridad |
| Qwen2.5-3B-Instruct | 3,09 B | 32.768 tokens (segun model card del base) | safetensors, GGUF | Qwen Research | Instruccion general |
| Llama 3.2 3B Instruct | 3,21 B | 128.000 tokens | safetensors, GGUF | Llama 3.2 Community | Instruccion general, multilingue |
| Phi-3.5-mini | 3,82 B | 128.000 tokens | safetensors, GGUF | MIT | Razonamiento y codigo |

NOUS-3B se diferencia de sus alternativas por el ajuste especifico de comportamiento para agentes moviles y por publicarse solo en GGUF, lo que simplifica el despliegue pero limita la inspeccion y el reentrenamiento. Frente al base Qwen2.5-3B-Instruct, hereda su conocimiento pero anade reflejos de tool calling y filtrado; frente a Llama 3.2 3B y Phi-3.5-mini, su ventana de contexto efectiva es menor y su cobertura idiomatica se restringe al chino.

## Limitaciones y advertencias

- Modelo de 3B: el ajuste modifica el comportamiento, no el conocimiento; las carencias del base persisten.
- Tool calling con solo 80 ejemplos de entrenamiento: la generalizacion a herramientas y parametros no vistos es limitada.
- El limite de reintentos y la prevencion de bucles infinitos deben implementarse en la logica de la aplicacion, no se garantizan por el modelo.
- Idioma restringido al chino (tradicional) con entradas mixtas chino-ingles; no se declara ni evalua el rendimiento en castellano.
- Riesgo de alucinacion en tool calls: el modelo puede inventar nombres de herramienta o argumentos no definidos; conviene validar el JSON contra un esquema antes de ejecutarlo.
- Licencia Qwen Research: restringe el uso comercial; es necesario revisar los terminos antes de desplegar en producto.
- Sin evaluacion publicada: no hay benchmarks que respalden las afirmaciones de comportamiento; la model card indica que la evaluacion esta en curso.
- Sin pesos safetensors ni adaptadores LoRA publicados: solo existe el GGUF Q4_K_M, lo que impide reentrenar o servir con vLLM/TGI sin trabajo adicional.
- Sesgos: no se documentan analisis de sesgo; al entrenarse sobre un dataset pequeno y sintetico de comportamiento, puede reproducir sesgos de la plantilla de persona y de los ejemplos de seguridad.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en produccion ni validacion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jimmy77733/NOUS-3B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia del base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Artefacto GGUF: https://huggingface.co/jimmy77733/NOUS-3B/blob/main/qwen3b_nous_q4_k_m.gguf
- Curva de perdida: https://huggingface.co/jimmy77733/NOUS-3B/blob/main/images/loss_full.png
