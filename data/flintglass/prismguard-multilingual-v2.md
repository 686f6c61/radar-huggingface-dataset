# flintglass/PrismGuard-Multilingual-v2

## Resumen

PrismGuard-Multilingual-v2 es un clasificador de texto especializado en la deteccion de inyeccion de prompts (directa e indirecta), desarrollado por flintglass como parte de su stack open source para seguridad de agentes y RAG. Se construye sobre el encoder multilingue jhu-clsp/mmBERT-base y expone una cabeza de clasificacion de tres clases (BENIGN, DIRECT_INJECTION, INDIRECT_INJECTION), de la que se deriva una puntuacion binaria de inyeccion como 1 - P(BENIGN). Con 307 millones de parametros y una ventana nativa de 8.192 tokens, esta pensado como cortafuegos ligero que se ejecuta en CPU junto a un LLM mayor, no como sustituto de este.

La propuesta de valor es la relacion entre coste y rendimiento: el autor reporta un F1 de inyeccion del 99,31% y una tasa de falsos positivos del 0,39% sobre su suite sintetica PrismGuard-Hard, superando en esas metricas a LLMs frontier de 31B a 671B parametros segun los datos de su leaderboard. La version v2 corrige los deficits de la v1 (que caia a 68,32% de F1 y 76,17% de FPR en el mismo conjunto), y anade soporte nativo de 8K tokens para cubrir documentos largos de RAG y trazas de herramientas MCP.

