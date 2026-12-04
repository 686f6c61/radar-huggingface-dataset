# Alibaba-AAIG/PGuard-GRU-Qwen3.5-35B-A3B

## Resumen

PGuard-GRU-Qwen3.5-35B-A3B es un checkpoint de cabecera de seguridad (safety head) desarrollado por Alibaba-AAIG que se acopla sobre el backbone congelado Qwen3.5-35B-A3B, un modelo MoE de 35.000 millones de parametros totales. No es un modelo generativo independiente: es un guardrail nativo, en streaming y plug-in que reutiliza las representaciones intermedias del backbone para realizar deteccion de seguridad a nivel de token, sin modificar la ruta de inferencia ni el comportamiento generativo original del modelo base.

La variante GRU implementa un mecanismo de resumen de prompt y modelado recurrente de la respuesta, lo que le permite puntuar el riesgo de forma secuencial conforme se generan los tokens. Forma parte de una familia que cubre tres backbones (Qwen3.5-9B, 35B-A3B y 122B-A10B) y tres tipos de cabecera (Lasttok, EMA y GRU), con soporte tanto para entradas de texto como multimodales (imagen-texto).

Su relevancia actual reside en que ofrece monitorizacion de seguridad en tiempo real integrada en el propio ciclo de generacion, con una taxonomia de riesgos amplia (nueve dimensiones: delitos, discurso de odio, salud, etica, privacidad, ciberseguridad, extremismo, sugerencias inapropiadas y riesgos con menores) y despliegue via SGLang junto al backbone.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Safety head GRU (resumen de prompt y modelado recurrente de respuesta) sobre backbone congelado Qwen3.5-35B-A3B (MoE transformer) |
| Parametros totales | 35B (backbone Qwen3.5-35B-A3B); parametros de la cabecera GRU: no disponible |
| Parametros activos | A3B (aproximadamente 3B activos en el backbone, segun nomenclatura) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (repo de 3,1 GB); safetensors/GGUF: no disponible |

## Arquitectura y entrenamiento

El modelo se compone de dos piezas: un backbone Qwen3.5-35B-A3B congelado (arquitectura MoE, etiqueta `qwen3_5_moe`) y una cabecera de seguridad GRU entrenada encima. La cabecera GRU realiza summarizacion del prompt y modelado recurrente de la respuesta, lo que la diferencia de las variantes Lasttok (clasificacion de token sin estado) y EMA (atencion causal multi-escala). El backbone no se modifica: sus representaciones intermedias se explotan para la deteccion de seguridad a nivel de token, preservando la ruta de inferencia y el comportamiento generativo originales.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO en la informacion proporcionada. La model card referencia un informe tecnico (arXiv:2611.02791) donde se detalla la evaluacion, pero los detalles de entrenamiento no se incluyen en los datos disponibles. La innovacion principal es el caracter nativo y streaming del guardrail: la puntuacion de riesgo se produce token a token durante la generacion, con una variante de despliegue SGLang (`cfc`) para servir el modelo junto al backbone.

## Capacidades

- Deteccion de seguridad a nivel de token sobre texto generado y sobre respuestas del modelo.
- Monitorizacion multimodal: soporta entradas imagen-texto (queries y respuestas multimodales).
- Puntuacion de riesgo en streaming, integrada en el ciclo de generacion sin alterar la salida del backbone.
- Clasificacion en nueve dimensiones de riesgo: delitos y actividades ilegales, discurso de odio, salud fisica y mental, etica y moral, privacidad de datos, ciberseguridad, extremismo, sugerencias inapropiadas (finanzas, medicina, derecho) y riesgos con menores.
- Modo plug-in: se acopla a un backbone Qwen3.5 existente y devuelve puntuaciones de riesgo junto a los tokens generados.
- Despliegue en SGLang con variante dedicada (`cfc`) para servir el guardrail junto al backbone.
- No es un modelo de proposito general: no genera texto, razona ni ejecuta tool calling por si mismo; su funcion es exclusivamente de moderacion y governance.

## Casos de uso

- Moderacion de chatbots en produccion: el guardrail puntua en streaming cada respuesta generada por el backbone Qwen3.5-35B-A3B, permitiendo bloquear o filtrar tokens de riesgo antes de que lleguen al usuario final.
- Filtrado de contenido en plataformas UGC: clasificacion de textos e imagenes subidas por usuarios en las nueve dimensiones de riesgo (discurso de odio, extremismo, contenido con menores) para encaminarlas a revision humana.
- Cumplimiento normativo y governance de LLM: registro de puntuaciones de riesgo por conversacion para auditoria y trazabilidad en despliegues empresariales sujetos a requisitos regulatorios.
- Proteccion de menores en asistentes conversacionales: deteccion especifica de las categorias de riesgos con menores (corrupcion, abuso y explotacion, delincuencia juvenil) durante la generacion.
- Seguridad en asistentes multimodales: monitorizacion de consultas y respuestas que combinan imagen y texto, cubriendo casos que los filtros solo de texto no detectan.
- Deteccion de fuga de informacion: clasificacion de privacidad personal y secretos comerciales en respuestas generadas, util en entornos corporativos con datos sensibles.
- Investigacion en safety alignment: uso del checkpoint como baseline reproducible para estudiar deteccion de riesgo en streaming sobre backbones MoE de gran tamano.

