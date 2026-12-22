# Carangueijo-Labs/Carangas-2B

## Resumen

Carangas-2B es un modelo de lenguaje de 1.881.825.088 parámetros (aproximadamente 2B) desarrollado por Carangueijo Labs, un laboratorio brasileño, como adaptación al portugués de Brasil de Qwen/Qwen3.5-2B. Se distribuye bajo licencia Apache-2.0 y está orientado a generación de texto conversacional en portugués y en inglés.

El modelo se construye en dos fases: primero una destilación de doble profesor (Dual-Teacher Knowledge Distillation) que combina destilación KL con el mismo tokenizador desde Qwen/Qwen3.8-27B y destilación universal de logits entre tokenizadores distintos (ULD) desde Muse-Glimmer-1.5, fusionada linealmente con el modelo base (α = 0.50); después una programación quirúrgica del espacio de pesos (Weight-Space Programming) que injerta únicamente 4 capas (L7, L9, L10 y L11, el 9,31 % de los parámetros) desde Qwen/Qwen3.5-2B para corregir un cortocircuito prematuro detectado en problemas matemáticos en portugués.

Su relevancia actual radica en que demuestra una técnica de edición selectiva de pesos que recupera rendimiento en razonamiento matemático en portugués (GSM8K-PT pasa del 12,20 % al 68,65 %) sin reentrenar el modelo completo, manteniendo las ganancias en conocimiento brasileño (ENEM, BLUEX, OAB) y mejorando el seguimiento de instrucciones en portugués (IFEval-PT, del 47,67 % al 53,00 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (qwen3_5_text), modelo base Qwen/Qwen3.5-2B |
| Parametros totales | 1.881.825.088 (aproximadamente 2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (CPU, llama.cpp, Ollama, LM Studio); MLX 4-bit y 8-bit para Apple Silicon |
| Idiomas soportados | pt (portugués de Brasil), en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 3,8 GB); GGUF y MLX en repos derivados |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer de aproximadamente 2B parámetros con arquitectura qwen3_5_text. Sobre ese base se aplica una destilación de doble profesor: destilación KL con el mismo tokenizador desde Qwen/Qwen3.8-27B y destilación universal de logits entre tokenizadores distintos (ULD) desde Muse-Glimmer-1.5. El resultado de la destilación se fusiona linealmente (α = 0.50) con el modelo base Qwen/Qwen3.5-2B. Esta fase elevó ENEM al 67,71 %, OAB al 45,25 %, GSM8K EN al 76,27 % y MMLU-Pro al 34,80 %, pero introdujo un cortocircuito prematuro con la etiqueta `####` en 1.132 de 1.295 ítems de GSM8K-PT (rendimiento del 12,20 %).

La segunda fase, Weight-Space Programming (WSP), utiliza 24 prompts matemáticos sintéticos en PT-BR (disjuntos de GSM8K-PT) y localización causal por capas sobre las 24 capas del modelo, identificando el cortocircuito en L10, L9, L11 y L7. Se injertan únicamente esas 4 capas (9,31 % de los pesos) desde Qwen/Qwen3.5-2B. El resultado elimina por completo los cortocircuitos fuera de muestra en GSM8K-PT (de 1.132 a 0) y eleva el rendimiento del 12,20 % al 68,65 % (+4,94 pp sobre Qwen3.5-2B, p = 2,6e-4), preservando las ganancias en conocimiento brasileño y mejorando IFEval-PT del 47,67 % al 53,00 %.

## Capacidades

- Generación de texto conversacional en portugués de Brasil y en inglés.
- Razonamiento matemático en portugués e inglés, con mejoras notables en GSM8K-PT (68,65 %) y GSM8K EN (78,09 %).
- Conocimiento específico de Brasil: exámenes ENEM (67,23 %), BLUEX (57,11 %) y OAB (45,93 %).
- Conocimiento general multidisciplinar evaluado en MMLU-Pro (34,70 %).
- Generación de código: HumanEval+ 43,90 % y MBPP+ 55,03 %.
- Seguimiento de instrucciones: IFEval EN 56,75 % e IFEval-PT 53,00 %.
- Soporte de modo de razonamiento con etiquetas think, desactivado (`enable_thinking=False`) en la evaluación publicada.
- Capacidad de tool calling y function calling: no disponible en la información proporcionada.
- Capacidad de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Preparación de exámenes brasileños (ENEM, OAB, BLUEX): el modelo puede resolver preguntas de opción múltiple y explicar la respuesta en portugués de Brasil, con rendimiento superior al modelo base en ENEM (+2,03 pp) y OAB (+2,90 pp), lo que lo hace adecuado para tutores de estudio y bancos de preguntas.
- Asistencia matemática en portugués: tras la corrección WSP, el modelo resuelve problemas de aritmética de varios pasos en PT-BR (GSM8K-PT 68,65 %), útil en aplicaciones educativas y de refuerzo escolar en Brasil.
- Generación de código en portugués: con MBPP+ del 55,03 % (+5,82 pp sobre el base), puede emplearse para asistencia de programación en entornos de desarrollo hispanohablantes/brasileños, aunque con cautela por la caída en HumanEval+.
- Despliegue en local y en el borde: al ser un modelo de 2B con builds GGUF y MLX 4-bit/8-bit, puede ejecutarse en CPU con llama.cpp u Ollama y en Apple Silicon con MLX, lo que permite asistentes de texto en portugués sin GPU dedicada.
- Atención al cliente en portugués de Brasil: el modelo mantiene conversaciones en pt-BR con conocimiento local (ENEM, OAB, BLUEX), adecuado para chatbots de soporte en mercados brasileños.
- Clasificación y resumen de documentos en portugués: el modelo puede procesar texto en pt-BR e inglés, útil para pipelines de procesamiento de documentos en organizaciones brasileñas.
- Investigación sobre edición de pesos: el modelo sirve como caso de estudio reproducible de Weight-Space Programming y destilación de doble profesor, con informe de evaluación público.

## Benchmarks y rendimiento

Evaluación en BF16 con `vllm_bf16`, modo thinking desactivado y decodificación greedy. Los resultados en BF16 no representan el rendimiento de versiones cuantizadas a 4 bits.

| Benchmark (n) | Qwen3.5-2B | Carangas-2B-0079 (pre-WSP) | Carangas-2B (WSP 9,31 %) | LFM3-1.7B-BR | Tucano3-1.5B | Carangas-2B vs Qwen3.5-2B (McNemar) |
|---|---:|---:|---:|---:|---:|---|
| ENEM (1.431) | 65,20 % | 67,71 % | 67,23 % | 58,07 % | 62,82 % | +2,03 pp (p=0,017) |
| BLUEX (809) | 55,87 % | 56,86 % | 57,11 % | 49,07 % | 50,19 % | +1,24 pp (p=0,35) |
| OAB (2.210) | 43,03 % | 45,25 % | 45,93 % | 39,05 % | 40,23 % | +2,90 pp (p=1,8e-4) |
| IFEval EN (541) | 64,14 % | 56,19 % | 56,75 % | 81,52 % | 61,55 % | -7,39 pp (p=2,3e-4) |
| IFEval-PT (300) | 58,33 % | 47,67 % | 53,00 % | 69,00 % | 60,67 % | -5,33 pp (p=0,052) |
| HumanEval+ (164) | 50,61 % | 44,51 % | 43,90 % | 71,95 % | 28,05 % | -6,71 pp (p=0,071) |
| MBPP+ (378) | 49,21 % | 53,44 % | 55,03 % | 64,29 % | 44,18 % | +5,82 pp (p=4,6e-3) |
| MBPP+ no-13g (320) | 49,69 % | 54,06 % | 55,94 % | 65,00 % | 45,00 % | sin solapamiento de 13-gramas |
| GSM8K EN (1.319) | 71,34 % | 76,27 % | 78,09 % | 85,52 % | 20,17 % | +6,75 pp (p=6,2e-8) |
| GSM8K-PT (1.295) | 63,71 % | 12,20 % | 68,65 % | 78,38 % | 9,73 % | +4,94 pp (p=2,6e-4) |
| MMLU-Pro (2.000) | 31,25 % | 34,80 % | 34,70 % | 30,85 % | 24,80 % | +3,45 pp (p=3,3e-6) |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 3,8 GB solo para pesos, más overhead de activaciones y KV cache (el repo pesa 3,8 GB).
- VRAM estimada en cuantización 4-bit: no disponible de forma explícita, pero el repo GGUF y los builds MLX 4-bit/8-bit están pensados para reducir el consumo.
- GPU recomendadas: no disponible; por tamaño (2B), cabe en GPUs de consumo como RTX 4090, RTX 4080 o RTX 3090 en BF16, y en GPUs de gama media con cuantización.
- Cabe en GPU de consumo: sí, por el tamaño de 2B parámetros; los builds GGUF y MLX están orientados a CPU y Apple Silicon.
- Opciones de despliegue: vLLM (evaluación realizada con `vllm_bf16`), llama.cpp, Ollama, LM Studio (vía GGUF) y MLX en Apple Silicon (vía builds MLX 4-bit/8-bit).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Rendimiento destacado |
|---|---|---|---|---|
| Carangas-2B | 1.881.825.088 (aproximadamente 2B) | no disponible | Apache-2.0 | ENEM 67,23 %, OAB 45,93 %, GSM8K-PT 68,65 %, MMLU-Pro 34,70 % |
| Qwen/Qwen3.5-2B | aproximadamente 2B | no disponible | Apache-2.0 | ENEM 65,20 %, GSM8K EN 71,34 %, IFEval EN 64,14 %, HumanEval+ 50,61 % |
| LFM3-1.7B-BR | 1,7B | no disponible | no disponible | IFEval EN 81,52 %, HumanEval+ 71,95 %, GSM8K EN 85,52 %, ENEM 58,07 % |
| Tucano3-1.5B | 1,5B | no disponible | no disponible | ENEM 62,82 %, IFEval-PT 60,67 %, HumanEval+ 28,05 % |

Carangas-2B lidera frente a Qwen3.5-2B en conocimiento brasileño (ENEM, BLUEX, OAB), MMLU-Pro, MBPP+ y GSM8K, pero queda por debajo en IFEval EN, IFEval-PT (p=0,052) y HumanEval+. Frente a LFM3-1.7B-BR, Carangas-2B gana en exámenes brasileños (ENEM +9,16 pp, BLUEX +8,04 pp, OAB +6,88 pp) y MMLU-Pro (+3,85 pp), mientras LFM3-1.7B-BR lidera en IFEval, código y GSM8K. Frente a Tucano3-1.5B, Carangas-2B supera en ENEM, OAB, GSM8K EN y GSM8K-PT, pero queda por debajo en IFEval-PT y HumanEval+.

## Limitaciones y advertencias

- Seguimiento estricto de instrucciones: pierde 7,39 pp en IFEval EN respecto a Qwen/Qwen3.5-2B (p=2,3e-4) y queda ligeramente por debajo en IFEval-PT (p=0,052).
- Generación de código: HumanEval+ cae 6,71 pp respecto al base (p=0,071), aunque MBPP+ mejora 5,82 pp; el rendimiento en código es irregular.
- Cuantización: los benchmarks se midieron en BF16; las versiones GGUF y MLX 4-bit/8-bit sacrifican precisión a cambio de memoria y velocidad.
- Riesgo de alucinación: no se han publicado mediciones específicas de tasas de alucinación en la información disponible.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Cobertura de idiomas: solo portugués de Brasil e inglés; no hay soporte declarado para otros idiomas.
- Longitud de contexto: no disponible, lo que impide evaluar su idoneidad para tareas de contexto largo.
- Licencia Apache-2.0: permite uso comercial, modificación y redistribución con atribución; no se indican restricciones adicionales.
- Advertencia de producción: el cortocircuito con la etiqueta `####` detectado en la fase de destilación muestra la fragilidad de los modelos destilados en tareas matemáticas; conviene validar el comportamiento en dominios específicos antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Carangueijo-Labs/Carangas-2B
- GGUF (CPU, llama.cpp, Ollama, LM Studio): https://huggingface.co/Carangueijo-Labs/Carangas-2B-GGUF
- MLX 4-bit (Apple Silicon): https://huggingface.co/Carangueijo-Labs/Carangas-2B-MLX-4bit
- MLX 8-bit (Apple Silicon): https://huggingface.co/Carangueijo-Labs/Carangas-2B-MLX-8bit
- Space del proyecto y benchmarks: https://huggingface.co/spaces/Carangueijo-Labs/Carangas
- Informe de evaluación Eval 2.0: https://github.com/Carangueijo-Labs/carangas-docs/blob/main/EVAL_2_0_REPORT.md
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
