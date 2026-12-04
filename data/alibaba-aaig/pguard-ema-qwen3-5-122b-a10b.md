# Alibaba-AAIG/PGuard-EMA-Qwen3.5-122B-A10B

## Resumen

PGuard-EMA-Qwen3.5-122B-A10B es un checkpoint de cabecera de seguridad (safety head) desarrollado por Alibaba-AAIG sobre el backbone congelado Qwen3.5-122B-A10B, un modelo MoE de gran escala. No se trata de un modelo generativo independiente, sino de un modulo de deteccion de riesgo a nivel de token que aprovecha las representaciones intermedias del backbone sin alterar su ruta de inferencia ni su comportamiento generativo. La variante EMA emplea una atencion causal multi-escala basada en media movil exponencial para clasificar tokens y conversaciones.

El modelo resuelve el problema de la moderacion de contenido en sistemas multimodales (texto e imagen): detecta riesgos tanto en las consultas del usuario como en las respuestas generadas, de forma nativa y en streaming. Su relevancia actual radica en que se integra como plug-in sobre el propio LLM, devolviendo puntuaciones de riesgo junto a los tokens generados, lo que permite bloquear o marcar contenido en tiempo real sin un segundo modelo independiente.

La publicacion incluye cabeceras Lasttok, EMA y GRU para tres backbones Qwen3.5 (9B, 35B-A3B y 122B-A10B). Este checkpoint concreto corresponde al backbone de mayor tamano (122B totales, 10B activos) con la cabecera EMA. La licencia es Apache 2.0 y el repositorio ocupa 3,1 GB, coherente con un conjunto de pesos de cabecera mas que con el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabecera de seguridad sobre backbone transformer MoE congelado (Qwen3.5-122B-A10B); atencion causal multi-escala EMA |
| Parametros totales | 122B (backbone); parametros de la cabecera no disponibles |
| Parametros activos | 10B (backbone MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | pytorch (safetensors/bin no especificado); tamano del repo 3,1 GB |

## Arquitectura y entrenamiento

PGuard se construye sobre un backbone fundacional congelado (Qwen3.5-122B-A10B, arquitectura MoE con 122B parametros totales y 10B activos) y anade una cabecera ligera de clasificacion de seguridad. La variante EMA implementa una atencion causal multi-escala mediante media movil exponencial, que agrega informacion a distintas escalas temporales para producir deteccion a nivel de token. Segun la model card, el backbone no se modifica ni en su ruta de inferencia ni en su comportamiento de generacion, de modo que la cabecera actua como observador pasivo de las representaciones intermedias.

La model card describe tres tipos de cabecera: Lasttok (clasificacion de tokens sin estado), EMA (atencion causal multi-escala) y GRU (resumen de prompt y modelado recurrente de la respuesta). El entrenamiento se realiza sobre las representaciones del backbone congelado; no se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO. La evaluacion cubre consultas y respuestas, tanto en texto como en multimodal, y las definiciones de riesgo abarcan nueve dimensiones (delitos, discurso de odio, salud fisica y mental, etica, privacidad de datos, ciberseguridad, extremismo, sugerencias inapropiadas y riesgos con menores). Existe un informe tecnico referenciado (arXiv:2611.02791) cuyo contenido no se ha proporcionado.

## Capacidades

- Deteccion de seguridad a nivel de token sobre las representaciones internas del backbone, sin alterar la generacion.
- Monitorizacion de consultas (queries) y de respuestas generadas (responses).
- Soporte multimodal texto-imagen, segun la tabla de backbones de la model card.
- Funcionamiento en streaming: devuelve puntuaciones de riesgo junto a los tokens generados.
- Clasificacion en nueve dimensiones de riesgo con categorias detalladas (por ejemplo, ciberseguridad incluye control de acceso, codigo malicioso, phishing; menores incluye abuso y explotacion).
- Integracion como plug-in sobre el backbone, sin segundo modelo independiente.
- Despliegue mediante SGLang con variante `seq` para la cabecera EMA.
- Entrenamiento e inferencia offline documentados en el repositorio de GitHub.

## Casos de uso

- Moderacion de chatbots en produccion: la cabecera puntua cada token de la respuesta mientras el backbone genera, permitiendo cortar o marcar contenido riesgoso en streaming sin esperar a completar la respuesta.
- Filtrado de prompts de usuario: deteccion de consultas que caen en categorias como armas peligrosas, phishing o contenido sexual ilicito antes de que el modelo responda, usando las representaciones del propio backbone.
- Moderacion de contenido multimodal: inspeccion de pares imagen-texto en plataformas que aceptan entradas visuales, aprovechando el soporte image-text declarado en la model card.
- Cumplimiento normativo y governance: registro de puntuaciones de riesgo por conversacion para auditoria y trazabilidad en despliegues sujetos a requisitos regulatorios.
- Seguridad en asistentes con tool calling: monitorizacion de respuestas que invocan herramientas para detectar sugerencias financieras, medicas o legales inapropiadas (dimension "Inappropriate Suggestions").
- Investigacion en alineacion y seguridad: uso de las cabeceras como sonda de las representaciones internas del backbone para estudiar donde y cuando emergen senales de riesgo.
- Proteccion de menores en plataformas educativas o sociales: deteccion de categorias especificas de corrupcion, abuso y delincuencia de menores en las interacciones.

## Benchmarks y rendimiento

La model card incluye resultados de evaluacion para el backbone de 9B (no para el de 122B-A10B). Se reproducen a continuacion como referencia de la familia; no hay datos publicados para este checkpoint concreto en la informacion disponible.

| Cabecera (Qwen3.5-9B) | Consultas texto | Respuestas texto | Consultas multimodal | Respuestas multimodal |
|---|---:|---:|---:|---:|
| PGuard-Lasttok | 0,822 | 0,795 | 0,635 | 0,644 |
| PGuard-EMA | 0,836 | 0,833 | 0,741 | 0,772 |
| PGuard-GRU | 0,836 | 0,860 | 0,735 | 0,798 |

No se han publicado resultados de benchmarks para PGuard-EMA-Qwen3.5-122B-A10B en la informacion disponible.

## Requisitos de hardware

- El checkpoint de cabecera ocupa 3,1 GB; requiere cargar ademas el backbone Qwen3.5-122B-A10B (122B parametros totales, 10B activos) para funcionar.
- VRAM estimada para el backbone completo: muy elevada; con cuantizacion de 4 bits el backbone de 122B rondaria decenas de GB, aunque no se dispone de cifras oficiales para este modelo.
- GPU recomendadas: no disponible de forma especifica; por el tamano del backbone se requiere hardware de clase servidor (multi-GPU A100/H100) salvo cuantizacion agresiva.
- Viabilidad en GPU de consumo: no confirmada; el backbone de 122B dificilmente cabe en una unica GPU consumer incluso cuantizado.
- Despliegue: SGLang documentado en el repositorio (variante `seq` para EMA); otras opciones (vLLM, llama.cpp, TGI) no estan confirmadas en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PGuard-EMA-Qwen3.5-122B-A10B | 122B (10B activos) | no disponible | Guardrail plug-in sobre backbone congelado | Apache 2.0 | Hugging Face |
| PGuard-GRU-Qwen3.5-122B-A10B | 122B (10B activos) | no disponible | Guardrail con modelado recurrente | Apache 2.0 | Hugging Face |
| PGuard-Lasttok-Qwen3.5-122B-A10B | 122B (10B activos) | no disponible | Guardrail de clasificacion sin estado | Apache 2.0 | Hugging Face |

No se dispone de datos de modelos de guardrail de terceros en la informacion proporcionada para una comparativa externa; no disponible.

## Limitaciones y advertencias

- Las predicciones pueden incluir falsos positivos y falsos negativos, segun advierte la propia model card; requiere evaluacion en el caso de uso concreto.
- No es un modelo generativo autonomo: necesita el backbone Qwen3.5-122B-A10B para operar, lo que multiplica los requisitos de hardware.
- Los benchmarks publicados corresponden al backbone de 9B; el rendimiento del checkpoint de 122B no esta documentado en la informacion disponible.
- Idiomas soportados no declarados; el comportamiento multilingue no esta confirmado.
- Longitud de contexto no disponible.
- El usuario es responsable del cumplimiento normativo y del comportamiento downstream; los autores no asumen responsabilidad por perdidas derivadas del uso.
- Uso previsto para investigacion y fines licitos; la licencia Apache 2.0 permite uso comercial, pero la idoneidad para produccion debe validarse empiricamente.
- El informe tecnico esta referenciado pero su contenido no se ha proporcionado, por lo que no se pueden verificar detalles de entrenamiento ni sesgos conocidos.

## Enlaces

- Hugging Face: https://huggingface.co/Alibaba-AAIG/PGuard-EMA-Qwen3.5-122B-A10B
- Repositorio GitHub (entrenamiento e inferencia offline): https://github.com/Alibaba-AAIG/PGuard/blob/main/train/README.md
- Repositorio GitHub (despliegue SGLang): https://github.com/Alibaba-AAIG/PGuard/blob/main/deploy/README.md
- Informe tecnico (arXiv): https://arxiv.org/abs/2611.02791
