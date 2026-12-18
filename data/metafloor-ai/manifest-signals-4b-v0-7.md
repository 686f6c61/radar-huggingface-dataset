# metafloor-ai/manifest-signals-4b-v0.7

## Resumen

manifest-signals-4b-v0.7 es un adaptador LoRA (PEFT) para Qwen/Qwen3.5-4B, desarrollado por metafloor-ai como parte de la familia Manifest v0.7. Su proposito es actuar como analista de senales externas para ejecutivos de cadena de suministro: responde preguntas sobre una empresa concreta ante una senal externa (fletes, politica comercial, cuellos de botella logisticos, riesgos naturales, materias primas, energia, divisas, tipos de interes, demanda), y va desde la senal hasta la exposicion de la empresa, el calendario, el dinero en juego y una recomendacion de actuar, vigilar o ignorar.

El modelo no es un modelo base nuevo, sino un ajuste fino de bajo rango sobre Qwen3.5-4B, por lo que hereda la arquitectura y el contexto del modelo base. Su relevancia radica en el salto de rendimiento sobre el base en la tarea objetivo: 86,0 frente a 18,6 sobre 200 tareas de senales retenidas, con una mejora en el 92 % de las tareas y un empeoramiento en el 0 %. El adaptador ocupa 122 MB y el entrenamiento completo consumio 1,0 GPU-horas.

