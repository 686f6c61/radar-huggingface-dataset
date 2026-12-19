# kunalkushwaha/gpt-oss-20b-appsec-lora-r64

## Resumen

`kunalkushwaha/gpt-oss-20b-appsec-lora-r64` es un adaptador LoRA de rango 16 (α=32) sobre el modelo base `openai/gpt-oss-20b` de OpenAI, entrenado por el usuario kunalkushwaha para la competición White Circle Halo (track `ft-gpt-oss`). El adaptador convierte el modelo base en un auditor de seguridad de aplicaciones web no destructivo: el modelo opera cuatro herramientas (`http`, `bash`, `file_read`, `file_write`) una llamada por turno dentro de los canales harmony propios de gpt-oss, razona en el canal `analysis` y cierra la tarea con un informe en texto plano cuyas citas (códigos de estado, cabeceras, fragmentos de cuerpo) deben proceder de salidas de herramienta realmente observadas.

El entrenamiento se realizó con Halo 1.3.0 SFT sobre 364 trayectorias multiturno auditadas, destiladas de DeepSeek V4.1 Flash contra 17 aplicaciones vulnerables en sandbox (Juice Shop, DVWA, VAmPI, crAPI, WebGoat, entre otras). El adaptador se publica bajo licencia Apache-2.0 y se distribuye en formato PEFT/safetensors, con checkpoints en `checkpoint-34` y `checkpoint-51`.

