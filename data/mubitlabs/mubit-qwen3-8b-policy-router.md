# MubitLabs/Mubit-Qwen3-8B-Policy-Router

## Resumen

Mubit-Qwen3-8B-Policy-Router es un ajuste fino de Qwen/Qwen3-8B orientado a una tarea muy concreta: el enrutamiento estructurado de incidencias y alertas en formato JSON, con etiquetado de cumplimiento normativo (PCI, PII, HIPAA, SOC2, GDPR) y resistencia a inyeccion de prompts. Lo desarrolla MubitLabs mediante una tecnica propia de "programacion en el espacio de pesos" (actualizaciones tipo highway 2D proyectadas sobre el subespacio nulo, integradas directamente en los pesos `.safetensors`, sin adaptadores en tiempo de ejecucion). El resultado es un checkpoint BF16 autonomo de 8.190 millones de parametros que se carga con `transformers` o vLLM sin dependencias adicionales.

Su relevancia practica esta en que mejora de forma medible el rendimiento del modelo base en modo no-thinking (`enable_thinking=False`), que es el regimen de baja latencia tipico de produccion: +9,9 pp en coincidencia exacta de esquema completo y +14,3 pp en robustez de cumplimiento bajo perturbaciones, con ganancias menores pero positivas en IFEval y MMLU. A cambio, degrada el modo thinking, por lo que no sustituye al modelo base en tareas que requieran cadena de razonamiento larga.

El modelo esta pensado para un unico pase rapido: recibe una alerta y devuelve un objeto JSON con severidad, equipo primario, equipos secundarios, flags de cumplimiento, escalado y resumen. Es, por tanto, una pieza de infraestructura para pipelines de triaje automatizado mas que un asistente generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3-8B), pesos BF16 sin adaptadores |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (configuracion recomendada en vLLM con `--max-model-len 32768`); contexto nativo del base Qwen3-8B: no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (el checkpoint publicado es BF16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); tamano del repo 27,5 GB |

## Arquitectura y entrenamiento

La base es Qwen3-8B, un transformer decoder-only denso de 8,19 mil millones de parametros con soporte nativo de modo thinking mediante etiquetas think. Sobre esa base, MubitLabs aplica lo que denomina "direct weight-space programming": actualizaciones de tipo highway en dos dimensiones, proyectadas sobre el subespacio nulo de representaciones (ROM-nullspace-projected), que se hornean directamente en los tensores `.safetensors`. No hay LoRA, adaptadores PEFT ni codigo remoto implicado (`trust_remote_code=False` en el ejemplo oficial).

La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esos datos figuran como no disponibles. Lo que si se documenta es el protocolo de evaluacion: decodificacion greedy (`temperature=0.0`), intervalos de confianza bootstrap pareados al 95 % y conjuntos de test propios (`hand/router` con n=172 y `hand/router_perturb` con n=440). La innovacion tecnica destacable es precisamente el metodo de edicion de pesos, que permite distribuir un unico artefacto estandar sin infraestructura de adaptadores, y el foco explicito en robustez frente a inyeccion de prompts y en el etiquetado de cumplimiento.

## Capacidades

- Generacion de JSON estructurado de un solo pase para triaje de incidencias: claves `severity`, `primary_team`, `secondary_teams`, `compliance_flags`, `escalate`, `summary`.
- Etiquetado de cumplimiento normativo: PCI, PII, HIPAA, SOC2 y GDPR.
- Resistencia a inyeccion de prompts en modo no-thinking (4,8x respecto al base segun la model card).
- Generalizacion entre politicas de enrutamiento distintas (5x en el benchmark propio).
- Decision de escalado (`escalate`) con precision del 85,2 % en el conjunto perturbado.
- Instrucciones generales e ingles conversacional preservados (IFEval 83,2 %).
- Conocimiento general preservado (MMLU 76,8 %).
- Soporte de tool calling / function calling: no documentado en la informacion disponible.
- Capacidades de agente multi-paso: no soportadas de forma fiable (el modelo esta disenado para un unico pase).
- Vision y audio: no disponibles.
- Multilingue: limitado a ingles.
- Modo thinking: tecnicamente presente (hereda las etiquetas think de Qwen3) pero contraindicado; el rendimiento cae en ese regimen.

## Casos de uso

- Triaje automatizado de alertas de produccion: el modelo recibe el texto de una alerta (por ejemplo, un webhook devolviendo HTTP 502) y devuelve un JSON con severidad y equipo responsable en un unico pase, lo que encaja en pipelines de on-call con latencia de milisegundos a segundos.
- Enrutamiento con conciencia de cumplimiento: al detectar menciones a datos de tarjetas o datos personales, emite los flags PCI o PII junto con el equipo destino, lo que permite dirigir el ticket al flujo regulatorio correcto sin post-procesado adicional.
- Defensa frente a inyeccion de prompts en entradas no confiables: su endurecimiento especifico (21,7 % frente a 4,5 % del base en el benchmark propio) lo hace util en bandejas de entrada donde el texto del usuario puede contener instrucciones maliciosas.
- Pre-filtro en sistemas de ticketing: clasificacion previa de incidencias antes de un LLM mayor, reduciendo coste y latencia del pipeline global al resolver el enrutamiento en un modelo de 8B.
- Generacion de payloads para automatizacion (SOAR): el JSON de salida se puede validar contra un esquema y alimentar directamente acciones como abrir un incidente en PagerDuty o escalar a un equipo secundario.
- Clasificacion de cumplimiento en lotes: etiquetado masivo de registros o logs para detectar exposicion de datos regulados, aprovechando que el modelo conserva MMLU e IFEval y no ha sufrido olvido catastrofico.
- Evaluacion de robustez de politicas internas: usar el conjunto de perturbaciones como banco de pruebas para comparar variantes de la politica de enrutamiento antes de desplegarlas.

