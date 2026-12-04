# liamreeves34/shortlist-student-lora

## Resumen

Shortlist student es un adaptador LoRA sobre el modelo Qwen/Qwen3-1.7B desarrollado por liamreeves34 como parte de un proyecto de curso universitario de ingenieria de software. Su funcion es la extraccion estructurada de informacion a partir de una unica oferta de practicas (internship posting): recibe el texto del anuncio y devuelve 12 campos en formato JSON, cada uno acompanado de una cita textual que lo respalda (titulo, organizacion, ubicacion, periodo de inicio, fecha limite, tipo de fecha limite, niveles de titulacion, ciudadania, habilitacion de seguridad, modalidad de trabajo, salario y habilidades).

El modelo no es un modelo base autonomo, sino un adaptador PEFT que requiere cargar Qwen3-1.7B como modelo subyacente. El adaptador anade 17,4 millones de parametros entrenables (el 1,0% del total del modelo base) y se distribuye bajo licencia Apache 2.0. Es relevante como ejemplo de destilacion de un modelo "profesor" de mayor tamano hacia un modelo pequeno especializado en una tarea concreta de extraccion, con un coste de entrenamiento muy bajo (42,5 minutos en una unica GPU de consumo).

La arquitectura subyacente es la de Qwen3-1.7B (transformer denso de la familia Qwen3), y el adaptador se aplica sobre las proyecciones de atencion (q/k/v/o) y las proyecciones de las capas feed-forward (gate/up/down). La longitud de contexto heredada del modelo base es de 32.768 tokens, aunque la tarea practica se limita al tamano de una oferta de practicas individual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer denso (Qwen3-1.7B) |
| Parametros totales | 17,4 M entrenables en el adaptador (1,0% del modelo base Qwen3-1.7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base Qwen3-1.7B) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el modelo base admite cuantizacion estandar de Qwen3) |
| Idiomas soportados | no disponible (entrenado con ofertas de practicas en ingles de EE. UU.) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador LoRA se configura con r=16, alpha=32 y dropout 0,05, aplicado sobre las proyecciones q/k/v/o de atencion y gate/up/down de las capas feed-forward, lo que resulta en 17,4 millones de parametros entrenables (1,0% del modelo base). El entrenamiento se realizo durante 2 epocas con tasa de aprendizaje 2e-4 (cosine, 3% de warmup), batch efectivo de 16, bf16, activation checkpointing, en una unica RTX 5070 Ti durante 42,5 minutos. La perdida de validacion final fue de 0,0275.

El dataset de entrenamiento consta de 2.451 ofertas publicas de practicas procedentes de los portales Greenhouse, Lever y Ashby, etiquetadas por un LLM de mayor tamano ("profesor") siguiendo una guia de etiquetado escrita. Para validacion se reservaron 176 ofertas de 31 empleadores no vistos. El formato de entrenamiento es conversacional: un system prompt corto, la oferta dentro de etiquetas posting y la respuesta JSON del profesor; la perdida se calcula unicamente sobre los tokens de la respuesta. El adaptador aprende por tanto a imitar las etiquetas del profesor, no a partir de anotaciones humanas directas.

## Capacidades

- Extraccion de informacion estructurada: devuelve 12 campos JSON a partir de una oferta de practicas, cada uno con una cita textual de respaldo.
- Generacion de texto conversacional en formato chat (heredada de Qwen3-1.7B).
- Verificacion de citas: el backend del servicio comprueba cada cita contra el texto original de la oferta.
- Generacion greedy con modo de pensamiento desactivado (enable_thinking=False en la plantilla de chat).
- Puntuaciones de confianza basadas en la probabilidad media de los tokens (no calibradas).
- No soporta tool calling ni function calling de forma nativa para esta tarea.
- No soporta agentes ni razonamiento multi-paso mas alla de la extraccion en una pasada.
- Capacidades multilingues: no documentadas; el entrenamiento se realizo con ofertas en ingles de EE. UU.

## Casos de uso

