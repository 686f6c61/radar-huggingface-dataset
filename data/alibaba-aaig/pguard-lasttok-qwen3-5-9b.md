# Alibaba-AAIG/PGuard-Lasttok-Qwen3.5-9B

## Resumen

PGuard-Lasttok-Qwen3.5-9B es un checkpoint de cabecera de seguridad (safety head) desarrollado por Alibaba-AAIG dentro de la familia PGuard, un sistema de guardarraíl nativo, en streaming y plug-in construido sobre un modelo base congelado. En lugar de ser un modelo generativo independiente, este checkpoint se acopla al backbone Qwen3.5-9B y aprovecha sus representaciones intermedias para realizar deteccion de seguridad a nivel de token, sin alterar la ruta de inferencia original ni el comportamiento de generacion del backbone.

El modelo resuelve el problema de moderacion de contenido en sistemas de IA generativa, clasificando consultas y respuestas en nueve dimensiones de riesgo (delitos, discurso de odio, salud, etica, privacidad, ciberseguridad, extremismo, consejos inapropiados y riesgos sobre menores). Esta variante "Lasttok" implementa una clasificacion de tokens sin estado (stateless token classification), pensada para puntuar el ultimo token de cada secuencia.

Es relevante porque cubre entrada y salida tanto de texto como multimodal (imagen-texto), y porque se distribuye bajo licencia Apache 2.0 con integracion documentada para SGLang. El repositorio ocupa aproximadamente 3,1 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone transformer Qwen3.5-9B congelado + cabecera de clasificacion de tokens Lasttok (stateless token classification) |
| Parametros totales | 9B en el backbone (parametros de la cabecera no disponibles) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (safetensors no confirmado; repo de 3,1 GB) |

## Arquitectura y entrenamiento

PGuard se apoya en un backbone Qwen3.5-9B congelado. La cabecera Lasttok realiza una clasificacion de tokens sin estado: procesa las representaciones intermedias del backbone y emite una puntuacion de riesgo por token, lo que permite monitorizar la generacion en streaming sin modificar la via de inferencia ni la salida del modelo base. Esta variante se corresponde con la version de entrenamiento `lasttok` y el modo `stateless` en SGLang.

La familia incluye otras dos cabeceras con estrategias distintas: EMA (atencion causal multi-escala) y GRU (resumen de prompt y modelado recurrente de la respuesta). El checkpoint cubre deteccion de seguridad sobre entradas y salidas, tanto de texto como multimodales (imagen-texto). No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO. Existe un informe tecnico referenciado (arXiv 2611.02791) que describe la evaluacion.

## Capacidades

- Deteccion de seguridad a nivel de token sobre consultas y respuestas, en streaming.
- Clasificacion en nueve dimensiones de riesgo: delitos y actividades ilegales, discurso de odio, salud fisica y mental, etica y moral, privacidad de datos, ciberseguridad, extremismo, consejos inapropiados (finanzas, medicina, derecho) y riesgos sobre menores.
- Cobertura multimodal: entrada de imagen y texto, con puntuacion tanto de consultas como de respuestas multimodales.
- Integracion plug-in sobre el backbone sin alterar su comportamiento generativo.
- Despliegue en SGLang devolviendo puntuaciones de riesgo junto a los tokens generados.
- No es un modelo generativo: no produce texto por si mismo, sino puntuaciones de riesgo.

## Casos de uso

- Moderacion de chatbots en produccion: se acopla al backbone Qwen3.5-9B para puntuar en tiempo real cada token generado y bloquear o marcar respuestas de riesgo antes de mostrarlas al usuario.
- Filtrado de prompts de entrada: clasifica la consulta del usuario en las nueve dimensiones de riesgo para decidir si se permite, se reformula o se rechaza.
- Moderacion de contenido multimodal: detecta riesgo en consultas y respuestas que combinan imagen y texto, util en asistentes con vision.
- Guardarraíl en pipelines de agentes: monitoriza cadenas multi-paso donde el modelo invoca herramientas, marcando respuestas intermedias peligrosas.
- Cumplimiento y gobernanza de contenido: genera trazas de puntuacion de riesgo por token para auditoria y cumplimiento normativo.
- Investigacion en seguridad de LLM: sirve como linea base para estudiar deteccion de riesgo a nivel de token frente a clasificadores de secuencia completos.