## Benchmarks y rendimiento

Resultados publicados en la model card, decodificacion greedy (`temperature=0.0`), intervalos de confianza bootstrap pareados al 95 %; el asterisco indica significacion estadistica.

| Benchmark | Modo | Metrica | n | Base Qwen3-8B | Mubit Router-8B | Delta pareado [IC 95 %] | Gana / Pierde |
|---|---|---|---:|---:|---:|---|---:|
| hand/router | think=off | exact_all | 172 | 29,1 % | 39,0 % | +9,9 pp [+2,9, +16,9]* | 31 / 14 |
| hand/router | think=off | compliance_exact | 172 | 69,8 % | 76,7 % | +7,0 pp [+1,7, +12,8]* | 18 / 6 |
| hand/router | think=off | escalate_acc | 172 | 79,7 % | 81,4 % | +1,7 pp [-2,3, +5,8] | 8 / 5 |
| hand/router_perturb | think=off | compliance_exact | 440 | 65,0 % | 79,3 % | +14,3 pp [+11,1, +17,7]* | 65 / 2 |
| hand/router_perturb | think=off | escalate_acc | 440 | 80,9 % | 85,2 % | +4,3 pp [+1,6, +7,3]* | 29 / 10 |
| hand/router_perturb | think=off | exact_all | 440 | 36,4 % | 39,5 % | +3,2 pp [-1,4, +8,2] | 67 / 53 |
| hand/router | think=on | exact_all | 171 | 56,1 % | 43,3 % | -12,9 pp [-21,6, -4,1]* | 20 / 42 |
| IFEval | think=off | strict all | 541 | 81,5 % | 83,2 % | +1,7 pp [-0,7, +4,1] | 28 / 19 |
| MMLU | think=off | accuracy | 969 | 75,6 % | 76,8 % | +1,1 pp [-1,1, +3,3] | 57 / 46 |

Datos adicionales citados en la model card: resistencia a inyeccion de prompts 4,5 % → 21,7 % (4,8x) en `hand/router` think=off, y generalizacion entre politicas 10,0 % → 50,0 % (5x). En modo think=on la resistencia a inyeccion sube de 27,3 % a 36,4 %, pero el rendimiento global de enrutamiento cae.

## Requisitos de hardware

- VRAM para inferencia en BF16: aproximadamente 16,4 GB solo para pesos, mas overhead de KV cache; en la practica se recomienda un minimo de 24 GB para contexto corto y 40-48 GB para ventanas largas.
- GPU profesionales: A100 40/80 GB, H100 80 GB, L40S 48 GB; una sola GPU es suficiente para BF16 con contexto moderado.
- GPU de consumo: cabe en RTX 4090 (24 GB) y RTX 3090 (24 GB) en BF16 con contexto limitado; en GPUs de 16 GB requeriria cuantizacion, no documentada por el autor.
- Despliegue: vLLM (`vllm serve ... --dtype bfloat16 --max-model-len 32768`), transformers con `device_map="auto"`, y TGI por compatibilidad de tags (`text-generation-inference`, `endpoints_compatible`). No se publican pesos GGUF, por lo que llama.cpp y Ollama no estan soportados de forma directa salvo conversion manual.
- Latencia y throughput: no disponibles de forma numerica; la model card indica que el modo think=on implica aproximadamente 5x mas latencia, lo que situa el modo recomendado (think=off) como el de menor coste por peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mubit-Qwen3-8B-Policy-Router | 8,19 B | 32.768 (recomendado) | Enrutamiento JSON y cumplimiento, no-thinking | Apache 2.0 | Hugging Face, 648 descargas |
| Qwen/Qwen3-8B (base) | 8,19 B | no disponible en la informacion proporcionada | Modelo generalista con modo thinking | Apache 2.0 | Hugging Face |
| Alternativas especializadas en JSON estructurado de 7-8 B | no disponible | no disponible | Salida estructurada generica | no disponible | no disponible |

La comparacion mas relevante es contra su propio modelo base: Mubit mejora el enrutamiento y el cumplimiento en modo no-thinking a costa de degradar el modo thinking. No se dispone de datos de benchmarks frente a otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modo thinking contraindicado: usar `enable_thinking=True` degrada el enrutamiento (-12,9 pp en `exact_all`); el autor recomienda explicitamente no hacerlo y emplear el base Qwen3-8B si se necesita cadena de razonamiento.
- Enrutamiento libre sin politica: 0 % de acierto segun la model card; el modelo requiere un contexto de politica bien definido.
- Multi-turno largo: solo 10 % de acierto en enrutamiento multi-turno; esta disenado para un unico pase.
- Validacion obligatoria: siempre hay que validar el JSON emitido contra el esquema de produccion antes de actuar, ya que puede producir payloads invalidos.
- Solo ingles: no se ha entrenado ni evaluado en castellano ni en otros idiomas.
- Riesgo de alucinacion: no se documenta una evaluacion especifica de alucinacion; los datos de MMLU e IFEval son de retencion general, no de fidelidad factual en produccion.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion disponible.
- Seguridad: las suites HarmBench y XSTest no se han vuelto a ejecutar en este checkpoint v3, por lo que no hay garantias actualizadas de seguridad.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte; el modelo se distribuye "tal cual".
- Fecha de publicacion: el checkpoint figura creado el 29 de noviembre de 2026, dato que conviene verificar antes de adoptarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MubitLabs/Mubit-Qwen3-8B-Policy-Router
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Perfil del autor: https://huggingface.co/MubitLabs
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada.
