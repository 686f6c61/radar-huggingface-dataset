# LeoTem/qwen3.5-9b-alert-triage-grpo

## Resumen

Qwen3.5-9B alert triage es un ajuste fino del modelo base Qwen/Qwen3.5-9B realizado por el usuario LeoTem como participacion en la competicion White Circle Halo (pista `ft-hf`). El modelo esta especializado en la triage de alertas sinteticas de inicio de sesion en la nube: recibe una alerta, la investiga utilizando cinco herramientas de telemetria de solo lectura bajo un presupuesto maximo de tres llamadas y devuelve un unico objeto JSON con una disposicion (`escalate`, `dismiss` o `request_analyst_review`), una puntuacion de riesgo, los identificadores de evidencia en los que se basa y una justificacion breve.

Tecnicamente se trata de un modelo de 9.409.813.744 parametros (9,4 mil millones) con arquitectura Qwen3.5, multimodal de entrada (etiqueta image-text-to-text) y pipeline de generacion de texto. El entrenamiento combina una fase de SFT con LoRA sobre investigaciones multiturno verificadas, una continuacion supervisada sobre investigaciones de referencia y recuperacion, y una fase final de GRPO multiturno de sesenta pasos ejecutada contra un servidor de rollout vLLM en el entorno de entrenamiento de Halo.

Su relevancia es acotada pero concreta: demuestra un flujo completo de post-entrenamiento con refuerzo (GRPO) sobre una tarea de seguridad operativa con uso de herramientas y presupuesto de llamadas, y publica resultados de evaluacion en un conjunto de desarrollo de 97 casos sinteticos. No es un modelo de proposito general ni un sustituto de un analista de seguridad, sino una prueba de concepto reproducible de triage automatizado bajo restricciones de herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (transformer, base Qwen/Qwen3.5-9B); modalidad image-text-to-text segun etiquetas |
| Parametros totales | 9.409.813.744 (9,4 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor no detalla cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 18,9 GB); adaptador LoRA en `adapter/` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer de 9,4 mil millones de parametros. El post-entrenamiento se estructura en tres fases segun la model card: (1) SFT con LoRA sobre investigaciones multiturno verificadas; (2) una continuacion supervisada (Stage 1b) sobre investigaciones de referencia y de recuperacion; y (3) sesenta pasos de GRPO multiturno (Stage 2) en el entorno de entrenamiento de Halo contra un servidor de rollout vLLM, con una alerta por paso y semilla de entrenamiento 42. Los pesos publicados son el adaptador de la Stage 2 fusionado en el checkpoint de la Stage 1b; el adaptador aislado se distribuye en `adapter/`.

La innovacion tecnica principal no esta en la arquitectura sino en el procedimiento: entrenamiento con refuerzo sobre una tarea agentica con herramientas de solo lectura y un presupuesto estricto de tres llamadas, con recompensa basada en la disposicion correcta y en citas de evidencia que cubran la evidencia decisoria. El modelo fue entrenado y evaluado con el modo de razonamiento desactivado (thinking off). No se detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas como DPO o decodificacion especulativa.

## Capacidades

- Triage de alertas de inicio de sesion en la nube: clasifica en `escalate`, `dismiss` o `request_analyst_review` con puntuacion de riesgo.
- Uso de herramientas (tool calling): invoca cinco herramientas de telemetria de solo lectura con un presupuesto maximo de tres llamadas por alerta.
- Razonamiento multiturno orientado a agentes: planifica que telemetria consultar y encadena llamadas dentro del presupuesto.
- Salida estructurada: devuelve un unico objeto JSON con disposicion, riesgo, IDs de evidencia y justificacion.
- Citacion de evidencia: identifica y referencia los IDs de telemetria que sustentan la decision.
- Generacion de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Capacidad multimodal de entrada declarada por la etiqueta `image-text-to-text` del modelo base; no se documenta su uso en esta tarea.
- Capacidades multilingues: no documentadas; no disponible.

## Casos de uso

- Triage automatizado de alertas de identidad en un SOC: el modelo recibe alertas de inicio de sesion en la nube, consulta telemetria de solo lectura (hasta tres llamadas) y devuelve una disposicion con justificacion y evidencias citadas, lo que permite priorizar la cola de analisis humano.
- Filtrado previo de falsos positivos: las alertas clasificadas como `dismiss` con evidencia citada pueden cerrarse automaticamente o con revision ligera, reduciendo el volumen que llega a los analistas.
- Enrutamiento a revision de analista: la disposicion `request_analyst_review` permite derivar casos ambiguos a un humano con un paquete de evidencia ya preparado.
- Generacion de informes de investigacion: el JSON de salida (disposicion, riesgo, IDs de evidencia, rationale) se integra directamente en tickets o en un SIEM como registro estructurado.
- Evaluacion y benchmarking de pipelines de triage: sirve como referencia reproducible para comparar estrategias de investigacion con presupuesto de herramientas en entornos sinteticos.
- Prototipado de agentes de seguridad con GRPO: el codigo de generacion de datos y evaluacion (`projects/triage_rl_qwen35` en el fork de Halo del participante) sirve de plantilla para entrenar agentes similares en otras tareas de triage.
- Docencia e investigacion en post-entrenamiento con refuerzo: ejemplo completo de SFT con LoRA mas GRPO multiturno contra un servidor vLLM, con resultados de dev publicados.

