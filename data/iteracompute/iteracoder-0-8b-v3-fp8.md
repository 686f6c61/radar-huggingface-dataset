# IteraCompute/IteraCoder-0.8B-v3-FP8

## Resumen
IteraCoder-0.8B-v3-FP8 es la version cuantizada en FP8 (bloques de 128x128) del checkpoint IteraCoder-0.8B-v3, un modelo de 873 millones de parametros desarrollado por IteraCompute y afinado a partir de Qwen/Qwen3.5-0.8B. El modelo esta orientado a generacion de codigo, tool calling y conversacion multimodal (entrada imagen-texto), y su objetivo es reducir el gasto de tokens de razonamiento durante la generacion de codigo sin degradar el rendimiento en llamadas a funciones.

El modelo resulto relevante en su lanzamiento porque su checkpoint padre mejoro el rendimiento en EvalPlus HumanEval+ un +15.80 pp frente a Qwen3.5-0.8B, mientras reducia la longitud media del bloque de razonamiento etiquetas think en un 51.3% y aumentaba la tasa de cierre de las mismas del 20.7% al 67.7%. La version FP8 ocupa 1.16 GiB (un 28.4% menos que BF16) con 31.55 dB de SQNR medio en pesos, lo que facilita su despliegue en GPU de baja capacidad de memoria y en servicios con vLLM o SGLang.

El lanzamiento de esta variante se produjo el 30 de diciembre de 2026, con licencia Apache 2.0 y formato safetensors para transformers. Es una opcion para entornos de produccion que necesitan un modelo compacto, con capacidades de razonamiento acotadas y soporte de herramientas, sobre hardware sin capacidad para modelos de gama media.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal de la familia Qwen3.5 (`qwen3_5`), con Vision y MTP, segun tags y model card |
| Parametros totales | 873.438.784 (metadatos del Hub); modelo base de 0,8B |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 blockwise [128x128]; Vision y MTP en BF16 |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, transformers; compatible con vLLM y SGLang |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.5-0.8B, una arquitectura multimodal de tipo transformer (pipeline image-text-to-text) con modulos de Vision y MTP (multi-token prediction) segregados y mantenidos en BF16 durante la cuantizacion. La variante FP8 se cuantiza en bloques de 128x128 en pesos lineales, con un SQNR medio reportado de 31.55 dB y un tamano final de 1.16 GiB, un 28.4% inferior al checkpoint BF16.

Segun la model card, el pipeline de ajuste del modelo padre se denomina SFT + ORPO + KL-RLVR en tres etapas, con optimizacion orientada a reducir la longitud de la etiquetas think durante la generacion de codigo y herramienta. Los benchmarks oficiales se evaluaron con decodificacion greedy determinista (`do_sample=False`, `max_new_tokens=4096`) y `enable_thinking=True`. No se detallan datos como numero de tokens de entrenamiento, composicion del dataset ni deteccion de RLHF/DPO, por lo que dichos extremos son no disponibles.

## Capacidades
- Generacion de codigo de programacion: el checkpoint padre sube HumanEval+ del 11.60% al 27.40% y HumanEval del 12.80% al 29.30% frente a Qwen3.5-0.8B.
- Razonamiento con modo thinking: soporte de etiquetas think con cierre medido del 99.0% en BFCL v3 y reduccion del 40.2% en tokens medios de pensamiento.
- Tool calling y function calling: BFCL v3 (AST) con 70.24% global y mejoria en simple, multiple, parallel y parallel_multiple.
- Capacidades multimodales: pipeline image-text-to-text y modulos Vision en BF16, lo que sugiere soporte de entrada de imagenes; la model card no detalla tareas de vision concretas.
- Conversacion multirronda y uso en agentes: tags conversacional y tool-use, con cierre de etiquetas think mas consistente.
- Capacidades multilingues: no disponibles; no se enumeran idiomas en la informacion proporcionada.
- Compatibilidad de despliegue: pensado para vLLM y SGLang con cuantizacion FP8 en bloques.

## Casos de uso
- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con soporte de tool calling (70.24% en BFCL v3) para consultas, reservas o cambios de estado mediante funciones; no se dispone de contexto maximo reportado, por lo que el dimensionado de la ventana debe validarse en pruebas propias.
- Generacion de codigo en produccion: con HumanEval del 29.30% y cierre del bloque think del 67.7%, es adecuado para completado de funciones y tests en entornos de integracion CI/CD con restricciones de memoria, cuando el coste de tokens debe ser acotado.
- Agentes de automatizacion con herramientas: su combinacion de tool use (BFCL v3) y reduccion de tokens thinks lo hace util para agentes de varios pasos que invocan APIs internas y registran llamadas en formato AST.
- Analisis de documentos con capturas: el pipeline image-text-to-text permite pasar capturas de pantalla de errores o interfaces junto a texto para diagnosticar problemas y proponer parches.
- Asistentes locales en portatiles o equipos de borde: al ocupar 1.16 GiB en FP8, puede servir en GPU de 4-8 GB dedicadas a asistentes de codigo o edicion y resumen de repositorios pequenos.
- Automatizacion de soporte tecnico con lectura de imagen: combinar entrada de imagenes con llamadas a funciones para clasificar tickets e invocar flujos de escalado, manteniendo el consumo de tokens de razonamiento bajo control.
- Evaluacion de pipeline propio: su compatibilidad con vLLM y SGLang permite desplegarlo como baseline compacto en comparativas internas de modelos de codigo de menos de 1B.

## Benchmarks y rendimiento
Resultados reportados por la model card para el checkpoint padre IteraCompute/IteraCoder-0.8B-v3 (BF16), con decodificacion greedy determinista, 4096 tokens, `vllm_half` en Tesla T4 y `enable_thinking=True`:

