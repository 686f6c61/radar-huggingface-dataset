# mangaba-ai/Mangaba-Saude-Suplementar-8B

## Resumen

Mangaba-Saude-Suplementar-8B es un adaptador LoRA publicado por mangaba-ai sobre el modelo base Qwen/Qwen3-8B (8B parametros, licencia Apache-2.0). Resuelve un problema sectorial concreto: responder preguntas sobre legislacion brasilena de salud suplementaria (planes de salud, ANS, contratacion de prestadores, rol de procedimientos y SUS) en portugues de Brasil, citando el articulo y la norma exactos a partir de fragmentos recuperados por un motor de busqueda (RAG con bge-m3).

Su relevancia radica en que el autor documenta que, sin busqueda, el modelo base falla sistematicamente (0% de respuestas correctas en su evaluacion interna); con busqueda y el adaptador, la tasa de respuesta correcta asciende al 67% en la version de la raiz. Existe ademas una v5 en la carpeta `v5/` del mismo repositorio, entrenada sobre Qwen/Qwen3.5-9B y que reporta un 78% de respuestas correctas. El repositorio ocupa 0,6 GB y se distribuye como pesos PEFT en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3-8B; v5 sobre Qwen3.5-9B |
| Parametros totales | 8B en el modelo base (no disponible el numero de parametros del adaptador LoRA; r=32, alpha=64) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos del adaptador en safetensors; la cuantizacion depende del despliegue del modelo base) |
| Idiomas soportados | Portugues (pt / pt-br) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 y alpha 64 aplicado sobre las proyecciones lineales de la torre de lenguaje de Qwen3-8B. El entrenamiento se realizo en dos etapas: la primera, con LoRA r=32/alpha=64 en todas las proyecciones lineales durante 3 epocas, usando preguntas y respuestas generadas por articulo junto con la recuperacion del texto de cada articulo por su numero. La segunda etapa, de 1 epoca, introduce la pregunta acompanada de fragmentos recuperados (el dispositivo correcto mezclado con fragmentos similares), de modo que el modelo aprende a responder a partir de los fragmentos y a citar la etiqueta exacta. El entrenamiento se ejecuto en 2x NVIDIA L40S en servidores de Mangaba en Brasil.

La version v5 se entrena con LoRA r=32/alpha=64 en las proyecciones de atencion y MLP de la torre de lenguaje, 2 epocas y aproximadamente 4000 ejemplos con fragmentos recuperados. La tuberia RAG asociada emplea bge-m3 para embeddings y bge-reranker-v2-m3 (ambos de BAAI) sobre un corpus de artículos vigentes del Planalto recolectado el 19/10/2026. Las normas cubiertas son la Lei 9.656/1998 (planes de salud), Lei 9.961/2000 (ANS), Lei 13.003/2014 (contratacion) y Lei 8.080/1990 (Ley Organica de Salud). El autor recomienda desactivar el modo de razonamiento con `chat_template_kwargs={"enable_thinking": false}`.

## Capacidades

- Generacion de texto conversacional en portugues de Brasil.
- Respuesta a preguntas sobre legislacion de salud suplementaria citando articulo y norma.
- Razonamiento sobre fragmentos recuperados (RAG): sintetiza la respuesta a partir del contexto proporcionado y etiqueta la fuente exacta.
- Integracion con tuberias de recuperacion basadas en bge-m3 y bge-reranker-v2-m3.
- Compatibilidad con despliegue como modulo LoRA en vLLM (`--enable-lora --max-lora-rank 32`).
- No se documentan capacidades de tool calling, function calling, vision, audio ni generacion de codigo.

## Casos de uso

- Atencion al cliente en operadoras de planes de salud: el modelo responde a consultas de beneficiarios sobre coberturas, plazos y derechos citando el articulo de la Lei 9.656/1998 recuperado por la busqueda.
- Auditoria de cuentas medicas: los auditores consultan al modelo sobre requisitos de contratualizacion (Lei 13.003/2014) con recuperacion previa de los articulos relevantes para validar glosas y facturacion.
- Facturacion hospitalaria: soporte a equipos de facturacion para verificar que procedimientos y plazos se ajustan al rol de procedimientos y a la normativa vigente.
- Base de conocimiento interna para aseguradoras: despliegue on-premise en datacenters brasilenos con vLLM, cumpliendo requisitos de soberania de datos del sector salud.
- Formacion de equipos juridicos y regulatorios: generacion de borradores de dictamenes con citas exactas de norma y articulo, revision posterior por un profesional.
- Asistentes RAG sobre normativa complementaria: el adaptador aprende a trabajar con fragmentos recuperados, por lo que encaja en arquitecturas RAG existentes de la empresa sin reentrenar el modelo base.
- Migracion a la v5: para entornos con presupuesto de GPU algo mayor (base 9B), la v5 mejora la tasa de respuesta correcta del 60% al 78% en la evaluacion del autor.