## Benchmarks y rendimiento

Resultados en el conjunto de desarrollo (97 casos sinteticos de familias de escenarios no vistas en entrenamiento; tres semillas de evaluacion a temperatura 0,2, 291 rollouts, 99 de ellos incidentes):

| Modelo | Passes estrictos de 291 | Recall de incidentes de 99 | Enviados a analista de 291 |
|---|---|---|---|
| Qwen/Qwen3.5-9B | 60 | 42 | no comparable: 115 respuestas invalidas |
| Stage 1b | 241 | 93 | 210 |
| Este modelo (Stage 2 GRPO) | 257 | 96 | 199 |

Un pase estricto exige la disposicion correcta y citas que cubran la evidencia decisoria. El recall se mide con un presupuesto de revision del 50%. Las semillas de entrenamiento 43 y 44 alcanzaron 254 y 250 pases estrictos respectivamente. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 9,4 mil millones de parametros, en FP16 se situaria en torno a 19 GB de pesos mas overhead, y en cuantizaciones de 8 o 4 bits aproximadamente 10 GB y 6 GB respectivamente (estimacion orientativa, no publicada por el autor).
- GPU recomendadas: no especificadas por el autor; por tamano, una A100 o H100 para FP16 sin cuantizar, y GPUs de consumo de gama alta para cuantizacion.
- Cabe en GPU de consumo: probablemente si con cuantizacion, pero el autor no publica pesos GGUF ni cuantizaciones, por lo que no esta verificado.
- Opciones de despliegue: el autor menciona vLLM como servidor de rollout durante el entrenamiento; al ser pesos safetensors compatibles con transformers, son desplegables con transformers, vLLM o TGI. No se mencionan llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado dev (passes estrictos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Qwen3.5-9B alert triage GRPO) | 9,4 mil millones | no disponible | 257 de 291 | apache-2.0 | Hugging Face |
| Stage 1b (checkpoint intermedio del mismo autor) | 9,4 mil millones | no disponible | 241 de 291 | no disponible | no disponible como modelo independiente |
| Qwen/Qwen3.5-9B (base) | 9,4 mil millones | no disponible | 60 de 291 | no disponible en la informacion | Hugging Face |

No se dispone de comparaciones con otros modelos de triage de seguridad o agentes de SOC en la informacion proporcionada.

## Limitaciones y advertencias

- Los datos de entrenamiento y evaluacion son sinteticos y cubren un unico tipo de alerta (inicio de sesion en la nube); la generalizacion a trafico real no esta demostrada.
- Con toda la evidencia en el prompt y sin herramientas, el modelo publicado pasa mas rollouts de dev estrictamente (165 de 291) que este modelo (152); la mejora se concentra en el triage con herramientas bajo presupuesto de llamadas.
- Se selecciono una sola semilla de entrenamiento (42); las semillas 43 y 44 confirman la direccion con una mejora menor (254 y 250 passes estrictos).
- No sustituye a un analista: lee telemetria y recomienda, pero no ejecuta acciones.
- Riesgo de alucinacion en la citacion de evidencia no cuantificado en la informacion disponible.
- Sesgos conocidos: no documentados.
- Idiomas soportados: no documentados; el modelo esta entrenado y evaluado para una tarea en un contexto especifico.
- Licencia apache-2.0, que permite uso comercial, pero el modelo base Qwen3.5-9B puede tener condiciones propias que conviene verificar antes de un despliegue en produccion.
- Modelo con muy pocas descargas (6) y sin likes en el momento de la consulta; madurez y soporte de la comunidad limitados.
- Entrenado y evaluado con el modo de razonamiento desactivado (thinking off); el comportamiento con razonamiento activado no esta documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LeoTem/qwen3.5-9b-alert-triage-grpo
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio de Halo (framework de entrenamiento): https://github.com/whitecircle/halo
- Codigo, generacion de datos y evaluacion: `projects/triage_rl_qwen35` en el fork de Halo del participante (no se proporciona URL directa)
