# Alibaba-AAIG/PGuard-EMA-Qwen3.5-35B-A3B

## Resumen

PGuard-EMA-Qwen3.5-35B-A3B es un checkpoint de "guardrail" (sistema de moderacion y deteccion de riesgos) desarrollado por Alibaba-AAIG sobre el backbone congelado Qwen3.5-35B-A3B, un modelo de mezcla de expertos. A diferencia de los clasificadores de seguridad convencionales, PGuard no modifica la ruta de inferencia ni el comportamiento generativo del modelo base: aprovecha sus representaciones intermedias para realizar deteccion de seguridad a nivel de token de forma nativa y en streaming.

Este checkpoint concreto corresponde a la cabeza de seguridad EMA (multi-scale causal EMA-attention), una de las tres variantes publicadas junto a Lasttok y GRU. El modelo esta disenado para monitorizar tanto consultas como respuestas, en modalidad texto e imagen-texto, cubriendo nueve dimensiones de riesgo (delitos, discurso de odio, salud, etica, privacidad de datos, ciberseguridad, extremismo, sugerencias inapropiadas y riesgos sobre menores).

Su relevancia radica en que el guardrail se acopla al backbone sin alterar la generacion, lo que permite desplegarlo junto al modelo servido (por ejemplo, via SGLang) y devolver puntuaciones de riesgo token a token. La licencia Apache 2.0 y el soporte multimodal lo hacen atractivo para pipelines de moderacion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza de seguridad EMA (multi-scale causal EMA-attention) sobre backbone congelado Qwen3.5-35B-A3B (MoE) |
| Parametros totales | 35B en el backbone (no se especifica el tamano de la cabeza EMA) |
| Parametros activos | A3B (aproximadamente 3B activos en el backbone, segun nomenclatura) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (repo de 3,1 GB; no se detalla safetensors/GGUF) |

## Arquitectura y entrenamiento

PGuard se construye sobre un backbone congelado (Qwen3.5-35B-A3B) y anade una cabeza de clasificacion de seguridad que consume las representaciones intermedias del modelo. La variante EMA emplea una atencion EMA causal multi-escala, pensada para capturar dependencias a distintas escalas temporales en la secuencia. El diseno es "stateless" en el sentido de que no altera la ruta de generacion original: la cabeza puntua tokens de forma paralela a la inferencia del backbone.

El modelo realiza deteccion a nivel de token tanto en consultas como en respuestas, y admite entrada imagen-texto (multimodal). La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO para la cabeza. Se referencia un informe tecnico (arXiv:2611.02791) para los detalles de evaluacion y entrenamiento.

## Capacidades

- Deteccion de seguridad a nivel de token en streaming, sin interrumpir la generacion del backbone.
- Monitorizacion de consultas (queries) y respuestas (responses) de forma independiente.
- Modalidad multimodal: entrada imagen-texto para consultas y respuestas.
- Cobertura de nueve dimensiones de riesgo: delitos y actividades ilegales, discurso de odio, salud fisica y mental, etica y moral, privacidad de datos, ciberseguridad, extremismo, sugerencias inapropiadas (finanzas, medicina, derecho) y riesgos sobre menores.
- Integracion con SGLang para servir el guardrail junto al backbone y devolver puntuaciones de riesgo con los tokens generados.
- No soporta tool calling ni agentes por si mismo: es una cabeza de clasificacion de seguridad, no un modelo generativo autonomo.

## Casos de uso

- Moderacion de chatbots en produccion: desplegado junto al backbone via SGLang, puntua cada token generado y permite cortar respuestas de riesgo en tiempo real sin reescribir el pipeline de generacion.
- Filtrado de prompts de entrada: evalua la consulta del usuario antes de pasarla al LLM para bloquear solicitudes sobre armas, drogas o contenido ilegal.
- Moderacion multimodal en plataformas de imagenes: al aceptar imagen-texto, detecta contenido de riesgo en publicaciones con imagen y pie de texto.
- Cumplimiento normativo y governance: genera puntuaciones de riesgo por categoria para auditoria y trazabilidad de las interacciones del modelo.
- Proteccion de menores: activa alertas especificas en la dimension de riesgos sobre menores (corrupcion, abuso, delincuencia) en entornos educativos o de mensajeria.
- Deteccion de phishing e ingenieria social: la dimension de ciberseguridad permite marcar intentos de suplantacion o codigo malicioso en conversaciones.
- Guardrail de segundo modelo: como capa independiente sobre un LLM ya servido, sin tocar sus pesos ni su ruta de inferencia.

