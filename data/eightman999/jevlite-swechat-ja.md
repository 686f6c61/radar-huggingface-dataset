# eightman999/jevlite-swechat-ja

## Resumen

JevLite-SWEChat-JA es una cabeza de decisión tipada (typed-decision head) para enrutamiento y revisión de sesiones de agentes de código, desarrollada por eightman999. No es un modelo generativo: se construye sobre el encoder `sbintuitions/modernbert-ja-130m` (130 millones de parámetros) y produce probabilidades agrupadas por softmax sobre etiquetas discretas para cuatro preguntas predefinidas de una sesión de agente. Resuelve un problema muy concreto en pipelines de agentes: decidir antes de ejecutar un turno si hará falta una herramienta y cuánta complejidad tendrá, y decidir después del turno si el usuario va a corregir y qué acción tomar a continuación.

El modelo se entrena sobre el dataset SWE-chat (SALT-NLP), con etiquetas derivadas de forma determinista del ground truth: recuento de herramientas entre prompts y la anotación `prompt_pushback` del prompt siguiente del usuario. La relevancia actual está en el control de coste y latencia de agentes de código: un router ligero que cabe en el Apple Neural Engine con latencias de milisegundos permite saltarse turnos innecesarios o anticipar correcciones sin invocar un LLM grande.

La arquitectura es un encoder ModernBERT con una cabeza lineal por etiqueta y un esquema de pregunta embebido como tokens marcadores. El paquete incluye pesos PyTorch y conversiones Core ML (fp16) para el runtime Open Jev / JevLite. La licencia es ODC-BY y los idiomas declarados son japonés e inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder ModernBERT (typed-decision) con cabeza lineal por etiqueta y softmax agrupado |
| Parámetros totales | 130 millones (modelo base `sbintuitions/modernbert-ja-130m`) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (max_len de entrenamiento; buckets Core ML de 128, 256 y 512) |
| Tipos de cuantización | fp16 en las conversiones Core ML; checkpoint PyTorch sin cuantizar declarada |
| Idiomas soportados | japonés (ja) e inglés (en) |
| Licencia | ODC-BY |
| Formato de pesos | PyTorch checkpoint (state dict del encoder, registros de preguntas/etiquetas y temperaturas); Core ML `.mlpackage` (fp16) |

## Arquitectura y entrenamiento

JevLite es una arquitectura typed-decision: el encoder ModernBERT lee un estado de sesión junto con un esquema de pregunta embebido (texto de la pregunta y etiquetas candidatas como tokens marcadores) y una cabeza lineal por etiqueta produce probabilidades mediante softmax agrupado para cada pregunta. El modelo no genera texto; emite decisiones discretas con confianza calibrada. Las cuatro preguntas son `tool_needed` (sí/no), `complexity` (0-3), `needs_correction` (sí/no) y `next_action` (correction / continue / done). Las etiquetas se derivan de forma determinista del ground truth de SWE-chat: recuento de herramientas entre prompts y la anotación `prompt_pushback` del prompt de usuario siguiente.

El entrenamiento usó 64.000 estados muestreados de forma disjunta por sesión de SWE-chat (incluidas las 5.275 filas del pool japonés), 6.000 de validación y 12.000 de test, con max_len 512, 3 épocas, batch 16, learning rate 3e-5 y checkpoint de mejor validación. Se ajustaron temperaturas por tipo de pregunta sobre validación: [1.4, 1.3, 1.4]. La conversión Core ML usa el exportador de Open Jev (fp16, arquitectura orientada a ANE, objetivo de despliegue macOS 26) con buckets de longitud fija de 128, 256 y 512.

## Capacidades

- Clasificación de decisión tipada: responde cuatro preguntas discretas sobre una sesión de agente de código, sin generar texto libre.
- Enrutamiento previo al turno: predice si la petición del usuario requerirá ejecución de herramientas (`tool_needed`) y el número esperado de llamadas (`complexity`: 0 = ninguna, 1 = 1-3, 2 = 4-12, 3 = 13+).
- Revisión posterior al turno: predice si el usuario corregirá al asistente (`needs_correction`) y la acción siguiente (`next_action`: correction / continue / done).
- Confianza calibrada: temperaturas ajustadas por pregunta y ECE calibrado (0.009 en `needs_correction`, 0.039 en `tool_needed`), lo que permite enrutamiento por umbral de confianza.
- Enrutamiento por confianza: a umbral 0.90 alcanza 26,1 % de cobertura con 0.942 de accuracy.
- Multilingüe limitado: entrenado con prompts en japonés e inglés, aunque el estado de sesión es mayoritariamente en inglés.
- Inferencia en Apple Neural Engine: paquetes Core ML con latencias de milisegundos y paridad con la referencia PyTorch.
- No soporta tool calling, agentes multi-paso, visión, audio ni generación de texto; es exclusivamente un clasificador de decisión.

## Casos de uso

