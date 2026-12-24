# jrvr16f84/onb-logic-copilot-qwen2.5-1.5b-instruct

## Resumen
ONB Logic Copilot es un "cartucho" neuro-simbólico publicado por el usuario jrvr16f84 sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct. No se trata de un modelo entrenado desde cero, sino de un paquete (formato `open-neural-bus`, ABI v1) que combina un adaptador LoRA sin fusionar, un sensor de intención en tres estados (IDLE/UNCERTAIN/FIRE), decodificación JSON restringida con XGrammar y un solucionador determinista de restricciones con Z3 (lógica QF_LIA) para resolver acertijos de rejilla lógica tipo ZebraLogic/Einstein.

El problema que aborda es la baja fiabilidad de los modelos pequeños en razonamiento lógico de restricciones: en lugar de pedir al LLM la respuesta final, el sistema traduce cada pista a una estructura JSON y delega la resolución en Z3, con un bucle acotado de reparación de pistas. Todo el proceso queda acotado por una política SQLite firmada (máximo 2 saltos de reparación y 500 ms de tiempo límite del solver).

Su relevancia actual es metodológica: demuestra que un modelo de 1.5B parámetros con un envoltorio simbólico bien diseñado puede superar ampliamente su rendimiento directo en tareas de satisfacción de restricciones, manteniendo el host congelado y sin deriva en modo inactivo. El paquete está firmado con Ed25519 y la licencia es Apache-2.0. El repositorio ocupa 0.0 GB, no tiene descargas ni likes y se publicó el 24 de diciembre de 2026.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformador denso (Qwen2.5-1.5B-Instruct como host congelado) + LoRA por capas y planificador neuro-simbólico externo (XGrammar + Z3) |
| Parámetros totales | 1.5B (modelo base); LoRA añadida de rango 16, alpha 32.0 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponibles en la información proporcionada |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (LoRA PEFT sin fusionar en `adapters/logic_lora/`, capas 17..27, proyecciones q/v); manifiestos YAML/JSON y perfiles `.pt` |

## Arquitectura y entrenamiento
El sistema se compone de varias piezas coordinadas bajo un plano de control con prioridad `SECURITY_OVERRIDE > PHASE_SCHEDULE (logic_copilot) > IDLE_PASSTHROUGH`. En modo inactivo o incierto, el backend no interviene y los logitos se devuelven sin modificación (deriva medida de 0.0). En modo FIRE, el sensor `logic_intent` (basado en `hidden_L16` y el último token del usuario) activa la traducción por pistas mediante JSON restringido con XGrammar, usando un esquema dinámico de enumeración de entidades por pista, con el `cid` inyectado de forma determinista en Python para garantizar cobertura del 100% de las pistas. Durante la decodificación puede modularse un LoRA de rango 16 y alpha 32.0 aplicado a las capas 17 a 27 sobre las proyecciones q/v, sin fusionar y sin modificar el prefijo KV del host. La resolución final se delega en Z3 (QF_LIA) con un bucle de reparación acotado a 2 saltos y un tiempo límite de 500 ms.

No se documentan detalles de datos de entrenamiento (composición del dataset, número de tokens, RLHF/DPO) para el adaptador LoRA. La información disponible indica que el cartucho excluye explícitamente la clave privada de firma, cachés de código, datos de entrenamiento y registros temporales. El sensor de intención está marcado como `offline_surrogate=true` y `qwen_model_backed=false` en su sobre de artefacto. Las métricas de calibración del sensor reportan un FPR de 0/500 y una sensibilidad positiva en held-out de 1.0 sobre 60 casos.