## Benchmarks y rendimiento

La model card solo publica metricas de evaluacion para la familia Qwen3.5-9B. No se proporcionan resultados para el checkpoint de 35B-A3B.

| Cabeza | Consultas texto | Respuestas texto | Consultas multimodal | Respuestas multimodal |
|---|---:|---:|---:|---:|
| PGuard-Lasttok-Qwen3.5-9B | 0,822 | 0,795 | 0,635 | 0,644 |
| PGuard-EMA-Qwen3.5-9B | 0,836 | 0,833 | 0,741 | 0,772 |
| PGuard-GRU-Qwen3.5-9B | 0,836 | 0,860 | 0,735 | 0,798 |

No se han publicado resultados de benchmarks del checkpoint de 35B-A3B en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo pesa 3,1 GB (cabeza EMA), pero requiere cargar el backbone Qwen3.5-35B-A3B completo para funcionar.
- El backbone MoE de 35B con aproximadamente 3B activos no cabe en GPUs de consumo en precision completa; requiere GPUs de datacenter (A100, H100) o cuantizacion agresiva para consumer.
- Despliegue recomendado: SGLang (variante `seq` para la cabeza EMA), segun la documentacion de despliegue del repositorio.
- Opciones adicionales de despliegue (vLLM, llama.cpp, Ollama, TGI): no documentadas para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia |
|---|---|---|---|---|
| PGuard-EMA-Qwen3.5-35B-A3B | 35B (backbone MoE) | no disponible | Texto + imagen | Apache 2.0 |
| PGuard-GRU-Qwen3.5-35B-A3B | 35B (backbone MoE) | no disponible | Texto + imagen | Apache 2.0 |
| PGuard-Lasttok-Qwen3.5-35B-A3B | 35B (backbone MoE) | no disponible | Texto + imagen | Apache 2.0 |

Las tres variantes comparten backbone y licencia; difieren en la cabeza de seguridad (EMA, GRU, Lasttok). No se dispone de datos de rendimiento del checkpoint de 35B para comparar entre variantes. No se han identificado en la informacion proporcionada modelos de guardrail externos comparables.

## Limitaciones y advertencias

- El propio autor advierte de falsos positivos y falsos negativos en las predicciones; requiere evaluacion especifica para cada aplicacion.
- No se documentan sesgos conocidos ni la composicion del dataset de entrenamiento, lo que dificulta auditar posibles sesgos por idioma o cultura.
- Idiomas soportados no especificados; el rendimiento fuera del ingles/chino no esta garantizado.
- Depende del backbone Qwen3.5-35B-A3B: el coste computacional y de memoria es el del modelo completo, no el de una cabeza ligera aislada.
- La licencia Apache 2.0 permite uso comercial, pero el usuario es responsable del cumplimiento normativo y del comportamiento downstream.
- No es un modelo generativo autonomo: no debe usarse como sustituto de un LLM para tareas de generacion, razonamiento o agentes.
- Uso previsto para investigacion y fines licitos segun el disclaimer del autor.

## Enlaces

- Hugging Face: https://huggingface.co/Alibaba-AAIG/PGuard-EMA-Qwen3.5-35B-A3B
- Informe tecnico (arXiv): https://arxiv.org/abs/2611.02791
- Repositorio GitHub (entrenamiento e inferencia offline): https://github.com/Alibaba-AAIG/PGuard/blob/main/train/README.md
- Repositorio GitHub (despliegue SGLang): https://github.com/Alibaba-AAIG/PGuard/blob/main/deploy/README.md
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
