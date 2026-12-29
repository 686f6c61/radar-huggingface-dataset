# IteraCompute/IteraCoder-2B-v3

## Resumen

IteraCoder-2B-v3 es un ajuste fino (fine-tune) de Qwen/Qwen3.5-2B desarrollado por IteraCompute, orientado a generacion de codigo, tareas de ingenieria de software agentica (SWE-agent), uso de herramientas y function calling estructurado. El modelo mantiene la arquitectura multimodal del base (pipeline image-text-to-text, con vision encoder) y una cabeza de decodificacion especulativa Multi-Token Prediction (mtp) preservada bit a bit. Su propuesta principal es un "razonamiento adaptativo": reducir el numero de tokens de razonamiento (etiquetas think) en tareas sencillas de invocacion de herramientas mientras se conserva el razonamiento estructurado en problemas complejos.

El entrenamiento se realizo en tres etapas (LoRA SFT, ORPO ligero y RLVR con KL en linea) sobre el dataset IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO, con 1445 ventanas de SFT y 505 pares ORPO contrastivos de eficiencia de longitud. Los LoRA (r=16, alpha=16) se aplicaron solo a las 150 proyecciones del backbone de lenguaje y se fusionaron directamente sobre los shards safetensors, preservando los 297 tensores de vision y los 15 tensores mtp.

