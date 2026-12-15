# Lysandra999/Watch-Senik-0.3B-Dec

## Resumen
Watch-Senik-0.3B-Dec es un modelo de decisión de tipo router, de aproximadamente 0,3B de parámetros, desarrollado por Nikolas Perez para el ecosistema Watch Senik AI. Su función no es la generación de texto libre, sino la clasificación y el enrutado de intenciones en un único paso (single-pass) para un asistente de reloj inteligente conectado por BLE y atajos móviles. Resuelve el problema de mapear una entrada del usuario a una de varias decisiones tipadas: seleccionar una herramienta de reloj, determinar si se requiere acción de hardware, asignar una expresión, decidir si escalar a un modelo mayor y estimar la urgencia de la notificación.

El modelo se distribuye en formato safetensors bajo licencia Apache 2.0, con un tamaño de repositorio de 0,8 GB y soporte declarado únicamente para inglés. La model card reporta una puntuación de evaluación held-out de 9/9, sin detallar el conjunto de evaluación ni la metodología. El autor lo presenta como parte de una familia más amplia de modelos Senik, con varios modelos "flagship" de acceso restringido mediante pago y otros de acceso público gratuito.

La relevancia de este modelo radica en su enfoque de "decision routing" para edge AI: en lugar de ejecutar un LLM generativo completo en el reloj o en el móvil, se emplea un modelo pequeño especializado que produce salidas estructuradas y tipadas, lo que reduce latencia y consumo en dispositivos con recursos limitados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de decisión/router; la model card no detalla la arquitectura base) |
| Parámetros totales | ~0,3B (según el nombre del modelo) |
| Parámetros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (artefactos: `adapter/adapter_model.safetensors`, `base/model.safetensors`, `decision_head.safetensors`) |

## Arquitectura y entrenamiento
La información disponible no describe la arquitectura interna del modelo. Los artefactos publicados sugieren una estructura compuesta por una base (`base/model.safetensors`), un adaptador (`adapter/adapter_model.safetensors`) y una cabeza de decisión (`decision_head.safetensors`), lo que apunta a un esquema de ajuste fino con adaptador sobre un modelo base más una cabeza específica de clasificación. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO.

El modelo define cinco "decision topics" con salidas tipadas: `primary_tool` (elección entre 11 clases: `heart_rate`, `set_timer`, `set_alarm`, `sync_time`, `change_expression`, `switch_face`, `find_watch`, `set_step_goal`, `set_dnd`, `watch_status`, `general_chat`), `needs_watch_tool` (booleano tipo "noul" para distinguir acción BLE de chat puro), `expression_mood` (elección entre 11 expresiones), `escalate_to_full_senik` (booleano para decidir entre `Mini-Senik-0.3B` local y `Senik-Quantum-1.7B`) y `urgency` (puntuación de 0 a 3 para prioridad de notificación con conciencia de horas de silencio). La model card incluye además una sección sobre un "Quantum-Influenced Anti-Abliteration & Integrity Seal" con atestación en hardware IBM Quantum (`ibm_kingston`, job `dc26eadhdvas73bln6og`), sin detalles técnicos verificables sobre su implementación.

## Capacidades
- Enrutado de intenciones en un solo paso hacia 11 herramientas de reloj inteligente.
- Clasificación binaria (tipo "noul") para decidir si se requiere una acción de hardware BLE frente a chat puro o modismos de falso positivo.
- Selección de expresión/mood del reloj entre 11 clases.
- Decisión de escalado entre un modelo local pequeño y uno mayor (`Senik-Quantum-1.7B`).
- Puntuación de urgencia en escala 0 a 3 para priorizar notificaciones según horas de silencio.
- Salidas estructuradas y tipadas (`choice`, `noul`, `score`), adecuadas para consumo programático.
- Soporte de tool calling: no como capacidad generativa, sino como salida de clasificación de herramienta.
- Capacidades multilingües: limitadas al inglés.
- Capacidades especiales: no se declaran visión, audio ni modo de razonamiento extendido.

