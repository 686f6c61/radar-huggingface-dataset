# erenextlabs/pusula

## Resumen

Pusula es un motor de decisión de código abierto para turco, publicado por el laboratorio erenextlabs. Se construye como un adaptador LoRA de rango 32 sobre Decision 3.0 (vllm-sr/d3), un modelo base de 26.000 millones de parámetros con licencia Apache-2.0, y se distribuye con un paquete de inferencia propio (`pusula`) que aplica la lectura de código y el gancho de atención no causal del contrato de prompt de d3.

El modelo no genera texto: para cada mensaje de entrada responde preguntas tipadas (por ejemplo, cómo debe enrutarse una solicitud, qué urgencia tiene, si requiere intervención humana o si contiene una inyección de prompt) devolviendo una probabilidad para cada opción en un único paso hacia delante. Esto lo sitúa en la categoría de modelos de decisión y clasificación de texto, no en la de modelos generativos de propósito general.

La versión actual es la 2.0 (31 de octubre de 2026), con pesos anteriores disponibles como revisiones `v1.0` y `v1.0-onizleme`. El repositorio ocupa 4,4 GB e incluye el adaptador (~0,9 GB) más el código de lectura. Su relevancia radica en ofrecer una alternativa determinista, de baja latencia y sin generación de texto para el enrutamiento y la clasificación de mensajes de atención al cliente en turco, con una taxonomía integrada de 20 dominios, 103 subdominios y 333 intenciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 32) sobre Transformer Decision 3.0 (vllm-sr/d3), con lectura de código y atención no causal |
| Parametros totales | 26B en el modelo base; adaptador de ~0,9 GB |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se evaluan documentos largos de ~12.000 caracteres) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); requiere el paquete `pusula` para su carga |
| Version | v2.0 (31 de octubre de 2026); revisiones v1.0 y v1.0-onizleme |
| Tamano del repositorio | 4,4 GB |
| Pipeline | text-classification |
| Modelo base | vllm-sr/d3 (relacion: adapter) |
| Libreria | pusula |

## Arquitectura y entrenamiento

Pusula se implementa como un adaptador LoRA de rango 32 sobre Decision 3.0, un transformer de 26.000 millones de parámetros. La innovación clave es que el adaptador no se carga con PEFT genérico: el paquete `pusula` aplica la lectura de código y el gancho de atención no causal del contrato de prompt de d3, de modo que el modelo responde preguntas tipadas con una distribución de probabilidad sobre las opciones en un solo paso hacia delante, sin decodificación autoregresiva de texto.

Los datos de entrenamiento son un conjunto curado específicamente para el proyecto: mensajes sintéticos generados en los sectores de NACE Rev. 2.1 y las ocupaciones de ESCO. El adaptador inicial (v1.0) se entrenó además con mensajes de clientes reales licenciados de un socio comercial. Las preguntas personalizadas (fuera de las plantillas integradas) y la plantilla de información faltante (`eksik_bilgi`) se responden con el modelo base d3 con el adaptador desactivado; este comportamiento se puede desactivar con `PUSULA_OWN_BASE=0` o `D3Engine.load(..., own_base=False)`.

## Capacidades