| Benchmark | Tareas | Qwen/Qwen3.5-0.8B (base) | IteraCoder-0.8B-v3 | Delta | Media tokens think (Base -> Cand) | Cierre etiquetas think |
|---|---:|---:|---:|---:|---:|---:|
| EvalPlus HumanEval+ | 164 | 11.60% | 27.40% | +15.80 pp | 3393.7 -> 1652.5 (-51.3%) | 20.7% -> 67.7% |
| BFCL v3 (Tool-Use AST) | 1240 | 70.40% | 70.24% | -0.16 pp | 238.3 -> 142.5 (-40.2%) | 98.2% -> 99.0% |

Detalle adicional reportado: EvalPlus HumanEval (164 tareas) del 12.80% al 29.30% (+16.50 pp). Desglose por split de BFCL v3 (base -> candidato): simple 79.0% -> 81.5%, multiple 79.5% -> 80.5%, parallel 67.5% -> 72.0%, parallel_multiple 64.0% -> 66.5%, irrelevance 56.2% -> 44.6%.

Nota: las metricas corresponden al padre en BF16; la variante FP8 no tiene benchmarks propios publicados en la informacion disponible, aunque el autor indica que la cuantizacion preserva 31.55 dB de SQNR.

## Requisitos de hardware
- VRAM estimada para inferencia: pesos en 1.16 GiB en FP8; con Vision/MTP en BF16 y margen de activaciones/contenedores, es razonable reservar entre 2 y 4 GB de VRAM.
- GPU recomendadas: el benchmark del padre se ejecuto con `vllm_half` en Tesla T4; la variante FP8 encaja en GPU de 4-8 GB (T4, L4, RTX 3060 8 GB, RTX 4060 8 GB) y en A100/H100 sin aprovechar su ancho de banda por tamano.
- Cabe en GPU de consumo: si, con las precauciones de que la cuantizacion FP8 requiere soporte nativo o emulacion en la GPU/backend, y de que el backend debe manejar bloques 128x128.
- Opciones de despliegue: vLLM (`vllm serve IteraCompute/IteraCoder-0.8B-v3-FP8 --dtype bfloat16 --gpu-memory-utilization 0.90`) y SGLang segun los tags del Hub. No se mencionan GGUF, llama.cpp ni Ollama para esta variante.
- Latencia y throughput estimados: no disponibles; la model card solo informa de una reduccion del 40.2-51.3% en tokens de pensamiento respecto a la base, sin cifras absolutas de tokens/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmark clave | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| IteraCoder-0.8B-v3-FP8 (este) | 873M | no disponible | HumanEval+ 27.40%; BFCL v3 70.24% (datos del padre BF16) | Apache 2.0 | pesos FP8 en HF, vLLM/SGLang |
| Qwen/Qwen3.5-0.8B (base) | ~0.8B | no disponible | HumanEval+ 11.60%; BFCL v3 70.40% | no disponible en la informacion | pesos en HF |
| IteraCoder-2B-v3 (IteraCompute) | ~2B | no disponible | no disponible en detalle; la model card indica "100% tight-budget tool-use" para su gama | no disponible | GGUF y pesos en HF |
| IteraCoder-4B-v4 (IteraCompute) | ~4B | no disponible | no disponible en detalle; GGUF 2.62 GiB orientado a GPU de 4 GB | no disponible | GGUF y pesos en HF |

La comparativa con modelos externos de tamano similar (por ejemplo, otros modelos de codigo de menos de 1B) no puede completarse con los datos proporcionados; sus resultados y especificaciones no estan en la informacion disponible.

## Limitaciones y advertencias
- Los benchmarks de codigo y herramientas corresponden al checkpoint BF16; la variante FP8 no tiene evaluacion publicada, por lo que puede haber degradacion no medida en tareas sensibles a precision.
- El split `irrelevance` de BFCL v3 empeora 11.7 pp (56.2% -> 44.6%), lo que indica mayor tendencia a invocar herramientas cuando no procede.
- La tasa de cierre de etiquetas think en HumanEval+ sigue en 67.7% (frente a 99.0% en BFCL v3); en generacion de codigo pueden quedar bloques de razonamiento sin cerrar y consumir presupuesto.
- Tamano de 0.8B: alta probabilidad de alucinacion en codigo extenso, APIs desconocidas y razonamiento algebraicamente complejo; conviene verificar salidas.
- Idiomas soportados y longitud de contexto no disponibles: no se puede asumir cobertura multilingue ni ventanas largas sin validacion.
- La cuantizacion FP8 blockwise exige backends con soporte de bloques 128x128; otros runners pueden requerir conversion o no funcionar.
- Licencia Apache 2.0 sin restricciones conocidas para uso comercial, pero el autor es un tercero independiente (IteraCompute) que no es el propietario de Qwen3.5; verificar futuros cambios en la cadena de base.
- El modelo se publico con 0 descargas y 0 likes en el momento del registro, sin terceros que lo hayan evaluado independientemente.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/IteraCompute/IteraCoder-0.8B-v3-FP8
- Modelo padre BF16: https://huggingface.co/IteraCompute/IteraCoder-0.8B-v3
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Plataforma IteraCompute: https://iteracompute.com/
- Catalogo de modelos: https://iteracompute.com/models/
- IteraBot: https://iteracompute.com/harness/
- Repositorio del pipeline de cuantizacion: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Repositorio del pipeline IteraCoder: https://github.com/IteraCompute/iteracoder-4b-adaptive
- Repositorio de skills y MCP: https://github.com/IteraCompute/agent-skills-mcp