## Benchmarks y rendimiento

Datos declarados por el autor (juiz: Mangaba Titan 122B; 60 preguntas fuera del entrenamiento; configuracion con busqueda):

| Metrica | Qwen3-8B sin busqueda | Qwen3-8B + busqueda | Mangaba-Saude-Suplementar-8B + busqueda |
|---|---|---|---|
| Respuesta correcta (nota 5 de contenido) | 0% | 53% | 67% |
| Correcta y con el articulo exacto | no disponible | 43% | 60% |
| Cita el articulo correcto | 8% | 87% | 87% |
| Cita la norma correcta | 63% | 100% | 98% |
| Nota media de contenido (1-5) | 1,13 | 3,63 | 4,03 |

Metricas del model-index (sin verificacion externa): exactitud de respuesta correcta 67% y cita del articulo correcto 87%.

Version v5 (mismas 60 preguntas, misma busqueda, juez Mangaba Titan; respuesta correcta = nota 4 o 5):

| Metrica | Base 9B + busqueda | Mangaba-Saude-Suplementar-8B + busqueda | Mangaba-Saude-Suplementar v5 + busqueda |
|---|---|---|---|
| Respuesta correcta | 58% | 60% | 78% |
| Cita el articulo correcto | 90% | 87% | 85% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con el modelo base Qwen3-8B en precision BF16 se situa en torno a 16 GB para pesos, mas cache KV segun contexto y configuracion de despliegue.
- El adaptador LoRA tiene un rango 32 y ocupa una fraccion pequena del repositorio de 0,6 GB.
- GPU recomendadas: el autor entreno con 2x NVIDIA L40S; para inferencia con vLLM se requiere una GPU con suficiente VRAM para el modelo base (L40S, A100, H100 o RTX 4090 en configuraciones cuantizadas).
- Cabe en GPU de consumo: probablemente en RTX 4090 con cuantizacion int4/int8 del modelo base, aunque el autor no lo documenta.
- Opciones de despliegue: vLLM con `--enable-lora --max-lora-rank 32 --lora-modules saude=...`; la v5 se descarga con `hf download mangaba-ai/Mangaba-Saude-Suplementar-8B --include "v5/*" --local-dir .`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mangaba-Saude-Suplementar-8B (raiz) | LoRA sobre 8B | no disponible | 67% respuesta correcta, 87% cita articulo | Apache-2.0 | Hugging Face, PEFT |
| Mangaba-Saude-Suplementar-8B (v5) | LoRA sobre 9B | no disponible | 78% respuesta correcta, 85% cita articulo | Apache-2.0 | Hugging Face, PEFT |
| Qwen/Qwen3-8B + busqueda | 8B | no disponible | 53% respuesta correcta, 87% cita articulo | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-9B + busqueda | 9B | no disponible | 58% respuesta correcta, 90% cita articulo | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Sin el fragmento correcto en la busqueda, la calidad cae mucho segun el propio autor; el modelo depende fuertemente del pipeline RAG.
- No cubre normas infralegales ni jurisprudencia; solo las cuatro leyes recolectadas del Planalto el 19/10/2026.
- No sustituye el dictamen de un profesional; se recomienda revision humana en usos legales o auditores.
- Solo soporta portugues; no hay soporte documentado para castellano ni otros idiomas.
- Riesgo de alucinacion en citas: aunque el autor reporta un 87% de acierto en el articulo, el 13% restante puede citar articulos incorrectos o inexistentes.
- El nombre "8B" es historico: la version v5 usa un modelo base de 9B, lo que puede confundir en despliegues.
- El adaptador requiere descargar el modelo base Qwen3-8B o Qwen3.5-9B por separado y desactivar el modo de razonamiento; no es un modelo autonomo.
- La titularidad del ajuste esta registrada a nombre del fundador, Dheiver Santos, con cesion pendiente a Mangaba AI Tecnologia Ltda; conviene verificar los terminos de uso comercial en el repositorio antes de produccion.
- No se han publicado resultados de benchmarks verificados externamente; las cifras son autoevaluacion del autor con un juez LLM propio.

## Enlaces

- Modelo: https://huggingface.co/mangaba-ai/Mangaba-Saude-Suplementar-8B
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Modelo base v5: https://huggingface.co/Qwen/Qwen3.5-9B
- Coleccion Especialistas Sectoriales: https://huggingface.co/collections/mangaba-ai/mangaba-ai-especialistas-setoriais-8b-6b0c19d1294d30cac4a10c8a
- Dataset: mangaba-ai/mangaba-especialistas-legislacao (referenciado en la model card)
- Sitio del autor: https://www.mangaba.ia.br
- Repositorio de Mangaba AI: https://huggingface.co/mangaba-ai