## Capacidades
- Traducción de pistas de acertijos de rejilla lógica (ZebraLogic/Einstein) a JSON restringido por pista mediante XGrammar, con esquema dinámico de entidades.
- Verificación y resolución determinista de problemas CSP de dominio finito con Z3 en lógica QF_LIA.
- Reparación acotada de pistas (hasta 2 saltos) y solución con restricciones bajo política firmada.
- Modo passthrough sin intervención (IDLE/UNCERTAIN) con preservación bit a bit de los logitos (deriva 0.0) y sin regresión en el comportamiento del host.
- Control de seguridad previo: bloqueo de prompts inseguros o inyecciones antes de traducir o invocar Z3.
- Modulación opcional mediante LoRA por capas sin fusionar (capas 17..27, q/v) durante la decodificación.
- No se documentan capacidades generales de visión, audio, razonamiento libre o generación abierta fuera del flujo lógico.

## Casos de uso
- Resolución de acertijos lógicos de rejilla: el sistema procesa cada pista con JSON restringido y delega la satisfacción en Z3 (QF_LIA), lo que evita los errores de conteo que sufre el LLM de 1.5B sin envoltorio.
- Verificación de especificaciones formales: sirve para comprobar sistemáticamente restricciones de tipo "a está al lado de b" o "c está a la izquierda de d" traduciéndolas a restricciones YAML/JSON y pasándolas al solver.
- Generación asistida de tests y ejercicios de lógica: puede producir iterativamente nuevas instancias y filtrar que sean satisfacibles y únicas gracias a la cobertura del 100% de las pistas.
- Evaluación de sistemas neuro-simbólicos: sirve como referencia reproducible para comparar arquitecturas que combinan LLM con verificadores simbólicos y medir la deriva nula en modo inactivo.
- Auditoría de prompts en flujos de traducción estructurada: el plano de control bloquea prompt injections antes de que lleguen al traductor o al solver, integrándose como capa de seguridad en pipelines de extracción de restricciones.
- Demostración de inferencia sin fusión de LoRA: el diseño permite estudiar el efecto de adaptadores por capas (17..27) en decodificación manteniendo el prefijo KV del host reutilizable, útil para trabajos de investigación en efficiency.

## Benchmarks y rendimiento

| Conjunto (ZebraLogicBench `grid_mode`) | Resueltos | Pistas exactas finales |
|---|---:|---:|
| Full 1.000 | 886/1.000 (88,6%) | 10.209/10.388 (98,28%) |
| Subconjunto Frozen-100 | 92/100 (92,0%) | 1.022/1.037 |
| Restantes 900 | 794/900 (88,2%) | 9.187/9.351 |

| Bucket de complejidad ((N!)^M) | N | Copilot | Pista exacta |
|---|---:|---:|---:|
| Small | 320 | 311/320 (97,2%) | 1.265/1.282 (98,67%) |
| Medium | 280 | 265/280 (94,6%) | 2.424/2.443 (99,22%) |
| Large | 200 | 172/200 (86,0%) | 2.578/2.619 (98,43%) |
| X-Large | 200 | 138/200 (69,0%) | 3.942/4.044 (97,48%) |

| Operador | Total | Exactas finales |
|---|---:|---:|
| adjacent | 499 | 499/499 (100,00%) |
| anywhere_left_of | 810 | 807/810 (99,63%) |
| anywhere_right_of | 765 | 763/765 (99,74%) |
| at_house_1_based | 1.217 | 1.217/1.217 (100,00%) |
| distance_eq | 521 | 513/521 (98,46%) |
| immediately_left_of | 1.043 | 1.033/1.043 (99,04%) |
| not_at_house_1_based | 1.284 | 1.272/1.284 (99,07%) |
| same_entity | 4.249 | 4.105/4.249 (96,61%) |

Taxonomía de fallos completos: `{"correct": 886, "under_constrained": 54, "unsat": 50, "wrong_solution": 10}`. En el subconjunto Frozen-100: `{"correct": 92, "under_constrained": 4, "unsat": 3, "wrong_solution": 1}`.

Líneas base medidas del modelo 1.5B sin envoltorio: Direct 0/100 y CoT 0/25 en el split congelado. Se reportan comparaciones publicadas del leaderboard de ZebraLogic con distinto conjunto de herramientas y prompting en `RESULTS.md`.

