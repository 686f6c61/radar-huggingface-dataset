# gabsthl/ministral-3-8b-formfill-v3.1-lora

## Resumen

Ministral 3 8B form-filling v3.1 es un adaptador LoRA de ajuste supervisado (SFT) construido sobre el modelo base mistralai/Ministral-3-8B-Instruct-2512-BF16. Lo desarrolla el usuario gabsthl en el contexto de la competición White Circle Halo (pista ft-mistral) y su propósito es muy concreto: asistir a personas recién llegadas a Alemania en la cumplimentación de formularios oficiales, manteniendo la conversación en el idioma del usuario (portugués, inglés o alemán) y devolviendo al final el formulario relleno como JSON.

El adaptador no modifica el modelo base en su totalidad: cubre únicamente las proyecciones de atención y MLP del modelo de lenguaje, sin tocar la torre de visión. Se entrenó con el framework Halo sobre 3.209 filas de un dataset de diálogos de form-filling, con rango LoRA 64, alpha 128 y una única pasada de 200 pasos sobre una H200 en Modal, en 586 segundos.

Su relevancia es doble: por un lado demuestra un caso de uso vertical muy específico (extracción estructurada de datos mediante diálogo multi-turno con control estricto de lo que el usuario declara); por otro, publica una evaluación propia con métricas de corrección estricta ("fully correct" y "clean") que separan formularios vistos en entrenamiento de formularios no vistos, lo que permite juzgar la generalización real del adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Mistral) con adaptador LoRA sobre proyecciones de atención y MLP |
| Parametros totales | 8B en el modelo base; el adaptador LoRA ocupa 0,4 GB en el repositorio |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 6.144 tokens de longitud máxima de entrenamiento (contexto nativo del modelo base no disponible) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantización depende del modelo base) |
| Idiomas soportados | aleman (de), portugues (pt), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); existe un repositorio fusionado gabsthl/ministral-3-8b-formfill-v3.1 listo para transformers |

## Arquitectura y entrenamiento

El adaptador se aplica sobre mistralai/Ministral-3-8B-Instruct-2512-BF16 (revision fb3313d27dd71163eb24636a1845883489b542f2), un transformer decoder-only de 8.000 millones de parámetros con torre de visión que el adaptador no modifica. El LoRA usa r=64, alpha=128, learning rate 1e-4 con schedule coseno y 5 pasos de warm-up, 16 conversaciones por paso, 200 pasos totales y una sola pasada sobre 3.209 filas. La longitud máxima es de 6.144 tokens y la pérdida se calcula únicamente sobre los turnos del asistente. El entrenamiento se ejecutó en una H200 en Modal durante 586 segundos, con semilla 42 y una pérdida final de entrenamiento de 0,379. Se seleccionó el checkpoint del paso 100 de 200 según una regla fijada sobre el split `dev` antes de conocer ninguna puntuación de la v3.1.

Los datos provienen del dataset gabsthl/german-formfill-dialogs-sft-v3.1 (3.209 filas; 2.227 diálogos de form-filling generados con DeepSeek-V4.1-Flash-1017 como asistente y Qwen3-30B-A3B-Instruct-2507 como usuario, ambos servidos en Nebius Token Factory, más filas generales y de habilidades). El prompt de sistema del formulario se construye con `gen/prompt.py` del repositorio de código y el modelo fue entrenado con ese prompt exacto. La reproducibilidad es alta pero no bit a bit: los kernels de GPU no son deterministas, y un reentrenamiento limpio alcanzó una similitud coseno de 0,994 con los pesos publicados.

## Capacidades

- Diálogo multi-turno de cumplimentación de formularios: pregunta campo a campo, acepta solo valores declarados por el usuario, repregunta ante respuestas parciales o vagas y cierra con el formulario en JSON.
- Multilingüe en tres idiomas: mantiene la conversación en portugués, inglés o alemán según el idioma del usuario.
- Control estricto de fidelidad: no inventa valores que el usuario no haya declarado; la evaluación "fully correct" exige que cada campo contenga el valor declarado y nada más.
- Gestión de grupos de campos y aplicabilidad: la métrica "clean" penaliza repreguntar campos ya respondidos, preguntar campos que no aplican o preguntar varios grupos a la vez.
- Generación de texto general y razonamiento: conserva las capacidades del modelo base (GSM8K, MMLU, IFEval-style) con ligeras variaciones respecto al base.
- Soporte de tool calling / function calling: no disponible de forma explícita en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible de forma explícita; el flujo es conversacional y acotado al formulario.
- Capacidades de visión: el modelo base tiene torre de visión, pero el adaptador no la cubre, por lo que no se puede asumir mejora alguna en tareas visuales.
- Restricción explícita: no ofrece asesoramiento legal.

## Casos de uso

- Onboarding administrativo de inmigrantes: el modelo conduce una entrevista en el idioma materno del usuario (portugués, inglés o alemán) para rellenar formularios alemanes de registro, y devuelve el JSON listo para revisión humana. Es adecuado porque su entrenamiento está centrado exactamente en ese flujo y en no aceptar valores no declarados.
- Extracción estructurada mediante diálogo: en lugar de pedir al usuario que rellene un formulario web, se le conversa y el modelo construye el JSON campo a campo. Útil en aplicaciones de atención ciudadana o servicios sociales.
- Asistencia en ventanilla o kiosco: integrado en un terminal de autoservicio, guía al usuario en su idioma y produce un formulario pre-relleno que el funcionario valida antes de presentarlo.
- Pre-rellenado de solicitudes en portales públicos: el modelo genera el JSON de campos a partir de una conversación y un backend lo inyecta en el formulario oficial, reduciendo errores de transcripción.
- Evaluación de calidad de flujos conversacionales: el propio adaptador y su script de evaluación (`python -m eval.run`) sirven como referencia para medir sistemas de form-filling con usuarios simulados y métricas estrictas de corrección.
- Prototipado de asistentes verticales con LoRA: al ser un adaptador pequeño (0,4 GB) sobre un base de 8B, es un ejemplo reproducible para equipos que quieran adaptar un modelo a un dominio acotado con un único GPU y pocas horas de entrenamiento.
- Formación de personal de acogida: simulación de entrevistas con usuarios sintéticos para entrenar a trabajadores sociales en la recogida correcta de datos.

