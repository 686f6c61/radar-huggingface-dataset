# krystv/decision-q1-2b

## Resumen

decision-q1-2b es un modelo de decisión de 2B parámetros desarrollado por el usuario krystv, pensado para ejecutarse en local (on-device) y orientado a triaje de seguridad y otras decisiones tipadas. No es un modelo generativo: en lugar de producir texto libre, devuelve probabilidades calibradas para un conjunto de preguntas estructuradas en una única pasada hacia delante (forward pass). Se construye a partir de Qwen3.5-2B, sustituyendo la cabeza de lenguaje por una cabeza de esquema conjunta y adaptando el backbone con LoRA.

El modelo aborda un problema concreto: muchas tareas operativas (triaje de alertas, moderación, control de acceso, gating de acciones de agentes) requieren una decisión rápida, auditable y con confianza calibrada, no una respuesta en lenguaje natural. Al emitir tablas de probabilidad en lugar de texto, el resultado es determinista, registrable y reproducible.

Es relevante ahora porque permite desplegar triaje de seguridad totalmente en hardware propio, sin enviar logs ni alertas a APIs externas, con un consumo de VRAM de unos 6 GB en cuantización de 4 bits. La licencia es Apache 2.0 y el checkpoint se publicó en noviembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Gated DeltaNet y atención (base Qwen3.5-2B) con cabeza de esquema conjunta; adaptación LoRA |
| Parametros totales | 2B (modelo base); adaptador LoRA de unos 128 MB y cabeza conjunta de unos 58 MB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | 4-bit NF4 para el backbone; cabeza conjunta y temperaturas en FP32; opción `--no-4bit` para mayor precisión |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA y cabeza conjunta); pesos base descargados por separado |

## Arquitectura y entrenamiento

El modelo parte de unsloth/Qwen3.5-2B, un transformer híbrido que combina Gated DeltaNet y mecanismos de atención, e incluye una torre de visión. La adaptación se realiza con LoRA (r = 32, alpha = 32, sin dropout) sobre las proyecciones de atención, DeltaNet y MLP del modelo de lenguaje. La cabeza de lenguaje original se reemplaza por una cabeza de esquema conjunta de anchura 512, 4 capas, 8 cabezas y feed-forward de 2048, con entrada de tamaño oculto 2048, que lee los marcadores de opción de los estados ocultos finales.

El checkpoint resulta de una fusión en espacio de pesos multiobjetivo con pesos `[prior, s2a, s2b] = [0.0, 0.7, 0.3]`. La calibración se aplica mediante escalado de temperatura por tipo de pregunta, almacenado en `unsloth_decision_config.json`. La entrada de imagen es de 280 x 280 píxeles. No se detalla en la información disponible el volumen de tokens de entrenamiento ni la composición exacta del dataset, ni si hubo RLHF o DPO.

## Capacidades

- Decisión tipada con cuatro tipos de salida: `choice` (probabilidad sobre opciones etiquetadas), `score` (distribución sobre escala ordinal más puntuación esperada), `noul` (probabilidad verdadero/falso) y `box` (zona, distribuciones de borde y caja delimitadora sobre entrada de imagen).
- Respuesta a varias preguntas, incluidas varias consultas `box`, en una sola pasada.
- Salida con probabilidades y valor de confianza por respuesta, lo que permite enrutar casos de baja confianza.
- Entrada de estado en JSON o texto, opcionalmente con imágenes.
- Capacidad de visión mediante la torre del modelo base (entrada 280 x 280).
- No genera texto libre: su salida es una tabla de probabilidades.
- Soporte multilingüe limitado al inglés según la model card.
- No se documenta soporte de tool calling ni de razonamiento multi-paso en el sentido de agentes generativos; su función es el gating de acciones de agentes mediante preguntas `noul`.

## Casos de uso