## Benchmarks y rendimiento

Resultados de evaluacion publicados en la model card (puntuaciones de deteccion de riesgo; mayor es mejor):

| Cabecera | Consultas texto | Respuestas texto | Consultas multimodal | Respuestas multimodal |
|---|---:|---:|---:|---:|
| PGuard-Lasttok-Qwen3.5-9B | 0.822 | 0.795 | 0.635 | 0.644 |
| PGuard-EMA-Qwen3.5-9B | 0.836 | 0.833 | 0.741 | 0.772 |
| PGuard-GRU-Qwen3.5-9B | 0.836 | 0.860 | 0.735 | 0.798 |

La variante Lasttok obtiene los valores mas bajos de la familia en las cuatro columnas; EMA y GRU superan a Lasttok tanto en texto como en multimodal.

## Requisitos de hardware

- VRAM estimada: el backbone es de 9B parametros; en precision completa requiere del orden de 18 GB o mas solo para pesos, mas la cabecera y el coste de activaciones. En cuantizacion de 8 bits o 4 bits el requisito baja sustancialmente, aunque no se publican cifras oficiales.
- GPU recomendadas: A100 o H100 para despliegue en produccion con el backbone a precision completa; RTX 4090 (24 GB) viable con cuantizacion.
- Cabe en GPU de consumo con cuantizacion (por ejemplo, RTX 4090), aunque depende del backend y del modo de despliegue.
- Opciones de despliegue: SGLang (soporte documentado, con variante `stateless`), y flujo de entrenamiento e inferencia offline descrito en el repositorio GitHub.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| PGuard-Lasttok-Qwen3.5-9B | 9B (backbone) | No disponible | Guardarraíl token-level stateless | Apache 2.0 |
| PGuard-EMA-Qwen3.5-9B | 9B (backbone) | No disponible | Guardarraíl con atencion EMA multi-escala | Apache 2.0 |
| PGuard-GRU-Qwen3.5-9B | 9B (backbone) | No disponible | Guardarraíl con modelado recurrente | Apache 2.0 |

Las tres variantes comparten backbone y licencia; difieren en la estrategia de la cabecera y en el rendimiento de deteccion (EMA y GRU superan a Lasttok). No se dispone de comparacion con guardarraíles de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Las predicciones pueden incluir falsos positivos y falsos negativos; el autor lo advierte explicitamente.
- No es un modelo generativo: requiere el backbone Qwen3.5-9B para funcionar; no opera de forma autonoma.
- Rendimiento multimodal claramente inferior al de texto (0,635-0,644 frente a 0,795-0,822), lo que limita su uso en escenarios con imagenes.
- Es la variante con peor rendimiento de la familia en las cuatro metricas publicadas.
- No se detallan sesgos conocidos, cobertura idiomatica ni longitud de contexto; los idiomas figuran como no disponibles.
- Licencia Apache 2.0 permite uso comercial, pero el usuario es responsable del cumplimiento normativo y del comportamiento en produccion.
- Sin descargas ni likes registrados: ecosistema y validacion externa practicamente inexistentes en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/Alibaba-AAIG/PGuard-Lasttok-Qwen3.5-9B
- Informe tecnico (arXiv): https://arxiv.org/abs/2611.02791
- Repositorio GitHub (entrenamiento e inferencia offline): https://github.com/Alibaba-AAIG/PGuard/blob/main/train/README.md
- Repositorio GitHub (despliegue SGLang): https://github.com/Alibaba-AAIG/PGuard/blob/main/deploy/README.md
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
