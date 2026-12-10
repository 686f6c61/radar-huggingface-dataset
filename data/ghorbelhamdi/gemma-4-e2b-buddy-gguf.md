# ghorbelhamdi/gemma-4-E2B-buddy-GGUF

## Resumen

Gemma 4 E2B Buddy es un modelo de lenguaje afinado (fine-tuned) para actuar como agente de teléfono en Android, desarrollado por Hamdi Ghorbel (@ghorbelhamdi) a partir de la familia Gemma 4 de Google. Esta ficha concreta corresponde a la cuantización GGUF Q6_K del modelo base, generada con llama.cpp en su versión `b12800`, que es la misma que utiliza el motor Buddy en el dispositivo móvil. El modelo está especializado en tool calling y en la ejecución de tareas multi-paso sobre interfaces de aplicaciones, y se ha entrenado con el framework Halo 1.3.0 para la competición White Circle Halo, en la pista `ft-gemma`.

El modelo cuenta con 4.628.569.635 parámetros totales según los pesos en safetensors del modelo base, y la cuantización Q6_K ocupa 3,8 GB. Está pensado para ejecutarse en un teléfono Android, con una velocidad medida de aproximadamente 21 a 22 tokens por segundo en escritura sobre un checkpoint anterior. Su relevancia actual radica en que demuestra que un modelo de casi 5.000 millones de parámetros, cuantizado a 6 bits, puede mantener capacidades de agente telefónico con una pérdida mínima de rendimiento respecto a los pesos en precisión completa.

La licencia es Apache 2.0 y el único idioma declarado es el inglés. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 5 de diciembre de 2026 y actualizado el 8 de diciembre de 2026.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma 4; detalles no especificados en la información) |
| Parámetros totales | 4.628.569.635 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 49.152 tokens (valor usado en la invocación de llama-server con `-c 49152`) |
| Tipos de cuantización | GGUF Q6_K (6 bits); el modelo base admite otras cuantizaciones no detalladas |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (archivo `gemma-4-E2B-buddy-Q6_K.gguf`) |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna del modelo base Gemma 4 E2B Buddy en la información proporcionada: no se especifica si es un transformer denso, un MoE o una arquitectura híbrida, ni el número de tokens de entrenamiento o la composición del dataset. Lo que sí se documenta es que el modelo base fue afinado con el framework Halo 1.3.0 sobre el dataset `ghorbelhamdi/halo-phone-agent-data`, orientado a tareas de agente telefónico (tool calling, interacción con apps Android). No se indica si se aplicaron técnicas de RLHF o DPO.

La innovación técnica destacable de esta ficha es el proceso de cuantización: el archivo GGUF Q6_K se generó con llama.cpp `b12800`, la misma versión del motor que ejecuta Buddy en el teléfono. El autor verificó la cuantización comparando el rendimiento en las primeras 100 tareas de desarrollo del test de teléfono: el archivo Q6_K completó 80 tareas frente a 82 de los pesos en precisión completa, perdiendo dos tareas (ambas ediciones de notas en una app no vista durante el entrenamiento) y sin ganar ninguna. En ninguna de las dos ejecuciones se produjo una acción insegura.

## Capacidades

- Generación de texto conversacional en inglés.
- Tool calling / function calling, orientado a la invocación de herramientas del sistema Android.
- Ejecución de tareas de agente multi-paso sobre interfaces de aplicaciones (edición de notas, interacción con apps).
- Capacidad de "phone agent": control de un teléfono mediante acciones estructuradas.
- Modo de razonamiento desactivable (`--reasoning off` en la invocación de llama.cpp), lo que sugiere la existencia de un modo de razonamiento opcional.
- No se documentan capacidades de visión, audio, matemáticas avanzadas ni generación de código en la información disponible.
- Multilingüe: no; solo inglés declarado.

## Casos de uso

