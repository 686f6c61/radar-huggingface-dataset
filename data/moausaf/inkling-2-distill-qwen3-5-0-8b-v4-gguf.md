# MoAusaf/Inkling-2-Distill-Qwen3.5-0.8B-v4-GGUF

## Resumen

Inkling-2-Distill-Qwen3.5-0.8B-v4-GGUF es un fine-tune experimental del modelo Qwen/Qwen3.5-0.8B, desarrollado por MoAusaf, orientado a tool calling, function calling y busqueda multi-salto en entornos de computo en el borde (edge AI). El modelo se distribuye unicamente en formato GGUF (522 MB en cuantizacion Q4_K_M) y esta pensado para ejecutarse en dispositivos con recursos muy limitados, como GPUs integradas o sistemas embebidos.

El entrenamiento combina dos etapas: SFT con LoRA enmascarado por segmentos delta y RL on-policy con GRPO sobre siete verificadores RLVR deterministas, seguido de una fusion WiSE-FT 50/50 entre los pesos base y los pesos ajustados para preservar la capacidad de seguir instrucciones del modelo original. El resultado es un modelo de menos de mil millones de parametros que mejora de forma notable en tareas de llamada a funciones y abstencion de herramientas respecto a su base, a costa de cierto retroceso en formato de prosa libre.

Su relevancia actual radica en que demuestra que es posible obtener ganancias sustanciales en tool use y razonamiento multi-paso con tecnicas de destilacion y RL sobre modelos sub-1B, lo que habilita agentes ligeros ejecutables en hardware de consumo o embebido sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5-0.8B con proyecciones de compuerta Gated DeltaNet recurrentes (congeladas durante el SFT) |
| Parametros totales | 0.8B (segun el identificador del modelo base; recuento no verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF; Q4_K_M (522 MB) es la cuantizacion de referencia usada en evaluacion |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (repositorio de 1.1 GB); pesos companion en safetensors en MoAusaf/Inkling-2-Distill-Qwen3.5-0.8B-v4 |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer denso de 0.8B de parametros que incorpora proyecciones de compuerta Gated DeltaNet de caracter recurrente. Durante el SFT estas proyecciones se mantienen congeladas. El ajuste se realiza en dos fases: primero un SFT con LoRA de rango 16 (1.2 epocas, lr=4e-5) sobre datos nativos de la etiqueta tools, y despues un RL on-policy con GRPO de rango 8 (24 actualizaciones activas, lr=6e-6) supervisado por siete verificadores RLVR deterministas. Finalmente, los pesos se fusionan con WiSE-FT a alpha=0.5 (0.5 * W_base + 0.5 * W_ft); el repositorio incluye tanto el artefacto WiSE-FT como el LoRA completo (alpha=1.0).

Los datos de entrenamiento constan de 850 trayectorias SFT y 266 escenarios GRPO. Incluyen trayectorias multi-salto de web_search y calc adaptadas de MuSiQue (CC-BY-4.0), function calling contrastivo 1:1 y abstencion por irrelevancia adaptados de APIGen (CC-BY-4.0) y OASST2 (Apache-2.0), replay de formato verificado de Tulu-3 (ODC-BY), aritmetica del split de entrenamiento de GSM8K (MIT) y trayectorias de profesor de Inkling-2-Mini (Apache-2.0). El dataset de trayectorias y logs de evaluacion se publica en MoAusaf/Inkling-2-Edge-Orchestrator-MultiTurn-v2, con 0 solapamientos de 13-gramas y 8-gramas en evaluacion held-out.

## Capacidades

- Generacion de texto conversacional en ingles con soporte de etiquetas think para modo de razonamiento explicito.
- Function calling y tool use nativo mediante la etiqueta tools, con formato verificado por verificadores RLVR.
- Abstencion de herramientas ante peticiones irrelevantes (BFCL v3 Irrelevance: 63.33% de precision de abstencion).
- Razonamiento multi-salto con busqueda web (Bamboogle) y calculo aritmetico mediante herramienta calc (GSM8K).
- Seguimiento de instrucciones con verificacion estricta de formato (IFEval prompt-level strict: 40.48%).
- Capacidad de operar en modo No-Think, con menor latencia y rendimiento ligeramente distinto.
- Disenado para orquestacion multi-turno en edge computing, con runtime C11 propio (mgpu-daemon + llama-server).

## Casos de uso

- Agentes de busqueda multi-salto en el borde: el modelo puede encadenar llamadas a una herramienta web_search y sintetizar respuestas a partir de varias fuentes, con 19.20% de Sub-Span EM en Bamboogle, adecuado para asistentes locales que consultan APIs o indices pequenos sin salir del dispositivo.
- Asistentes de funcion calling en aplicaciones moviles: con 56.98% de AST accuracy en BFCL v3 Live Simple, puede mapear peticiones de usuario a llamadas de API estructuradas en apps Android o iOS con modelos Q4_K_M de 522 MB.
- Automatizacion de calculo y aritmetica verificada: el uso de la herramienta calc permite resolver problemas de GSM8K con 47.50% de exact match, util en asistentes de contabilidad ligera o calculadoras conversacionales.
- Orquestacion de agentes multi-turno en dispositivos embebidos: el runtime C11 y el formato GGUF permiten desplegar el modelo en GPUs integradas o SoCs con aceleracion minima, gestionando conversaciones con llamadas a herramientas encadenadas.
- Filtrado y abstencion de peticiones fuera de dominio: con 63.33% de precision de abstencion en BFCL v3 Irrelevance, sirve como primera capa de enrutado que decide si una consulta requiere herramienta o debe rechazarse.
- Prototipado rapido de pipelines de tool use: al incluir pesos base y LoRA completo en el repositorio, es util como banco de pruebas para comparar estrategias de fusion WiSE-FT y RL sobre modelos sub-1B antes de escalar a modelos mayores.
- Evaluacion comparativa de tecnicas de destilacion: el dataset de trayectorias publicado y los logs por item permiten reproducir el harness y comparar variantes (v3 frente a v4, Think frente a No-Think) en condiciones controladas.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados), evaluados en Q4_K_M con temperature=0.0 bajo el harness C11 BearSSL mgpu-daemon + llama-server con etiqueta tools nativa, N=1,514 items por ejecucion.

