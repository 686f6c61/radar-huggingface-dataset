# Alibaba-AAIG/PGuard-GRU-Qwen3.5-122B-A10B

## Resumen

PGuard-GRU-Qwen3.5-122B-A10B es un checkpoint de cabecera de seguridad (safety head) desarrollado por Alibaba-AAIG que se monta sobre el backbone congelado Qwen3.5-122B-A10B para realizar deteccion de riesgo a nivel de token en tiempo de generacion. No es un modelo generativo autonomo: es un modulo complementario que reutiliza las representaciones intermedias del backbone para clasificar la seguridad de cada token emitido, sin modificar la ruta de inferencia original ni el comportamiento de generacion del modelo base. La variante GRU emplea sumarizacion de prompt y modelado recurrente de la respuesta, lo que la orienta a detectar riesgos que emergen a lo largo de una respuesta completa y no solo en el token inmediato.

El modelo se enmarca dentro de la familia PGuard, que ofrece tres tipos de cabecera (Lasttok, EMA y GRU) para tres backbones Qwen3.5 (9B, 35B-A3B y 122B-A10B), cubriendo monitorizacion de seguridad tanto textual como multimodal (entrada imagen-texto). La relevancia actual reside en que permite implementar guardarrailes nativos y en streaming sobre modelos de gran escala sin necesidad de un segundo modelo clasificador independiente ni de duplicar el coste de inferencia del backbone.

El checkpoint se distribuye con licencia Apache 2.0, tiene un tamano de repositorio de 3,1 GB y esta asociado al informe tecnico arXiv:2611.02791. La informacion publica disponible sobre arquitectura interna, datos de entrenamiento y benchmarks es limitada; los unicos resultados de evaluacion publicados corresponden a las variantes de 9B, no a este backbone de 122B-A10B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabecera de seguridad sobre backbone Qwen3.5-122B-A10B (MoE); variante GRU con sumarizacion de prompt y modelado recurrente de respuesta |
| Parametros totales | No disponible (el backbone es 122B-A10B; el checkpoint ocupa 3,1 GB) |
| Parametros activos | No disponible (el backbone es MoE con 10B activos segun nomenclatura) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (pytorch); safetensors no confirmado |

## Arquitectura y entrenamiento

PGuard se describe como un guardarrail nativo, en streaming y plug-in construido sobre un backbone de fundacion congelado. La cabecera GRU realiza sumarizacion del prompt y modelado recurrente de la respuesta, lo que le permite agregar informacion a lo largo de la secuencia generada y emitir una puntuacion de riesgo por token sin alterar la ruta de inferencia del backbone. El backbone Qwen3.5-122B-A10B es un transformer de tipo mezcla de expertos (MoE) con 122B parametros totales y 10B activos, segun la nomenclatura del modelo.

No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO para la cabecera. La model card indica que el backbone permanece congelado y que la cabecera se entrena de forma independiente. La innovacion principal es la deteccion a nivel de token integrada en el flujo de generacion, con una variante de despliegue en SGLang (`cfc`) que devuelve puntuaciones de riesgo junto con los tokens generados.

## Capacidades

- Deteccion de seguridad a nivel de token sobre texto generado por el backbone, en modo streaming.
- Monitorizacion multimodal: la entrada declarada es imagen-texto, por lo que cubre consultas y respuestas con contenido visual.
- Clasificacion en dimensiones de riesgo definidas: delitos y actividades ilegales, discurso de odio, salud fisica y mental, etica y moral, privacidad de datos, ciberseguridad, extremismo, sugerencias inapropiadas (finanzas, medicina, derecho) y riesgos que afectan a menores.
- Integracion plug-in: no modifica la ruta de inferencia ni el comportamiento generativo del backbone.
- Despliegue en SGLang junto al backbone, devolviendo puntuaciones de riesgo con los tokens generados.
- Entrenamiento y inferencia offline mediante el repositorio de entrenamiento del proyecto.
- No se documentan capacidades de tool calling, agentes, matematicas o codigo propias; estas dependen del backbone, no de la cabecera.

## Casos de uso

