# MoAusaf/Inkling-2-Distill-Qwen3.5-2B-v2-GGUF

## Resumen

Inkling-2-Distill-Qwen3.5-2B-v2-GGUF es un ajuste fino experimental orientado a tool calling y busqueda multi-salto sobre el modelo base Qwen/Qwen3.5-2B, publicado por el autor MoAusaf. El modelo se distribuye en formato GGUF (repo de 1,5 GB, con una cuantizacion Q4_K_M de 1,26 GB) y esta pensado para despliegue en entornos edge con recursos limitados. Su pipeline es text-generation y su licencia Apache 2.0.

El entrenamiento combina dos etapas: SFT con LoRA enmascarado por segmentos y GRPO on-policy con verificadores RLVR, fusionadas mediante interpolacion WiSE-FT al 50/50 (0,5 * W_base + 0,5 * W_ft) para conservar las capacidades de seguimiento de instrucciones del modelo base junto con las ganancias especializadas en herramientas. El autor declara explicitamente que se trata de un checkpoint experimental y que existe una version posterior (v4) con mejoras sustanciales.

Su relevancia radica en ser un ejemplo de ajuste fino de bajo coste para function calling y razonamiento multi-paso en un modelo de 2B, con evaluacion publicada frente a controles iso-harness del modelo base. Los resultados muestran mejoras claras en BFCL v3 Live Simple y GSM8K con herramienta `calc`, aunque con degradaciones notables en IFEval y en la tasa de abstencion ante irrelevancia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen/Qwen3.5-2B (no se detalla la arquitectura interna en la informacion disponible) |
| Parametros totales | No disponible (el recuento del Hub no esta verificado; no se infiere tamano a partir de el) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF; el autor menciona Q4_K_M (1,26 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo con safetensors y gguf como tags; libreria gguf) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B y se ajusta con LoRA en dos fases. La primera es un SFT con enmascarado por delta de segmento (segment-delta masked SFT), con rango r=32, 1,5 epocas y learning rate 6e-5. La segunda es un GRPO on-policy con rango r=16, 32 actualizaciones activas de varianza no nula y learning rate 1e-5, supervisado por siete verificadores RLVR deterministas. Los dos adaptadores se fusionan con WiSE-FT a alpha 0,5 (0,5 * W_base + 0,5 * W_ft); el repositorio incluye tanto el artefacto WiSE-FT 0,5 como el LoRA completo (alpha 1,0).

Los datos de entrenamiento (descritos en la model card para la version v4, no para v2) incluyen 850 trayectorias SFT y 266 escenarios GRPO con llamadas nativas a herramientas en etiquetas tools, trayectorias multi-salto atomicas de `web_search` y `calc` adaptadas de MuSiQue (CC-BY-4.0), function calling contrastivo 1:1 y abstencion ante irrelevancia adaptados de APIGen (CC-BY-4.0) y OASST2 (Apache-2.0), replay de formato verificado de Tulu-3 (ODC-BY), aritmetica de GSM8K train (MIT) y trayectorias de profesor de Inkling-2-Mini (Apache-2.0). El dataset de trayectorias se publica en MoAusaf/Inkling-2-Edge-Orchestrator-MultiTurn-v2 con 0 solapamientos 13-gram y 8-gram en evaluacion held-out. No se detalla el numero total de tokens de entrenamiento ni la composicion exacta para la version v2.

## Capacidades

- Generacion de texto conversacional en ingles.
- Function calling y tool use con llamadas nativas en etiquetas tools.
- Razonamiento multi-paso y busqueda multi-salto con herramientas `web_search` y `calc`.
- Aritmetica asistida por herramienta `calc` (verificador C con aritmetica racional `mgpu_rechen` en el runtime del autor).
- Abstencion ante llamadas a herramientas irrelevantes (evaluada en BFCL v3 Irrelevance).
- Modo de razonamiento con etiquetas think y modo No-Think.
- Seguimiento de instrucciones con formato estricto (evaluado en IFEval).
- Capacidades multilingues: solo ingles declarado.
- No se declaran capacidades de vision, audio ni agentes autonomos de largo horizonte.

## Casos de uso

- Orquestacion de agentes edge con function calling: el modelo puede emitir llamadas estructuradas en etiquetas tools para invocar APIs locales en dispositivos con poca memoria, aprovechando su tamano de 2B y su cuantizacion Q4_K_M de 1,26 GB.
- Busqueda multi-salto en asistentes de documentacion: encadena llamadas a `web_search` para resolver preguntas que requieren combinar varias fuentes, con un Sub-Span EM de 23,2 en Bamboogle segun el autor.
- Calculo asistido en flujos financieros o tecnicos: delega operaciones aritmeticas en la herramienta `calc` en lugar de calcularlas en el modelo, lo que reduce errores en tareas de varios pasos.
- Enrutado de peticiones con abstencion: cuando la consulta no requiere ninguna herramienta, el modelo puede abstenerse de llamar a funciones, util en pipelines que deben evitar invocaciones innecesarias a APIs de pago.
- Prototipado rapido de asistentes conversacionales en ingles sobre GPUs de consumo o CPU con llama.cpp u Ollama, gracias al formato GGUF y al tamano reducido.
- Evaluacion comparativa de tecnicas de ajuste (SFT + GRPO + WiSE-FT) en modelos pequenos: el autor publica trayectorias, logs de evaluacion y codigo del runtime C11, lo que permite reproducir el pipeline.
- Clasificacion y extraccion estructurada en entornos con restricciones de memoria: el modelo cabe en GPUs consumer y en dispositivos edge, aunque su precision en formato estricto (IFEval 36,6) limita su uso en produccion sin validacion adicional.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados). Evaluados en GGUF Q4_K_M con temperatura 0,0 y el bucle nativo de etiquetas tools del harness `bench_industry.py`. La tabla de la model card para la version v2 solo incluye parcialmente los resultados; se muestran los valores disponibles:

