# MoAusaf/Inkling-2-Distill-Qwen3.5-0.8B-v2-GGUF

## Resumen

Inkling-2-Distill-Qwen3.5-0.8B-v2-GGUF es un ajuste fino experimental del modelo Qwen/Qwen3.5-0.8B, desarrollado por MoAusaf, orientado a tool calling, function calling y busqueda multi-salto (multi-hop search). El modelo se distribuye en formato GGUF (cuantizacion Q4_K_M de 522 MB) y esta pensado para despliegue en entornos de computo en el borde (edge AI) con recursos muy limitados.

La propuesta tecnica combina un SFT con LoRA enmascarado por segmentos, RL on-policy con GRPO sobre verificadores RLVR deterministas y una fusion WiSE-FT 50/50 (`0.5 * W_base + 0.5 * W_ft`) para retener las capacidades de instruccion del modelo base junto con las ganancias especializadas en uso de herramientas. El autor publica tambien un checkpoint posterior v4 que unifica el formato nativo de herramientas de OpenAI y eleva la puntuacion macro de 44,63% a 49,71% en la variante de 2B y de 28,73% a 39,86% en la de 0,8B.

El modelo es relevante porque demuestra que un ajuste fino pequeno y bien dirigido sobre un modelo de menos de mil millones de parametros puede mejorar de forma sustancial el comportamiento en function calling (BFCL v3 Live Simple pasa de 35,66% en el base a 60,08% en v2) y en aritmetica asistida por herramienta (GSM8K con `calc` pasa de 36,50% a 47,50%), a costa de degradar otras capacidades como la abstencion en herramientas irrelevantes o el seguimiento de instrucciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con proyecciones de compuerta Gated DeltaNet recurrentes (heredada de Qwen3.5); el ajuste congela las proyecciones de compuerta Gated DeltaNet |
| Parametros totales | 0.8B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF, con variante Q4_K_M (522 MB) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF y safetensors (el repo incluye tanto el artefacto WiSE-FT 0.5 como el LoRA completo) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer de 0,8B parametros con proyecciones de compuerta Gated DeltaNet recurrentes. El ajuste se realizo en dos etapas: primero un SFT con LoRA enmascarado por segmentos (rango 16, 1,2 epocas, lr=4e-5, con las proyecciones de compuerta Gated DeltaNet congeladas) y despues un RL on-policy con GRPO (rango 8, 24 actualizaciones activas no nulas en varianza, lr=6e-6) sobre siete verificadores RLVR deterministas. Finalmente, los pesos se fusionaron mediante WiSE-FT con alpha 0,5, interpolando al 50% entre el modelo base y el ajustado.

Los datos de entrenamiento de la version v4 (que el autor documenta en detalle) incluyen 850 trayectorias SFT y 266 escenarios GRPO con el formato nativo de herramientas de OpenAI: trayectorias atomicas de `web_search` y `calc` adaptadas de MuSiQue (CC-BY-4.0), function calling contrastivo 1:1 y abstencion ante irrelevancia adaptados de APIGen (CC-BY-4.0) y OASST2 (Apache-2.0), replay de formato verificado de Tulu-3 (ODC-BY), aritmetica del split de entrenamiento de GSM8K (MIT) y trayectorias de profesor de Inkling-2-Mini (Apache-2.0). El dataset de trayectorias y logs de evaluacion por item esta publicado como MoAusaf/Inkling-2-Edge-Orchestrator-MultiTurn-v2, con 0 solapamientos de 13-gramas y 8-gramas en evaluacion held-out sobre 3.774 elementos.

## Capacidades

- Generacion de texto conversacional en ingles.
- Function calling y tool calling con el formato nativo de herramientas de OpenAI (etiquetas `tools`).
- Razonamiento multi-paso y multi-salto con busqueda web (`web_search`) y calculadora (`calc`).
- Modo de razonamiento con etiquetas think y modo sin razonamiento (No-Think).
- Abstencion ante llamadas a herramientas irrelevantes (BFCL v3 Irrelevance).
- Aritmetica asistida por herramienta: el modelo puede invocar `calc` para resolver problemas de GSM8K.
- Capacidad de ejecucion en entornos de borde mediante el runtime C11 del autor.
- Capacidades multilingues: limitadas al ingles segun la metadata del modelo.

## Casos de uso

- Agentes de busqueda multi-salto en el borde: el modelo puede orquestar llamadas encadenadas a `web_search` para responder preguntas que requieren sintetizar informacion de varias fuentes, con un peso de 522 MB en Q4_K_M que cabe en dispositivos con RAM muy limitada.
- Asistentes de function calling en aplicaciones moviles o embebidas: su soporte nativo de tool calling y su tamano permiten integrarlo en apps de movil o dispositivos IoT que necesitan invocar APIs locales sin depender de la nube.
- Automatizacion de calculo asistido: el modelo puede invocar la herramienta `calc` para resolver operaciones aritmeticas dentro de flujos de facturacion, inventario o analitica ligera, mejorando la precision frente al calculo puramente neuronal.
- Enrutamiento de consultas con abstencion: su capacidad de abstenerse ante herramientas irrelevantes (71,67% en BFCL v3 Irrelevance en la version v2) lo hace util como primera capa de un orquestador que decide si una peticion requiere herramienta o no.
- Prototipado rapido de pipelines de agentes: al estar disponible en GGUF y con un runtime C11 publicado, se puede desplegar con llama.cpp o llama-server para validar flujos de tool calling antes de escalar a modelos mayores.
- Educacion e investigacion en destilacion y RL: el modelo y sus trayectorias publicadas sirven como caso de estudio reproducible de SFT con LoRA enmascarado, GRPO con verificadores RLVR y fusion WiSE-FT en modelos sub-1B.
- Clasificacion y extraccion de formato estructurado: el replay de formato verificado de Tulu-3 y el entrenamiento contrastivo permiten usarlo para generar salidas JSON o llamadas estructuradas en pipelines de extraccion de datos.