## Benchmarks y rendimiento

Evaluación propia del autor con usuario simulado por script, media de semillas 1-3, temperatura 0,3 y top-p 0,95. Split `test` sellado: 150 diálogos (60 sobre 4 formularios vistos en entrenamiento y 90 sobre 2 formularios no vistos). Formato "fully correct / clean":

| Modelo | test, usuario difícil | fresh, usuario difícil | test, usuario estándar | fresh, usuario estándar |
|---|---|---|---|---|
| Base | .42 / .08 | .40 / .10 | .48 / .15 | .47 / .14 |
| Este modelo | .74 / .69 | .75 / .64 | .78 / .78 | .76 / .71 |

Dato destacado: diálogos "clean" con usuario difícil en `test`, 8,0 % para el base y 68,7 % para este modelo.

Comprobación general, 1.120 ítems, una ejecución cada uno (base / este modelo):

| Benchmark | Base | Este modelo |
|---|---|---|
| GSM8K | .958 | .943 |
| MMLU | .680 | .725 |
| IFEval-style | .877 | .953 |
| GSM8K sellado adicional (918 ítems) | .938 | .928 |

## Requisitos de hardware

- El adaptador LoRA pesa 0,4 GB; el modelo base de 8B requiere su propio espacio en VRAM según precisión y cuantización.
- Entrenamiento validado en una sola H200 (586 s); no se documentan otras GPU para entrenamiento.
- Inferencia: no se publican cifras de VRAM ni de throughput. Como referencia de orden de magnitud para un base de 8B, se necesita una GPU con al menos 16-24 GB en cuantización de 4-8 bits y 24-48 GB en BF16; estas cifras son estimaciones y no datos del autor.
- Cabe en GPU de consumo (RTX 4090, RTX 3090) si se cuantiza el modelo base; no confirmado por el autor.
- Despliegue: la model card menciona `transformers` con PEFT o el repositorio fusionado; también se puede usar vLLM, llama.cpp u Ollama con el modelo fusionado o cuantizado, aunque no se documenta soporte explícito.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Ministral 3 8B form-filling v3.1) | 8B (base) + LoRA | 6.144 tokens de entrenamiento | Form-filling alemán multi-turno | Apache-2.0 | Hugging Face (adaptador y fusionado) |
| Ministral-3-8B-Instruct-2512 (base) | 8B | no disponible | Asistente general | Apache-2.0 | Hugging Face |
| Modelo profesor (DeepSeek-V4.1-Flash-1017) | no disponible | no disponible | Generación de datos y referencia de calidad | MIT | Nebius Token Factory |

El autor indica que el modelo profesor es mejor en todos los splits completos, aunque no publica la tabla comparativa con sus cifras. No se dispone de comparación con otros adaptadores de form-filling de la misma categoría.

## Limitaciones y advertencias

- Solo se ha probado con usuarios simulados, sobre formularios alemanes y en un único tipo de GPU; no se ha validado con personas reales.
- En formularios no vistos la corrección "clean" baja a 0,56 frente a 0,85 en formularios vistos (usuario difícil, `test` y `fresh` agrupados).
- Los resultados en formularios nuevos varían según la semilla de entrenamiento (clean 0,60-0,80 en un formulario de `dev` no visto entre las semillas 42-44); la semilla 42, que corresponde a este adaptador, fue la mejor de las tres.
- Puede no detectar un cambio de idioma que el usuario haga sin pedirlo, o saltarse un campo y no volver a él.
- No es un asesor legal; el autor recomienda revisar cada formulario relleno antes de presentarlo.
- Riesgo de alucinación: mitigado por diseño (solo acepta valores declarados), pero no eliminado; la evaluación mide exactamente ese fallo y no es perfecta.
- Sesgos conocidos: no documentados por el autor.
- Licencia: Apache-2.0 para el adaptador, siguiendo la del modelo base. Los datos de entrenamiento incluyen salidas de DeepSeek-V4.1-Flash-1017 (MIT) y Qwen3-30B-A3B-Instruct-2507 (Apache-2.0), además de filas de UltraChat 200k y Aya Dataset; conviene revisar la dataset card para obligaciones de atribución.
- El adaptador no cubre la torre de visión del modelo base; no debe usarse para tareas visuales esperando la mejora del ajuste.
- En producción, usar el prompt de sistema generado por `gen/prompt.py`; el modelo fue entrenado con ese prompt y otros formatos pueden degradar el comportamiento.

## Enlaces

- Adaptador LoRA: https://huggingface.co/gabsthl/ministral-3-8b-formfill-v3.1-lora
- Modelo fusionado: https://huggingface.co/gabsthl/ministral-3-8b-formfill-v3.1
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/gabsthl/german-formfill-dialogs-sft-v3.1
- Repositorio de código y framework Halo: https://github.com/whitecircle/halo
- Competición White Circle Halo: no disponible (no se proporciona URL directa)
