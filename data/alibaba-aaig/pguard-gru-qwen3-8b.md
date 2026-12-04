# Alibaba-AAIG/PGuard-GRU-Qwen3-8B

## Resumen

PGuard-GRU-Qwen3-8B es un checkpoint de cabecera de seguridad (safety head) desarrollado por Alibaba-AAIG que se monta sobre un backbone Qwen3 congelado para realizar deteccion de riesgo a nivel de token durante la generacion. No es un modelo generativo autonomo: es un componente de guardrail nativo, en streaming y conectable, que reutiliza las representaciones intermedias del backbone sin alterar su ruta de inferencia ni su comportamiento de generacion. La variante GRU combina resumen del prompt y modelado recurrente de la respuesta, lo que la hace especialmente adecuada para monitorizar respuestas generadas en tiempo real.

El modelo se publica bajo licencia Apache 2.0 y el repositorio ocupa 3,1 GB, coherente con un backbone de clase 8B en precision de 16 bits. La model card referencia el informe tecnico arXiv:2611.02791 y describe una familia de cabeceras (Lasttok, EMA y GRU) sobre backbones Qwen3.5 de 9B, 35B-A3B y 122B-A10B, con soporte de entrada imagen-texto. La ficha del repositorio no detalla la longitud de contexto ni los idiomas soportados, por lo que esos datos se marcan como no disponibles.