La informacion disponible no detalla la longitud de contexto del modelo base ni los parametros totales de Qwen3.5-4B, por lo que esos datos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-4B) con atencion lineal; adaptador LoRA sobre atencion, atencion lineal y MLP |
| Parametros totales | No disponible (modelo base Qwen3.5-4B; adaptador LoRA de 122 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (entrenado y probado en bf16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base Qwen/Qwen3.5-4B |
| Rango LoRA | 16 (alpha 16, dropout 0,05) |
| Libreria | peft 0.20.0, transformers 5.5.0 |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-4B, un transformer con atencion lineal. Los modulos adaptados con LoRA (rango 16, alpha 16, dropout 0,05) son q_proj, k_proj, v_proj y o_proj en la atencion; in_proj_qkv, in_proj_z y out_proj en la atencion lineal; y gate_proj, up_proj y down_proj en el MLP. El entrenamiento se realizo en bf16 con kernels de flash-linear-attention, en una unica GPU alquilada de 24 GB o mas, con un coste total de 1,0 GPU-horas.

El ajuste fino consta de dos etapas de SFT. La primera parte del modelo base con 1.784 registros de senales (mas 42 de desarrollo), 2,0 millones de tokens por epoca, 3 epocas, tasa de aprendizaje 2e-4 y 282 pasos, con perdida de entrenamiento 0,530 y de desarrollo 0,473. La segunda etapa continua el ajuste con los mismos registros en el formato de prompt de la prueba, terminando en un bloque de lineas `name: value`, con 2,5 millones de tokens por epoca, 1 epoca, tasa 1e-4 y 119 pasos, con perdida de entrenamiento 0,383 y de desarrollo 0,432. No se menciona el uso de RLHF ni DPO.

El modelo se entrena y se prueba con el modo de razonamiento activado (etiquetas think), y la respuesta final se emite despues del bloque de razonamiento.

## Capacidades

- Generacion de texto y razonamiento orientado a analisis financiero y de cadena de suministro.
- Analisis de senales externas: fletes, politica comercial, cuellos de botella, riesgos naturales, materias primas, energia, divisas, tipos de interes y demanda.
- Evaluacion de exposicion de una empresa a una senal, calendario de impacto y cuantificacion del dinero en juego.
- Emision de una recomendacion final (actuar, vigilar o ignorar).
- Salida estructurada: cierra cada respuesta con una linea `name: value` por cada salida solicitada.
- Modo de razonamiento (thinking) activado por defecto, con el razonamiento dentro de etiquetas think.
- Capacidad de seguir instrucciones de formato para salidas legibles por maquina.
- Soporte de conversacion de un turno de usuario con contexto de empresa y pregunta.
- No se documentan capacidades de vision, audio, tool calling ni uso de agentes multi-paso.

## Casos de uso

- Analisis de exposicion a senales logisticas: un ejecutivo introduce los datos de su empresa y una senal de fletes o cuellos de botella; el modelo calcula la exposicion, el calendario y el impacto economico, y emite una recomendacion. Es adecuado porque fue entrenado especificamente con registros de este tipo y produce salidas numericas verificables.
- Evaluacion de riesgo por politica comercial: ante cambios arancelarios o restricciones de exportacion, el modelo estima el impacto sobre la empresa y sugiere actuar o vigilar, con lineas `name: value` para integrar los resultados en un panel de riesgo.
- Monitorizacion de materias primas y energia: el modelo traduce una variacion de precio o un riesgo de suministro en exposicion concreta y dinero en juego, util para informes ejecutivos periodicos.
- Analisis de divisas y tipos de interes: dado el contexto financiero de la empresa y una senal macro, el modelo cuantifica la exposicion y el calendario de impacto, con salida estructurada para sistemas de tesoreria.
- Generacion de informes ejecutivos breves: el modelo produce respuestas concisas y precisas con recomendacion final, adecuadas para resumenes de direccion.
- Integracion en flujos de decision con salida maquina-legible: al solicitar salidas con nombre y unidad, el modelo cierra con lineas `name: value` que pueden parsearse en pipelines de riesgo o cuadros de mando.
- Formacion y simulacion de escenarios: con datos sinteticos de empresa y senal, el modelo genera analisis de exposicion para entrenar o validar equipos de cadena de suministro.

## Benchmarks y rendimiento

| Prueba | Modelo base | Items | Base | Este modelo | Ganancia (IC 95 %) | Relativa | Mejor / igual / peor que base |
|---|---|---|---|---|---|---|---|
| Tareas de senales (SIG-200) | Qwen3.5-4B | 200 | 18,6 | 86,0 | +67,4 (+62,6 a +71,9) | 4,6x | 92 % / 7 % / 0 % |
| Tareas de senales (SIG-200), base con segundo turno para listar numeros | Qwen3.5-4B | 200 | 18,9 | 86,0 | +67,1 (+62,4 a +71,5) | 4,6x | 92 % / 7 % / 0 % |

| Prueba | Comparado con | Items | Su puntuacion | Este modelo | Diferencia (IC 95 %) | Mejor / igual / peor |
|---|---|---|---|---|---|---|
| Tareas de senales (SIG-200) | Manifest v0.6 4B (manifest-orchestrator-4b) | 200 | 27,0 | 86,0 | +58,9 (+54,1 a +63,6) | 87 % / 12 % / 2 % |

Las puntuaciones son de 0 a 100 y se evaluan por codigo: cada numero requerido debe estar dentro de la tolerancia de un oraculo de codigo, mas la etiqueta de veredicto. La decodificacion es greedy. El modelo base se ejecuta con el razonamiento desactivado (su mejor ajuste: 23,8 con razonamiento desactivado y 9,5 activado en la prueba financiera), mientras que este modelo se ejecuta con razonamiento activado. El presupuesto de tokens es de 2.048 para el base y 1.536 para este modelo, ampliado a 4.096 solo si la respuesta se corta (0 de 200 casos). El base necesito un segundo turno en 23 de 200 tareas; este modelo, en 0.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el entrenamiento se realizo en una GPU de 24 GB o mas en bf16. El adaptador anade solo 122 MB sobre el modelo base.
- GPU recomendadas: no disponible; el entrenamiento uso una GPU alquilada de 24 GB o mas.
- Cabe en GPU de consumo: no disponible; depende del modelo base Qwen3.5-4B y de la cuantizacion elegida.
- Opciones de despliegue: transformers 5.5.0 con peft 0.20.0 y kernels de flash-linear-attention; no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en SIG-200 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| manifest-signals-4b-v0.7 | Adaptador LoRA sobre Qwen3.5-4B | No disponible | 86,0 | Apache 2.0 | Hugging Face (adaptador PEFT) |
| Qwen/Qwen3.5-4B (base) | 4B (aproximado, no confirmado) | No disponible | 18,6 | No disponible | Hugging Face |
| Manifest v0.6 4B (manifest-orchestrator-4b) | Adaptador sobre modelo de 4B | No disponible | 27,0 | No disponible | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado y probado solo con preguntas que incluyen los datos necesarios; no se ha evaluado con datos faltantes ni con casos reales complejos (la model card se corta en este punto).
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- Requiere el modo de razonamiento activado para funcionar como fue entrenado y probado; con el razonamiento desactivado el rendimiento puede degradarse.
- Depende del modelo base Qwen3.5-4B; la licencia Apache 2.0 del adaptador no exime de cumplir la licencia del modelo base.
- Riesgo de alucinacion no cuantificado; las salidas numericas deben validarse contra el oraculo o fuentes de datos en produccion.
- La evaluacion se realizo con datos sinteticos de un motor de escenarios, no con datos reales de empresas.
- No se documentan sesgos conocidos.
- El adaptador es de bajo rango (122 MB); su comportamiento fuera del dominio de senales de cadena de suministro y finanzas no esta garantizado.

## Enlaces

- Hugging Face: https://huggingface.co/metafloor-ai/manifest-signals-4b-v0.7
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