- Triaje de alertas e incidentes: con preguntas `choice` (ignorar / monitorizar / step-up / aislar) y `score` de severidad, el modelo devuelve en una pasada la acción recomendada y su probabilidad, permitiendo umbrales de confianza para escalar a un analista.
- Filtrado de phishing y spam: una pregunta `noul` sobre si el mensaje es malicioso ofrece una probabilidad calibrada que se puede comparar con un umbral operativo.
- Gestión de solicitudes de acceso y permisos: preguntas `choice` (aprobar / denegar / escalar) y `noul` (requiere revisión humana) permiten automatizar decisiones rutinarias y derivar las dudosas.
- Gating de acciones de agentes: una pregunta `noul` sobre si una llamada a herramienta es segura de ejecutar actúa como barrera determinista antes de permitir la acción.
- Moderación de contenido y abuso: preguntas `choice` o `noul` sobre categorías de política, con salida registrable y reproducible.
- Localización de elementos en interfaz: consultas `box` sobre capturas de imagen (por ejemplo, localizar un control deslizante) para automatización de pruebas o asistentes de interfaz.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse en hardware propio, logs y mensajes no salen del perímetro, lo que encaja en auditoría y cumplimiento.

## Benchmarks y rendimiento

Los datos disponibles provienen de `jev_summary.json` del propio repositorio, con tamaños de muestra pequeños (150 filas por suite de dominio y 100 por conjunto público), por lo que diferencias de pocos puntos quedan dentro del ruido.

| Conjunto | Resultado |
|---|---|
| sms_spam | 98,0% |
| civil_comments | 93,0% |

El autor indica que este checkpoint no se ha evaluado en conjuntos de datos de seguridad dedicados. No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks generativos en la información disponible, ya que el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada: unos 6 GB con cuantización de 4 bits (backbone en NF4, cabeza y temperaturas en FP32), lo que permite su uso en GPU de portátil.
- GPU recomendadas: no se especifican modelos concretos; se requiere una GPU NVIDIA con CUDA.
- Compatibilidad con GPU de consumo: sí, con aproximadamente 6 GB de VRAM en 4 bits; el runner no soporta CPU ni Apple Silicon.
- Sistemas operativos: Linux y Windows.
- Opciones de despliegue: runner propio `decision_engine.py` (con `--serve` para HTTP, `POST /v1/systemone`), `--text-only` para descargar la torre de visión a CPU y `--merge-16bit DIR` para exportar un checkpoint fusionado de 16 bits. Requiere una build de `unsloth` que incluya `FastDecisionModel` (probado con `unsloth 2026.10.6`).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. Como referencia estructural, el modelo se basa en Qwen3.5-2B, pero no se ofrecen métricas comparativas frente a alternativas de decisión tipada.

| Modelo | Parámetros | Contexto | Tipo de salida | Licencia |
|---|---|---|---|---|
| decision-q1-2b | 2B | 2048 | Probabilidades tipadas | apache-2.0 |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No evaluado en conjuntos de datos de seguridad dedicados; el autor recomienda validar con datos etiquetados propios antes de confiar en él y mantener supervisión humana en acciones destructivas.
- Tamaños de muestra pequeños en la evaluación (150 y 100 filas), lo que limita la significación estadística de las diferencias observadas.
- Solo soporta inglés según la model card; el rendimiento en otros idiomas no está documentado.
- Ventana de contexto de 2048 tokens, que restringe la cantidad de estado que se puede pasar por consulta.
- Requiere GPU NVIDIA con CUDA; no hay soporte para CPU ni Apple Silicon en el runner.
- Dependencia de una build específica de `unsloth` con `FastDecisionModel`, lo que puede complicar la reproducibilidad.
- Riesgo de calibración deficiente fuera de la distribución de entrenamiento; los umbrales de confianza deben ajustarse con datos propios.
- No se documentan sesgos conocidos ni tasas de alucinación; al no generar texto, el riesgo de alucinación textual no aplica, pero sí el de decisiones erróneas con alta confianza.
- Licencia Apache 2.0, que permite uso comercial con las obligaciones habituales de atribución y avisos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/krystv/decision-q1-2b
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-2B