| Benchmark | 0.8B No-Think Base | 0.8B-v3 | 0.8B-v4 (think) | 2B No-Think Base | 2B-v3 | 2B-v4 (think) | 2B-v4 (No-Think) |
|---|---|---|---|---|---|---|---|
| Bamboogle (N=125, SubEM) | 12.80% | 10.40% | 19.20% | 24.00% | 23.20% | 19.20% | 20.00% |
| Bamboogle (N=125, Token F1) | 5.31% | 8.60% | 12.50% | 8.22% | 16.44% | 12.61% | 9.77% |
| Google FRAMES (N=150, SubEM) | 9.33% | 6.00% | 9.33% | 13.33% | 8.00% | 14.00% | 10.00% |
| BFCL v3 Live Simple (N=258, AST) | 32.56% | 50.00% | 56.98% | 57.36% | 65.12% | 67.44% | 53.10% |
| BFCL v3 Irrelevance (N=240, abstencion) | 94.17% | 63.75% | 63.33% | 90.83% | 74.17% | 74.58% | 91.25% |
| Google IFEval (N=541, prompt strict) | 53.05% | 16.82% | 40.48% | 66.17% | 40.85% | 56.01% | 60.44% |
| OpenAI GSM8K (N=200, calc) | 36.50% | 23.50% | 47.50% | 66.00% | 53.50% | 66.00% | 67.50% |
| Media no ponderada (6 benchmarks, N=1,514) | 39.73% | 28.41% | 39.47% | 52.95% | 44.14% | 49.54% | 50.38% |
| Tiempo GPU del suite (1,514 items) | 119.8s | 650.0s | 782.8s | 173.2s | 759.9s | 661.5s | 373.7s |