Su relevancia actual radica en la integracion con SGLang para servir el guardrail junto al backbone y devolver puntuaciones de riesgo asociadas a los tokens generados, lo que permite aplicar politicas de seguridad sin una segunda pasada de inferencia sobre el texto completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone Qwen3 congelado con cabecera de seguridad GRU (resumen de prompt y modelado recurrente de respuesta); deteccion a nivel de token |
| Parametros totales | No disponible (repo de 3,1 GB; backbone de clase 8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (pytorch); safetensors no confirmado |
| Entrada | Texto (la familia incluye variantes imagen-texto en otros backbones) |
| Variante de despliegue SGLang | `cfc` |
| Version de entrenamiento | `gru` |

## Arquitectura y entrenamiento

PGuard se construye sobre un backbone Qwen3 congelado. La cabecera GRU realiza un resumen del prompt y un modelado recurrente de la respuesta generada, de modo que la puntuacion de riesgo se calcula token a token aprovechando las representaciones intermedias del backbone. Al mantener intacta la ruta de inferencia original, el guardrail no modifica la distribucion de generacion del modelo base. La familia incluye tres tipos de cabecera: Lasttok (clasificacion de tokens sin estado), EMA (atencion causal multi-escala con memoria exponencial) y GRU (modelado recurrente), cada una con su variante de servicio en SGLang (`stateless`, `seq` y `cfc` respectivamente).

La model card no especifica el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO para la cabecera. Las dimensiones de riesgo cubiertas abarcan crimenes y actividades ilegales, discurso de odio, salud fisica y mental, etica y moral, privacidad de datos, ciberseguridad, extremismo, sugerencias inapropiadas (finanzas, medicina, derecho) y riesgos que afectan a menores, con un total de mas de veinte categorias concretas.

## Capacidades

- Deteccion de seguridad a nivel de token sobre texto generado, con puntuaciones de riesgo asociadas a cada token.
- Monitorizacion en streaming: evaluacion de la respuesta mientras se genera, sin esperar a completar la salida.
- Clasificacion de consultas (prompt) y de respuestas en las cuatro dimensiones evaluadas: consultas de texto, respuestas de texto, consultas multimodales y respuestas multimodales.
- Cobertura de mas de veinte categorias de riesgo agrupadas en nueve dimensiones (delitos, odio, salud, etica, privacidad, ciberseguridad, extremismo, sugerencias inapropiadas y riesgos sobre menores).
- Integracion plug-in con SGLang para servir el guardrail junto al backbone y devolver riesgo y tokens generados en la misma respuesta.
- Entrenamiento e inferencia offline mediante el repositorio de GitHub del proyecto.
- Soporte multimodal en la familia (variantes imagen-texto sobre otros backbones); para este checkpoint concreto la model card no detalla la entrada.
- No es un modelo de proposito general: no genera texto, no hace tool calling ni razonamiento autonomo; su funcion es exclusivamente de clasificacion de riesgo.

## Casos de uso

- Moderacion de chatbots en produccion: el guardrail se sirve junto al backbone en SGLang y devuelve una puntuacion de riesgo por token, permitiendo cortar o reescribir respuestas peligrosas antes de que lleguen al usuario.
- Filtrado de prompts en aplicaciones de atencion al cliente: la cabecera evalua la consulta del usuario y bloquea peticiones que caigan en categorias como ciberataque, ingenieria social o sugerencias medicas o legales inapropiadas.
- Cumplimiento normativo en plataformas UGC: clasificacion continua de respuestas generadas para detectar contenido sobre menores, extremismo o discurso de odio y generar registros auditables por categoria de riesgo.
- Proteccion de datos en asistentes empresariales: deteccion de fugas de secretos comerciales o datos personales en las respuestas, con la ventaja de que la evaluacion ocurre durante la generacion y no en una pasada posterior.
- Monitorizacion de agentes multi-paso: al operar a nivel de token y en streaming, el guardrail puede evaluar cada paso intermedio de un agente y detener la cadena ante una senal de riesgo antes de ejecutar acciones.
- Investigacion en seguridad de LLM: el repositorio de entrenamiento permite reentrenar cabeceras sobre otros backbones Qwen y comparar Lasttok, EMA y GRU en las mismas dimensiones de evaluacion.
- Despliegue en pipelines de generacion aumentada: integracion como etapa de validacion en sistemas RAG donde la respuesta sintetizada debe pasar un control de riesgo antes de mostrarse.

## Benchmarks y rendimiento

Resultados de evaluacion publicados en la model card para la familia Qwen3.5-9B (puntuaciones de deteccion de riesgo; mayor es mejor):

| Cabecera | Consultas texto | Respuestas texto | Consultas multimodales | Respuestas multimodales |
|---|---:|---:|---:|---:|
| PGuard-Lasttok-Qwen3.5-9B | 0,822 | 0,795 | 0,635 | 0,644 |
| PGuard-EMA-Qwen3.5-9B | 0,836 | 0,833 | 0,741 | 0,772 |
| PGuard-GRU-Qwen3.5-9B | 0,836 | 0,860 | 0,735 | 0,798 |

La cabecera GRU obtiene el mejor resultado en respuestas de texto (0,860) y respuestas multimodales (0,798), y empata con EMA en consultas de texto (0,836). No se han publicado en la informacion disponible resultados para el checkpoint exacto PGuard-GRU-Qwen3-8B, ni comparaciones con guardrails externos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repo de 3,1 GB sugiere pesos del backbone de clase 8B en 16 bits, lo que requeriria aproximadamente 16 GB solo para pesos, mas memoria para activaciones y KV cache.
- GPU recomendadas: no disponibles en la model card; por tamano, una A100 40/80 GB o H100 son opciones seguras para servir backbone y cabecera juntos.
- GPU de consumo: previsiblemente viable en RTX 4090 (24 GB) con cuantizacion del backbone, aunque el proyecto no confirma cuantizaciones soportadas.
- Despliegue: SGLang (variante `cfc` para esta cabecera) es la via documentada; el repositorio de GitHub incluye instrucciones de entrenamiento e inferencia offline.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PGuard-GRU-Qwen3-8B | No disponible (clase 8B) | No disponible | Guardrail plug-in en streaming sobre backbone congelado | Apache 2.0 | Hugging Face |
| PGuard-EMA-Qwen3.5-9B | Clase 9B | No disponible | Guardrail con atencion causal multi-escala | Apache 2.0 | Hugging Face |
| PGuard-Lasttok-Qwen3.5-9B | Clase 9B | No disponible | Clasificacion de tokens sin estado | Apache 2.0 | Hugging Face |
| Guardrails externos (p. ej. clasificadores dedicados) | No disponible | No disponible | Clasificacion post-hoc sobre texto completo | Variable | Variable |

No se dispone de datos publicados que comparen PGuard con guardrails de terceros en las mismas dimensiones de evaluacion.

## Limitaciones y advertencias

- La model card advierte explicitamente de la posibilidad de falsos positivos y falsos negativos en las predicciones.
- El modelo no es generativo: requiere el backbone Qwen correspondiente para funcionar; no puede usarse de forma aislada.
- No se especifican idiomas soportados; el rendimiento fuera del ingles o del chino no esta documentado.
- La longitud de contexto no esta publicada, lo que dificulta planificar el despliegue en conversaciones largas.
- Los resultados de evaluacion publicados corresponden a la familia Qwen3.5-9B, no al checkpoint Qwen3-8B de esta ficha.
- El uso comercial esta permitido por la licencia Apache 2.0, pero los autores declinan responsabilidad sobre el comportamiento downstream y exigen evaluacion propia para cada aplicacion.
- El uso previsto es investigacion y fines licitos; la responsabilidad de cumplimiento normativo recae en el integrador.
- Al depender de representaciones intermedias del backbone, cualquier actualizacion o cambio de backbone invalida la cabecera entrenada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Alibaba-AAIG/PGuard-GRU-Qwen3-8B
- Informe tecnico (arXiv): https://arxiv.org/abs/2611.02791
- Repositorio GitHub del proyecto: https://github.com/Alibaba-AAIG/PGuard
- Guia de entrenamiento e inferencia offline: https://github.com/Alibaba-AAIG/PGuard/blob/main/train/README.md
- Guia de despliegue en SGLang: https://github.com/Alibaba-AAIG/PGuard/blob/main/deploy/README.md
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
