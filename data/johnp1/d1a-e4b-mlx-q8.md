# JohnP1/d1a-e4b-mlx-q8

## Resumen

D1A-E4B v0.6 en formato MLX 8-bit es un modelo de decisión (no generativo) desarrollado por JohnP1, construido sobre el backbone de Google Gemma 4 E4B mediante un adaptador LoRA de rango 16 y una cabeza de puntero de 256 dimensiones. Su función no es generar texto, sino recibir un documento junto con un conjunto de preguntas (sí/no, elección múltiple o puntuación) y devolver una probabilidad calibrada para cada opción en un único forward pass. Esto garantiza que toda respuesta sea una opción válida, eliminando el riesgo de salidas malformadas.

El modelo resuelve tareas de clasificación y enrutamiento estructurado: etiquetado de pull requests (tipo de cambio, severidad, radio de impacto), enrutamiento de peticiones a equipos o agentes, triaje de mensajes y preguntas sobre imágenes, audio o vídeo. Está optimizado para Apple Silicon, con un tamaño aproximado de 6 GB en disco (más 1 GB de codificadores multimedia) y una latencia de unos 0,6 segundos por petición en un Apple M4.

Esta versión concreta (v0.6.1) introduce una temperatura de enrutamiento de 1,18 para peticiones con `"use_case": "routing"`, reduciendo el error de calibración de 0,093 a 0,026. El modelo se distribuye con licencia Apache 2.0 y soporta documentos en inglés y japonés, aunque las preguntas deben formularse en inglés. Es relevante ahora porque ofrece una alternativa determinista y ligera a los modelos generativos para tareas de decisión, con pesos cuantizados a 8 bits para inferencia local en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4 E4B) con adaptador LoRA (rango 16) y cabeza de puntero (256 dimensiones) |
| Parametros totales | 7.463.013.376 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 4.096 tokens en entrenamiento; documentos de hasta 1.536 tokens en etapas de PR |
| Tipos de cuantizacion | 8-bit en capas lineales y embeddings de token (grupo 64); embeddings por capa a 4-bit; cabeza de puntero en fp32 |
| Idiomas soportados | Preguntas en inglés; documentos en inglés y japonés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

D1A-E4B se construye sobre el backbone de Google Gemma 4 E4B (revisión `411aa17b`) al que se añade un adaptador LoRA de rango 16 aplicado a las proyecciones de atención y MLP (q, k, v, o, gate, up, down), junto con una cabeza de puntero de 256 dimensiones que produce las probabilidades por opción. El entrenamiento es incremental por versiones: v0.1 entrena decisiones generales sobre el suite decision-v7 (~12.500 registros de datasets públicos de clasificación más datos generados de políticas y reglas, 2 épocas, lr 5e-5); v0.2 añade fechas y evidencia faltante, decisiones duras, herramientas de desarrollo y documentos largos (hasta 4.096 tokens), además de decisiones en japonés desde JGLUE y enrutamiento de agentes; v0.3 y v0.4 se centran en etiquetado de pull requests con 3.500 PRs en inglés y 768 en japonés, ampliando en v0.4 con 4.063 PRs no vistos, 2.396 PRs de etiquetas raras y 2.185 PRs adicionales con etiqueta de radio de impacto.

La innovación principal es la sustitución de la generación de texto por una clasificación calibrada en un solo paso: cada pregunta se responde con una distribución de probabilidad sobre opciones predefinidas, lo que evita alucinaciones de formato y permite umbrales de confianza explícitos. La temperatura de calibración (1,95 general, 1,18 para enrutamiento) se almacena en `d1a_config.json`. No se menciona el uso de RLHF o DPO; el ajuste es supervisado sobre datos etiquetados y datos generados de políticas.

## Capacidades

- Clasificación de documentos con preguntas de tipo sí/no (`noul`), elección múltiple (`choice`) y puntuación, devolviendo probabilidades calibradas por opción.
- Etiquetado de pull requests: tipo de cambio, severidad (P0-P4) y radio de impacto.
- Enrutamiento de peticiones a equipos o agentes (routing) con temperatura específica de 1,18.
- Triaje de mensajes y soporte al cliente (por ejemplo, detección de enfado o asignación a equipo de facturación).
- Preguntas sobre imágenes, clips de voz y vídeo mediante codificadores multimedia adicionales (~1 GB).
- Soporte de documentos en inglés y japonés; preguntas únicamente en inglés.
- No es un modelo de chat: no genera texto libre; las respuestas provienen exclusivamente de la cabeza de decisión.
- No se menciona soporte de tool calling ni de razonamiento multi-paso en el sentido de agentes generativos.

## Casos de uso