## Casos de uso
- Enrutado de comandos en reloj inteligente: el modelo recibe la transcripción de una orden del usuario y devuelve la herramienta correspondiente (`set_timer`, `heart_rate`, etc.), evitando ejecutar un LLM generativo en el dispositivo y reduciendo la latencia en un dispositivo con recursos limitados.
- Control de acciones BLE: la salida `needs_watch_tool` permite decidir si la petición requiere comunicación con el hardware del reloj o si puede resolverse como conversación, filtrando modismos que podrían activar acciones por error.
- Gestión de notificaciones: la puntuación `urgency` (0 a 3) con conciencia de horas de silencio permite priorizar alertas en el reloj o silenciarlas según el contexto, integrándose en la lógica de notificaciones del sistema.
- Escalado selectivo a modelos mayores: `escalate_to_full_senik` decide cuándo derivar una consulta compleja a `Senik-Quantum-1.7B`, manteniendo la mayoría del tráfico en el modelo local de 0,3B y reservando el modelo mayor para casos que lo requieran.
- Personalización de la esfera del reloj: `expression_mood` y `switch_face` / `change_expression` permiten cambiar la expresión o el aspecto de la esfera mediante comandos de voz, con una clasificación directa entre 11 opciones.
- Integración en atajos móviles: el modelo puede actuar como router en flujos de atajos (shortcuts) del móvil, clasificando la entrada y despachando a la acción adecuada sin necesidad de un servidor remoto, gracias a su tamaño reducido y formato safetensors.
- Filtro de falsos positivos en wake-word: combinado con `Senik-Wake-STT-Small`, la clase `needs_watch_tool` y la detección de modismos permiten descartar activaciones espurias antes de ejecutar una acción de hardware.

## Benchmarks y rendimiento
La model card reporta únicamente una puntuación de evaluación held-out de 9/9, sin especificar el conjunto de evaluación, el número de muestras ni la metodología. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

| Benchmark | Resultado | Notas |
|---|---|---|
| Held-out eval (autor) | 9/9 | Conjunto y metodología no disponibles |

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la model card; por el tamaño (~0,3B de parámetros) y el repo de 0,8 GB, es plausible que quepa en GPUs de consumo, pero no hay datos oficiales.
- GPU recomendadas: no disponibles.
- Cabe en GPU de consumo: no confirmado explícitamente; el tamaño del repositorio (0,8 GB) sugiere que sí, pero no hay especificación oficial.
- Opciones de despliegue: no se documentan (no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. La model card menciona otros modelos de la familia Senik (`Senik-Omni-Morph-1.7B-Hybrid`, `Senik-Omni-Morph-2B-Dense`, `Senik-Quantum-1.7B`, `Mini-Senik-0.3B`), pero no ofrece una comparativa técnica con parámetros, contexto y rendimiento de cada uno.

| Modelo | Parámetros | Contexto | Licencia | Acceso |
|---|---|---|---|---|
| Watch-Senik-0.3B-Dec | ~0,3B | no disponible | Apache 2.0 | Público gratuito |
| Senik-Omni-Morph-1.7B-Hybrid | 1,7B | no disponible | no disponible | Restringido ($1) |
| Senik-Omni-Morph-2B-Dense | 2B | no disponible | no disponible | Restringido ($1) |
| Senik-Quantum-1.7B | 1,7B | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan sesgos específicos; al ser un modelo de clasificación entrenado para un dominio muy acotado, puede fallar ante entradas fuera de distribución.
- Riesgo de alucinación: bajo en el sentido generativo (no produce texto libre), pero existe riesgo de clasificación errónea en las salidas tipadas, especialmente en entradas ambiguas o modismos.
- Limitaciones de contexto e idioma: solo inglés; no se especifica la longitud de contexto, lo que impide evaluar su comportamiento con entradas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la model card incluye afirmaciones sobre un "Quantum-Influenced Anti-Abliteration & Integrity Seal" y atestaciones en hardware IBM Quantum cuya verificabilidad técnica no está documentada; conviene tratarlas con cautela.
- Caveats para producción: la evaluación reportada (9/9) carece de metodología pública; el pipeline no está declarado en Hugging Face; no hay documentación de cuantizaciones ni de opciones de despliegue; el modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- La model card incluye enlaces a una página de pago (Stripe) y a modelos "flagship" restringidos; esto no afecta a la licencia del modelo aquí descrito, pero debe considerarse al evaluar el ecosistema del autor.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Lysandra999/Watch-Senik-0.3B-Dec
- Página oficial y demos: https://senik-ai-official.netlify.app
- Modelo flagship híbrido: https://huggingface.co/Lysandra999/Senik-Omni-Morph-1.7B-Hybrid
- Modelo flagship denso: https://huggingface.co/Lysandra999/Senik-Omni-Morph-2B-Dense
- Checkout (acceso a flagships): https://buy.stripe.com/00w6oG9dO5wvd3XfAQ4Vy00
- Voz neuronal 82M: https://huggingface.co/Lysandra999/Senik-Voice-82M
- Voz expresiva 0.5B: https://huggingface.co/Lysandra999/Senik-Voice-Expressive-0.5B
- STT wake-word: https://huggingface.co/Lysandra999/Senik-Wake-STT-Small
