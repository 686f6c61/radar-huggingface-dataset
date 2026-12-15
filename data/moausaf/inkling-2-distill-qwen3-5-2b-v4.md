# MoAusaf/Inkling-2-Distill-Qwen3.5-2B-v4

## Resumen

Inkling-2-Distill-Qwen3.5-2B-v4 es un ajuste fino experimental de Qwen/Qwen3.5-2B orientado a tool calling, function calling y busqueda multi-hop, desarrollado por MoAusaf. El modelo se entrena en dos etapas: SFT con LoRA enmascarado por segmentos y RL on-policy con GRPO sobre siete verificadores RLVR deterministas, y los pesos se fusionan mediante WiSE-FT con alpha 0.5 (0.5 * W_base + 0.5 * W_ft) para conservar la capacidad de seguimiento de instrucciones del modelo base junto con las ganancias en uso de herramientas.

El modelo parte de una arquitectura Qwen3.5 de aproximadamente 2B parametros (el autor indica 1,26 GB en GGUF Q4_K_M) y se distribuye bajo licencia Apache 2.0, con pesos en safetensors y una variante GGUF complementaria. Su relevancia actual radica en que demuestra un flujo de destilacion y RL aplicado a un modelo pequeno de borde, con evaluacion iso-harness frente al base sin modo think, y con mejoras medibles en BFCL Live Simple, GSM8K y Bamboogle a costa de un retroceso en IFEval.

La ficha se basa en la informacion publicada en la model card y en el model-index del autor; los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 (modelo base Qwen/Qwen3.5-2B); la model card menciona proyecciones de compuerta Gated DeltaNet recurrentes en la variante 0.8B |
| Parametros totales | No disponible de forma verificada; el autor indica 1,26 GB en GGUF Q4_K_M para la variante 2B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (variante publicada); el resto no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers) y GGUF |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen/Qwen3.5-2B y se ajusta con un esquema de dos fases. La primera fase es un SFT con LoRA enmascarado por delta de segmento (r=32, 1,5 epocas, lr=6e-5) sobre 850 trayectorias SFT y 266 escenarios GRPO. Los datos incluyen trayectorias multi-hop atomicas de web_search y calc adaptadas de MuSiQue (CC-BY-4.0), function calling contrastivo 1:1 y abstencion ante irrelevancia adaptados de APIGen (CC-BY-4.0) y OASST2 (Apache-2.0), replay de formato verificado por verificador estricto de Tulu-3 (ODC-BY), aritmetica del split de entrenamiento de GSM8K (MIT) y trayectorias de profesor de Inkling-2-Mini (Apache-2.0). La segunda fase es RL on-policy con GRPO (r=16, 32 actualizaciones activas con varianza no nula, lr=1e-5) sobre siete verificadores RLVR deterministas.

Los pesos finales se fusionan con WiSE-FT a alpha 0.5 (0.5 * W_base + 0.5 * W_ft) para retener el seguimiento de instrucciones del base junto con las ganancias en herramientas; el repositorio incluye tanto el artefacto WiSE-FT 0.5 como el LoRA completo (1.0). El autor declara 0 solapamientos de 13-gram y 8-gram en evaluacion held-out sobre las trayectorias de entrenamiento. La model card menciona etiquetas think para el modo de razonamiento, y la evaluacion se realiza en GGUF Q4_K_M con temperatura 0.0 bajo un harness nativo de herramientas con llama-server y un daemon C11 BearSSL.

## Capacidades

- Generacion de texto conversacional en ingles.
- Tool calling y function calling nativo mediante etiquetas de herramientas (formato `<tools>`).
- Razonamiento multi-paso y multi-hop con busqueda web y calculadora como herramientas atomicas.
- Abstencion ante llamadas a herramientas irrelevantes (BFCL v3 Irrelevance).
- Aritmetica y resolucion de problemas matematicos con apoyo de la herramienta calc (GSM8K).
- Modo de razonamiento con etiquetas think y modo No-Think.
- Seguimiento de instrucciones y formato (IFEval).
- Capacidades de vision: la etiqueta image-text-to-text aparece en los metadatos, pero la model card no detalla tareas de vision; tratar como no disponible.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Orquestacion de agentes en dispositivos de borde: el modelo cabe en GGUF Q4_K_M (1,26 GB) y puede ejecutarse con llama-server en hardware modesto para decidir llamadas a herramientas en pipelines de agentes locales.
- Function calling en asistentes de API: el 67,44% de AST Accuracy en BFCL v3 Live Simple lo hace util para enrutar peticiones a funciones con esquemas JSON en backends de atencion al cliente.
- Busqueda multi-hop en asistentes de investigacion: las trayectorias de web_search y calc permiten encadenar consultas y sintetizar respuestas con citas en flujos de recuperacion aumentada.
- Calculo asistido en tutoria o finanzas: con la herramienta calc y 67,50% en GSM8K, es adecuado para resolver operaciones paso a paso en interfaces conversacionales.
- Filtrado de llamadas irrelevantes: el 91,25% de abstencion en BFCL v3 Irrelevance lo hace util como capa de guardia que decide cuando no invocar una herramienta.
- Prototipado de agentes en CI/CD: al ser Apache 2.0 y ligero, puede integrarse en pruebas automatizadas de pipelines de tool calling sin coste de licencia.
- Evaluacion de tecnicas de destilacion y RL: el repositorio incluye trayectorias y logs por item, util para reproducir experimentos de GRPO y WiSE-FT en modelos pequenos.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados), evaluados en GGUF Q4_K_M con temperatura 0.0 y harness iso-harness de N=1.514 items por ejecucion. Se comparan el base No-Think, la version v3 y la v4 en modos think y No-Think para 0.8B y 2B.

