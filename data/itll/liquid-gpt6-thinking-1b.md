# ITLL/Liquid.GPT6.Thinking.1B

## Resumen

Liquid.GPT6.Thinking.1B es un ajuste fino (fine-tune) del modelo LiquidAI/LFM2.5-1.2B-Thinking, desarrollado por el usuario ITLL (con el trabajo de entrenamiento atribuido a WithinUsAI en la model card). Se trata de un modelo de generacion de texto de aproximadamente 1.170 millones de parametros, basado en la arquitectura LFM2 (familia de modelos de Liquid AI), orientado a razonamiento con modo "thinking" permanente y entrenado mediante destilacion de trazas de razonamiento y codigo procedentes de multiples datasets sinteticos.

El modelo resuelve el problema de dotar a un modelo pequeno (1.2B) de capacidades de razonamiento paso a paso y generacion de codigo mediante destilacion de modelos mayores, manteniendo un coste de inferencia bajo. Es relevante porque demuestra que es posible transferir trazas de razonamiento de modelos frontera a arquitecturas compactas con un presupuesto de computo reducido (entrenamiento con LoRA sobre GPU T4).

El ajuste se realizo en tres fases con LoRA (r=64, alpha=128) sobre las capas de atencion, convolucion y MLP, con el modelo base congelado en fp16 y fusion del adaptador en el modelo bf16 en cada guardado. El contexto de entrenamiento se limita a 8192 tokens (los ejemplos mayores se descartan, no se truncan).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2 (transformer/convolucional hibrida de Liquid AI, segun modelo base) |
| Parametros totales | 1.170.340.608 (~1.17B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (limite de entrenamiento; contexto nativo del modelo base no disponible) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (LFM Open License v1.0; uso comercial condicionado a umbral de 10M USD de ingresos) |
| Formato de pesos | safetensors (bfloat16, 2340.7 MB) |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM2.5-1.2B-Thinking, de la familia LFM2 de Liquid AI, una arquitectura hibrida que combina mecanismos de atencion con capas convolucionales (se mencionan capas `conv`, `in_proj`, `out_proj`, `q_proj`, `k_proj`, `v_proj`, `w1`, `w2`, `w3`). El ajuste fino se aplico con LoRA de rango 64, alpha 128 y dropout 0.05 sobre esas capas lineales, con el modelo base congelado en fp16, adaptador en fp32 y fusion en bf16 en cada guardado. El entrenamiento se ejecuto en una Kaggle T4 con `chunked_sdpa` y autocast fp16.

El entrenamiento consta de tres fases con datos de destilacion de razonamiento y codigo:

- **Fase 1**: 330 pasos, 7.610.734 tokens de loss, 5.270 ejemplos. Datasets: TeichAI/gpt-5-codex-1000x, TeichAI/gpt-5.1-codex-max-1000x, TeichAI/gpt-5.1-high-reasoning-1000x, Roman1111111/gpt-5.4-step-by-step-reasoning, empero-ai/gpt-5.6-luna-sft-900x y techfren/pelican-astra-trace. Loss en held-out: 1.6476 -> 1.4406.
- **Fase 2**: 802 pasos, 801.475 tokens de loss, 12.830 ejemplos. Datasets: greghavens/gpt-5.6-sol-coding-and-debugging-traces, Kazuki1450/pb-traj-astra_6_3_xhigh, Kazuki1450/pb-traj-astra_6_3_high y zai-org/AgentInstruct. Loss en held-out: 2.3226 -> 0.6540.
- **Fase 3**: 67 pasos, 118.185 tokens de loss, 1.068 ejemplos (1 epoch). Datasets: Kazuki1450/pb-traj-astra_6_3_medium, FlaneAI/GPT-6.1-Sol-Problem-solving-Reasoning-Distilled y FVLabs/tiny-gpt6.2sol-distill-math. Loss en held-out: 2.3351 -> 1.9925 (-0.3427 nats).

El modelo tiene un modo "thinking" permanente: la plantilla de chat rellena las etiquetas think en cada generacion y selecciona el esfuerzo de razonamiento mediante la variable `reasoning_effort` con valores `med`, `high` (por defecto), `xhigh` y `xhyper`. No existe modo sin razonamiento. La loss se calcula unicamente sobre el turno final del asistente y el token de fin, y se auditaron 1.876 objetivos supervisados con 0 violaciones de sincronizacion de las etiquetas think (227 con razonamiento real preservado, 1.649 con bloque think vacio).

## Capacidades

- Generacion de texto conversacional en formato chat (pipeline `text-generation`, tag `conversational`).
- Razonamiento paso a paso con modo thinking permanente y cuatro niveles de esfuerzo (`med`, `high`, `xhigh`, `xhyper`).
- Generacion de codigo y depuracion: entrenado con trazas de coding y debugging (datasets de TeichAI, greghavens, Kazuki).
- Razonamiento matematico: datos de destilacion matematica con pasos numerados y verificacion (FVLabs).
- Resolucion de problemas de forma estructurada (dataset FlaneAI GPT-6.1-Sol).
- Soporte de tool calling en formato de herramientas LFM: la model card indica que se renderizaron llamadas a herramientas fielmente en el formato tool de LFM (3.383 conjuntos de argumentos JSON parseados, 0 no parseables).
- Capacidades agenticas: entrenado con zai-org/AgentInstruct y trazas de trayectorias multi-turno.
- Capacidades multilingues: no disponible (los idiomas no estan declarados en los metadatos).

## Casos de uso

- **Generacion de codigo asistida en local**: el modelo puede generar y depurar codigo en entornos con recursos limitados (1.17B parametros) gracias a su entrenamiento con trazas de coding y debugging; adecuado para autocompletado o revision de codigo en estaciones de trabajo sin GPU de gran memoria.
- **Razonamiento matematico paso a paso**: los datos de destilacion matematica con verificacion intermedia permiten usarlo para resolver problemas aritmeticos o algebraicos mostrando el desarrollo, util en herramientas educativas o de validacion de calculos.
- **Agentes con tool calling**: el soporte del formato de herramientas LFM y el entrenamiento con AgentInstruct lo hacen apto para pipelines agenticos que invocan funciones externas (APIs, busquedas, calculadoras) en entornos con presupuesto de computo reducido.
- **Atencion al cliente automatizada**: al ser un modelo conversacional con modo thinking y contexto de hasta 8192 tokens, puede gestionar conversaciones multi-turno con historial moderado en despliegues de bajo coste.
- **Destilacion y prototipado de razonamiento**: util como modelo de referencia para investigar tecnicas de destilacion de trazas de razonamiento en modelos pequenos, dado que la model card documenta el proceso completo (fases, datasets, auditoria de etiquetas think).
- **Evaluacion de esfuerzo de razonamiento**: la variable `reasoning_effort` permite comparar el comportamiento del modelo con distintos niveles de esfuerzo (`med` a `xhyper`) en tareas de codigo o matematicas, util para estudios de trade-off calidad/latencia.
- **Generacion de tests y codigo de prueba**: las trayectorias de Kazuki incluyen codegen y testgen, por lo que el modelo puede emplearse para generar casos de prueba a partir de especificaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las puntuaciones del modelo base describen al modelo fuente, no a este fine-tune, hasta que exista una evaluacion independiente. Los unicos datos de rendimiento publicados son las losses en held-out:

| Fase | Loss held-out antes | Loss held-out despues |
|---|---|---|
| Fase 1 | 1.6476 | 1.4406 |
| Fase 2 | 2.3226 | 0.6540 |
| Fase 3 | 2.3351 | 1.9925 |

## Requisitos de hardware

- **VRAM estimada para inferencia**: con pesos en bfloat16 (2.340,7 MB) se necesitan aproximadamente 2,5-3 GB de VRAM para los pesos, mas memoria para el contexto (hasta 8192 tokens) y buffers de activacion; en cuantizacion de 8 bits o 4 bits (no publicada en el repo) el requisito bajaria a aproximadamente 1,5-2 GB y 1-1,5 GB respectivamente.
- **GPU recomendadas**: el entrenamiento se realizo en una Kaggle T4 (16 GB), lo que indica que el modelo cabe holgadamente en GPUs consumer. Cualquier GPU con al menos 4-6 GB de VRAM es suficiente para inferencia en bf16; RTX 3060, RTX 4090, A100 y H100 lo ejecutan sin problemas.
- **Cabe en GPU consumer**: si, en GPUs con 6 GB o mas de VRAM en bf16, y en GPUs de 4 GB con cuantizacion.
- **Opciones de despliegue**: transformers (libreria declarada), con compatibilidad de endpoints (`endpoints_compatible` en los metadatos). No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Liquid.GPT6.Thinking.1B | 1.17B | 8192 (entrenamiento) | lfm1.0 | Fine-tune de LFM2.5-1.2B-Thinking con thinking permanente |
| LiquidAI/LFM2.5-1.2B-Thinking | ~1.2B | no disponible | lfm1.0 | Modelo base; sin fine-tune de destilacion de trazas |
| Otros modelos de ~1B con razonamiento | no disponible | no disponible | no disponible | No se dispone de datos de modelos comparables en la informacion proporcionada |

La comparativa con alternativas de la misma categoria no esta disponible en la informacion proporcionada; el unico punto de referencia directo es el modelo base LiquidAI/LFM2.5-1.2B-Thinking, del que este modelo es un fine-tune.

## Limitaciones y advertencias

- **Riesgo de alucinacion**: el modelo se entrena con datos sinteticos destilados; la model card advierte que el dataset FlaneAI puede contener errores de razonamiento y no esta verificado de forma independiente.
- **Modo thinking permanente**: no existe modo sin razonamiento; todas las generaciones incluyen un bloque think, lo que incrementa la latencia y el consumo de tokens frente a modelos con modo directo.
- **Contexto limitado**: los ejemplos de entrenamiento superiores a 8192 tokens se descartaron (9396 ejemplos omitidos en la fase 3), por lo que el modelo no ha sido entrenado para contextos mas largos.
- **Idiomas**: no se declaran idiomas soportados; el entrenamiento se realizo con datasets en su mayoria en ingles, por lo que el rendimiento en castellano no esta garantizado.
- **Licencia**: LFM Open License v1.0; el uso comercial esta condicionado a un umbral de 10 millones de USD de ingresos. Es necesario revisar el archivo LICENSE antes de uso en produccion.
- **Datos de entrenamiento con licencias mixtas**: algunos datasets tienen licencias especificas (GPL-2.0 para FlaneAI, CC BY 4.0 para greghavens, sin licencia declarada para FVLabs), lo que puede afectar a la redistribucion.
- **Sin benchmarks independientes**: no hay evaluaciones publicadas del fine-tune; las losses en held-out no constituyen una medida de calidad en tareas reales.
- **Procedencia y autoría**: el modelo es un fine-tune de terceros (ITLL/WithinUsAI) sobre un modelo de Liquid AI; la atribucion a Liquid AI se mantiene en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/ITLL/Liquid.GPT6.Thinking.1B
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Thinking
- Paper de referencia (arxiv:2511.23404): https://arxiv.org/abs/2511.23404
- Licencia LFM Open License v1.0: archivo LICENSE en el repositorio de Hugging Face
