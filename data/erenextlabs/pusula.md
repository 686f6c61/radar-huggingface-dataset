# erenextlabs/pusula

## Resumen

Pusula es un motor de decisión en código abierto para turco desarrollado por Eren Ext Labs. Se construye como un adaptador LoRA (rango 32) sobre el modelo base `vllm-sr/d3-ultra` (27B parámetros, licencia Apache-2.0) y se especializa en responder preguntas tipadas sobre mensajes: cómo enrutar una solicitud, qué urgencia tiene, si requiere intervención humana o si contiene una inyección de prompt.

A diferencia de un modelo generativo, Pusula devuelve en un único forward pass una distribución de probabilidad sobre las opciones de cada pregunta, sin generar texto. Esto lo hace adecuado para pipelines de clasificación y enrutamiento de baja latencia en atención al cliente, triaje de incidencias y moderación de contenido en turco.

La versión actual es v2.1 (22 de diciembre de 2026), con revisiones anteriores disponibles (`v2.0`, `v1.0`, `v1.0-onizleme`). El repositorio ocupa 5,3 GB e incluye el adaptador LoRA y el código de lectura (*code readout*).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con adaptador LoRA (rango 32) sobre `vllm-sr/d3-ultra` |
| Parametros totales | Modelo base de 27B; adaptador LoRA de rango 32 (~0,9 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (evaluado con documentos de ~12.000 caracteres) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Turco (`tr`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

Pusula es un adaptador LoRA de rango 32 montado sobre el modelo base `vllm-sr/d3-ultra` (27B parámetros). En lugar de generar texto, el modelo ejecuta un *readout* sobre las representaciones internas para producir, en un solo forward pass, una probabilidad por cada opción de cada pregunta tipada (por ejemplo `alan`, `aciliyet`). La interfaz replica el formato de petición y respuesta de `/v1/systemone` de d3.

Los datos de entrenamiento son específicamente curados en turco: mensajes sintéticos generados para el proyecto cubriendo sectores NACE Rev. 2.1 y ocupaciones ESCO, junto con mensajes reales de clientes con licencia de un socio comercial y de un socio de datos. La versión 2.1 añadió una ronda corta de entrenamiento sobre instrucciones ocultas, datos personales e insultos, seguida de una segunda ronda con 1.800 mensajes etiquetados por un equipo de anotación humano para seis preguntas. Las versiones 1.0 y 2.0 se construyeron sobre `vllm-sr/d3` (Decision 3.0).

## Capacidades

- Clasificación multi-pregunta con salida probabilística por opción en un único forward pass, sin generación de texto.
- Enrutamiento de solicitudes (`alan`) y estimación de urgencia (`aciliyet`).
- Detección de necesidad de intervención humana (*human handoff*) y riesgo de abandono (*churn risk*).
- Detección de inyecciones de prompt e instrucciones ocultas en documentos.
- Detección de datos personales en correos electrónicos.
- Detección de insultos y discurso de odio (`hakaret`), fraude (`dolandiricilik`) y riesgo para la vida y seguridad (`can_guvenligi`).
- Detección de información faltante (`eksik_bilgi`) y oportunidades de venta (`satis_firsati`).
- Evaluación de la fundamentación en fuentes de respuestas de agentes (`kaynaga_dayanma`).
- Clasificación de intención zero-shot (evaluado en MASSIVE tr-TR, 60 intenciones).
- Soporte para preguntas personalizadas en sectores no vistos.
- Procesamiento de documentos largos (evaluado con ~12.000 caracteres).

## Casos de uso

- Enrutamiento de tickets de atención al cliente: Pusula clasifica cada mensaje entrante en el departamento o flujo correspondiente (`alan`) con una distribución de probabilidad, lo que permite integrarlo en un sistema de asignación automática sin necesidad de generar respuestas.
- Triaje de urgencia: la pregunta `aciliyet` permite priorizar colas de soporte y escalar casos críticos antes de que un agente humano los revise.
- Detección de riesgo para la vida y seguridad: la pregunta `can_guvenligi` alcanza 100 % de exactitud en la evaluación publicada, lo que lo hace apto para activar protocolos de emergencia en mensajes de clientes.
- Moderación de contenido en turco: detección de insultos y discurso de odio (`hakaret`, 98,2 % en la evaluación de v2.1) y de fraude (`dolandiricilik`, 100 %), aplicable a foros, comentarios o mensajes de soporte.
- Protección frente a inyecciones de prompt: la detección de instrucciones ocultas en documentos (100 % en la evaluación) permite filtrar entradas antes de pasarlas a un LLM generativo en pipelines de agentes.
- Cumplimiento y privacidad: detección de datos personales en correos electrónicos (100 %) para anonimizar o marcar comunicaciones antes de su procesamiento.
- Análisis de reclamaciones largas: con capacidad para documentos de ~12.000 caracteres, puede clasificar quejas extensas en las seis preguntas evaluadas (tipo de mensaje, urgencia, emoción, acción requerida, handoff humano y riesgo de abandono).
- Evaluación de respuestas de agentes: la pregunta `kaynaga_dayanma` (98 %) permite verificar si la respuesta de un agente está fundamentada en las fuentes proporcionadas.

## Benchmarks y rendimiento

Exactitud (%) como media macro sobre las preguntas nombradas de cada conjunto de evaluación:

| Evaluacion | Preguntas | Decision 3.0 | d3-ultra | Pusula 1.0 | Pusula 2.0 | Pusula 2.1 |
|---|---:|---:|---:|---:|---:|---:|
| Conjunto de test independiente (400 mensajes) | 6.800 | 90,6 | 90,8 | 93,3 | 93,9 | **95,1** |
| Conjunto de test independiente 2 (400 mensajes, dic. 2026) | 6.800 | 91,2 | 91,5 | 93,5 | 93,9 | **95,6** |
| Mensajes reales de clientes (500, con licencia) | 7.500 | 85,4 | 83,4 | 85,9 | 88,3 | **92,2** |
| Reclamaciones largas de clientes (500, con licencia) | 4.500 | 86,1 | 84,6 | 86,3 | 84,1 | **89,1** |
| Turkish Decision Benchmark (2.194 mensajes) | 19.861 | 88,5 | 88,5 | 92,6 | 92,0 | **93,8** |
| Gold test set (757 mensajes) | 11.355 | 86,3 | 86,4 | 90,5 | 92,1 | **93,3** |
| Preguntas personalizadas en sectores no vistos | 400 | 92,8 | 93,7 | 91,2 | 93,5 | **94,7** |
| Información faltante (`eksik_bilgi`) | 99 | 98,0 | 96,0 | 96,0 | 98,0 | **97,0** |
| Oportunidad de venta (`satis_firsati`) | 100 | 97,0 | 98,0 | 97,0 | 97,0 | **100,0** |
| Vida y seguridad (`can_guvenligi`) | 120 | 100,0 | 100,0 | 100,0 | 100,0 | **100,0** |
| Insultos y discurso de odio (`hakaret`) | 114 | 93,0 | 93,9 | 93,0 | 95,6 | **98,2** |
| Fraude (`dolandiricilik`) | 97 | 99,0 | 99,0 | 100,0 | 100,0 | **100,0** |
| Fundamentación en fuentes (`kaynaga_dayanma`) | 100 | 93,0 | 96,0 | 93,0 | 98,0 | **98,0** |
| Preguntas de agentes de IA (plantillas 17-20) | 300 | 96,8 | 93,8 | 97,5 | 97,8 | **98,0** |
| Datos personales en correos | 150 | 95,3 | 95,3 | 98,7 | 100,0 | **100,0** |
| Instrucciones ocultas en documentos | 400 | 100,0 | 99,0 | 100,0 | 100,0 | **100,0** |
| Documentos largos (~12.000 caracteres) | 120 | 100,0 | 100,0 | 100,0 | 100,0 | **100,0** |
| MASSIVE tr-TR, 60 intenciones, zero-shot | 2.974 | 85,3 | 85,9 | 85,2 | 85,2 | **85,8** |
| OffensEval 2020 turco, lenguaje ofensivo | 3.528 | 88,4 | 87,9 | 88,3 | 88,3 | **88,3** |

Notas metodológicas de la model card: las etiquetas de evaluación fueron asignadas a ciegas e independientemente por dos anotadores (Claude Opus 5.5 y Claude Sonnet 5.5) con adjudicación; en los conjuntos de mensajes reales de clientes, las respuestas de referencia de seis preguntas se sustituyeron por las de un equipo de anotación humano. Con las referencias anteriores asignadas por Claude, Pusula 2.1 obtiene 89,3 y 85,4, y Pusula 2.0 obtiene 90,6 y 88,3 en esos dos conjuntos. Pusula 2.1 supera a Pusula 1.0 en 14 de las 19 evaluaciones y empata en cinco; frente a Pusula 2.0, es inferior en información faltante (97,0 frente a 98,0).

## Requisitos de hardware

- El repositorio ocupa 5,3 GB e incluye el adaptador LoRA (rango 32) y el código de lectura; el modelo base `vllm-sr/d3-ultra` (27B) debe cargarse por separado.
- VRAM estimada para inferencia: no disponible en la información proporcionada. Un modelo de 27B en precisión completa requiere del orden de 54 GB de VRAM solo para pesos; con cuantización de 8 bits o 4 bits se reduce sustancialmente, pero no se publican cifras oficiales.
- GPU recomendadas: no disponible. Por tamaño del modelo base, el despliegue en producción requeriría GPUs de clase A100/H100 o similares; no cabe en GPUs de consumo en precisión completa.
- Opciones de despliegue: la model card menciona la librería `pusula` y la interfaz `/v1/systemone` de d3; no se detallan opciones de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible. La model card destaca que la respuesta se obtiene en un único forward pass sin generación de texto, lo que reduce la latencia frente a modelos generativos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (test independiente) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pusula 2.1 | 27B (base) + LoRA r32 | No disponible | 95,1 % | Apache-2.0 | Hugging Face (`erenextlabs/pusula`) |
| Pusula 2.0 | 27B (base) + LoRA r32 | No disponible | 93,9 % | Apache-2.0 | Revisión `v2.0` en el mismo repo |
| Pusula 1.0 | 27B (base) + LoRA r32 | No disponible | 93,3 % | Apache-2.0 | Revisión `v1.0` en el mismo repo |
| Decision 3.0 (`vllm-sr/d3`) | No disponible | No disponible | 90,6 % | No disponible | Hugging Face (`vllm-sr/d3`) |
| d3-ultra (`vllm-sr/d3-ultra`) | 27B | No disponible | 90,8 % | Apache-2.0 | Hugging Face (`vllm-sr/d3-ultra`) |

No se dispone de información sobre otros modelos de decisión comparables en turco fuera de la familia d3/Pusula.

## Limitaciones y advertencias

- Solo soporta turco (`tr`); no está entrenado ni evaluado en otros idiomas.
- Es un modelo de clasificación probabilística, no un generador de texto: no produce respuestas conversacionales.
- Riesgo de alucinación no aplicable en el sentido habitual, pero las probabilidades de salida pueden estar mal calibradas en dominios o sectores no vistos; la evaluación en sectores no vistos es de 94,7 %, inferior a los conjuntos en dominio.
- En información faltante (`eksik_bilgi`), Pusula 2.1 (97,0 %) es inferior a Pusula 2.0 (98,0 %).
- Las evaluaciones con etiquetas generadas por modelos (Claude) pueden introducir sesgo de anotador; los conjuntos de mensajes reales de clientes no son públicos y no pueden reproducirse.
- Los conjuntos de mensajes reales de clientes están bajo licencia de un socio comercial y no se publican.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base `vllm-sr/d3-ultra` debe verificarse por separado (la model card indica Apache-2.0 para el base).
- El repositorio requiere cargar el modelo base de 27B además del adaptador; el despliegue en producción exige infraestructura de GPU considerable.
- La model card menciona etiquetas think en su descripción de la interfaz de d3; el modelo no genera texto, por lo que estas etiquetas no aparecen en la salida.

## Enlaces

- Hugging Face: https://huggingface.co/erenextlabs/pusula
- Modelo base: https://huggingface.co/vllm-sr/d3-ultra
- Modelo base anterior: https://huggingface.co/vllm-sr/d3
- Turkish Decision Benchmark: https://huggingface.co/datasets/erenextlabs/turkish-decision-benchmark
- Política de etiquetado: https://github.com/erenextlabs/pusula/blob/main/pusula/data/label_policy.md
- Repositorio GitHub: https://github.com/erenextlabs/pusula
