# MoAusaf/Inkling-2-Distill-Qwen3.5-2B-v4

## Resumen
Inkling-2-Distill-Qwen3.5-2B-v4 es un ajuste fino experimental de Qwen/Qwen3.5-2B, desarrollado por MoAusaf, orientado a tool calling y busqueda multi-salto en entornos de computo en el borde. El entrenamiento combina SFT con LoRA enmascarado por segmentos, RL on-policy con GRPO sobre siete verificadores RLVR deterministas y una fusion WiSE-FT 50/50 entre los pesos base y los ajustados para preservar el seguimiento de instrucciones.

El modelo se distribuye bajo licencia Apache-2.0, con pesos en safetensors y una variante GGUF companera en Q4_K_M de 1,26 GB, lo que lo hace desplegable en GPU de consumo y dispositivos con recursos limitados. Su interes radica en que demuestra que un modelo de 2B puede mejorar de forma medible en abstencion de herramientas, llamadas a funciones y aritmetica con calculadora, manteniendo un rendimiento competitivo frente a su base sin modo think.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 (base Qwen/Qwen3.5-2B), con proyecciones de compuerta Gated DeltaNet recurrentes segun la model card |
| Parametros totales | 2B (segun el nombre y el modelo base; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (1,26 GB); safetensors en el repo principal (4,7 GB) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.5-2B y se ajusta con dos etapas: SFT con LoRA enmascarado por delta de segmento (r=32, 1,5 epocas, lr=6e-5) sobre 850 trayectorias con formato nativo de etiquetas tools, y RL on-policy con GRPO (r=16, 32 actualizaciones activas no nulas, lr=1e-5) sobre 266 escenarios y siete verificadores RLVR deterministas. Los pesos finales se fusionan con WiSE-FT a alfa 0,5 (0,5 * W_base + 0,5 * W_ft); el repositorio incluye tambien el artefacto con LoRA completo (alfa 1,0).

Los datos de entrenamiento provienen de MuSiQue (CC-BY-4.0) para busqueda multi-salto atomica con web_search y calc, APIGen (CC-BY-4.0) y OASST2 (Apache-2.0) para function calling contrastivo 1:1 y abstencion ante irrelevancia, Tulu-3 (ODC-BY) para replay de formato verificado, GSM8K train-split (MIT) para aritmetica y trayectorias de profesor de Inkling-2-Mini (Apache-2.0). El dataset de trayectorias y logs de evaluacion por item esta publicado como MoAusaf/Inkling-2-Edge-Orchestrator-MultiTurn-v2, con 0 solapamientos de 13-gramas y 8-gramas en evaluacion held-out sobre 3.774 items.

## Capacidades
- Generacion de texto conversacional en ingles con soporte de modo think (etiquetas think) y modo No-Think.
- Tool calling y function calling con formato nativo de etiquetas tools, orientado a bucles multi-turno.
- Abstencion ante herramientas irrelevantes: 91,25% de precision en BFCL v3 Irrelevance en modo No-Think.
- Busqueda multi-salto con herramientas web_search y calc, con verificacion aritmetica mediante calculadora racional C (mgpu_rechen).
- Razonamiento aritmetico asistido por herramienta (GSM8K con test de calc).
- Seguimiento estricto de instrucciones de formato (IFEval).
- Capacidad image-text-to-text declarada en los tags del repositorio, aunque la model card no detalla el pipeline multimodal.
- Despliegue en el borde mediante runtime C11 propio (exp-edge-gpu-compute) y llama-server.

## Casos de uso
- Agentes de busqueda multi-salto en el borde: el modelo encadena llamadas a web_search y calc con verificacion intermedia, adecuado para asistentes locales que resuelven preguntas compuestas sin depender de la nube.
- Orquestacion de herramientas en dispositivos con poca VRAM: con Q4_K_M de 1,26 GB cabe en GPUs integradas o moviles, gestionando function calling con 69,38% de AST en BFCL Live Simple en modo think.
- Asistentes que deben abstenerse de invocar herramientas: el 91,25% de abstencion en BFCL v3 Irrelevance lo hace util en entornos donde una llamada erronea tiene coste alto (APIs de pago, sistemas con efectos secundarios).
- Calculo asistido en pipelines de datos: el uso de la herramienta calc con verificador racional reduce errores aritmeticos en tareas de contabilidad o extraccion numerica.
- Evaluacion y prototipado de tecnicas de destilacion y RL: al publicar trayectorias, logs y codigo del harness, sirve como referencia reproducible para investigadores que comparan SFT + GRPO + WiSE-FT en modelos pequenos.
- Generacion de codigo de pegamento para llamadas a funciones: el modelo produce argumentos JSON validos en el 55,43% de casos en modo No-Think y 69,38% en think, suficiente para asistentes de IDE con validacion posterior.
- Replay de formato estricto en respuestas estructuradas: IFEval de 58,78% en modo No-Think permite usarlo en tareas de formateo de salida con verificacion adicional.

## Benchmarks y rendimiento
Resultados declarados por el autor (no verificados), evaluados en GGUF Q4_K_M con temperatura 0,0 y el harness bench_industry.py sobre N=1.514 items por ejecucion. La columna v4 usa el checkpoint WiSE-FT alfa 0,5.

| Benchmark | 2B Base No-Think | 2B-v3 | 2B-v4 think | 2B-v4 No-Think |
|---|---:|---:|---:|---:|
| Bamboogle SubEM (N=125) | 24,00% | 23,20% | 19,20% | 20,00% |
| Bamboogle Token F1 (N=125) | 8,22% | 16,44% | 12,61% | 9,77% |
| Google FRAMES SubEM (N=150) | 13,33% | 8,00% | 14,00% | 10,00% |
| BFCL v3 Live Simple AST (N=258) | 59,69% | 68,99% | 69,38% | 55,43% |
| BFCL v3 Irrelevance (N=240) | 90,83% | 74,17% | 74,58% | 91,25% |
| Google IFEval Prompt Strict (N=541) | 64,88% | 39,93% | 55,08% | 58,78% |
| GSM8K Exact Match (N=200) | 66,00% | 53,50% | 66,00% | 67,50% |
| Media no ponderada 6 benchmarks | 53,12% | 44,63% | 49,71% | 50,49% |

Para la variante 0.8B-v4 (522 MB) el autor reporta mejoras sobre su base en 3 de 6 benchmarks: BFCL Live Simple +24,42 puntos (35,66% a 60,08%), GSM8K +11,00 puntos (36,50% a 47,50%) y Bamboogle +6,40 puntos (12,80% a 19,20%). La media no ponderada de 0.8B-v4 es 39,86% frente a 40,19% del base.

## Requisitos de hardware
- VRAM estimada: ~1,26 GB en Q4_K_M GGUF; el repo safetensors ocupa 4,7 GB en disco.
- GPU recomendadas: cualquier GPU con 2 GB o mas de VRAM para cuantizacion Q4_K_M; en fp16 se recomienda 6-8 GB.
- Cabe en GPU de consumo: si, incluidas RTX 3060, RTX 4060 y GPUs integradas con 2 GB o mas.
- Opciones de despliegue: llama.cpp y llama-server (usado en la evaluacion), Ollama, vLLM y TGI para el formato transformers; runtime C11 propio exp-edge-gpu-compute.
- Latencia y throughput: no disponible. El autor omite total_elapsed_s porque los runs base difieren ~4-4,6x en tiempo de pared contra una cache de busqueda no fijada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BFCL Live Simple | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Distill-Qwen3.5-2B-v4 | 2B | no disponible | 69,38% (think) / 55,43% (No-Think) | Apache-2.0 | Hugging Face, GGUF |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible | 59,69% (No-Think) | Apache-2.0 | Hugging Face |
| Inkling-2-Distill-Qwen3.5-0.8B-v4 | 0,8B | no disponible | 60,08% (think) | Apache-2.0 | Hugging Face, GGUF |
| Inkling-2-Distill-Qwen3.5-2B-v3 | 2B | no disponible | 68,99% (think) | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias
- Solo ingles: la model card declara language: en y no hay datos de rendimiento en castellano.
- Riesgo de alucinacion en busqueda multi-salto: Bamboogle SubEM queda en 19,20-20,00%, por debajo del base (24,00%), y FRAMES en 10,00-14,00%.
- Trade-off en abstencion en modo think: BFCL Irrelevance cae de 91,25% (No-Think) a 74,58% (think), por debajo del base (90,83%).
- IFEval inferior al base en ambos modos (55,08% think, 58,78% No-Think frente a 64,88%).
- Benchmarks declarados por el autor y marcados como verified: false; no hay verificacion independiente.
- Timings no publicados por inconsistencias del harness contra una cache de busqueda no fijada.
- Capacidad multimodal declarada en tags (image-text-to-text) sin documentacion en la model card.
- Modelo experimental con 136 descargas y 0 likes; sin garantias de mantenimiento.
- WiSE-FT alfa 0,5 mezcla pesos base y ajustados; el artefacto alfa 1,0 tambien esta incluido y puede comportarse distinto en produccion.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/MoAusaf/Inkling-2-Distill-Qwen3.5-2B-v4
- Pesos GGUF companeros: https://huggingface.co/MoAusaf/Inkling-2-Distill-Qwen3.5-2B-v4-GGUF
- Codigo y runtime C11: https://github.com/AusafMo/exp-edge-gpu-compute
- Dataset de trayectorias y logs: https://huggingface.co/datasets/MoAusaf/Inkling-2-Edge-Orchestrator-MultiTurn-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
