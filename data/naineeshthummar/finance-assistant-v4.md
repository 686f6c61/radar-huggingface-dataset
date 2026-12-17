# Naineeshthummar/finance-assistant-v4

## Resumen

Finance Assistant V4 es un adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct, desarrollado por el usuario Naineeshthummar. Su proposito es responder preguntas cortas basadas en extractos de informes financieros FY2024, generando citas de pagina con el formato `[AAPL FY2024, p.50]` y devolviendo la respuesta `INSUFFICIENT` cuando la evidencia disponible no permite responder.

El adaptador se entrena con QLoRA (4-bit NF4) sobre 2.500 ejemplos generados automaticamente a partir de informes anuales de NVDA, KO, CAT, AMZN, JNJ, DIS y META, con validacion sobre 250 ejemplos de Procter & Gamble (PG). La aplicacion que lo acompaña recupera fragmentos de documentos y verifica citas y llamadas a calculadora de forma separada, por lo que el modelo no opera de forma aislada sino dentro de un pipeline RAG con controles de grounding.

El proyecto es relevante como ejemplo de adaptacion de bajo coste (una sola Tesla T4) de un modelo de 1.500 millones de parametros para una tarea vertical de document question answering con requisitos estrictos de citacion y abstención. El autor advierte explicitamente de que no se trata de asesoramiento financiero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA adapter sobre transformer decoder-only (base: Qwen2.5-1.5B-Instruct) |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 1.500 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | Entrenamiento en 4-bit NF4 con computo FP16; el adaptador se distribuye en safetensors |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); los pesos base se descargan por separado |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y alpha 32, con dropout 0.05, aplicado sobre las proyecciones `q_proj` y `v_proj` del modelo base Qwen2.5-1.5B-Instruct. El entrenamiento se realizo en una unica pasada sobre 2.500 ejemplos generados automaticamente a partir de informes FY2024 de NVDA, KO, CAT, AMZN, JNJ, DIS y META, con validacion sobre 250 ejemplos del informe anual FY2024 de Procter & Gamble. Se uso cuantizacion 4-bit NF4 con computo FP16, optimizador AdamW, tasa de aprendizaje 0.0002, tamano de batch 8 y semilla 407, todo sobre una Tesla T4.

Las plantillas de entrenamiento son estrechas e incluyen evidencia ausente simulada, de modo que el modelo aprende tanto a responder con citas como a abstenerse cuando falta soporte documental. El pipeline de la aplicacion recupera pasajes, comprueba citas y valida llamadas a calculadora de forma independiente al modelo, lo que reduce el riesgo de afirmaciones sin respaldo. No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto orientada a preguntas cortas sobre extractos de informes financieros.
- Document question answering con citas de pagina en formato `[Empresa FY2024, p.N]`.
- Abstención controlada: devuelve `INSUFFICIENT` cuando la evidencia disponible no permite responder.
- Cumplimiento de protocolo de respuesta (formato de cita y refusal), que sube del 18% con Qwen zero-shot al 60% con V4 en el conjunto de desarrollo.
- Integracion con pipelines RAG que recuperan pasajes y verifican citas y calculadora de forma externa.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Question answering sobre informes anuales: el modelo responde preguntas concretas sobre cifras y hechos de un informe FY2024 citando la pagina exacta, lo que permite a un analista verificar cada dato en el documento original.
- Asistentes de analisis financiero con trazabilidad: al exigir citas de pagina y devolver `INSUFFICIENT` sin evidencia, el adaptador encaja en flujos donde cada afirmacion debe ser auditable, como revisiones internas o compliance.
- Extraccion de cifras con verificacion: combinado con el comprobador de calculadora del pipeline, el modelo puede responder preguntas que requieren operaciones aritmeticas simples sobre cifras extraidas del informe.
- Prototipado de RAG vertical de bajo coste: al ser un adaptador LoRA sobre un modelo de 1.500 millones de parametros, se puede desplegar en una unica GPU consumer o en una T4 para pilotos de document QA sin infraestructura dedicada.
- Evaluacion de pipelines de retrieval: el proyecto incluye protocolos de evaluacion con preguntas congeladas y metricas MRR@5, util como referencia para disenar evaluaciones reproducibles de sistemas RAG financieros.
- Filtrado de preguntas no respondibles: el comportamiento de refusal permite descartar consultas sin soporte documental antes de escalarlas a un analista humano, reduciendo respuestas inventadas en produccion.
- Educacion y formacion: sirve como ejemplo didactico de ajuste fino con QLoRA y PEFT sobre un modelo pequeno para una tarea de dominio especifico.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (conjunto holdout de 25 preguntas nuevas sobre los mismos cinco informes FY2024):

