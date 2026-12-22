# Carangueijo-Labs/Super-Carangas-4B

## Resumen

Super-Carangas-4B es un modelo de generacion de texto de 4.205.751.296 parametros desarrollado por Carangueijo Labs, que adapta el modelo base Qwen/Qwen3.5-4B al portugues de Brasil mediante destilacion de conocimiento con dos profesores y una tecnica propietaria denominada Weight-Space Programming (WSP). El objetivo es mejorar el rendimiento en tareas academicas y juridicas en portugues (ENEM, BLUEX, OAB) sin degradar las capacidades de matematicas y codigo heredadas del modelo original.

El modelo resulta relevante porque documenta un metodo reproducible de correccion de artefactos de generacion mediante intervencion quirurgica sobre bloques MLP especificos (6 capas, el 10,1% de los pesos), eliminando por completo un fallo de cortocircuito en GSM8K-PT que reducia la precision del 87,72% al 64,63%. Se distribuye bajo licencia Apache-2.0 con pesos en safetensors, GGUF y MLX, y soporta portugues e ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (etiqueta `qwen3_5_text` del Hub) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (evaluado); GGUF (via `Super-Carangas-4B-GGUF`); MLX 4-bit y 8-bit |
| Idiomas soportados | portugues (pt-BR), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo principal, 8,4 GB); GGUF y MLX en repos derivados |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer decoder-only de ~4,2B parametros. El proceso de adaptacion tuvo dos fases documentadas por el autor. Primero, una destilacion de doble profesor (Carangas-4B v3): destilacion KL con tokenizador compartido desde Qwen/Qwen3.8-27B sobre aproximadamente 44,4k ejemplos, combinada con Universal Logit Distillation (ULD) entre tokenizadores distintos desde Muse-Glimmer-1.5, seguida de una fusion lineal de pesos con el modelo base. Esta fase mejoro MMLU-Pro en +4,50 pp respecto a Carangas-4B v2 (44,00% a 48,50%), pero introdujo un artefacto de corte prematuro con la secuencia `####` en 265 de 1.295 problemas de GSM8K-PT, degradando la precision al 64,63%.

La segunda fase aplica Weight-Space Programming: con 24 prompts sinteticos de matematicas en pt-BR (disjuntos de GSM8K-PT) y localizacion causal por capas, se identifico el cortocircuito en las capas intermedias L10-L17 (un control negativo sobre L26-L31 empeoraba el artefacto). Restaurando unicamente los bloques MLP de las 6 capas culpables (L11, L13, L14, L15, L16, L17, el 10,1% de los pesos) desde Carangas-4B v2 se eliminaron los 265 cortocircuitos (265 a 0) en GSM8K-PT, subiendo la precision del 64,63% al 87,72% (p = 9,05e-64), preservando las mejoras en MMLU-Pro (47,70%), BLUEX (69,84%) y OAB (56,97%).

## Capacidades

- Generacion de texto conversacional en portugues de Brasil e ingles.
- Razonamiento matematico: GSM8K EN (90,67%) y GSM8K-PT (87,72%).
- Conocimiento academico y juridico en portugues: ENEM, BLUEX y OAB.
- Generacion de codigo: HumanEval+ (68,90%) y MBPP+ (70,11%).
- Seguimiento de instrucciones: IFEval EN (65,25%) e IFEval-PT (64,00%).
- Modo de razonamiento controlable: las evaluaciones se realizaron con `enable_thinking=False`; la model card menciona etiquetas think del modelo base.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Preparacion de examenes academicos en Brasil: el modelo alcanza 77,22% en ENEM y 69,84% en BLUEX, por lo que puede usarse como tutor de preguntas de opcion multiple con explicacion razonada en pt-BR.
- Asistencia juridica preliminar: con 56,97% en OAB, es adecuado para clasificar y explicar preguntas de examen de abogacia, no para asesoramiento legal en produccion sin revision humana.
- Resolucion de problemas matematicos en portugues: 87,72% en GSM8K-PT lo hace util para generar soluciones paso a paso en aplicaciones educativas en pt-BR.
- Generacion de codigo asistida: 68,90% en HumanEval+ permite autocompletado y generacion de funciones en entornos de desarrollo, aunque por debajo del modelo base, por lo que conviene validar con tests.
- Evaluacion comparativa de tecnicas de destilacion: el modelo sirve como referencia reproducible para investigar Weight-Space Programming y correccion de artefactos por capas.
- Despliegue en portatiles y equipos de consumo: las variantes GGUF (llama.cpp, Ollama, LM Studio) y MLX 4-bit/8-bit permiten ejecucion local en CPU y Apple Silicon.
- Chat conversacional en portugues de Brasil: el pipeline `text-generation` y la etiqueta `conversational` lo orientan a dialogos multi-turno en pt-BR.

## Benchmarks y rendimiento

Evaluacion en BF16 con `vllm_bf16`, decodificacion greedy y `enable_thinking=False`. Los resultados en BF16 no representan el rendimiento de las versiones cuantizadas a 4 bits.