- Clasificación y enrutamiento de mensajes: responde preguntas tipadas con una probabilidad por opción en un único paso hacia delante, sin generar texto.
- Preguntas de decisión integradas: plantillas listas para usar sobre dominio, urgencia, derivación a humano, oportunidad de venta, seguridad vital, insultos, fraude, fundamentación en fuentes, datos personales, instrucciones ocultas e inyección de prompt.
- Taxonomía turca integrada: 20 dominios, 103 subdominios y 333 intenciones.
- Preguntas personalizadas: admite preguntas definidas por el usuario con instrucciones y criterios propios.
- Detección de inyección de prompt e instrucciones ocultas en documentos.
- Detección de datos personales en correos electrónicos.
- Procesamiento de documentos largos (evaluado con documentos de ~12.000 caracteres).
- Soporte de agentes: evalúa la fundamentación en fuentes de respuestas de agentes (`kaynaga_dayanma`).
- Interfaz HTTP mediante `pusula-serve`.
- Modelo reducido con la misma interfaz: Pusula Nano (149M, ejecutable en CPU).

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo clasifica cada mensaje entrante en la taxonomía integrada (20 dominios, 103 subdominios, 333 intenciones) y devuelve la probabilidad de cada opción, lo que permite dirigir el ticket al equipo adecuado sin generación de texto y con una sola pasada.
- Priorización por urgencia: mediante la plantilla `aciliyet` con criterios Rutina, Cercano, Alto y Crítico, se puede ordenar la cola de atención al cliente y escalar los casos críticos de forma determinista.
- Derivación a agente humano: la plantilla `temsilci` indica si un mensaje debe pasar a una persona, útil para automatizar el triaje en centros de contacto con alto volumen.
- Detección de fraude y seguridad: las plantillas `dolandiricilik` y `can_guvenligi` permiten marcar mensajes sospechosos o con riesgo para la seguridad de forma automática; en la evaluación alcanzan el 100 % de acierto.
- Protección frente a inyección de prompt: la detección de instrucciones ocultas en documentos (100 % en la evaluación de 400 casos) sirve como filtro previo en pipelines de agentes que ingieren documentos de terceros.
- Cumplimiento y privacidad: la detección de datos personales en correos electrónicos (100 % en la evaluación de 150 casos) permite anonimizar o bloquear comunicaciones antes de que lleguen a sistemas posteriores.
- Control de calidad de agentes: la plantilla `kaynaga_dayanma` evalúa si las respuestas de un agente están fundamentadas en las fuentes, lo que permite monitorizar la fiabilidad en producción.
- Análisis de reclamaciones largas: el modelo se ha evaluado con reclamaciones de clientes largas (4.500 preguntas sobre 500 mensajes) y documentos de ~12.000 caracteres, por lo que es adecuado para correos extensos y expedientes.

## Benchmarks y rendimiento

Los resultados se reportan como exactitud (%) en media macro: la exactitud se calcula por separado para cada pregunta nombrada y se promedia. Las etiquetas de evaluación fueron asignadas a ciegas por dos anotadores (Claude Opus 5.5 y Claude Sonnet 5.5) con adjudicación, bajo la política de etiquetado publicada.

| Evaluacion | Preguntas | Decision 3.0 | Pusula 1.0 | Pusula 2.0 |
|---|---:|---:|---:|---:|
| Mensajes reales de clientes (500 reservados, licenciados) | 7.500 | 84,0 | 88,5 | 90,6 |
| Reclamaciones largas de clientes (500 reservados, licenciados) | 4.500 | 81,5 | 88,1 | 88,3 |
| Turkish Decision Benchmark (2.194 mensajes) | 19.861 | 88,5 | 92,6 | 92,0 |
| Conjunto de test gold (757 mensajes reservados) | 11.355 | 86,3 | 90,5 | 92,1 |
| Preguntas personalizadas en sectores no vistos | 400 | 92,8 | 91,2 | 93,5 |
| Informacion faltante (`eksik_bilgi`) | 99 | 98,0 | 96,0 | 98,0 |
| Oportunidad de venta (`satis_firsati`) | 100 | 97,0 | 97,0 | 97,0 |
| Seguridad vital (`can_guvenligi`) | 120 | 100,0 | 100,0 | 100,0 |
| Insultos y discurso de odio (`hakaret`) | 114 | 93,0 | 93,0 | 95,6 |
| Fraude (`dolandiricilik`) | 97 | 99,0 | 100,0 | 100,0 |
| Fundamentacion en fuentes (`kaynaga_dayanma`) | 100 | 93,0 | 93,0 | 98,0 |
| Preguntas de agentes de IA (plantillas 17-20) | 300 | 96,8 | 97,5 | 97,8 |
| Datos personales en correos | 150 | 95,3 | 98,7 | 100,0 |
| Instrucciones ocultas en documentos | 400 | 100,0 | 100,0 | 100,0 |
| Documentos largos (~12.000 caracteres) | 120 | 100,0 | 100,0 | 100,0 |
| MASSIVE tr-TR, 60 intenciones, zero-shot | 2.974 | 85,3 | 85,2 | 85,2 |
| OffensEval 2020 turco, lenguaje ofensivo | 3.528 | 88,4 | 88,3 | 88,3 |