| Modelo | Contenido correcto | App correcta | Correcto + pagina etiquetada | Refusals de la app |
|---|---:|---:|---:|---:|
| Qwen zero-shot | 11/25 | 1/25 | 1/25 | 24/25 |
| Finance Assistant V4 | 15/25 | 10/25 | 7/25 | 10/25 |

Analisis post-hoc del holdout: V4 obtuvo respuesta correcta que paso el comprobador en 10/25 frente a 1/25 de Qwen zero-shot (40% vs 4%, p = 0.004, McNemar exacto bilateral). Exigiendo coincidencia de pagina etiquetada, 7/25 frente a 1/25 (28% vs 4%, p = 0.031). La diferencia en contenido solo no fue estadisticamente significativa (p = 0.219).

Resultados de recuperacion en las mismas 25 preguntas: 22/25 (88%) con pagina etiquetada en el top 5 y MRR@5 de 0.663. El resultado previo de 38/40 (95%) corresponde a desarrollo, no a holdout.

Piloto de desarrollo FY2024 (50 preguntas con evidencia recuperada): V4 obtuvo 58% en contenido frente a 32% de Qwen few-shot (p = 0.00235) y frente a 46% de Qwen zero-shot (p = 0.07031, no significativo). El cumplimiento de protocolo subio del 18% con Qwen zero-shot al 60% con V4.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base de 1.500 millones de parametros en FP16 requiere aproximadamente 3 GB de pesos, y en cuantizacion 4-bit alrededor de 1 GB, mas overhead de contexto y activaciones.
- GPU recomendadas: el entrenamiento se realizo en una Tesla T4; para inferencia son suficientes GPUs consumer con 4-8 GB de VRAM.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060 o superiores, dependiendo de la cuantizacion y la longitud de contexto.
- Opciones de despliegue: Transformers 4.57.6 con Accelerate y PEFT 0.18.0 segun la model card; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Finance Assistant V4 (adaptador) | Base 1.5B + LoRA r=16 | No disponible | 10/25 app correcta en holdout | Apache 2.0 | Hugging Face (adaptador) |
| Qwen2.5-1.5B-Instruct zero-shot | 1.5B | No disponible | 1/25 app correcta en holdout | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct few-shot | 1.5B | No disponible | 32% contenido en desarrollo (vs 58% V4) | Apache 2.0 | Hugging Face |

No se dispone de comparativas con otros adaptadores financieros en la informacion proporcionada.

## Limitaciones y advertencias

- El autor indica explicitamente que el modelo no constituye asesoramiento financiero.
- Los resultados se basan en cinco informes FY2024 familiares y plantillas estrechas; no establecen generalizacion a nuevas empresas ni a otros ejercicios.
- El conjunto holdout tiene solo 25 preguntas y los analisis post-hoc se añadieron tras revisar las salidas, sin correccion por comparaciones multiples.
- El scorer congelado cometio errores conocidos: elimino respuestas validas como `[164,000]` al confundirlas con citas y rechazo respuestas correctas con unidades o porcentajes.
- Riesgo de alucinacion: aunque el modelo aprende a devolver `INSUFFICIENT`, la verificacion de cifras en el documento original es responsabilidad del pipeline y del usuario.
- Solo soporta ingles.
- La licencia Apache 2.0 permite uso comercial, pero el adaptador depende de los pesos base de Qwen2.5-1.5B-Instruct, cuyos terminos deben respetarse por separado.
- El tamano del repo es de 0.0 GB, lo que sugiere que solo se distribuye el adaptador y no los pesos completos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Naineeshthummar/finance-assistant-v4
- Dashboard (Space): https://huggingface.co/spaces/Naineeshthummar/finance-assistant
- Codigo y evaluacion: https://github.com/naineshthummar/finance-assistant
- Log de entrenamiento: loss.csv (en el repositorio del modelo)
- Script de generacion RAG: https://github.com/naineshthummar/finance-assistant/blob/main/rag/generate.py
- Resultados de holdout: https://github.com/naineshthummar/finance-assistant/blob/main/pilot/holdout-results.json
- Protocolo de scoring: https://github.com/naineshthummar/finance-assistant/blob/main/pilot/protocol.md
- Protocolo de respuestas: https://github.com/naineshthummar/finance-assistant/blob/main/pilot/answer-protocol.md
- Predicciones crudas: https://github.com/naineshthummar/finance-assistant/blob/main/pilot/holdout-predictions.json
- Contextos congelados: https://github.com/naineshthummar/finance-assistant/blob/main/pilot/holdout-contexts.json.gz
- Log de Kaggle: https://github.com/naineshthummar/finance-assistant/blob/main/pilot/kaggle-holdout.log
- Notebook de Kaggle (requiere acceso): https://www.kaggle.com/code/naineesh/finance-assistant-v4-filing-qa?scriptVersionId=382941547