| Benchmark | 0.8B Base No-Think | 0.8B-v3 | 0.8B-v4 (think) | 2B Base No-Think | 2B-v3 | 2B-v4 (think) | 2B-v4 (No-Think) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Bamboogle (N=125, SubEM) | 12,80% | 10,40% | 19,20% | 24,00% | 23,20% | 19,20% | 20,00% |
| Bamboogle (N=125, Token F1) | 5,31% | 8,60% | 12,50% | 8,22% | 16,44% | 12,61% | 9,77% |
| Google FRAMES (N=150, SubEM) | 9,33% | 6,00% | 9,33% | 13,33% | 8,00% | 14,00% | 10,00% |
| BFCL v3 Live Simple (N=258, AST) | 32,56% | 50,00% | 56,98% | 57,36% | 65,12% | 67,44% | 53,10% |
| BFCL v3 Irrelevance (N=240) | 94,17% | 63,75% | 63,33% | 90,83% | 74,17% | 74,58% | 91,25% |
| Google IFEval (N=541, Prompt Strict) | 53,05% | 16,82% | 40,48% | 66,17% | 40,85% | 56,01% | 60,44% |
| OpenAI GSM8K (N=200, calc) | 36,50% | 23,50% | 47,50% | 66,00% | 53,50% | 66,00% | 67,50% |
| Media no ponderada 6 benchmarks | 39,73% | 28,41% | 39,47% | 52,95% | 44,14% | 49,54% | 50,38% |
| Tiempo GPU de la suite (1.514 items) | 119,8 s | 650,0 s | 782,8 s | 173,2 s | 759,9 s | 661,5 s | 373,7 s |

Notas del autor: 2B-v4 (No-Think) sube +6,24 puntos de media sobre v3 (44,14% -> 50,38%), con BFCL Live Simple en 67,44% (+10,08 sobre el base), FRAMES en 14,00%, GSM8K en 67,50% y BFCL Irrelevance recuperada hasta 91,25% (96,67% en LoRA completo No-Think). El trade-off principal es IFEval, donde el modo think cae frente al base (56,01% frente a 66,17%); el modo No-Think recupera hasta 60,44%.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,26 GB en GGUF Q4_K_M segun el autor; en safetensors fp16 el repo ocupa 4,7 GB, por lo que la inferencia en precision completa requiere del orden de 5-6 GB de VRAM (estimacion no confirmada por el autor).
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, el modelo es apto para GPU de consumo.
- Cabe en GPU de consumo: si, en cuantizacion Q4_K_M (1,26 GB); el modo fp16 depende de la VRAM disponible.
- Opciones de despliegue: transformers, llama-server (llama.cpp) con el daemon C11 mgpu-daemon del autor, y la variante GGUF complementaria; no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: el autor reporta tiempos de pared de la suite de 1.514 items: 373,7 s en 2B-v4 No-Think y 661,5 s en 2B-v4 think, frente a 173,2 s del 2B base No-Think. No se detalla el hardware empleado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (media 6 benchmarks, autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Distill-Qwen3.5-2B-v4 (No-Think) | ~2B (1,26 GB Q4_K_M) | No disponible | 50,38% | Apache 2.0 | Hugging Face (safetensors + GGUF) |
| Qwen/Qwen3.5-2B (base No-Think) | ~2B | No disponible | 52,95% | No disponible | Hugging Face |
| Inkling-2-Distill-Qwen3.5-2B-v3 | ~2B | No disponible | 44,14% | Apache 2.0 | Hugging Face |
| Inkling-2-Distill-Qwen3.5-0.8B-v4 (think) | ~0.8B (522 MB Q4_K_M) | No disponible | 39,47% | Apache 2.0 | Hugging Face |

La comparativa se limita a variantes del mismo autor y al modelo base, porque no se han proporcionado datos de otros modelos de la misma categoria.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues declaradas.
- Los benchmarks son declarados por el autor y no estan verificados de forma independiente; el model-index marca los resultados como no verificados.
- Trade-off en IFEval: el modo think empeora el seguimiento de formato frente al base (56,01% frente a 66,17%), y v3 cae hasta 16,82%.
- BFCL Irrelevance en modo think baja a 74,58% frente al 90,83% del base; solo el modo No-Think recupera el 91,25%.
- Riesgo de alucinacion en busqueda multi-hop: Bamboogle SubEM es 20,00% en 2B-v4, lo que implica respuestas incorrectas frecuentes en tareas de recuperacion.
- La etiqueta image-text-to-text sugiere capacidades de vision, pero la model card no las documenta; no asumir soporte de imagen en produccion.
- El repositorio incluye dos artefactos (WiSE-FT 0.5 y LoRA completo 1.0); verificar cual se despliega, ya que el autor reporta diferencias (por ejemplo, 96,67% en BFCL Irrelevance con LoRA completo No-Think).
- Licencia Apache 2.0 permite uso comercial, pero los datos de entrenamiento tienen licencias variadas (CC-BY-4.0, Apache-2.0, ODC-BY, MIT) que conviene revisar en despliegues comerciales.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; es experimental y sin validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MoAusaf/Inkling-2-Distill-Qwen3.5-2B-v4
- Pesos GGUF: https://huggingface.co/MoAusaf/Inkling-2-Distill-Qwen3.5-2B-v4-GGUF
- Codigo y runtime C11: https://github.com/AusafMo/exp-edge-gpu-compute
- Dataset de trayectorias y logs: https://huggingface.co/datasets/MoAusaf/Inkling-2-Edge-Orchestrator-MultiTurn-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