Su relevancia es acotada: es un adaptador de nicho para evaluación de seguridad asistida por agentes, no un modelo generalista. Resulta útil para investigadores que quieran reproducir el pipeline de auditoría con tool calling sobre gpt-oss-20b sin reentrenar, aunque el conjunto de evaluación es pequeño (24 tareas) y el repositorio ocupa 91,9 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer MoE `openai/gpt-oss-20b`; proyecciones de atención, r=16, α=32 |
| Parametros totales | No disponible para el adaptador; el modelo base gpt-oss-20b tiene del orden de 20 000 millones (dato del nombre del modelo, no confirmado en la información proporcionada) |
| Parametros activos | No disponible |
| Longitud de contexto | 16 384 tokens (max_length de entrenamiento) |
| Tipos de cuantizacion | No disponible (el adaptador se entrenó en bf16; la cuantización dependería del despliegue del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (PEFT: `adapter_config.json`, `adapter_model.safetensors`) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `openai/gpt-oss-20b`, un modelo de mezcla de expertos (MoE) según la información del entrenamiento (`moe_expert_token_counts.json`, `router_aux_loss_coef 0.001`). El LoRA tiene rango 16 y α=32 sobre las proyecciones de atención. El entrenamiento usó `attn_implementation flash_attention_2`, bf16, 3 épocas, batch efectivo 8, learning rate 1e-4 con schedule coseno, warmup 32, semilla 42 y `max_length` 16 384. Se empleó la plantilla `gpt-oss-harmony.jinja` con enmascaramiento solo de completación en cada turno del asistente (`<|start|>assistant`).

Los datos consisten en 364 trayectorias multiturno auditadas, destiladas de DeepSeek V4.1 Flash vía la API de Mistral, generadas contra 17 aplicaciones vulnerables en sandbox: Juice Shop, DVWA, VAmPI, crAPI, Hackazon, DVGA, DVWS, Broken Crystals, PyGoat, NodeGoat, bWAPP, SQLi-Labs, VulnerableApp, vAPI, SKF Labs, BodgeIt y WebGoat. Cada trayectoria superó una comprobación determinista de evidencias y un modelo juez antes de ser aceptada. No se menciona RLHF ni DPO. La innovación técnica destacable es el uso de los canales harmony del modelo base (`analysis`, `commentary to=functions.*`, `final`) para estructurar el razonamiento y las llamadas a herramientas, con una llamada por turno.

## Capacidades

- Generación de texto y razonamiento estructurado en canales harmony (etiquetas think en el canal `analysis`).
- Llamada a herramientas (tool calling) sobre cuatro funciones: `http`, `bash`, `file_read` y `file_write`, una por turno.
- Ejecución de agentes multiturno orientados a auditoría de seguridad web.
- Generación de informes finales en texto plano con evidencias citadas procedentes de salidas de herramientas observadas.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades de visión, audio o matemáticas avanzadas: no disponibles.

## Casos de uso

- Auditoría de seguridad web automatizada en entornos autorizados: el adaptador guía al modelo a inspeccionar endpoints con `http`, leer ficheros de configuración con `file_read` y documentar hallazgos con evidencias verificables, lo que reduce las alucinaciones en informes de vulnerabilidades.
- Evaluación de aplicaciones de formación (DVWA, Juice Shop, WebGoat): el modelo puede ejecutar el flujo completo de reconocimiento, prueba mínima no destructiva y redacción de informe sobre entornos de laboratorio.
- Integración en pipelines de pentesting asistido: mediante vLLM con `--enable-lora` se puede servir el adaptador junto al modelo base y exponerlo como agente de auditoría en un orquestador interno.
- Generación de pruebas de concepto mínimas: el modelo está entrenado para usar marcadores desechables (cuentas temporales, marcadores de eco/aritmética) en lugar de explotaciones destructivas, adecuado para validar hallazgos en preproducción.
- Formación de analistas de seguridad: las trayectorias generadas sirven como material de estudio estructurado con razonamiento explícito en el canal `analysis`.
- Investigación sobre agentes con tool calling en modelos MoE: el adaptador es un caso reproducible de ajuste fino con enmascaramiento de completación y canales harmony, útil para estudiar cómo se comporta gpt-oss-20b como agente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a `competition/submission.yaml` y `competition/SUBMISSION.md` para los números de la evaluación (24 tareas retenidas sobre BodgeIt, WebGoat y una aplicación Flask generada, con dos controles negativos por tarea), pero esos ficheros no están incluidos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del modelo base gpt-oss-20b y de la cuantización elegida.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: vLLM con `--enable-lora --lora-modules target=<ruta>/checkpoint-51`; transformers con `PeftModel.from_pretrained` sobre `openai/gpt-oss-20b` en bfloat16.
- Latencia y throughput estimados: no disponibles.
- Nota: el repositorio ocupa 91,9 GB, lo que incluye checkpoints y artefactos de entrenamiento; el adaptador en sí es mucho más pequeño.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de rendimiento ni de modelos comparables en la misma categoría (adaptadores LoRA de auditoría de seguridad sobre gpt-oss-20b).

## Limitaciones y advertencias

- Conjunto de evaluación pequeño: 24 tareas retenidas, y una tarea vale cuatro puntos, por lo que la señal estadística es limitada.
- Diseño no destructivo por construcción: no cubre persistencia, denegación de servicio ni reinicios de base de datos; las pruebas se limitan a PoC mínimas (una cuenta desechable, marcadores de eco/aritmética).
- Uso ético y legal: debe emplearse únicamente en sistemas para los que se tenga autorización explícita de pruebas.
- Riesgo de alucinación en informes: aunque el entrenamiento exige evidencias observadas, no hay garantía formal de que el modelo no cite fragmentos no vistos.
- Idiomas soportados no documentados; el prompt de sistema y el esquema de herramientas provienen de `competition/appsec_inspect/prompts.py`, no incluido en la información disponible.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base (`openai/gpt-oss-20b`) tiene su propia licencia que debe verificarse por separado.
- Dependencia fuerte del harness: el adaptador espera el prompt de sistema y el esquema de herramientas específicos; fuera de ese contexto su comportamiento puede degradarse.
- Sin descargas ni likes registrados en el momento de la consulta; proyecto de competición sin validación externa conocida.

## Enlaces

- Hugging Face: https://huggingface.co/kunalkushwaha/gpt-oss-20b-appsec-lora-r64
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Adaptador alternativo: `kunalkushwaha/gpt-oss-20b-appsec-lora` (referenciado en la model card, sin URL explícita en la información proporcionada)
- Repositorio de la competición (referenciado en la model card, sin URL explícita): `competition/appsec_inspect/`, `competition/submission.yaml`, `competition/SUBMISSION.md`
