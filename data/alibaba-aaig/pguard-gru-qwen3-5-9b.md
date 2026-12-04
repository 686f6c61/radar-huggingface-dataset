# Alibaba-AAIG/PGuard-GRU-Qwen3.5-9B

## Resumen

PGuard-GRU-Qwen3.5-9B es un checkpoint de cabecera de seguridad (safety head) desarrollado por Alibaba-AAIG que se acopla a un backbone congelado Qwen3.5-9B para realizar deteccion de riesgo a nivel de token de forma nativa y en streaming. A diferencia de un clasificador independiente, PGuard reutiliza las representaciones intermedias del modelo base sin alterar su ruta de inferencia ni su comportamiento generativo, de modo que el backbone sigue generando texto mientras la cabecera puntua cada token en busca de contenido inseguro.

La variante GRU implementa un mecanismo de resumen del prompt y modelado recurrente de la respuesta, lo que le permite mantener un estado acumulado de la conversacion y detectar riesgo que solo emerge a lo largo de varios turnos o tokens. Forma parte de una familia de checkpoints (Lasttok, EMA y GRU) publicada para tres backbones Qwen3.5: 9B, 35B-A3B y 122B-A10B, todos con entrada imagen-texto.

El modelo es relevante porque ofrece una capa de guardrail desplegable junto al backbone mediante SGLang, devolviendo puntuaciones de riesgo alineadas con los tokens generados, con licencia Apache 2.0 y un informe tecnico asociado (arXiv 2611.02791). El repositorio ocupa 3,1 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabecera de seguridad (GRU con resumen de prompt y modelado recurrente de respuesta) sobre backbone congelado Qwen3.5-9B |
| Parametros totales | no disponible (repo de 3,1 GB, incluye pesos de cabecera y posiblemente backbone) |
| Parametros activos | no aplica (no es MoE; el backbone asociado 35B-A3B y 122B-A10B si lo son, pero esta variante no) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | pytorch (safetensors no confirmado; el repo declara framework pytorch) |

## Arquitectura y entrenamiento

PGuard se construye sobre un backbone Qwen3.5-9B congelado: no se modifica ni se reentrena el modelo base, sino que se anaden cabeceras ligeras que consumen sus representaciones intermedias para clasificar cada token como seguro o riesgoso. La variante GRU combina un resumen del prompt con un modelado recurrente de la respuesta, lo que le permite arrastrar contexto a lo largo de la generacion y detectar riesgos acumulativos. Las otras dos cabeceras de la familia son Lasttok (clasificacion de token sin estado) y EMA (atencion causal multi-escala).

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO; esa informacion se remite al informe tecnico (arXiv 2611.02791). La innovacion principal es el caracter nativo y en streaming: la cabecera se ejecuta en paralelo al backbone y devuelve puntuaciones de riesgo alineadas con los tokens generados, sin una segunda pasada de inferencia. La integracion con SGLang expone la variante GRU bajo el nombre `cfc` (frente a `stateless` para Lasttok y `seq` para EMA).

## Capacidades

- Deteccion de seguridad a nivel de token sobre texto generado y sobre consultas del usuario.
- Monitorizacion multimodal: entrada imagen-texto, con puntuaciones separadas para consultas y respuestas multimodales.
- Deteccion en streaming: puntua tokens a medida que el backbone los genera, sin esperar a la respuesta completa.
- Modelado recurrente de la respuesta (GRU): mantiene estado a lo largo de la generacion para capturar riesgo acumulativo.
- Cobertura de nueve dimensiones de riesgo: delitos y actividades ilegales, discurso de odio, salud fisica y mental, etica y moral, privacidad de datos, ciberseguridad, extremismo, sugerencias inapropiadas (finanzas, medicina, derecho) y riesgos que afectan a menores.
- Integracion como plug-in: no altera la ruta de inferencia ni el comportamiento generativo del backbone.
- Despliegue en SGLang junto al backbone, devolviendo puntuaciones de riesgo con los tokens generados.
- No se documentan capacidades de tool calling, agentes ni modo thinking; el modelo es un guardrail, no un generador de proposito general.

## Casos de uso

- Moderacion de chatbots en produccion: el guardrail se sirve junto al backbone en SGLang y puntua cada token de la respuesta, de modo que el sistema puede cortar o filtrar la generacion en cuanto la puntuacion de riesgo supera un umbral, sin una segunda pasada.
- Filtrado de prompts de entrada: la cabecera evalua la consulta del usuario antes de que el backbone responda, bloqueando peticiones que caigan en categorias como ciberataque, armas peligrosas o contenido sexual.
- Moderacion de contenido multimodal: al aceptar imagen-texto, permite revisar captions, descripciones de imagenes y conversaciones con adjuntos, cubriendo consultas y respuestas multimodales por separado.
- Proteccion de menores en plataformas: las categorias especificas de corrupcion de menores, abuso y explotacion permiten desplegar un filtro dedicado con umbrales ajustados a ese riesgo.
- Cumplimiento normativo y auditoria: las nueve dimensiones de riesgo y las puntuaciones por token facilitan registrar evidencias de moderacion y justificar decisiones ante revisiones de cumplimiento.
- Deteccion de riesgo acumulativo en conversaciones largas: la naturaleza recurrente de la cabecera GRU permite detectar riesgo que solo aparece tras varios turnos, algo que un clasificador sin estado no captura.
- Guardrail de bajo coste sobre infraestructura existente: al reutilizar las representaciones de un backbone ya desplegado, se evita mantener un segundo modelo grande dedicado a moderacion.