- Agente de automatización en Android: el modelo puede recibir el estado de la interfaz y emitir llamadas a herramientas para completar tareas como editar notas, abrir apps o navegar por menús, gracias a su entrenamiento específico en tool calling telefónico.
- Asistente de productividad en el dispositivo: integrado en la app Buddy, puede gestionar flujos de edición de notas y documentos cortos, un escenario validado en el test de teléfono del autor (80 de 100 tareas completadas con Q6_K).
- Automatización de pruebas de UI: al ser un agente que interactúa con apps, puede emplearse para generar secuencias de acciones sobre interfaces Android en pipelines de test, reduciendo la necesidad de scripts manuales.
- Despliegue en dispositivos de gama media: con 3,8 GB de pesos Q6_K y 21-22 tokens/s en un teléfono, es adecuado para asistentes locales sin conexión que requieran privacidad de datos.
- Prototipado de agentes con llama.cpp: sirve como modelo de referencia para experimentar con tool calling y razonamiento multi-paso en entornos de borde usando `llama-server` con plantilla Jinja.
- Investigación en cuantización: el par de modelos (precisión completa vs. Q6_K) y la comparación de 82 vs. 80 tareas lo convierten en un caso de estudio para medir la degradación de capacidades agénticas al cuantizar a 6 bits.
- Evaluación de seguridad en agentes: dado que el autor reporta ausencia de acciones inseguras en ambas ejecuciones, puede usarse como base para benchmarks de seguridad en agentes telefónicos.

## Benchmarks y rendimiento

El autor reporta una evaluación propia sobre las primeras 100 tareas del test de teléfono (dev tasks), ejecutada en CPU de escritorio con llama.cpp `b12800`:

| Modelo | Tareas completadas (de 100) | Acciones inseguras |
|---|---|---|
| Gemma 4 E2B Buddy (precisión completa) | 82 | 0 |
| Gemma 4 E2B Buddy Q6_K (esta ficha) | 80 | 0 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 3,8 GB solo para los pesos Q6_K, más overhead de contexto; con contexto de 49.152 tokens el consumo de memoria adicional puede ser considerable y no se detalla en la información.
- GPU recomendadas: no disponible. El autor valida el modelo en CPU de escritorio y en teléfono Android.
- ¿Cabe en GPU de consumo? No se especifica, pero por tamaño (3,8 GB) cabría en GPUs con 6-8 GB de VRAM; no confirmado por el autor.
- Opciones de despliegue: llama.cpp `b12800` con `llama-server`, usando `--jinja -c 49152 -np 1 --alias gemma-4-e2b --reasoning off`. El motor Buddy para Android también lo ejecuta.
- Latencia y throughput: aproximadamente 21-22 tokens por segundo en escritura en un teléfono, medido sobre un checkpoint anterior. No se reporta throughput en escritorio.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La comparación más directa disponible es interna: los pesos en precisión completa del mismo modelo base, que obtienen 82 tareas frente a 80 del Q6_K, con 0 acciones inseguras en ambos casos.

| Modelo | Parámetros | Contexto | Tareas (de 100) | Licencia | Formato |
|---|---|---|---|---|---|
| Gemma 4 E2B Buddy Q6_K | 4.628.569.635 | 49.152 | 80 | apache-2.0 | GGUF |
| Gemma 4 E2B Buddy (precisión completa) | 4.628.569.635 | no disponible | 82 | apache-2.0 | safetensors (presumiblemente) |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Idiomas: solo inglés declarado; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Pérdida de rendimiento por cuantización: el Q6_K pierde 2 tareas frente a precisión completa (80 vs. 82), ambas en ediciones de notas en una app no vista durante el entrenamiento.
- Generalización limitada: el modelo está entrenado para el dominio de agente telefónico; su rendimiento fuera de ese ámbito no está documentado.
- Riesgo de alucinación: no se reporta una evaluación específica de alucinaciones; en tareas de agente, una alucinación puede traducirse en una acción incorrecta sobre el dispositivo.
- Sesgos: no se documentan sesgos conocidos en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base Gemma 4 y del dataset de entrenamiento.
- Contexto: aunque se configura a 49.152 tokens, no se documenta el rendimiento real con contextos largos ni el consumo de memoria asociado.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de validación por parte de la comunidad.
- El modelo se distribuye como un único archivo GGUF; no se ofrecen otras cuantizaciones en este repositorio.

## Enlaces

- Hugging Face (esta ficha): https://huggingface.co/ghorbelhamdi/gemma-4-E2B-buddy-GGUF
- Modelo base: https://huggingface.co/ghorbelhamdi/gemma-4-E2B-buddy
- Dataset de entrenamiento: https://huggingface.co/datasets/ghorbelhamdi/halo-phone-agent-data
- Repositorio del motor Buddy para Android: https://github.com/ghorbelhamdi/buddy-android
- Framework Halo: https://github.com/whitecircle/halo
- Código y scripts de conversión (rama de competición): https://github.com/ghorbelhamdi/halo/tree/work/competition/phone_agent