## Benchmarks y rendimiento

Los resultados declarados por el autor en el model-index (no verificados) para la version v2 son:

| Benchmark | Metrica | Valor |
|---|---|---|
| Bamboogle (Multi-Hop Search) | Sub-Span EM | 12,8 |
| Google FRAMES | Accuracy | 3,33 |
| BFCL v3 Irrelevance | Abstention Accuracy | 71,67 |
| BFCL v3 Live Simple | AST Accuracy | 22,48 |
| IFEval | Prompt-Level Strict Accuracy | 21,44 |
| GSM8K | Exact Match | 25,5 |

El autor publica ademas una tabla comparativa de la version v4 frente a controles base sin razonamiento (No-Think) y frente a la version v3, evaluada en GGUF Q4_K_M con temperatura 0,0 sobre 1.514 elementos por ejecucion:

| Benchmark | 0.8B No-Think Base | 0.8B-v3 | 0.8B-v4 (think) |
|---|---|---|---|
| Bamboogle (N=125, SubEM) | 12,80% | 10,40% | 19,20% |
| Bamboogle (N=125, Token F1) | 5,31% | 8,60% | 12,50% |
| Google FRAMES (N=150, SubEM) | 9,33% | 6,00% | 9,33% |
| BFCL v3 Live Simple (N=258, AST) | 35,66% | 51,94% | 60,08% |
| BFCL v3 Irrelevance (N=240) | 94,17% | 63,75% | 63,33% |
| Google IFEval (N=541, Prompt Strict) | 52,68% | 16,82% | 39,74% |
| OpenAI GSM8K (N=200, `calc`) | 36,50% | 23,50% | 47,50% |
| Media no ponderada de 6 benchmarks | 40,19% | 28,73% | 39,86% (v4 0.8B) |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-1 GB en Q4_K_M (522 MB de pesos mas overhead de contexto y KV cache). En cuantizaciones de 8 bits o 16 bits, entre 1 y 2 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM (GTX 1050 Ti, RTX 3050, RTX 4060, etc.). Tambien cabe en GPUs de datacenter como A100 o H100, aunque estan sobredimensionadas para este modelo.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna y tambien en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, llama-server (usado por el autor en el harness de evaluacion), Ollama, y cualquier runtime compatible con GGUF. El autor publica un runtime C11 propio en el repositorio AusafMo/exp-edge-gpu-compute.
- Latencia y throughput estimados: no disponibles. El autor omite los tiempos de ejecucion (`total_elapsed_s`) porque las ejecuciones base difieren en un factor de 4-4,6x frente a una cache de busqueda no fijada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Distill-Qwen3.5-0.8B-v2-GGUF | 0.8B | No disponible | Tool calling y multi-hop search | Apache-2.0 | GGUF y safetensors en HF |
| Qwen/Qwen3.5-0.8B (base) | 0.8B | No disponible | Modelo base generalista | Apache-2.0 | HF |
| Inkling-2-Distill-Qwen3.5-0.8B-v4-GGUF | 0.8B | No disponible | Version posterior con formato nativo de herramientas OpenAI y 850 trayectorias descontaminadas | Apache-2.0 | GGUF en HF |
| Inkling-2-Distill-Qwen3.5-2B-v4-GGUF | 2B | No disponible | Version mayor con puntuacion macro de 49,71% (think) y 50,49% (No-Think) | Apache-2.0 | GGUF en HF |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, salvo los del propio autor para las variantes v3 y v4 de Inkling-2.

## Limitaciones y advertencias

- El modelo es experimental y su model card lo describe explicitamente como tal; no esta pensado para produccion sin validacion previa.
- Rendimiento debil en razonamiento multi-salto: 12,8 en Bamboogle Sub-Span EM y 3,33% de accuracy en Google FRAMES en la version v2.
- Degradacion en seguimiento de instrucciones: IFEval cae de 52,68% en el base a 39,74% en v4 (think) y 16,82% en v3.
- Degradacion en abstencion ante herramientas irrelevantes: BFCL v3 Irrelevance cae de 94,17% en el base a 63,33% en v4 (think) en la variante 0.8B.
- Solo soporta ingles; no hay capacidades multilingues declaradas.
- Riesgo de alucinacion en tareas de conocimiento factual y multi-salto, dado el bajo rendimiento en Bamboogle y FRAMES.
- Los benchmarks declarados en el model-index no estan verificados (`verified: false`).
- Los tiempos de ejecucion no estan publicados y las comparaciones de rendimiento del autor presentan inconsistencias de 4-4,6x en tiempo de reloj.
- La longitud de contexto no esta documentada en la informacion disponible.
- El recuento de parametros no esta verificado por el autor.
- Existe una version posterior (v4) que el propio autor recomienda como checkpoint mas nuevo; la v2 queda como version anterior.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MoAusaf/Inkling-2-Distill-Qwen3.5-0.8B-v2-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Pesos complementarios (safetensors): https://huggingface.co/MoAusaf/Inkling-2-Distill-Qwen3.5-0.8B-v2
- Checkpoint posterior v4: https://huggingface.co/MoAusaf/Inkling-2-Distill-Qwen3.5-0.8B-v4-GGUF
- Codigo y runtime C11: https://github.com/AusafMo/exp-edge-gpu-compute
- Dataset de trayectorias y logs de evaluacion: https://huggingface.co/datasets/MoAusaf/Inkling-2-Edge-Orchestrator-MultiTurn-v2