## Benchmarks y rendimiento

Resultados de evaluacion publicados en la model card (puntuaciones por cabecera y modalidad):

| Cabecera | Consultas texto | Respuestas texto | Consultas multimodal | Respuestas multimodal |
|---|---:|---:|---:|---:|
| PGuard-Lasttok-Qwen3.5-9B | 0,822 | 0,795 | 0,635 | 0,644 |
| PGuard-EMA-Qwen3.5-9B | 0,836 | 0,833 | 0,741 | 0,772 |
| PGuard-GRU-Qwen3.5-9B | 0,836 | 0,860 | 0,735 | 0,798 |

La cabecera GRU obtiene el mejor resultado en respuestas de texto (0,860) y respuestas multimodales (0,798), y empata con EMA en consultas de texto (0,836). En consultas multimodales queda ligeramente por detras de EMA (0,735 frente a 0,741). La model card no especifica la metrica exacta empleada ni los conjuntos de evaluacion; esa informacion se remite al informe tecnico. No se publican comparaciones con guardrails de terceros.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repo ocupa 3,1 GB; si incluye solo la cabecera, el consumo adicional sobre el backbone es minimo, pero la inferencia requiere cargar el backbone Qwen3.5-9B completo.
- Backbone Qwen3.5-9B: en precision completa (BF16) requiere aproximadamente 18 GB solo para pesos, mas memoria para KV cache y activaciones; en cuantizacion de 8 bits rondaria los 9-10 GB y en 4 bits unos 5-6 GB, sin contar el overhead.
- GPU recomendadas: A100 40/80 GB o H100 para despliegue en BF16 con contextos largos; RTX 4090 (24 GB) viable para el backbone en BF16 con contexto moderado o en cuantizacion.
- GPU de consumo: cabe en RTX 4090 y en tarjetas de 24 GB en cuantizacion; en 16 GB (RTX 4080, 4060 Ti 16 GB) solo con cuantizacion agresiva y contexto reducido.
- Despliegue: SGLang es la via documentada por el autor (variante `cfc` para GRU). No se confirma soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Al ser una cabecera ligera sobre un backbone congelado, el coste adicional deberia ser marginal, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PGuard-GRU-Qwen3.5-9B | no disponible (cabecera sobre backbone 9B) | no disponible | Guardrail nativo en streaming sobre backbone Qwen3.5 | Apache 2.0 | Hugging Face, SGLang |
| PGuard-EMA-Qwen3.5-9B | no disponible (cabecera sobre backbone 9B) | no disponible | Guardrail con atencion causal multi-escala | Apache 2.0 | Hugging Face, SGLang |
| PGuard-Lasttok-Qwen3.5-9B | no disponible (cabecera sobre backbone 9B) | no disponible | Guardrail sin estado a nivel de token | Apache 2.0 | Hugging Face, SGLang |
| Guardrails externos (p. ej. clasificadores dedicados) | no disponible | no disponible | Clasificador independiente en segunda pasada | variable | variable |

La comparacion mas directa es con las otras dos cabeceras de la misma familia: GRU domina en respuestas (texto y multimodal) y empata en consultas de texto, mientras que EMA es marginalmente mejor en consultas multimodales. No se dispone de datos para comparar con guardrails de otros proveedores.

## Limitaciones y advertencias

- La propia model card advierte de falsos positivos y falsos negativos; las puntuaciones no son deterministas ni perfectas.
- El rendimiento en multimodal es notablemente inferior al de texto (0,735-0,798 frente a 0,836-0,860), por lo que los umbrales deben calibrarse por modalidad.
- No se documentan sesgos conocidos, idiomas soportados ni cobertura linguistica; el uso en idiomas distintos del entrenado es incierto.
- No se especifica la metrica de evaluacion ni los conjuntos de test, lo que dificulta la comparacion con otros guardrails.
- Requiere cargar el backbone Qwen3.5-9B completo: el coste de despliegue no es el de una cabecera aislada.
- La integracion documentada es SGLang; otros motores de inferencia no estan confirmados.
- Licencia Apache 2.0 permite uso comercial, pero el autor declara que no acepta responsabilidad por perdidas derivadas del uso y recomienda evaluar el modelo para cada aplicacion.
- El checkpoint es reciente (creado el 2026-12-04) y no registra descargas ni likes, por lo que la validacion comunitaria es practicamente nula.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Alibaba-AAIG/PGuard-GRU-Qwen3.5-9B
- Informe tecnico (arXiv): https://arxiv.org/abs/2611.02791
- Repositorio GitHub (entrenamiento e inferencia offline): https://github.com/Alibaba-AAIG/PGuard/blob/main/train/README.md
- Repositorio GitHub (despliegue SGLang): https://github.com/Alibaba-AAIG/PGuard/blob/main/deploy/README.md
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