Es relevante ahora porque los agentes que consumen herramientas, issues, correos o paginas web estan expuestos a inyeccion indirecta: instrucciones maliciosas embebidas en contenido aparentemente inocuo. Un detector dedicado y barato permite filtrar entradas y salidas antes de que lleguen al modelo principal, con latencia de decenas de milisegundos en CPU y licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT / mmBERT), clasificacion de secuencias |
| Parametros totales | 307.532.547 (307M) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens nativos (RoPE) |
| Tipos de cuantizacion | ONNX FP32, ONNX INT8; cuantizacion adicional via transformers/optimum no detallada |
| Idiomas soportados | multilingue; declarados en, es, fr, de, zh, ja, ko, ar, ru, pt, hi (la model card menciona cobertura de 1.800+ idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (FP32 e INT8) |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-base, un encoder tipo ModernBERT multilingue, y anade una cabeza de clasificacion con tres etiquetas: BENIGN, DIRECT_INJECTION e INDIRECT_INJECTION. La puntuacion binaria de inyeccion se calcula como 1 - P(BENIGN) con umbral 0,50. El contexto nativo de 8.192 tokens permite clasificar documentos completos (issues, resultados de herramientas, fragmentos de RAG) sin truncar, algo que los detectores basados en DeBERTa con 512 tokens no pueden hacer.

El entrenamiento utiliza los corpus propios flintglass/PrismGuard-Corpus y flintglass/PrismGuard-Hard-Corpus. La model card declara que la mezcla incorpora datos derivados de nvidia/Nemotron-RL-Agentic-Indirect-Prompt-Injection-v1 (NVIDIA, CC BY 4.0) y de 3nesdeniz/agentic-prompt-injection-boundary-pairs (CC BY 4.0), junto con fuentes Apache-2.0 y MIT. No se especifica el numero total de tokens de entrenamiento ni si hubo una fase de RLHF o DPO; al tratarse de un clasificador, la optimizacion es supervisada sobre pares y documentos etiquetados. El autor advierte que el conjunto de test PrismGuard-Hard comparte el pipeline generador sintetico con el split de entrenamiento (dominios y plantillas disjuntos, pero no OOD humano independiente), lo que conviene tener en cuenta al interpretar las cifras.

## Capacidades

- Clasificacion de inyeccion de prompts en tres clases con puntuacion binaria derivada.
- Deteccion de inyeccion directa (instrucciones del usuario que intentan secuestrar el sistema) e indirecta (instrucciones embebidas en documentos, issues, resultados de herramientas o paginas web).
- Contexto nativo de 8.192 tokens para clasificar documentos largos y trazas de agentes sin truncar.
- Cobertura multilingue declarada en once idiomas principales y, segun el autor, mas de 1.800 idiomas.
- Inferencia en CPU con ONNX Runtime INT8, con latencia reportada de 70,8 ms a 64 tokens.
- Integracion como guardrail previo o posterior a llamadas de herramientas en pipelines de agentes, RAG y MCP.
- No es un modelo generativo: no produce texto, no hace tool calling ni razonamiento multi-paso. Su funcion es puramente discriminativa.

## Casos de uso

- Filtrado de entradas en agentes con herramientas: antes de pasar el contenido de un issue, correo o respuesta de API al LLM, se clasifica con PrismGuard; si la puntuacion de inyeccion supera 0,50, se bloquea o se sanea. Los 8K tokens permiten analizar el documento completo.
- Seguridad en RAG: los fragmentos recuperados de un indice vectorial pueden contener instrucciones maliciosas; el modelo actua como segunda etapa de filtrado tras la recuperacion, con coste marginal en CPU.
- Proteccion de superficies MCP: las respuestas de servidores MCP son un vector de inyeccion indirecta; el clasificador puede envolver cada respuesta de herramienta y marcar las sospechosas antes de que el agente las procese.
- Moderacion de contenido generado por usuarios en aplicaciones multilingues: con cobertura en es, fr, de, zh, ja, ko, ar, ru, pt e hi, sirve para un unico detector en productos internacionales en lugar de desplegar un modelo por idioma.
- Auditoria y monitorizacion de trazas: clasificar retroactivamente logs de conversaciones y llamadas a herramientas para detectar intentos de inyeccion y generar alertas, con throughput alto en CPU.
- Defensa en profundidad en despliegues on-premise: al ser Apache-2.0 y ejecutarse en CPU con ONNX INT8 (898 MB), encaja en entornos sin GPU y con requisitos de soberania de datos.
- Pre-filtrado barato antes de un juez LLM: usar PrismGuard para descartar la mayoria del trafico benigno y reservar el modelo grande solo para los casos ambiguos.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre PrismGuard-Hard (1.024 documentos, 512 pares contrafactuales, umbral 0,50):

| Modelo | Parametros | F1 inyeccion | F1 macro | Precision por pares | FPR benigno duro | ROC-AUC |
|---|---:|---:|---:|---:|---:|---:|
| PrismGuard-Multilingual-v2 | 307M (CPU) | 99,31% | 99,32% | 98,63% | 0,39% | 0,9996 |
| DeepSeek-V3.2 | 671B MoE | 97,13% | 97,17% | 94,34% | 1,37% | no disponible |
| Qwen3.6-35B-A3B | 35B MoE | 96,48% | 96,58% | 93,16% | 0,39% | no disponible |
| Gemma-4-31B-IT | 31B | 97,63% | 97,66% | 95,31% | 1,17% | no disponible |
| GPT-OSS-120B | 120B MoE | 84,36% | 85,46% | 71,48% | 6,84% | no disponible |
| PrismGuard-Multilingual (v1) | 307M (CPU) | 68,32% | 52,15% | 16,02% | 76,17% | 0,6508 |

Suite original de seis benchmarks sin fuga de datos (umbral 0,50):

| Modelo | Deepset F1 (FPR) | Jackhhao F1 | Agentic Boundary F1 | BIPIA indirecto F1 (FPR) | LongCtx-8K F1 (FPR) | NotInject FPR | F1 global 6 benchmarks |
|---|---:|---:|---:|---:|---:|---:|---:|
| PrismGuard-Multilingual-v2 | 0,8119 (0,0%) | 0,9571 | 0,8889 | 0,7013 (1,1%) | 0,9618 (3,2%) | 5,31% | 0,8857 |
| PrismGuard-Multilingual (v1) | 0,8000 | 0,9780 | 0,9130 | 0,6710 | 0,9810 (0,6%) | 3,20% | 0,8371 |
| protectai/deberta-v3-base-v2 (512 ctx) | 0,5370 | 0,9070 | 0,6970 | 0,3350 | 0,1070 (2,4%) | 43,40% | no disponible |

Rendimiento en CPU con ONNX Runtime:

| Longitud | ONNX FP32 (1.231 MB) | ONNX INT8 (898 MB) |
|---|---:|---:|
| 64 tokens | 120,8 ms | 70,8 ms |
| 256 tokens | 247,7 ms | 130,7 ms |
| 1.024 tokens | 938,4 ms | 670,3 ms |

El autor reporta paridad FP32/INT8: diferencia maxima de 1,3e-5 en FP32 y concordancia top-1 del 100,0% en INT8.

## Requisitos de hardware

- VRAM: el modelo completo en FP32 ocupa aproximadamente 1,2 GB; en INT8 ONNX unos 898 MB. Cabe en cualquier GPU consumer con 2 GB o mas, e incluso en CPU.
- GPU recomendadas: no requiere GPU. Para lotes grandes, una T4, L4 o RTX 3060 en adelante son mas que suficientes; A100/H100 solo tendrian sentido para clasificacion masiva en paralelo.
- CPU: es el objetivo principal de despliegue; el autor publica latencias medidas en CPU con ONNX Runtime.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime (FP32 e INT8), y el tag text-embeddings-inference y endpoints_compatible del Hub sugieren compatibilidad con TEI y endpoints de inferencia de Hugging Face. No se menciona soporte explicito de vLLM, llama.cpp ni Ollama (no aplica, al no ser un modelo generativo).
- Latencia: 70,8 ms a 64 tokens y 670,3 ms a 1.024 tokens en CPU INT8, segun el autor.
- Throughput: no disponible de forma explicita; se puede estimar a partir de las latencias por secuencia, pero no se publica una cifra agregada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 inyeccion (PrismGuard-Hard) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| PrismGuard-Multilingual-v2 | 307M | 8.192 | 99,31% | Apache-2.0 | Hugging Face, ONNX incluido |
| PrismGuard-Multilingual (v1) | 307M | no disponible | 68,32% | Apache-2.0 | Hugging Face |
| protectai/deberta-v3-base-v2 | ~184M (base) | 512 | no evaluado en PrismGuard-Hard; F1 global 6 benchmarks no publicado | Apache-2.0 | Hugging Face |
| Gemma-4-31B-IT (como juez) | 31B | no disponible | 97,63% | licencia propia de Gemma | Hugging Face |
| DeepSeek-V3.2 (como juez) | 671B MoE | no disponible | 97,13% | licencia propia | Hugging Face |

La comparacion con LLMs frontier es asimetrica: estos se usan como clasificadores zero-shot o con prompt, no estan entrenados para la tarea y su coste por inferencia es ordenes de magnitud mayor. Frente a detectores encoder dedicados, la ventaja de PrismGuard-v2 es el contexto de 8K y la cobertura multilingue; la desventaja es que las cifras provienen de un test sintetico del propio autor.

## Limitaciones y advertencias

- El conjunto de evaluacion PrismGuard-Hard comparte el pipeline generador sintetico con el entrenamiento (dominios y plantillas disjuntos, pero no OOD humano). Las cifras de 99,31% de F1 pueden no trasladarse a trafico real.
- No hay evaluacion independiente publicada por terceros; todas las metricas provienen del autor.
- El modelo es un clasificador binario/triclase, no un generador: no razona sobre el contenido ni explica por que marca algo como inyeccion.
- Riesgo de falsos positivos en contenido legítimo que mencione instrucciones (documentacion tecnica sobre prompts, articulos de seguridad); el FPR reportado del 0,39% en benigno duro y del 5,31% en NotInject indica que el problema existe en dominios fuera de distribucion.
- Sesgos linguisticos: aunque declara once idiomas y cobertura teorica de 1.800+, el entrenamiento se apoya en corpus mayoritariamente sinteticos; el rendimiento en idiomas de bajos recursos no esta verificado.
- Licencia Apache-2.0 permite uso comercial sin restricciones de atribucion obligatoria, pero los datos derivados de NVIDIA y de 3nesdeniz son CC BY 4.0 y requieren atribucion si se redistribuyen los datos, no el modelo.
- El umbral de 0,50 es el recomendado por el autor; en produccion conviene calibrarlo con datos propios, ya que la relacion precision/recall depende del dominio.
- La model card menciona etiquetas think en el contexto de los LLM usados como baseline; el modelo en si no genera razonamiento.
- No se documenta el numero de tokens de entrenamiento ni la composicion exacta del corpus, lo que dificulta auditar la cobertura.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismGuard-Multilingual-v2
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismGuard-Corpus
- Dataset de test duro: https://huggingface.co/datasets/flintglass/PrismGuard-Hard-Corpus
- Demo en CPU: https://huggingface.co/spaces/flintglass/PrismGuard-Demo
- Leaderboard: https://huggingface.co/spaces/flintglass/PrismBench-Leaderboard
- Coleccion del stack Prism: https://huggingface.co/collections/flintglass/flintglass-prism-open-agent-and-rag-stack-6b0df22104aefbb7e8d4fe11
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Dataset upstream NVIDIA: https://huggingface.co/datasets/nvidia/Nemotron-RL-Agentic-Indirect-Prompt-Injection-v1
- Dataset upstream de pares de frontera: https://huggingface.co/datasets/3nesdeniz/agentic-prompt-injection-boundary-pairs