- Etiquetado automático de pull requests en CI/CD: el modelo clasifica cada PR por tipo de cambio, severidad y radio de impacto, permitiendo priorizar revisiones y asignar revisores según el riesgo. Es adecuado porque devuelve probabilidades calibradas y funciona sobre documentos de hasta 1.536 tokens.
- Enrutamiento de tickets de soporte: dada una queja o consulta, el modelo asigna el equipo correcto (facturación, envíos, soporte) con una probabilidad por opción, lo que permite umbrales de confianza y escalado automático.
- Triaje de mensajes de clientes: detecta estados como enfado o urgencia mediante preguntas de tipo sí/no, útil para priorizar colas de atención al cliente.
- Clasificación de documentos largos: con contexto de hasta 4.096 tokens en entrenamiento, puede responder preguntas sobre contratos, informes o políticas internas sin generar texto libre.
- Análisis de contenido multimedia: usando los codificadores de foto, voz y vídeo, puede responder preguntas sobre una imagen o un clip de audio, por ejemplo para moderación o extracción de decisiones.
- Enrutamiento de peticiones a agentes en un sistema multi-agente: el modo routing con temperatura 1,18 permite decidir qué agente debe atender una solicitud con bajo error de calibración.
- Clasificación de documentación en japonés: aunque las preguntas van en inglés, los documentos pueden estar en japonés, lo que sirve para equipos con documentación mixta.

## Benchmarks y rendimiento

Los resultados publicados en la model card comparan v0.6 con v0.5 sobre distintos suites:

| Suite | v0.5 | v0.6 | Diferencia |
|---|---|---|---|
| Severidad en PRs nuevos (487 PRs posteriores al entrenamiento) | 74,7% | 79,1% | +4,3 puntos |
| Tipo de cambio en PRs nuevos | 86,7% | 90,6% | +3,9 puntos |
| Recall P1 | 0,22 | 0,35 | +0,13 |
| Documentos largos | no disponible | no disponible | +2,0 puntos |
| Enrutamiento agent-factory | no disponible | no disponible | +3,4 puntos |
| Transferencia held-out | no disponible | no disponible | +1,4 puntos |
| Decisiones duras (hard-v1) | no disponible | no disponible | −2,7 puntos |
| Tipo de cambio en test set antiguo congelado | no disponible | no disponible | −4,1 puntos |
| Error de calibración en routing (temperatura 1,18) | 0,093 | 0,026 | −0,067 |

No se han publicado resultados de benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 6 GB en disco para los pesos cuantizados, más 1 GB para los codificadores de foto, voz y vídeo; en memoria unificada de Apple Silicon se requiere un espacio similar.
- GPU recomendadas: Apple Silicon (M4 y superiores según la model card); no se mencionan GPU NVIDIA o AMD.
- Cabe en hardware de consumo: sí, en equipos Apple Silicon con al menos 8 GB de memoria unificada (recomendado 16 GB para incluir codificadores multimedia).
- Opciones de despliegue: paquete `d1a` (instalación vía pip desde el repositorio GitHub `jonpol01/d1a`), con soporte de `D1A.load` y `m.decide`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 0,6 segundos por petición en un Apple M4; no se proporcionan cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| D1A-E4B v0.6 MLX 8-bit | 7.463.013.376 | hasta 4.096 tokens | Clasificación y decisión calibrada | Apache 2.0 | Hugging Face (MLX) |
| JohnP1/d1a-e4b v0.5 | no disponible | no disponible | Clasificación y decisión | Apache 2.0 | Hugging Face |
| Gemma 4 E4B (base) | no disponible | no disponible | Generación de texto | no disponible | Hugging Face |
| Modelos de clasificación tipo BERT | no disponible | no disponible | Clasificación de texto | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo con alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de chat: `mlx_lm.generate` o LM Studio cargarán el backbone Gemma 4 y generarán texto ordinario, pero las respuestas de decisión solo las produce el paquete `d1a`.
- Las preguntas deben formularse en inglés; los documentos pueden estar en inglés o japonés, pero no se garantiza soporte para otras lenguas.
- v0.6 no supera la regla de release del proyecto frente a v0.5: pierde 2,7 puntos en decisiones duras (hard-v1) y 4,1 puntos en tipo de cambio sobre el test set antiguo congelado. Se distribuye como excepción por decisión del propietario.
- Riesgo de sesgo en las etiquetas de pull requests: las convenciones de etiquetado del proyecto han cambiado con el tiempo, y el modelo sigue las convenciones actuales, lo que puede discrepar con datos históricos.
- La calibración depende de la temperatura configurada; usar el modo routing sin la temperatura 1,18 puede aumentar el error de calibración.
- Licencia Apache 2.0 permite uso comercial, pero no se especifican restricciones adicionales sobre los datos de entrenamiento (PRs de NousResearch/hermes-agent, MIT, y JGLUE).
- No se han publicado evaluaciones de sesgos demográficos ni de alucinación en la información disponible.
- El modelo requiere el paquete `d1a` y hardware Apple Silicon; no hay soporte documentado para otras plataformas.

## Enlaces

- Hugging Face: https://huggingface.co/JohnP1/d1a-e4b-mlx-q8
- Modelo base: https://huggingface.co/JohnP1/d1a-e4b
- Gemma 4 E4B: https://huggingface.co/google/gemma-4-E4B
- Repositorio del paquete: https://github.com/jonpol01/d1a
- No se han encontrado papers, blogs o demos adicionales en la información disponible.