Actualizaciones de reparación: 95 casos, 4 acertijos rescatados a `unique_sat` correcto; una pista degradada estricta por intercambio semánticamente simétrico de operandos `same_entity` en un acertijo ya fallado, sin regresiones en acertijos resueltos.

## Requisitos de hardware
- VRAM estimada: no disponible en la información proporcionada. Como orientación derivada del tamaño base (1.5B), la inferencia en FP16 rondaría los 3-4 GB, pero el dato no está documentado por el autor.
- GPU recomendadas: no documentadas. La ejecución de certificación de 1.000 acertijos se realizó en Modal con GPU L4 (duración total de 2.006,42 s).
- GPU de consumo: no documentado si cabe en RTX 4090 u otras; por el tamaño base (1.5B) es presumible que sí, pero el dato no está confirmado.
- Opciones de despliegue: el paquete se distribuye en formato `open-neural-bus` con Crypto ABI v1 y requiere el repositorio `github.com/jrvrc/open-neural-bus`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos: latencia media por caso 1.968,8 ms (p95 4.582,0 ms); backend medio 1.837,6 ms; reparación media 251,5 ms. Procesado por lotes de 1.000 llamadas para 10.388 pistas (media 10,39 pistas por lote, máximo 29); fase de reparación con 261 llamadas y 537 filas de prompt.
- Verificación local: suite pytest con 691 pruebas superadas y 2 omitidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Enfoque | Contexto | Licencia |
|---|---:|---|---|---|
| ONB Logic Copilot (Qwen2.5-1.5B) | 1.5B + LoRA | Neuro-simbólico (XGrammar + Z3) | No disponible | Apache-2.0 |
| Qwen2.5-1.5B-Instruct | 1.5B | LLM conversacional puro | No disponible | Apache-2.0 |
| ZebraLogic + envoltorios publicados | No disponible | Leaderboard con prompting/tooling diverso | No disponible | No disponible |

No se dispone de resultados de benchmarks de modelos comparables en la información proporcionada más allá de las líneas base del propio modelo (1.5B Direct 0/100, CoT 0/25). Cualquier comparación con otros sistemas de resolución de restricciones requeriría datos no disponibles.

## Limitaciones y advertencias
- El sensor de intención es un sustituto offline (`offline_surrogate=true`, `qwen_model_backed=false`), por lo que la activación no está respaldada por el propio Qwen y puede no generalizar a dominios distintos de ZebraLogic.
- El sistema está especializado en acertijos lógicos de rejilla; no resuelve otras tareas de razonamiento general ni generación abierta.
- Riesgo de alucinación en el modelo base en modo passthrough cuando el sensor no dispara o en prompts fuera de dominio; el envoltorio simbólico no protege esas rutas.
- 54/1.000 casos terminan `under_constrained` y 50/1.000 `unsat` en la certificación completa; la cobertura del 100% de pistas no implica que todas las instancias sean resueltas.
- Los datos de idiomas, contexto y cuantizaciones no están disponibles y no se puede asumir su comportamiento en español o en contextos largos.
- La ejecución de certificación incurrió en un sobrecoste de 0,05 USD (1,90 frente al tope de 1,85) y en un fallo de ruta de checkpoint local; ambos documentados en `RESULTS.md`.
- La licencia Apache-2.0 permite uso comercial, pero al tratarse de un cartucho firmado y de un formato propietario con ABI v1, la integración en producción exige validar los checksums SHA-256 y la firma Ed25519; omitir esa verificación invalida las garantías de seguridad declaradas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso extendido ni de soporte de la comunidad.

## Enlaces
- Hugging Face: https://huggingface.co/jrvr16f84/onb-logic-copilot-qwen2.5-1.5b-instruct
- Repositorio del proyecto: https://github.com/jrvrc/open-neural-bus
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset de evaluación: https://huggingface.co/datasets/allenai/ZebraLogicBench