- Enrutamiento de coste en agentes de código: antes de ejecutar un turno, usar `tool_needed` y `complexity` para decidir si se invoca un LLM grande o se responde directamente, y para presupuestar el número de llamadas a herramientas; con 4,7 ms de latencia en ANE el coste de la decisión es despreciable.
- Control de bucles de corrección: tras cada turno del asistente, `needs_correction` y `next_action` permiten anticipar si el usuario va a rechazar la respuesta y decidir si continuar, corregir o cerrar la sesión, reduciendo turnos desperdiciados.
- Gate de ejecución en pipelines CI/CD de agentes: integrar el modelo como filtro previo que descarte peticiones triviales (complexity 0) antes de invocar herramientas costosas, con umbral de confianza 0.90 para mantener 0.942 de accuracy en el 26,1 % de casos cubiertos.
- Enrutamiento de sesiones en asistentes de código con soporte japonés: usar el pool japonés de SWE-chat (5.275 filas) para clasificar sesiones con prompts en japonés, asumiendo el rendimiento inferior en `complexity` (acc ~0.44) en ese idioma.
- Telemetría y análisis de sesiones: aplicar el modelo de forma retrospectiva sobre logs de sesiones para etiquetar automáticamente complejidad y necesidad de corrección, alimentando métricas de calidad del agente.
- Despliegue en dispositivo (macOS): ejecutar los paquetes Core ML residentes en el ANE de un MacBook Pro (M2 Max) para clasificar decisiones en local sin enviar estados de sesión a la nube, con latencias de 4,7-18,9 ms según la longitud de secuencia.
- Orquestación de agentes multi-herramienta: usar `complexity` para seleccionar el modelo o el presupuesto de herramientas adecuado por turno, y `next_action` para gestionar transiciones de estado en el orquestador.

## Benchmarks y rendimiento

Resultados en el split de test reservado (12.000 decisiones, temperaturas calibradas):

| Pregunta | Accuracy | Macro F1 | Baseline mayoritaria |
|---|---|---|---|
| tool_needed | 0.824 | 0.823 | 0.509 |
| complexity | 0.596 | 0.485 | 0.491 |
| needs_correction | 0.609 | 0.603 | 0.549 |
| next_action | 0.540 | 0.497 | 0.451 |

Enrutamiento por confianza: a umbral 0.90, 26,1 % de cobertura con 0.942 de accuracy. ECE calibrado: `needs_correction` 0.009, `tool_needed` 0.039.

Latencia Core ML en MacBook Pro (M2 Max, Neural Engine, mediana de `token_logits`): 4,7 ms (secuencia 128), 7,7 ms (256) y 18,9 ms (512). La concordancia de decisión con la referencia PyTorch fue del 100 % en 120 decisiones reservadas (error absoluto máximo de logit 0.015, MAE de confianza 0.0003).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 130 millones de parámetros en fp16 el checkpoint ronda los 260 MB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; el modelo está orientado a Apple Neural Engine (ANE) vía Core ML y a ejecución PyTorch en CPU/GPU.
- Cabe en GPU consumer: sí, por tamaño (130 M de parámetros); no hay requisitos publicados específicos.
- Opciones de despliegue: runtime Open Jev / JevLite (`JevLite.from_checkpoint`) para PyTorch y paquetes Core ML (`coreml/jevlite-128.mlpackage`, `jevlite-256.mlpackage`, `jevlite-512.mlpackage`) para ANE. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 4,7 / 7,7 / 18,9 ms por paquete Core ML en M2 Max; la primera carga compila para ANE y tarda unos 7-13 s por paquete, por lo que los paquetes deben permanecer residentes. Throughput no disponible.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la información disponible. El modelo es una cabeza de clasificación específica sobre ModernBERT-JA de 130 M, sin alternativas equivalentes documentadas en la model card.

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JevLite-SWEChat-JA | 130 M | 512 | Clasificación de decisión de sesión de agente | ODC-BY | Hugging Face |
| no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- `needs_correction` hereda el techo de anotación de `prompt_pushback` (acuerdo inter-anotador reportado ~0.79), lo que limita su accuracy máxima alcanzable.
- `complexity` rinde peor en sesiones con prompts en japonés (acc ~0.44) porque los estados de sesión son mayoritariamente logs de herramientas en inglés independientemente del idioma del prompt.
- El modelo se entrenó con la mezcla de agentes de SWE-chat (con fuerte peso de Claude Code); la transferencia a otros harness de agentes no está medida.
- No genera texto ni soporta tool calling, agentes multi-paso, visión o audio: es un clasificador de decisión y debe integrarse en un orquestador externo.
- Riesgo de alucinación no aplica en el sentido generativo, pero las decisiones pueden ser erróneas con confianza alta fuera de la distribución de entrenamiento; se recomienda usar el umbral de confianza (0.90) y monitorizar la cobertura.
- Licencia ODC-BY: permite uso comercial con atribución; conviene revisar los términos exactos de ODC-BY y las condiciones del dataset SWE-chat y del modelo base `sbintuitions/modernbert-ja-130m`.
- El despliegue Core ML requiere macOS 26 como objetivo y compilación inicial de 7-13 s por paquete; no está pensado para carga efímera.
- El modelo tiene 21 descargas y 0 likes en el momento de la ficha, lo que indica validación comunitaria muy limitada.

## Enlaces

- [Hugging Face: eightman999/jevlite-swechat-ja](https://huggingface.co/eightman999/jevlite-swechat-ja)
- [Modelo base: sbintuitions/modernbert-ja-130m](https://huggingface.co/sbintuitions/modernbert-ja-130m)
- [Dataset: SALT-NLP/SWE-chat](https://huggingface.co/datasets/SALT-NLP/SWE-chat)
- No se han encontrado papers, blogs, repositorios o demos adicionales en la información proporcionada.