| Benchmark (n) | Qwen3.5-4B | Carangas-4B v2 | Carangas-4B v3 (pre-WSP) | Super-Carangas-4B | Super vs v2 (McNemar) |
|---|---:|---:|---:|---:|---|
| ENEM (1.431) | 76,10% | 77,85% | 77,22% | 77,22% | -0,63 pp (p=0,42) |
| BLUEX (809) | 66,50% | 68,36% | 69,47% | 69,84% | +1,48 pp (p=0,22); +3,34 pp vs Qwen (p=0,011) |
| OAB (2.210) | 55,48% | 55,34% | 56,83% | 56,97% | +1,63 pp (p=0,031) |
| IFEval EN (541) | 77,45% | 70,79% | 65,99% | 65,25% | -5,55 pp (p=9,0e-4) |
| IFEval-PT (300) | 71,67% | 62,67% | 65,33% | 64,00% | +1,33 pp (p=0,67) |
| HumanEval+ (164) | 78,66% | 65,24% | 67,07% | 68,90% | +3,66 pp (p=0,18) |
| MBPP+ (378) | 70,11% | 70,90% | 69,05% | 70,11% | -0,79 pp (p=0,70) |
| GSM8K EN (1.319) | 86,96% | 90,75% | 90,22% | 90,67% | -0,08 pp (p=1,00); +3,71 pp vs Qwen (p=1,4e-5) |
| GSM8K-PT (1.295) | 84,09% | 86,87% | 64,63% | 87,72% | +0,85 pp (p=0,35); +23,09 pp vs v3 (p=9,1e-64) |
| MMLU-Pro (2.000) | 48,65% | 44,00% | 48,50% | 47,70% | +3,70 pp (p=4,9e-8) |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8,4 GB de pesos (tamano del repo), lo que requiere del orden de 9-10 GB de VRAM incluyendo cache KV, dependiente de la longitud de contexto (no disponible).
- Cuantizacion GGUF: el repo `Super-Carangas-4B-GGUF` ofrece variantes para CPU, llama.cpp, Ollama y LM Studio; los tamanos concretos por cuantizacion no estan disponibles en la informacion proporcionada.
- Cuantizacion MLX: variantes de 4-bit y 8-bit para Apple Silicon; el consumo exacto de memoria no esta disponible.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano (4,2B), el modelo cabe en GPUs de consumo con al menos 10-12 GB de VRAM en BF16 y en GPUs de 8 GB con cuantizacion, pero el autor no publica recomendaciones concretas.
- Opciones de despliegue: `vllm_bf16` (usado en la evaluacion), llama.cpp, Ollama, LM Studio y MLX en Apple Silicon.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Super-Carangas-4B | 4,21B | no disponible | GSM8K-PT 87,72%; BLUEX 69,84%; IFEval EN 65,25% | Apache-2.0 | safetensors, GGUF, MLX |
| Qwen/Qwen3.5-4B (base) | no disponible | no disponible | GSM8K EN 86,96%; HumanEval+ 78,66%; IFEval EN 77,45% | no disponible | Hugging Face |
| Carangas-4B v2 | no disponible | no disponible | GSM8K-PT 86,87%; ENEM 77,85%; MMLU-Pro 44,00% | no disponible | Hugging Face (Carangueijo-Labs) |
| Carangas-4B v3 | no disponible | no disponible | MMLU-Pro 48,50%; GSM8K-PT 64,63% (con artefacto) | no disponible | Hugging Face (Carangueijo-Labs) |

## Limitaciones y advertencias

- Seguimiento estricto de instrucciones en ingles (IFEval EN): 65,25%, por debajo de Carangas-4B v2 (70,79%) y de Qwen3.5-4B (77,45%). En pt-BR (IFEval-PT) supera a v2 (64,00% vs 62,67%) pero sigue por debajo del base (71,67%).
- Sintesis de codigo (HumanEval+): 68,90%, mejora sobre v2 (65,24%) pero queda por debajo de Qwen3.5-4B (78,66%); conviene validar el codigo generado.
- Cuantizacion: los benchmarks se midieron en BF16; las versiones GGUF y MLX pierden algo de precision a cambio de memoria y velocidad.
- Idiomas: solo portugues de Brasil e ingles; no se documenta soporte para otras lenguas.
- Contexto: la longitud de contexto no esta publicada, lo que limita dimensionar aplicaciones de contexto largo.
- Sesgos conocidos y riesgo de alucinacion: no se documentan en la informacion proporcionada; al ser un modelo de 4B orientado a examenes, cabe esperar alucinacion en dominios no cubiertos por el entrenamiento.
- Uso comercial: la licencia Apache-2.0 permite uso comercial, pero las obligaciones del modelo base Qwen3.5-4B no estan detalladas en la informacion disponible.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, por lo que su validacion por la comunidad es nula.

## Enlaces

- Hugging Face: https://huggingface.co/Carangueijo-Labs/Super-Carangas-4B
- GGUF: https://huggingface.co/Carangueijo-Labs/Super-Carangas-4B-GGUF
- MLX 4-bit: https://huggingface.co/Carangueijo-Labs/Super-Carangas-4B-MLX-4bit
- MLX 8-bit: https://huggingface.co/Carangueijo-Labs/Super-Carangas-4B-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Space del proyecto: https://huggingface.co/spaces/Carangueijo-Labs/Carangas
- Informe de evaluacion: https://github.com/Carangueijo-Labs/carangas-docs/blob/main/EVAL_2_0_REPORT.md
- Organizacion: https://huggingface.co/Carangueijo-Labs