Pusula 2.0 obtiene 92,0 en el Turkish Decision Benchmark, por debajo de Pusula 1.0 (92,6), principalmente en urgencia, derivación a humano y dominio. Las puntuaciones de MASSIVE y OffensEval de Decision 3.0 y Pusula 1.0 corresponden a la versión v1.0.

## Requisitos de hardware

- El adaptador ocupa ~0,9 GB, pero requiere cargar el modelo base d3 de 26B parámetros, por lo que la VRAM necesaria para inferencia es la del modelo base completo; el valor exacto según cuantización no está disponible.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño del modelo base, se requiere hardware de clase A100/H100 o equivalente.
- No cabe en GPU de consumo convencionales con el modelo base completo; para entornos sin GPU está disponible Pusula Nano (149M, ejecutable en CPU).
- Despliegue: paquete `pusula` (obligatorio, ya que PEFT genérico no es suficiente) y servidor HTTP `pusula-serve`; vLLM, llama.cpp, Ollama o TGI no están documentados como opciones de despliegue.
- Latencia y throughput: no disponibles; el diseño de una sola pasada hacia delante sin generación de texto reduce la latencia frente a modelos generativos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pusula 2.0 | 26B (base) + adaptador LoRA | no disponible | Decision por probabilidades, turco | Apache-2.0 | Hugging Face + GitHub |
| Decision 3.0 (vllm-sr/d3) | 26B | no disponible | Modelo base de decisión | Apache-2.0 | Hugging Face |
| Pusula Nano | 149M | no disponible | Misma interfaz, ejecutable en CPU | no disponible | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta turco; no se documentan capacidades multilingües.
- No genera texto: únicamente responde preguntas tipadas con probabilidades, por lo que no sirve para tareas generativas.
- En el Turkish Decision Benchmark, Pusula 2.0 rinde por debajo de Pusula 1.0 (92,0 frente a 92,6), sobre todo en urgencia, derivación a humano y dominio.
- Las preguntas personalizadas y la plantilla `eksik_bilgi` se responden con el modelo base sin adaptador por defecto; en mensajes reales el adaptador es más preciso para esa pregunta (91,3 frente a 70,9 en el test gold), lo que puede generar confusión si no se conoce el comportamiento.
- La carga genérica con PEFT no es suficiente; es obligatorio usar el paquete `pusula`, lo que limita la portabilidad a otros frameworks.
- Los conjuntos de mensajes reales de clientes son licenciados y no se publican, por lo que no son reproducibles externamente.
- Las etiquetas de evaluación fueron asignadas por modelos (Claude Opus 5.5 y Claude Sonnet 5.5), no por anotadores humanos, lo que introduce un sesgo de evaluación potencial.
- Riesgo de alucinación: no aplica en el sentido generativo, pero las probabilidades de decisión pueden ser erróneas en sectores o dominios no vistos.
- Licencia Apache-2.0: permite uso comercial, pero deben respetarse las condiciones de la licencia del modelo base d3.
- El tamaño del repositorio (4,4 GB) y la necesidad del modelo base de 26B implican requisitos de hardware elevados para producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/erenextlabs/pusula
- Modelo base Decision 3.0: https://huggingface.co/vllm-sr/d3
- Repositorio GitHub: https://github.com/erenextlabs/pusula
- Resultados completos: https://github.com/erenextlabs/pusula#results
- Politica de etiquetado: https://github.com/erenextlabs/pusula/blob/main/pusula/data/label_policy.md
- Turkish Decision Benchmark: https://huggingface.co/datasets/erenextlabs/turkish-decision-benchmark
- Pusula Nano: https://huggingface.co/erenextlabs/pusula-nano
- Demo en Google Colab: https://colab.research.google.com/github/erenextlabs/pusula
