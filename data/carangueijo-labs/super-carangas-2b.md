# Carangueijo-Labs/Super-Carangas-2B

## Resumen

Super-Carangas-2B es un modelo de generacion de texto de 1.881.825.088 parametros (aproximadamente 1.88B) desarrollado por Carangueijo Labs, especializado en portugues de Brasil y con soporte de ingles. Se construye sobre Qwen/Qwen3.5-2B mediante un proceso en dos fases: destilacion de conocimiento con dos profesores (KL distillation con Qwen/Qwen3.8-27B y ULD cross-tokenizer con Muse-Glimmer-1.5, seguido de un merge lineal con el modelo base) y un ajuste posterior con GRPO (RLVR on-policy) de 40 pasos orientado a razonamiento conciso.

El objetivo principal del modelo es eliminar los bucles descontrolados de razonamiento (etiquetas think) tipicos de los modelos con modo thinking, manteniendo el rendimiento en respuestas directas. El ajuste RLVR se realizo exclusivamente sobre GSM8K-train con recompensas de exactitud verificable y concision en la longitud del razonamiento, y segun la model card generaliza zero-shot a examenes en portugues (BLUEX) y razonamiento general (MMLU-Pro).

Es relevante porque demuestra que un modelo de menos de 2B parametros puede alcanzar en modo thinking resultados comparables a modelos de 4B en tareas de razonamiento en portugues, con una arquitectura estandar compatible con GGUF, Ollama y MLX, y bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (qwen3_5_text, arquitectura Qwen3.5-2B) |
| Parametros totales | 1.881.825.088 (aproximadamente 1.88B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (via repo Super-Carangas-2B-GGUF), MLX 4-bit y 8-bit; BF16 en vLLM segun benchmarks |
| Idiomas soportados | Portugues (pt, pt-br) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo principal), GGUF, MLX |

## Arquitectura y entrenamiento

El modelo mantiene la arquitectura completa de Qwen/Qwen3.5-2B sin modificaciones estructurales, lo que garantiza compatibilidad total con GGUF, Ollama y MLX. El entrenamiento se divide en dos etapas. La primera, Dual-Teacher Distillation (Carangas-2B), combina destilacion KL con el mismo tokenizador desde Qwen/Qwen3.8-27B, destilacion ULD cross-tokenizer desde Muse-Glimmer-1.5 y un merge lineal con Qwen/Qwen3.5-2B. La segunda, Concise-Thinking GRPO, aplica 40 pasos de RLVR on-policy exclusivamente sobre GSM8K-train, con recompensa de exactitud verificable y una penalizacion de concision sobre la longitud de las etiquetas think, seleccionando el checkpoint del paso 40 antes de que aparezca deriva KL.

La innovacion tecnica destacable es el uso de RLVR con recompensa de concision para corregir el problema de truncamiento por bucles de razonamiento: segun la model card, las truncaciones en GSM8K-PT se reducen 19 veces (de 938/1.295 a 49/1.295) y la precision sube a 72.82%. El modelo expone un modo thinking conmutable (enable_thinking=True/False en el chat template), sin regresion en el modo directo (Track A).

## Capacidades

- Generacion de texto conversacional en portugues de Brasil e ingles.
- Razonamiento multi-paso con modo thinking conmutable (etiquetas think) y modo directo sin razonamiento explicito.
- Resolucion de problemas matematicos (GSM8K-EN y GSM8K-PT) y razonamiento de examenes en portugues (BLUEX, ENEM, OAB).
- Generacion de codigo (HumanEval+, MBPP+).
- Seguimiento de instrucciones (IFEval-EN, IFEval-PT).
- Razonamiento general (MMLU-Pro).
- No se documenta soporte de tool calling ni function calling en la informacion disponible.
- No se documenta soporte de agentes, vision, audio ni multimodalidad.
- Capacidades multilingues limitadas a portugues (pt-br) e ingles.

## Casos de uso

- Atencion al cliente en portugues de Brasil: el modelo gestiona conversaciones multi-turno en pt-br con un modo directo (thinking=OFF) que evita latencia de razonamiento, adecuado para respuestas rapidas en produccion.
- Tutoria y resolucion de examenes brasileiros: con thinking=ON alcanza 67.00% en BLUEX y 45.61% en OAB en modo directo, lo que lo hace util para asistencia en preparacion de pruebas como ENEM o examenes de la OAB.
- Generacion de codigo asistida: obtiene 55.82% en MBPP+ y 50.00% en HumanEval+ en modo thinking, util para autocompletado y generacion de funciones en entornos de desarrollo con soporte de portugues.
- Razonamiento matematico en portugues: 72.82% en GSM8K-PT con thinking=ON y 69.65% en modo directo, adecuado para asistentes educativos de matematicas en portugues.
- Despliegue en local y edge: al ser un modelo de 1.88B con versiones GGUF, MLX 4-bit y 8-bit, puede ejecutarse en portatiles, Apple Silicon y CPUs para prototipado o aplicaciones offline.
- Evaluacion y benchmarking de tecnicas RLVR: el modelo sirve como referencia reproducible para investigar recompensas de concision en razonamiento y su generalizacion zero-shot a dominios no vistos durante el RL.
- Clasificacion y generacion de contenido en portugues: para tareas de generacion de texto y seguimiento de instrucciones (IFEval-PT 53.00%) en pipelines de contenido en pt-br.

