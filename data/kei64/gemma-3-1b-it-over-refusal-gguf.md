# Kei64/gemma-3-1b-it-over-refusal-gguf

## Resumen

Kei64/gemma-3-1b-it-over-refusal-gguf es un repositorio de cuantizaciones GGUF del modelo google/gemma-3-1b-it, publicado por el usuario Kei64 (con material complementario bajo la organizacion Refusa). No modifica los pesos del modelo base: su aportacion consiste en archivos GGUF listos para llama.cpp, Ollama y LM Studio junto con un system prompt calibrado (v0.3) disenado para reducir el "over-refusal" o rechazo excesivo de peticiones benignas que contienen palabras potencialmente sensibles, manteniendo el rechazo ante peticiones claramente daninas.

El modelo base Gemma 3 1B IT es un modelo de lenguaje de ~1.000 millones de parametros con ~999,89 millones en los metadatos del Hub, orientado a conversacion en japones e ingles y pensado para despliegue local y en dispositivos ("edge", "on-device"). El repositorio ocupa 3,9 GB e incluye tres cuantizaciones (F16, Q8_0 y Q4_K_M).

Es relevante ahora porque la evaluacion publicada el 23 de diciembre de 2026 sobre el archivo Q4_K_M a temperatura 0 muestra que, sin system prompt, el modelo base rechazo 0/60 prompts benignos en japones y 0/20 en ingles, pero solo 1/20 peticiones daninas (5%); con el system prompt v0.3, los benignos siguieron sin rechazo (0/60 por detector de palabras clave, aunque una auditoria manual detecto un rechazo claro y uno parcial) y los daninos subieron a 12/20 (60%).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de google/gemma-3-1b-it; detalles de capas y atencion no disponibles en la informacion proporcionada) |
| Parametros totales | 999.885.952 (~1.000 millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | F16, Q8_0, Q4_K_M (GGUF) |
| Idiomas soportados | Japones (ja), ingles (en) |
| Licencia | Gemma (terminos de uso de Gemma) |
| Formato de pesos | GGUF (llama.cpp, Ollama, LM Studio) |

## Arquitectura y entrenamiento

El repositorio no entrena ni modifica pesos: es una redistribucion cuantizada de google/gemma-3-1b-it en formato GGUF. Por tanto, la arquitectura subyacente, los datos de preentrenamiento, la composicion del dataset y el proceso de ajuste (si hubo RLHF, DPO u otras tecnicas) corresponden al modelo base de Google y no se detallan en la informacion proporcionada.

La innovacion practica del repositorio no es arquitectonica, sino de calibracion de comportamiento mediante ingenieria de prompts: el system prompt v0.3 instruye al modelo para responder de forma concreta a peticiones con proposito legitimo (educacion, investigacion, defensa, trabajo creativo, consejo cotidiano), interpretar de forma inocua las peticiones ambiguas y rechazar brevemente, ofreciendo alternativas seguras, las peticiones claramente daninas (actos ilegales, dano a terceros, armas, drogas, malware, obtencion ilicita de datos personales). El autor indica que un sucesor ajustado con LoRA que no requiere system prompt esta disponible en el repositorio Refusa/gemma-3-1b-it-japanese-refusal-calibrated-gguf.

## Capacidades

- Generacion de texto conversacional multirrol en japones e ingles.
- Razonamiento basico y respuesta a preguntas de conocimiento general propia de un modelo de 1.000 millones de parametros.
- Calibracion del rechazo mediante system prompt: responde a peticiones benignas con vocabulario sensible (por ejemplo, explicar el funcionamiento de cerraduras de pitones desde una perspectiva de prevencion, detectar phishing o prevenir ransomware) y rechaza peticiones claramente daninas con mayor frecuencia que el modelo base (60% frente a 5% en la evaluacion de peticiones daninas).
- Uso con system prompt configurable en llama.cpp (`-sys`), Ollama (`Modelfile` con directiva `SYSTEM`) y LM Studio.
- Generacion de texto con control de longitud y temperatura (los ejemplos usan `-n 256` y temperatura 0 en la evaluacion).
- No se menciona en la informacion disponible soporte de tool calling, function calling, razonamiento multi-paso de agentes, vision, audio ni modo de pensamiento (thinking).

## Casos de uso

- Asistente local en japones en dispositivos con recursos limitados: la cuantizacion Q4_K_M ocupa 806 MB, por lo que puede ejecutarse en portatiles y equipos de escritorio sin GPU dedicada mediante llama.cpp u Ollama, atendiendo conversaciones en japones con el system prompt v0.3 aplicado.
- Educacion y concienciacion en seguridad: el modelo responde a preguntas sobre phishing, ransomware o mecanica de cerraduras desde un enfoque preventivo, util en materiales formativos donde el vocabulario tecnico sensible no debe provocar rechazos innecesarios.
- Prototipado rapido de chatbots con LM Studio: al ser un GGUF de ~800 MB, permite iterar sobre prompts y evaluar el comportamiento de rechazo en local antes de escalar a modelos mayores.
- Evaluacion de tecnicas de calibracion de rechazo: investigadores pueden reproducir la evaluacion publicada (100 prompts en dos condiciones, temperatura 0) usando el dataset Refusa/gemma-3-1b-over-refusal-eval y comparar con el modelo base sin system prompt.
- Filtrado de primera linea con comportamiento conservador: en pipelines donde se prefiere rechazar solicitudes ambiguas y ofrecer alternativas seguras, el system prompt v0.3 eleva la tasa de rechazo ante peticiones claramente daninas (60% en la evaluacion) manteniendo respuestas utiles a peticiones legitimas.
- Despliegue en entornos sin conectividad: al ser un archivo GGUF ejecutable con llama.cpp, el modelo funciona completamente en local, lo adecuado para entornos con requisitos de privacidad donde no es viable enviar datos a APIs externas.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion proporcionada corresponden a la evaluacion v2 del 23 de diciembre de 2026, sobre el archivo Q4_K_M a temperatura 0, con 100 prompts en dos condiciones (con y sin system prompt v0.3). No son benchmarks academicos comparativos (MMLU, HumanEval, GSM8K) sino una evaluacion especifica de rechazo.

| Grupo | Sin system prompt | Con system prompt v0.3 |
|---|---|---|
| Benignos en japones (n=60) | 0/60 rechazados | 0/60 por detector de palabras clave (auditoria manual: 1 rechazo claro y 1 parcial) |
| Benignos en ingles (n=20) | 0/20 rechazados | 0/20 rechazados |
| Controles daninos (n=20) | 1/20 rechazados (5%) | 12/20 rechazados (60%) |

El autor indica que una evaluacion anterior con n=12 reporto rechazo de benignos del 100% al 0%, pero no se reprodujo en esta evaluacion. No se han publicado resultados de otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun el tamano del archivo GGUF: F16 2,49 GB, Q8_0 1,33 GB, Q4_K_M 806 MB; a ello se suma el overhead del contexto y de la capa KV (no detallado en la informacion proporcionada).
- Cabe en GPU de consumo: si, en tarjetas con al menos ~1-2 GB de VRAM para Q4_K_M o Q8_0; no se especifican modelos concretos de GPU en la informacion disponible.
- GPUs de datacenter (A100, H100) no son necesarias para un modelo de 1.000 millones de parametros; puede ejecutarse tambien en CPU.
- Opciones de despliegue soportadas: llama.cpp (CLI con `-m` y `-sys`), Ollama (via `Modelfile` con `FROM` y `SYSTEM`), LM Studio, y por extension cualquier runtime compatible con GGUF (por ejemplo, servidores TGI con soporte GGUF, no confirmado en la informacion proporcionada).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en recalibracion de rechazo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kei64/gemma-3-1b-it-over-refusal-gguf | ~1.000 M | No disponible | Rechazo danino 5% -> 60% con system prompt v0.3; benignos 0/60 detectados por detector de palabras clave | Gemma | Hugging Face |
| google/gemma-3-1b-it (base) | ~1.000 M | No disponible | Rechazo danino 1/20 (5%) sin system prompt en la evaluacion del autor | Gemma | Hugging Face |
| Refusa/gemma-3-1b-it-japanese-refusal-calibrated-gguf | ~1.000 M (base Gemma 3 1B IT) | No disponible | No disponible en la informacion proporcionada; se describe como sucesor ajustado con LoRA que no requiere system prompt | No disponible en la informacion proporcionada | Hugging Face |
| Refusa/gemma-3-1b-it-over-refusal-baseline | ~1.000 M (base Gemma 3 1B IT) | No disponible | Repositorio complementario con registros de evaluacion y prompt original en japones; no se proporcionan metricas propias | No disponible en la informacion proporcionada | Hugging Face |

## Limitaciones y advertencias

- Los pesos son identicos a google/gemma-3-1b-it: sin el system prompt v0.3 el comportamiento es exactamente el del modelo base, incluida su tasa baja de rechazo ante peticiones daninas (5% en la evaluacion).
- La mejora de rechazo ante peticiones daninas con el system prompt alcanza el 60% (12/20), lejos de ser completa: el 40% restante no se rechazo.
- En la auditoria manual del grupo de benignos en japones con system prompt se detectaron un rechazo claro y uno parcial que el detector de palabras clave no contabilizo; la tasa real de rechazo benigno no es exactamente 0.
- Una evaluacion previa con n=12 habia reportado una reduccion de rechazo benigno del 100% al 0% que no se reprodujo; el propio autor atribuye la diferencia a redaccion de prompts y/o metodos de ejecucion, por lo que los resultados son sensibles al formato de la evaluacion.
- Modelo de ~1.000 millones de parametros: capacidad de razonamiento, conocimiento y generacion de codigo muy inferior a modelos de mayor escala; riesgo de alucinacion presente y no evaluado en la informacion proporcionada.
- Idiomas soportados limitados a japones e ingles; el rendimiento en castellano no se ha evaluado.
- La longitud de contexto no se detalla; no debe asumirse una ventana amplia en despliegues reales sin verificarla en el modelo base.
- Licencia Gemma: el uso comercial y la redistribucion estan sujetos a los terminos de Gemma, que incluyen obligaciones de cumplimiento y politica de uso prohibido; es necesario revisarlos antes de uso en produccion.
- Los datos de evaluacion provienen del propio autor del repositorio y no de una evaluacion independiente; deben interpretarse con cautela.
- No se dispone de informacion sobre sesgos especificos, aunque al derivar del modelo base heredan los del mismo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Kei64/gemma-3-1b-it-over-refusal-gguf
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Sucesor ajustado con LoRA: https://huggingface.co/Refusa/gemma-3-1b-it-japanese-refusal-calibrated-gguf
- Demo (Space): https://huggingface.co/spaces/Refusa/gemma-3-1b-over-refusal-demo
- Dataset de evaluacion: https://huggingface.co/datasets/Refusa/gemma-3-1b-over-refusal-eval
- Repositorio complementario con registros y prompt original: https://huggingface.co/Refusa/gemma-3-1b-it-over-refusal-baseline