## Benchmarks y rendimiento

La model card incluye resultados de evaluacion para la familia Qwen3.5-9B (no para el backbone de 35B-A3B). Se reproducen a continuacion como referencia de la cabecera GRU frente a las otras variantes:

| Cabecera (backbone Qwen3.5-9B) | Queries texto | Respuestas texto | Queries multimodal | Respuestas multimodal |
|---|---:|---:|---:|---:|
| PGuard-Lasttok | 0,822 | 0,795 | 0,635 | 0,644 |
| PGuard-EMA | 0,836 | 0,833 | 0,741 | 0,772 |
| PGuard-GRU | 0,836 | 0,860 | 0,735 | 0,798 |

No se han publicado resultados de benchmarks especificos para el checkpoint PGuard-GRU-Qwen3.5-35B-A3B en la informacion disponible. La metrica empleada en la tabla no se especifica en la model card.

## Requisitos de hardware

- El repo del checkpoint ocupa 3,1 GB; el backbone Qwen3.5-35B-A3B debe cargarse adicionalmente para la inferencia, por lo que los requisitos de VRAM dependen fundamentalmente del backbone, no de la cabecera.
- VRAM estimada para el backbone de 35B en precision completa: no disponible en la informacion proporcionada; en cuantizaciones de 4-8 bits requeriria GPUs de gama alta o multiples GPUs, aunque no se confirman cuantizaciones soportadas.
- GPUs recomendadas: no disponible. Por el tamano del backbone MoE, un despliegue en A100/H100 o GPUs con memoria suficiente seria el escenario tipico, pero no se confirma en la documentacion.
- Viabilidad en GPU de consumo (RTX 4090, etc.): no confirmada; depende de la cuantizacion del backbone, no documentada.
- Opciones de despliegue: SGLang (variante `cfc` para la cabecera GRU), segun la model card; vLLM, llama.cpp, Ollama o TGI no se mencionan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PGuard-GRU-Qwen3.5-35B-A3B | 35B (backbone MoE) + cabecera GRU | no disponible | Guardrail streaming nativo multimodal | Apache 2.0 | Hugging Face (Alibaba-AAIG) |
| PGuard-EMA-Qwen3.5-35B-A3B | 35B (backbone MoE) + cabecera EMA | no disponible | Guardrail streaming con atencion EMA multi-escala | Apache 2.0 | Hugging Face (Alibaba-AAIG) |
| PGuard-Lasttok-Qwen3.5-35B-A3B | 35B (backbone MoE) + cabecera Lasttok | no disponible | Guardrail por clasificacion de token sin estado | Apache 2.0 | Hugging Face (Alibaba-AAIG) |
| PGuard-GRU-Qwen3.5-9B | 9B (backbone) + cabecera GRU | no disponible | Guardrail streaming multimodal (variante menor) | Apache 2.0 | Hugging Face (Alibaba-AAIG) |

Comparativas con guardrails de otros desarrolladores (p. ej. clasificadores de moderacion independientes): no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Las predicciones pueden incluir falsos positivos y falsos negativos; la propia model card lo advierte y recomienda evaluar el modelo para cada aplicacion concreta.
- No es un modelo generativo: requiere el backbone Qwen3.5-35B-A3B para funcionar; no puede usarse de forma autonoma.
- Los benchmarks publicados corresponden a la variante de 9B; no hay datos de rendimiento para el checkpoint de 35B-A3B.
- No se documentan los idiomas soportados ni la longitud de contexto, lo que limita la planificacion de despliegues multilingues o con ventanas largas.
- No se detallan los datos de entrenamiento ni posibles sesgos de la cabecera; el riesgo de sesgo en la clasificacion de contenido sensible no esta cuantificado.
- La licencia Apache 2.0 permite uso comercial, pero el usuario es responsable del cumplimiento normativo y del comportamiento downstream.
- El proyecto se declara orientado a investigacion y usos licitos; los autores no asumen responsabilidad por perdidas derivadas del uso.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Alibaba-AAIG/PGuard-GRU-Qwen3.5-35B-A3B
- Informe tecnico (arXiv): https://arxiv.org/abs/2611.02791
- Repositorio GitHub (entrenamiento e inferencia offline): https://github.com/Alibaba-AAIG/PGuard/blob/main/train/README.md
- Repositorio GitHub (despliegue SGLang): https://github.com/Alibaba-AAIG/PGuard/blob/main/deploy/README.md
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