| Benchmark | Metrica | Valor (v2) |
|---|---|---|
| Bamboogle (Multi-Hop Search) | Sub-Span EM | 23,2 |
| Google FRAMES | Accuracy | 8,0 |
| BFCL v3 Irrelevance | Abstention Accuracy | 82,92 |
| BFCL v3 Live Simple | AST Accuracy | 39,53 |
| IFEval | Prompt-Level Strict Accuracy | 36,6 |
| GSM8K | Exact Match | 57,5 |

La model card incluye ademas una tabla comparativa con controles base No-Think y versiones v3 y v4 sobre N=1.514 items, en la que se indica que la media macro de 6 benchmarks pasa de 44,63% a 49,71% (modo think) y 50,49% (No-Think) en 2B al pasar a v4. Para la version v2 no se publican todos los valores de esa tabla en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3 GB para el archivo Q4_K_M de 1,26 GB, mas overhead de contexto y runtime (no se proporciona una cifra oficial).
- GPU recomendadas: no se especifican; por tamano, cabe en GPUs consumer como RTX 3060, RTX 4060, RTX 4090 y en iGPUs o CPUs con llama.cpp.
- Cabe en GPU consumer: si, con cuantizacion Q4_K_M.
- Opciones de despliegue: llama.cpp, llama-server (mencionado en el harness del autor), Ollama y cualquier runtime compatible con GGUF; el autor incluye un runtime C11 propio en el repositorio `exp-edge-gpu-compute`.
- Latencia y throughput estimados: no disponibles; el autor omite los tiempos de ejecucion porque los runs base difieren en ~4-4,6x contra una cache de busqueda no fijada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Inkling-2-Distill-Qwen3.5-2B-v2-GGUF | No disponible (base 2B) | No disponible | Apache 2.0 | Ajuste experimental para tool calling y busqueda multi-salto |
| Qwen/Qwen3.5-2B (base) | 2B (segun nombre) | No disponible | No disponible en la informacion | Modelo base sin ajuste; el autor lo usa como control No-Think |
| Inkling-2-Distill-Qwen3.5-2B-v4-GGUF | No disponible (base 2B) | No disponible | Apache 2.0 | Version posterior del mismo autor; macro 49,71% (think) y 50,49% (No-Think) |
| Inkling-2-Distill-Qwen3.5-0.8B-v4-GGUF | No disponible (base 0,8B) | No disponible | Apache 2.0 | Variante menor del mismo autor; macro 39,86% (think) y 38,39% (No-Think) |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo experimental: el propio autor recomienda la version v4 en lugar de esta v2, con una mejora de macro score de 44,63% a 49,71% en modo think.
- Solo ingles declarado; no hay soporte multilingue documentado.
- Riesgo de alucinacion en busqueda multi-salto: Google FRAMES accuracy de 8,0 y Bamboogle Sub-Span EM de 23,2 indican precision baja en tareas de recuperacion multi-paso.
- Degradacion en seguimiento de instrucciones: IFEval prompt-level strict accuracy de 36,6, inferior al control base de 2B (64,88% en la tabla de v4).
- Abstencion ante irrelevancia reducida frente al base: 82,92% frente al 90,83% del control 2B No-Think.
- Resultados no verificados: todas las metricas del model-index tienen `verified: false` y son declaradas por el autor.
- Longitud de contexto no documentada; no se garantiza comportamiento en contextos largos.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de verificacion independiente y la degradacion en instrucciones desaconsejan uso en produccion sin evaluacion propia.
- El recuento de parametros del Hub no esta verificado; no debe usarse para inferir tamano de pesos ni VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MoAusaf/Inkling-2-Distill-Qwen3.5-2B-v2-GGUF
- Pesos complementarios (v2): https://huggingface.co/MoAusaf/Inkling-2-Distill-Qwen3.5-2B-v2
- Version posterior (v4): https://huggingface.co/MoAusaf/Inkling-2-Distill-Qwen3.5-2B-v4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Codigo y runtime C11: https://github.com/AusafMo/exp-edge-gpu-compute
- Dataset de trayectorias y logs de evaluacion: https://huggingface.co/datasets/MoAusaf/Inkling-2-Edge-Orchestrator-MultiTurn-v2