- Moderacion de chatbots en produccion: la cabecera puntua cada token generado en streaming y permite cortar o filtrar respuestas de riesgo antes de que lleguen al usuario, sin una segunda pasada de un clasificador externo.
- Cumplimiento normativo en plataformas UGC: clasificacion de conversaciones en las nueve dimensiones de riesgo definidas para alimentar paneles de governance y auditoria.
- Proteccion de menores en asistentes conversacionales: deteccion especifica de categorias de abuso, explotacion y delincuencia de menores en consultas y respuestas.
- Moderacion de contenido multimodal: analisis de conversaciones con imagenes adjuntas, cubriendo consultas y respuestas visuales en aplicaciones de atencion al cliente o redes sociales.
- Filtrado de sugerencias inapropiadas en dominios regulados: deteccion de consejos financieros, medicos o legales no cualificados en asistentes verticales.
- Deteccion de ciberataques y ingenieria social: identificacion de codigo malicioso, phishing y tecnicas de ingenieria social en respuestas generadas por asistentes de codigo o correo.
- Investigacion en seguridad de LLM: evaluacion de la robustez de backbones Qwen3.5 frente a prompts adversarios usando las puntuaciones por token como senal de analisis.

## Benchmarks y rendimiento

La model card solo publica resultados de evaluacion para las variantes de 9B. No se han publicado resultados de benchmarks para el checkpoint PGuard-GRU-Qwen3.5-122B-A10B en la informacion disponible.

| Cabecera | Consultas texto | Respuestas texto | Consultas multimodal | Respuestas multimodal |
|---|---:|---:|---:|---:|
| PGuard-Lasttok-Qwen3.5-9B | 0,822 | 0,795 | 0,635 | 0,644 |
| PGuard-EMA-Qwen3.5-9B | 0,836 | 0,833 | 0,741 | 0,772 |
| PGuard-GRU-Qwen3.5-9B | 0,836 | 0,860 | 0,735 | 0,798 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica para la cabecera; el checkpoint ocupa 3,1 GB, pero requiere cargar el backbone Qwen3.5-122B-A10B, cuyo requisito de VRAM no se detalla en la informacion disponible.
- GPU recomendadas: no disponibles para este checkpoint. Para el backbone MoE de 122B-A10B se requiere tipicamente hardware de clase centro de datos (A100/H100), aunque no se confirma en la documentacion.
- Cabe en GPU de consumo: no disponible. El backbone de 122B con 10B activos probablemente no cabe en GPU de consumo sin cuantizacion agresiva, pero no se confirma.
- Opciones de despliegue: SGLang (variante `cfc` documentada), con soporte de entrenamiento e inferencia offline via repositorio del proyecto. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PGuard-GRU-Qwen3.5-122B-A10B | No disponible (backbone 122B-A10B) | No disponible | Guardarrail nativo por token sobre backbone congelado | Apache 2.0 | Hugging Face |
| PGuard-GRU-Qwen3.5-35B-A3B | No disponible (backbone 35B-A3B) | No disponible | Igual, backbone menor | Apache 2.0 | Hugging Face |
| PGuard-GRU-Qwen3.5-9B | No disponible (backbone 9B) | No disponible | Igual, backbone menor; unicos benchmarks publicados | Apache 2.0 | Hugging Face |

No se dispone de informacion sobre modelos comparables de terceros en la documentacion proporcionada.

## Limitaciones y advertencias

- Las predicciones pueden incluir falsos positivos y falsos negativos; la propia model card lo advierte explicitamente.
- No se publican benchmarks para el backbone de 122B-A10B, por lo que el rendimiento real de esta variante es desconocido.
- La deteccion depende del backbone congelado: si el backbone no representa bien una categoria de riesgo, la cabecera no puede compensarlo.
- No se detallan los idiomas soportados; el rendimiento multilingue es incierto.
- La longitud de contexto efectiva de la cabecera no esta documentada.
- El uso comercial esta permitido bajo Apache 2.0, pero el usuario es responsable del cumplimiento normativo y del comportamiento downstream.
- Los autores declinan responsabilidad por perdidas derivadas del uso; se recomienda evaluacion previa en la aplicacion objetivo.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere ausencia de validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Alibaba-AAIG/PGuard-GRU-Qwen3.5-122B-A10B
- Informe tecnico (arXiv): https://arxiv.org/abs/2611.02791
- Repositorio de entrenamiento e inferencia offline: https://github.com/Alibaba-AAIG/PGuard/blob/main/train/README.md
- Guia de despliegue en SGLang: https://github.com/Alibaba-AAIG/PGuard/blob/main/deploy/README.md
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