- Extraccion automatizada de ofertas de practicas: el modelo procesa una oferta individual y devuelve los 12 campos estructurados en JSON, lo que permite poblar bases de datos de oportunidades sin intervencion manual.
- Agregadores de empleo universitarios: integrado en un pipeline que recibe ofertas de Greenhouse, Lever o Ashby y normaliza los campos para su busqueda y filtrado.
- Verificacion de citas en sistemas de extraccion: al devolver una cita textual por campo, permite auditar que cada dato extraido aparece literalmente en la oferta, reduciendo el riesgo de alucinacion en produccion.
- Prototipado rapido de servicios de extraccion: al requerir solo una GPU de consumo para el entrenamiento (42,5 minutos en una RTX 5070 Ti), sirve como base para experimentar con destilacion de modelos mayores.
- Clasificacion de requisitos de ciudadania y habilitacion de seguridad: el modelo extrae estos campos segun reglas centradas en EE. UU., util para filtrar ofertas segun elegibilidad del candidato.
- Investigacion academica sobre destilacion de LLM: el repositorio incluye run_info.json con todos los hiperparametros e historial de perdida, lo que facilita reproducir y comparar experimentos de LoRA sobre modelos pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card reporta unicamente perdida de validacion de 0,0275 y remite a eval/results.md del repositorio para la precision a nivel de campo sobre un conjunto de test etiquetado a mano, dato no incluido en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador anade 17,4 M de parametros al modelo base Qwen3-1.7B; en bf16 el modelo base ocupa aproximadamente 3,4 GB y el adaptador unos 35 MB, por lo que la inferencia completa cabe en GPUs de consumo con 8 GB o mas.
- GPU recomendadas: RTX 5070 Ti (usada para el entrenamiento), RTX 4090, A100 o H100 para mayor throughput; cualquier GPU con al menos 8 GB de VRAM para inferencia en bf16.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 de 12 GB, RTX 4060 Ti, RTX 4070 o superiores.
- Opciones de despliegue: PEFT con transformers (carga del adaptador sobre Qwen3-1.7B), vLLM con soporte de adaptadores LoRA, llama.cpp u Ollama tras fusionar el adaptador con el modelo base y convertir a GGUF.
- Latencia y throughput estimados: no disponible; la model card solo documenta el tiempo de entrenamiento (42,5 minutos en una RTX 5070 Ti).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shortlist-student-lora (este) | 17,4 M adaptador sobre Qwen3-1.7B | 32.768 tokens | Extraccion de ofertas de practicas | apache-2.0 | Hugging Face |
| Qwen/Qwen3-1.7B (base) | 1,7 B | 32.768 tokens | Generacion de texto general | apache-2.0 | Hugging Face |
| Modelo profesor (no identificado) | no disponible | no disponible | Etiquetado de ofertas | no disponible | no disponible |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de este adaptador con alternativas de la misma categoria de extraccion de informacion.

## Limitaciones y advertencias

- El adaptador imita las etiquetas del modelo profesor, por lo que hereda sus errores y no puede superar su calidad.
- Las reglas de ciudadania y habilitacion de seguridad estan centradas en EE. UU., lo que limita su uso fuera de ese contexto.
- Las puntuaciones de confianza son probabilidades medias de tokens y no estan calibradas; no deben interpretarse como probabilidades fiables.
- El entrenamiento se realizo con ofertas en ingles de portales estadounidenses; el rendimiento en otros idiomas o mercados no esta documentado.
- Riesgo de alucinacion en campos ausentes en la oferta; el backend del servicio mitiga esto verificando cada cita contra el texto original, pero el adaptador por si solo no garantiza la fidelidad.
- Requiere aplicar la plantilla de chat con enable_thinking=False; un uso incorrecto de la plantilla puede degradar la calidad de la extraccion.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-1.7B tiene su propia licencia que debe verificarse por separado.
- Proyecto de curso universitario con 20 descargas y 0 likes; no hay evidencia de validacion en produccion ni mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/liamreeves34/shortlist-student-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Repositorio del servicio: https://github.com/liamreeves34/shortlist-extractor
