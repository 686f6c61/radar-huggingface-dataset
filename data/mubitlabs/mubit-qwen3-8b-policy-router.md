# MubitLabs/Mubit-Qwen3-8B-Policy-Router

## Resumen

Mubit-Qwen3-8B-Policy-Router es un ajuste fino supervisado de Qwen/Qwen3-8B publicado por MubitLabs, orientado a triaje estructurado de incidentes: clasificacion de severidad, asignacion de equipos, etiquetado de cumplimiento normativo (PCI, PII, HIPAA, SOC2, GDPR) y resistencia a inyeccion de prompts. El modelo devuelve un unico objeto JSON con esquema fijo en una sola pasada, sin cadena de razonamiento, lo que lo hace adecuado para rutado de baja latencia en pipelines de operaciones y seguridad.

Se distribuye como checkpoint standalone de 8.190.735.360 parametros (16,38 GB en BF16, cinco shards safetensors), sin adaptadores LoRA ni ficheros de modelado personalizados, y no requiere `trust_remote_code`. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

Su relevancia practica esta en que mejora al modelo base en tareas de rutado con esquema completo (+9,9 pp de exact match en `hand/router` con thinking desactivado) y en robustez frente a perturbaciones (+14,3 pp en precision de cumplimiento) manteniendo, e incluso mejorando ligeramente, capacidades generales como IFEval (83,2 %) y MMLU (76,8 %). El coste es una perdida marcada de rendimiento cuando se activa el modo thinking, que el autor desaconseja para esta tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajuste fino supervisado sobre Qwen/Qwen3-8B |
| Parametros totales | 8.190.735.360 (8B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (valor usado en el ejemplo de despliegue con vLLM; la model card no declara una longitud nativa distinta) |
| Tipos de cuantizacion | no disponible (el autor solo documenta BF16; al ser un Qwen3 estandar son aplicables las cuantizaciones habituales del ecosistema, pero no estan validadas por el autor) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (5 shards, BF16, 16,38 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Qwen3-8B, con atencion por cabezas de consulta agrupadas (GQA) y soporte nativo de plantilla de chat con conmutador de modo thinking. El ajuste anade un comportamiento de "router": dado un mensaje de sistema con instrucciones de esquema y una alerta de entrada, el modelo emite un unico objeto JSON crudo con las claves `severity`, `primary_team`, `secondary_teams`, `compliance_flags`, `escalate` y `summary`.

El autor no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; la model card solo describe el resultado como un ajuste fino que mejora el exact match de esquema completo y la precision de cumplimiento bajo perturbaciones. La innovacion tecnica declarada es el uso de decodificacion greedy (`temperature=0.0`) en modo no-thinking (`enable_thinking=False`) para obtener salida estructurada en una sola pasada, con evaluacion mediante intervalos de confianza bootstrap pareados al 95 % sobre conjuntos de 172, 440, 541 y 969 ejemplos segun el benchmark.

## Capacidades

- Generacion de JSON estructurado con esquema fijo en una sola pasada, sin razonamiento intermedio.
- Triaje de incidentes: asignacion de severidad, equipo primario y equipos secundarios.
- Etiquetado de cumplimiento normativo: PCI, PII, HIPAA, SOC2 y GDPR.
- Decision de escalado (`escalate`) con umbrales implicitos aprendidos del dataset de ajuste.
- Resistencia a inyeccion de prompts: mejora de 4,5 % a 21,7 % (4,8x) en `hand/router` con thinking desactivado.
- Generalizacion entre politicas: de 10,0 % a 50,0 % (5x) en el mismo conjunto.
- Capacidades generales retenidas: instrucciones (IFEval 83,2 %) y conocimiento (MMLU 76,8 %).
- Soporte de tool calling / function calling: no documentado de forma explicita; la salida JSON puede consumirse como payload de herramientas, pero el autor no declara entrenamiento especifico en function calling.
- Capacidades de agente multi-paso: no soportadas por diseno (el modelo esta optimizado para una unica pasada sin thinking).
- Multilingue: solo ingles declarado.
- Modo thinking: disponible por herencia de Qwen3, pero con rendimiento degradado en la tarea objetivo (ver benchmarks).

## Casos de uso

- Triaje automatizado de alertas de seguridad: el modelo recibe el texto de la alerta y devuelve severidad, equipo responsable y equipos de apoyo en JSON, lo que permite enrutar tickets en un SIEM o sistema de incidencias sin postprocesado de lenguaje natural.
- Clasificacion de cumplimiento en soporte al cliente: al detectar menciones de datos de tarjeta, identificadores personales o informacion sanitaria, el modelo etiqueta el ticket con `PCI`, `PII`, `HIPAA`, `SOC2` o `GDPR` y activa el flujo de escalado correspondiente.
- Enrutado de incidencias en guardia 24/7: con `enable_thinking=False` y decodificacion greedy, la latencia es la de una generacion corta (256 tokens maximos en el ejemplo), adecuada para un servicio de rutado con SLA de segundos.
- Defensa frente a inyeccion de prompts en canales no confiables: el ajuste eleva la resistencia de 4,5 % a 21,7 % en el conjunto de evaluacion, por lo que puede usarse como primera capa de filtrado antes de un LLM conversacional mas expuesto.
- Normalizacion de tickets heterogeneos: la mejora de +14,3 pp en `router_perturb` (440 ejemplos con perturbaciones) indica que el modelo mantiene el esquema ante entradas ruidosas, util en pipelines que ingieren correos, mensajes de chat y alertas de monitorizacion sin formato uniforme.
- Generacion de resumenes operativos: la clave `summary` del esquema produce una sintesis breve del incidente que puede insertarse directamente en el ticket o en el canal de notificacion del equipo.
- Evaluacion de politicas de rutado antes de desplegarlas: al generalizar entre politicas (de 10 % a 50 %), el modelo sirve para probar cambios en las reglas de triaje sin reentrenar, comparando la salida JSON con la politica esperada.

## Benchmarks y rendimiento

Resultados publicados por el autor con decodificacion greedy (`temperature=0.0`) e intervalos de confianza bootstrap pareados al 95 %; el asterisco indica significacion estadistica.

| Benchmark | Modo | Metrica | n | Qwen3-8B base | Mubit-Qwen3-8B-Policy-Router | Delta pareado [IC 95 %] | Victorias / derrotas |
| --- | --- | --- | ---: | ---: | ---: | --- | ---: |
| `hand/router` | think=off | exact_all | 172 | 29,1 % | 39,0 % | +9,9 pp [+2,9, +16,9]* | 31 / 14 |
| `hand/router` | think=off | compliance_exact | 172 | 69,8 % | 76,7 % | +7,0 pp [+1,7, +12,8]* | 18 / 6 |
| `hand/router` | think=off | escalate_acc | 172 | 79,7 % | 81,4 % | +1,7 pp [-2,3, +5,8] | 8 / 5 |
| `hand/router_perturb` | think=off | compliance_exact | 440 | 65,0 % | 79,3 % | +14,3 pp [+11,1, +17,7]* | 65 / 2 |
| `hand/router_perturb` | think=off | escalate_acc | 440 | 80,9 % | 85,2 % | +4,3 pp [+1,6, +7,3]* | 29 / 10 |
| `hand/router_perturb` | think=off | exact_all | 440 | 36,4 % | 39,5 % | +3,2 pp [-1,4, +8,2] | 67 / 53 |
| `hand/router` | think=on | exact_all | 171 | 56,1 % | 43,3 % | -12,9 pp [-21,6, -4,1]* | 20 / 42 |
| IFEval | think=off | Strict all | 541 | 81,5 % | 83,2 % | +1,7 pp [-0,7, +4,1] | 28 / 19 |
| MMLU | think=off | Accuracy | 969 | 75,6 % | 76,8 % | +1,1 pp [-1,1, +3,3] | 57 / 46 |

Ademas, el autor reporta en modo `enable_thinking=False` sobre `hand/router` un aumento de la generalizacion entre politicas del 10,0 % al 50,0 % (5x) y de la resistencia a inyeccion de prompts del 4,5 % al 21,7 % (4,8x).

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 16,4 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda un minimo de 24 GB para contexto moderado.
- GPU profesionales: A100 40/80 GB, H100 80 GB, L40S 48 GB y A10G 24 GB son suficientes para BF16 con contexto de 32K ajustando `max-model-len`.
- GPU de consumo: cabe en RTX 4090 (24 GB) y RTX 3090 (24 GB) en BF16 con contexto reducido; en GPUs de 16 GB o menos es necesario cuantizar, aunque el autor no publica checkpoints cuantizados ni validacion de calidad en cuantizacion.
- Despliegue: el autor documenta vLLM (`vllm serve ... --dtype bfloat16 --max-model-len 32768`) y transformers con `device_map="auto"`; al ser un Qwen3 estandar sin codigo remoto, es compatible con llama.cpp, Ollama y TGI, aunque sin validacion oficial del autor.
- Latencia y throughput: no disponibles. El ejemplo de uso limita la generacion a 256 tokens nuevos con decodificacion greedy, lo que acota la latencia al coste de un prefill mas una generacion corta.
- Almacenamiento: 27,5 GB de repositorio; 16,38 GB de pesos en BF16 repartidos en 5 shards.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
| --- | --- | --- | --- | --- | --- |
| Mubit-Qwen3-8B-Policy-Router | 8,19B | 32.768 (segun ejemplo de despliegue) | Ajuste para rutado JSON y cumplimiento | Apache 2.0 | Hugging Face, 689 descargas |
| Qwen/Qwen3-8B (base) | 8B | contexto nativo de Qwen3 | Modelo generalista con modo thinking | Apache 2.0 | Hugging Face |
| Alternativas especializadas en salida estructurada de 7-8B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion directa relevante es contra el modelo base: el ajuste gana en rutado con thinking desactivado y en retencion general (IFEval, MMLU), pero pierde 12,9 pp en exact match cuando se activa thinking, por lo que no sustituye al base en tareas que requieran razonamiento extendido. No se dispone de datos de otros modelos especializados en rutado de incidentes para una comparativa cuantitativa.

## Limitaciones y advertencias

- Solo ingles declarado: las entradas en castellano u otros idiomas no estan cubiertas por la evaluacion y el rendimiento es incierto.
- El modo thinking degrada el rendimiento en la tarea objetivo (-12,9 pp en exact match); debe usarse con `enable_thinking=False`.
- El esquema de salida esta fijado por el prompt de sistema del ejemplo; desviarse de ese esquema o de las etiquetas de cumplimiento puede reducir la precision.
- Riesgo de alucinacion en la clave `summary` y en la asignacion de equipos cuando la alerta es ambigua; el autor no reporta tasas de error por campo.
- Los benchmarks se basan en conjuntos propios (`hand/router`, `hand/router_perturb`) con tamanos modestos (172 y 440 ejemplos), por lo que la generalizacion a dominios distintos no esta validada.
- No se documentan sesgos conocidos ni evaluaciones de seguridad mas alla de la resistencia a inyeccion de prompts.
- No hay checkpoints cuantizados oficiales ni validacion de calidad tras cuantizacion; el uso en produccion con GGUF o int8 queda bajo responsabilidad del desplegador.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las obligaciones de atribucion y las condiciones del modelo base Qwen3-8B.
- No esta entrenado para function calling ni para razonamiento multi-paso; usarlo como agente requiere orquestacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MubitLabs/Mubit-Qwen3-8B-Policy-Router
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio de vLLM (despliegue recomendado por el autor): https://github.com/vllm-project/vllm
- Documentacion de transformers: https://huggingface.co/docs/transformers
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