Es relevante ahora porque ofrece un modelo de ~2B con licencia Apache-2.0, cuantizaciones oficiales (FP8 y GGUF Q4/Q6/Q8), soporte de tool calling y multilingue EN/ZH, ejecutable en GPU de consumo, lo que facilita desplegar agentes de codigo en entornos con recursos limitados. El modelo es muy reciente (creado el 23 de diciembre de 2026) y tiene una adopcion inicial baja (56 descargas, 0 likes).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen/Qwen3.5-2B) con vision encoder y cabeza MTP de decodificacion especulativa |
| Parametros totales | ~2B (denominacion del modelo; recuento de parametros sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, FP8 (128x128), GGUF Q4_K_M / Q6_K / Q8_0 |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (632 tensores, 4.24 GiB en BF16); GGUF en la variante comunitaria |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base Qwen/Qwen3.5-2B: un transformer multimodal con vision encoder (297 tensores model.visual.*) y una cabeza de decodificacion especulativa Multi-Token Prediction (15 tensores mtp.*). El ajuste fino se aplico solo al backbone de lenguaje: LoRA con rango 16 y alpha 16 sobre las 150 proyecciones del backbone, fusionado directamente sobre los shards safetensors para evitar que las exportaciones estandar de transformers (merge_and_unload().save_pretrained()) eliminen silenciosamente los pesos mtp no instanciados.

El post-entrenamiento consta de tres etapas: LoRA SFT sobre 1445 ventanas, ORPO ligero con 505 pares contrastivos de eficiencia de longitud y RLVR con KL en linea. El dataset es IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO, partiendo del commit fijado 15852e8c16360a2fea060d615a32b45270f8a8fc de Qwen/Qwen3.5-2B. La innovacion destacada es la disciplina adaptativa de las etiquetas think: bajo la plantilla de chat con enable_thinking=True del base, el modelo cierra la etiqueta think de forma temprana en invocaciones de herramientas de un solo paso, reduciendo un 55.6% los tokens de think en tareas de nivel fast y un 29.2% en global, sin eliminar el razonamiento en correcciones SWE con multiples restricciones ni en tareas algoritmicas.

## Capacidades

- Generacion de codigo en lenguajes de programacion (evaluado con EvalPlus: HumanEval, HumanEval+, MBPP, MBPP+) y programacion competitiva (LiveCodeBench).
- Razonamiento adaptativo con etiquetas think: razonamiento extendido en tareas complejas y respuesta directa en tareas simples.
- Tool calling y function calling estructurado (evaluado con BFCL v3: simple, multiple, parallel, parallel_multiple, irrelevance).
- Comportamiento de agente SWE (swe-agent) con razonamiento en multiples pasos.
- Capacidades multimodales de entrada imagen+texto (pipeline image-text-to-text, vision encoder preservado).
- Decodificacion especulativa mediante cabeza MTP integrada.
- Multilingue limitado a ingles y chino.
- Modo conversacional compatible con la plantilla de chat del base.

## Casos de uso

- Atencion al cliente automatizada con agentes: el modelo soporta tool calling y function calling con buena puntuacion prevista en BFCL v3, por lo que puede orquestar consultas a APIs (estado de pedido, reservas) en conversaciones multi-turno y responder directamente en consultas simples gracias a la disciplina adaptativa de etiquetas think.
- Generacion de codigo en pipelines de CI/CD: puede integrarse como generador de parches o tests en repositorios, con calidad medida en HumanEval+ y MBPP+, y ejecutable en GPUs de consumo al ser un modelo de ~2B en GGUF Q4.
- Agentes de resolucion de incidencias SWE: la especializacion swe-agent y el razonamiento multi-paso permiten usarlo como agente local que lee el repositorio, ejecuta herramientas y propone correcciones.
- Asistentes de programacion en escritorio o IDE con privacidad: con cuantizacion GGUF Q4_K_M y ~2B de parametros puede correr en portatil con GPU de consumo, sin enviar codigo a la nube, manteniendo funcion calling.
- Analisis de capturas o diagramas con asistencia de codigo: el vision encoder preservado permite pasar imagenes (mockups, capturas de error) junto con texto para generar codigo o diagnosticos.
- Servicio de inferencia de bajo coste con decodificacion especulativa: al conservar la cabeza mtp, se puede desplegar en vLLM o backends compatibles y reducir latencia por token en produccion.
- Clasificacion y enrutamiento de llamadas a herramientas en agentes mayores: su BFCL v3 y su baja tasa de llamadas irrelevantes (benchmark irrelevance) lo hacen util como enrutador de function calling delante de un modelo mayor.

## Benchmarks y rendimiento

La model card describe la metodologia de evaluacion (EvalPlus, BFCL v3 y LiveCodeBench con max_new_tokens=4096 en presupuesto estandar, y un diagnostico interno de eficiencia con presupuesto acotado "IteraCoder 36 deterministic eval v1"), pero en la informacion disponible no se incluyen las cifras numericas de esos benchmarks. La unica metrica publicada es la reduccion de tokens de razonamiento: -55.6% en tareas fast y -29.2% global.

| Benchmark | IteraCoder-2B-v3 | Base Qwen/Qwen3.5-2B | Otros |
|---|---|---|---|
| HumanEval / HumanEval+ (EvalPlus) | no disponible | no disponible | no disponible |
| MBPP / MBPP+ (EvalPlus) | no disponible | no disponible | no disponible |
| BFCL v3 | no disponible | no disponible | no disponible |
| LiveCodeBench | no disponible | no disponible | no disponible |
| Tokens think (reduccion) | -29.2% global; -55.6% en fast | referencia | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: ~4.5-5 GB en BF16 (pesos 4.24 GiB mas KV cache); ~2.5-3 GB en FP8 128x128; ~1.5-2 GB en GGUF Q4_K_M (estimacion).
- GPU recomendadas: A100, H100, L40S, RTX A6000 para servicio; RTX 4090, RTX 3090 y similares para desarrollo.
- GPU de consumo: cabe en GPUs de 8 GB o mas en GGUF Q4 (RTX 3060 12 GB, RTX 4060 Ti 8 GB, RTX 4070, RTX 4090); en Q8_0 y BF16 conviene 12-16 GB.
- Opciones de despliegue: transformers, vLLM (usado por el harness de EvalPlus del autor), llama.cpp/Ollama con los GGUF, y backends compatibles FP8; el modelo declara endpoints_compatible.
- Latencia y throughput estimados: no disponibles; la cabeza MTP permite decodificacion especulativa para reducir latencia por token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Especializacion | Disponibilidad |
|---|---|---|---|---|---|
| IteraCoder-2B-v3 | ~2B | no disponible | Apache-2.0 | Codigo, SWE-agent, tool calling, multimodal | HF (BF16, FP8, GGUF) |
| Qwen/Qwen3.5-2B (base) | ~2B | no disponible | Apache-2.0 | General, multimodal | HF |
| Otros finetunes de codigo ~2B | no disponible | no disponible | variable | Codigo | no disponible |

No se dispone en la informacion proporcionada de cifras comparativas de rendimiento frente al modelo base ni a otras alternativas.

## Limitaciones y advertencias

- Solo soporta ingles y chino de forma declarada; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion de APIs, rutas o sintaxis de codigo, comun en modelos de ~2B; conviene validar salidas con ejecucion o tests.
- La reduccion de tokens think puede degradar el razonamiento en tareas que requieran cadenas largas si el modelo cierra la etiqueta think de forma prematura.
- La model card menciona una seccion de "Evaluation Scope & Limitations" no disponible en el extracto; sus detalles concretos no se pueden recoger.
- Licencia Apache-2.0 permite uso comercial sin restricciones relevantes, pero los datos de vision y el base Qwen/Qwen3.5-2B conservan sus obligaciones de atribucion.
- El modelo es muy reciente (creado el 23 de diciembre de 2026) y con adopcion baja (56 descargas, 0 likes): la validacion en produccion por terceros es practicamente inexistente.
- El recuento de parametros no esta verificado; no se debe inferir el tamano exacto de pesos o VRAM a partir del ID del modelo.
- El pipeline declarado es image-text-to-text; el soporte multimodal no esta cuantificado con benchmarks en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/IteraCoder-2B-v3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Variante FP8: https://huggingface.co/IteraCompute/IteraCoder-2B-v3-FP8
- Variante GGUF: https://huggingface.co/IteraCompute/IteraCoder-2B-v3-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO
- Coleccion IteraCoder: https://huggingface.co/collections/IteraCompute/iteracoder-adaptive-family-08b-2b-4b-9b-27b-6b18fca94c0b2c3f98c28deb
- Repositorio de codigo de entrenamiento y evaluacion: https://github.com/IteraCompute/iteracoder-4b-adaptive
- Web de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
- EvalPlus (harness oficial): https://github.com/evalplus/evalplus
- BFCL v3 (Berkeley Function Calling Leaderboard): https://github.com/gorilla-llm/Berkeley-Function-Calling-Leaderboard
- LiveCodeBench: https://github.com/LiveCodeBench/LiveCodeBench