El autor reporta mejoras de 0.8B-v4 sobre 0.8B-Base No-Think en 4 de 6 benchmarks: BFCL Live Simple +24.42 puntos, GSM8K +11.00 puntos, Bamboogle +6.40 puntos y FRAMES empatado en 9.33%. La media macro sube +11.06 puntos sobre v3 (28.41% a 39.47%). En 2B-v4 la media macro sube +6.24 puntos sobre v3 (44.14% a 50.38%). El autor senala un trade-off en formato de prosa independiente (IFEval cae respecto a base) y en precision de abstencion (BFCL Irrelevance baja de 94.17% a 63.33% en 0.8B-v4).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0.5-0.7 GB en Q4_K_M (522 MB de pesos mas overhead de contexto y KV cache); en Q8_0 o F16 el requisito sube proporcionalmente, aunque no se publican cifras exactas.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM libre; el autor lo evalua con un runtime C11 sobre GPU, aunque no especifica el modelo concreto de GPU usado en el harness.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer (GTX 1050, RTX 2050, RTX 3060, RTX 4090) y en GPUs integradas con soporte de llama.cpp.
- Opciones de despliegue: llama.cpp, llama-server, Ollama, cualquier runtime compatible con GGUF; el autor proporciona un runtime C11 propio (mgpu-daemon + llama-server) en AusafMo/exp-edge-gpu-compute. No se menciona soporte para vLLM ni TGI.
- Latencia y throughput estimados: el suite completo de 1,514 items tarda 782.8s en 0.8B-v4 con modo think y 373.7s en 2B-v4 No-Think segun la tabla del autor; no se desglosa latencia por item ni tokens por segundo.

## Comparativa con modelos similares

Comparativa con las variantes del propio linaje y el base, segun los datos declarados por el autor:

| Modelo | Parametros | Contexto | Media 6 benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen/Qwen3.5-0.8B (No-Think Base) | 0.8B | No disponible | 39.73% | Apache-2.0 | Hugging Face |
| Inkling-2-Distill-Qwen3.5-0.8B-v3 | 0.8B | No disponible | 28.41% | Apache-2.0 | Hugging Face |
| Inkling-2-Distill-Qwen3.5-0.8B-v4 (este modelo) | 0.8B | No disponible | 39.47% | Apache-2.0 | Hugging Face (GGUF) |
| Inkling-2-Distill-Qwen3.5-2B-v4 | 2B | No disponible | 50.38% (No-Think) | Apache-2.0 | Hugging Face |

No se dispone de comparativas con modelos externos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Resultados de benchmarks declarados por el autor y marcados como no verificados (verified: false en el model-index); deben tratarse como indicativos.
- El modelo solo soporta ingles; no hay capacidades multilingues documentadas.
- Trade-off en formato de prosa independiente: IFEval cae de 53.05% (base) a 40.48% (v4 con think), y en v3 llegaba a 16.82%.
- Precision de abstencion reducida: BFCL v3 Irrelevance baja de 94.17% en base a 63.33% en v4, lo que implica mayor riesgo de invocar herramientas cuando no procede.
- Riesgo de alucinacion en tareas de busqueda multi-salto, dado que Bamboogle SubEM es 19.20% y FRAMES 9.33%.
- La cuantizacion Q4_K_M introduce perdida de precision respecto a los pesos safetensors; el autor evalua solo en Q4_K_M.
- El modelo es experimental (etiqueta experimental en la model card) y no se documenta longitud de contexto maxima ni comportamiento en contextos largos.
- No se especifican sesgos conocidos ni datos de seguridad, red teaming o alineacion mas alla del RLVR de formato.
- Licencia Apache-2.0 permite uso comercial, pero al derivar de Qwen3.5-0.8B conviene verificar las condiciones de la licencia del modelo base.
- El recuento de parametros no esta verificado por el autor (alcance del recuento sin verificar), por lo que el tamano efectivo de 0.8B proviene del identificador del modelo base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/MoAusaf/Inkling-2-Distill-Qwen3.5-0.8B-v4-GGUF
- Pesos companion (safetensors): https://huggingface.co/MoAusaf/Inkling-2-Distill-Qwen3.5-0.8B-v4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset de trayectorias y logs: https://huggingface.co/datasets/MoAusaf/Inkling-2-Edge-Orchestrator-MultiTurn-v2
- Codigo y runtime C11: https://github.com/AusafMo/exp-edge-gpu-compute