## Benchmarks y rendimiento

Track B — modo razonamiento (thinking=ON, vLLM BF16, 4096 tokens maximos):

| Modelo | BLUEX (trunc) | MMLU-Pro (trunc) | GSM8K-PT (trunc) | MBPP+ | HumanEval+ |
|---|---:|---:|---:|---:|---:|
| Qwen3.5-2B | 25.96% (740) | 27.85% (1637) | 63.24% (855) | 43.12% | 49.39% |
| Carangas-2B (v1, pre-RLVR) | 28.06% (760) | 29.70% (1574) | 71.35% (938) | 54.23% | 54.27% |
| Super-Carangas-2B (Concise-RLVR) | 67.00% (122) | 45.45% (1018) | 72.82% (49) | 55.82% | 50.00% |
| LFM3-1.7B-BR (referencia) | 64.77% (281) | 51.75% (798) | 87.95% (75) | 71.16% | 74.39% |
| Super-Carangas-4B (referencia 4B) | 65.14% (316) | 45.80% (1199) | 82.63% (700) | 60.85% | 66.46% |

Track A — modo directo (thinking=OFF, vLLM BF16, greedy):

| ENEM | BLUEX | OAB | IFEval-EN | IFEval-PT | HE+ | MBPP+ | GSM8K-EN | GSM8K-PT | MMLU-Pro | Avg 10 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 67.44% | 56.86% | 45.61% | 59.33% | 53.00% | 43.29% | 52.65% | 76.95% | 69.65% | 34.90% | 55.97% |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 3.8 GB de pesos mas overhead de activaciones y KV cache; el tamano del repo es de 3.8 GB.
- En cuantizacion de 4 bits (MLX 4-bit o GGUF Q4) se estima alrededor de 1.2-1.5 GB de pesos, apto para GPUs consumer de 8 GB o menos.
- GPU recomendadas: A100 o H100 para evaluacion con vLLM BF16 (configuracion usada en los benchmarks); RTX 4090 o similar para inferencia en BF16 o cuantizado.
- Cabe en GPU consumer: si, en tarjetas de 8 GB o superiores con cuantizacion de 4 bits; en BF16 requiere al menos 6-8 GB.
- Opciones de despliegue: vLLM (BF16, usado en benchmarks), llama.cpp, Ollama y LM Studio via GGUF, y MLX en Apple Silicon (4-bit y 8-bit).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BLUEX (thinking=ON) | MMLU-Pro (thinking=ON) | Licencia |
|---|---|---|---|---|---|
| Super-Carangas-2B | 1.88B | No disponible | 67.00% | 45.45% | Apache-2.0 |
| Qwen3.5-2B (base) | 2B | No disponible | 25.96% | 27.85% | Apache-2.0 |
| LFM3-1.7B-BR | 1.7B | No disponible | 64.77% | 51.75% | No disponible |
| Super-Carangas-4B | 4B (aprox.) | No disponible | 65.14% | 45.80% | Apache-2.0 |

Super-Carangas-2B supera a su base Qwen3.5-2B en todas las metricas de razonamiento mostradas, iguala a Super-Carangas-4B en BLUEX con la mitad de parametros y queda por debajo de LFM3-1.7B-BR en MMLU-Pro, GSM8K-PT, MBPP+ y HumanEval+.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al estar orientado a portugues de Brasil, el comportamiento en otras variantes del portugues o en ingles puede ser desigual.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad ni de tasas de alucinacion; el modelo puede generar contenido incorrecto en dominios no cubiertos por el entrenamiento.
- Limitaciones de contexto: la longitud de contexto no esta documentada; los benchmarks usan 4096 tokens maximos de generacion, pero no se especifica la ventana de entrada.
- Limitaciones de idioma: solo se declaran portugues (pt-br) e ingles; no hay soporte documentado de castellano ni de otros idiomas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion y aviso de licencia; no impone restricciones de uso adicionales conocidas.
- Caveats para produccion: el modelo es muy reciente (creado el 2026-12-23) y tiene 0 descargas y 0 likes en el Hub, sin validacion externa; el RLVR se entreno solo sobre GSM8K-train, por lo que la generalizacion a otros dominios debe validarse en el caso de uso concreto; el modo thinking incrementa la longitud de generacion y la latencia frente al modo directo.
- No se documenta soporte de tool calling, function calling ni uso como agente; si se requiere, debe verificarse experimentalmente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Carangueijo-Labs/Super-Carangas-2B
- GGUF: https://huggingface.co/Carangueijo-Labs/Super-Carangas-2B-GGUF
- MLX 4-bit: https://huggingface.co/Carangueijo-Labs/Super-Carangas-2B-MLX-4bit
- MLX 8-bit: https://huggingface.co/Carangueijo-Labs/Super-Carangas-2B-MLX-8bit
- Space del proyecto con benchmarks: https://huggingface.co/spaces/Carangueijo-Labs/Carangas
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
