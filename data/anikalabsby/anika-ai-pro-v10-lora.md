# anikalabsby/anika-ai-pro-v10-lora

## Resumen

Anika AI Pro v1.0 (`anika-ai-pro-v10-lora`) es un adaptador LoRA de PEFT publicado por `anikalabsby` que se aplica sobre el modelo base `unsloth/gemma-4-E2B-it-unsloth-bnb-4bit`, una version cuantizada en 4 bits de la familia Gemma 4 E2B afinada por Unsloth. El adaptador se ha entrenado sobre el dataset propio `anikalabsby/anika-mega-dataset-v10` (211.858 filas de entrenamiento) con el objetivo de reforzar el rendimiento en bielorruso y ruso, ademas de mantener capacidades de codigo y conversacion en ingles.

Se trata del tercer checkpoint de un entrenamiento secuencial en tres fases (1.200 pasos totales, 19.200 ejemplos efectivos), con un total de 48.316.416 parametros entrenables sobre 5.152.613.920 (un 0,94 % del total). La relevancia practica del repositorio reside en que documenta de forma transparente las metricas de `eval_loss` por fase (descenso monotono de 1,1942 a 1,065) y los resultados de pruebas cualitativas, incluyendo las limitaciones reconocidas en ortografia bielorrusa.

El repositorio ocupa 0,6 GB, se distribuye bajo licencia Apache 2.0 y esta pensado para cargarse con la libreria `peft` junto al modelo base cuantizado, no como un modelo autonomo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4 E2B) con adaptador LoRA/PEFT |
| Parametros totales | 5.152.613.920 (modelo base); adaptador: 48.316.416 entrenables (0,94 %) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Base en 4 bits (bnb-4bit via Unsloth); adaptador en pesos PEFT sin cuantizar |
| Idiomas soportados | Bielorruso (be), ruso (ru), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (PEFT/LoRA) |

Hiperparametros de entrenamiento del adaptador: LoRA con rango 32 y alpha 64, tokenizador con 24 entradas en `added_tokens_decoder`, y formato de chat con etiquetas de turno `<|turn>user` y `<|turn>model`.

## Arquitectura y entrenamiento

El adaptador se ha entrenado con Unsloth `FastModel` sobre la variante cuantizada en 4 bits de Gemma 4 E2B. Solo se actualizan las capas de texto; las capas de vision y audio permanecen congeladas. El entrenamiento emplea `train_on_responses_only`, de modo que la perdida se calcula unicamente sobre las respuestas del asistente y no sobre los turnos de usuario.

El proceso se divide en tres fases secuenciales sobre el dataset `anika-mega-dataset-v10`:

- Fase 1 (`phase1/`): shards 0-20.000, 300 pasos (4.800 ejemplos), `lr=1.5e-4`, 52,3 minutos, `train_loss=1.0690`.
- Fase 2 (`phase2/`): shards 4.800-24.800 con sobremuestreo `BE ×2` (25.108 ejemplos), 400 pasos (6.400 ejemplos), `lr=9e-5`, 66,4 minutos, `train_loss=1.0362`.
- Fase 3 (raiz del repositorio): shards 24.800-44.800 con sobremuestreo `BE ×2` (25.174 ejemplos), 500 pasos (8.000 ejemplos), `lr=6e-5`, 79,4 minutos, `train_loss=1.0154`.

El sobremuestreo de datos bielorrusos por factor 2 en las fases 2 y 3 busca compensar la escasez de corpus limpios en ese idioma. No se documentan tecnicas de RLHF ni DPO, ni detalles sobre decodificacion especulativa o atencion lineal en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en bielorruso, ruso e ingles.
- Generacion de codigo: la prueba cualitativa con `merge_intervals` produce una funcion completa con comprobacion de lista vacia, ordenacion, fusion, explicacion de casos limite y evaluacion de complejidad `O(n log n)`.
- Razonamiento conversacional y respuestas de apoyo en ruso (por ejemplo, consejos ante fatiga).
- Turnos de chat multi-idioma con plantilla de turnos personalizada (`<|turn>user` / `<|turn>model`).
- Capacidades heredadas del modelo base Gemma 4 E2B, aunque las capas de vision y audio han permanecido congeladas durante el ajuste.
- Soporte de tool calling, function calling y razonamiento multi-paso: no documentado de forma especifica en la informacion disponible.

## Casos de uso

- Chat de atencion al ciudadano en bielorruso: el adaptador esta ajustado con datos nativos y sobremuestreo `BE ×2`, lo que permite mantener conversaciones en bielorruso cuando el modelo base tiene un soporte mas debil.
- Soporte tecnico en ruso: respuestas conversacionales con consejos concretos y tono natural, validado en la prueba cualitativa de apoyo ante fatiga.
- Asistente de programacion en ingles: genera funciones completas con explicacion de casos limite y complejidad algoritmica, util en herramientas de autocompletado o revision de codigo.
- Generacion de ejemplos y material didactico en bielorruso: util para ampliar corpus y practicas linguisticas, siempre con revision humana por los errores ortograficos documentados.
- Chatbot multilingue con deteccion implicita de idioma: cubre be/ru/en en un unico adaptador, adecuado para entornos con usuarios mixtos.
- Prototipado en entornos con poca VRAM: al ser un adaptador sobre un base en 4 bits, puede desplegarse en GPUs consumer y sirve para validar producto antes de escalar a un modelo mayor.
- Generacion de codigo asistida en pipelines internos: integrable como microservicio de PEFT con la plantilla de turnos documentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor si documenta metricas de perdida por fase sobre un corte de validacion de 150 filas (50 be / 50 ru / 50 en) ejecutado en una Tesla T4:

| Fase | Paso de fase (total) | `train_loss` | `eval_loss` |
|---|---:|---:|---:|
| Phase 1 | 100 (100) | 1.0321 | 1.1942 |
| Phase 1 | 200 (200) | 0.9762 | 1.1539 |
| Phase 1 | 300 (300) | 0.8735 | 1.1456 |
| Phase 2 | 100 (400) | 1.0418 | 1.1255 |
| Phase 2 | 200 (500) | 0.9993 | 1.1083 |
| Phase 2 | 300 (600) | 1.0425 | 1.0953 |
| Phase 2 | 400 (700) | 1.0411 | 1.0919 |
| Phase 3 | 100 (800) | 1.049 | 1.092 |
| Phase 3 | 200 (900) | 1.019 | 1.079 |
| Phase 3 | 300 (1.000) | 0.9758 | 1.071 |
| Phase 3 | 400 (1.100) | 0.9604 | 1.066 |
| Phase 3 | 500 (1.200) | 1.036 | 1.065 |

Descenso total de `eval_loss`: 1,1942 a 1,065 (-0,1292).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio documenta entrenamiento en una Tesla T4, GPU de 16 GB, sobre el base cuantizado en 4 bits y un adaptador de ~48 M de parametros.
- GPU recomendadas: no documentadas; la T4 es suficiente segun los tiempos de entrenamiento reportados (entre 52 y 80 minutos por fase).
- GPU consumer: el base en 4 bits y el adaptador de 0,6 GB sugieren viabilidad en GPUs consumer con 8-16 GB, aunque no hay confirmacion oficial.
- Opciones de despliegue: `peft` es la libreria declarada; integracion con Unsloth para carga y fusion del adaptador. vLLM, llama.cpp, Ollama y TGI no estan documentados para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Anika AI Pro v1.0 LoRA | 5,15 B base + 48,3 M adaptador | No disponible | `eval_loss` 1,065 en corte propio | Apache 2.0 | Hugging Face |
| `unsloth/gemma-4-E2B-it-unsloth-bnb-4bit` | 5,15 B (4 bits) | No disponible | No disponible | No disponible | Hugging Face |
| Gemma 4 E2B (base original) | No disponible | No disponible | No disponible | No disponible | No disponible |
| Adaptadores LoRA para bielorruso en Gemma | No disponible | No disponible | No disponible | No disponible | No disponible |

La informacion proporcionada no incluye comparativas oficiales con modelos alternativos; se recomienda evaluar directamente sobre el caso de uso concreto antes de adoptar el adaptador en produccion.

## Limitaciones y advertencias

- Limitacion reconocida en ortografia bielorrusa: el modelo no resuelve correctamente la regla `у/ў`; el autor atribuye el fallo a la falta de datasets bielorrusos limpios en Hugging Face.
- Errores gramaticales persistentes en bielorruso tras la fase 3: ejemplos citados como `я плануеў`, `па прафесіяналаму`, `сериал`, `распавясціце`.
- Riesgo de alucinacion propio de modelos de 5 B con datos de ajuste acotados: no hay mediciones publicas de fidelidad.
- La longitud de contexto no se documenta, por lo que no se puede garantizar rendimiento en conversaciones largas.
- El repositorio contiene solo el adaptador; es necesario emparejarlo con `unsloth/gemma-4-E2B-it-unsloth-bnb-4bit` y respetar la licencia Apache 2.0 del conjunto.
- Las capas de vision y audio estan congeladas, por lo que la calidad multimodal no se ha mejorado respecto al base.
- El formato de chat emplea etiquetas de turno personalizadas (`<|turn>user` / `<|turn>model`): integrar sin respetar la plantilla degrada la calidad de las respuestas.
- No hay informacion sobre sesgos demograficos ni linguisticos del corpus `anika-mega-dataset-v10`.
- Recomendado para prototipos y entornos de investigacion; en produccion conviene validar con revision humana y pruebas en el dominio objetivo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/anikalabsby/anika-ai-pro-v10-lora
- Modelo base: https://huggingface.co/unsloth/gemma-4-E2B-it-unsloth-bnb-4bit
- Dataset de entrenamiento: https://huggingface.co/datasets/anikalabsby/anika-mega-dataset-v10
- No se han encontrado otros enlaces (paper, blog, demo o repositorio) en la informacion disponible.
