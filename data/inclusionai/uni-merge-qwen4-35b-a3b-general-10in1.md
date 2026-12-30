# inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1

## Resumen

Uni-Merge-Qwen4-35B-A3B-General-10in1 es un punto de control multimodal publicado por inclusionAI (Ant Group) que fusiona diez especialistas de código abierto bajo licencia Apache-2.0, todos derivados de Qwen/Qwen4-35B-A3B, en un único modelo Sparse-MoE en `bfloat16`. La fusión se realiza con CalibFlow (Base-Anchored Sparse-MoE Hybrid Merging), una técnica de merging que ancla los pesos al modelo base y combina tres especialistas completos en BF16 con siete adaptadores PEFT LoRA o quirúrgicos, sin reentrenamiento y sin sobrecoste en inferencia.

El modelo está pensado para desarrolladores e investigadores que quieren un único checkpoint que cubra razonamiento matemático, generación de código, agentes y uso de herramientas, seguridad (SecEval, CTI-MCQ), comprensión de vídeo, escritura y capacidades de visión (pipeline `image-text-to-text`). El autor declara mejoras sobre el Qwen4-35B-A3B base en todos los benchmarks evaluados: SecEval de 60,60 a 78,00 (+17,40), C-Eval de 59,81 a 76,08 (+16,27) o HumanEval+ de 87,80 a 90,85 (+3,05).

Su relevancia inmediata radica en la combinación de pesos BF16 completos (repositorio de 218,1 GB) con builds GGUF oficiales cuantizados con `imatrix` (Q8_0, Q4_K_M y `mmproj-F16.gguf`), que permiten desplegar el modelo tanto en servidores con vLLM o TGI como en entornos locales con llama.cpp, Ollama o LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sparse-MoE multimodal (etiqueta `qwen4_moe`), fusion de 10 especialistas mediante CalibFlow; parametros exactos de capas no disponibles |
| Parametros totales | No disponible (el ID indica 35B y el sufijo A3B sugiere 3B activos, sin verificar) |
| Parametros activos | No disponible (sugerido 3B por el sufijo A3B del ID, sin verificar) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (raiz del repo), GGUF `Q8_0` y `Q4_K_M` con `imatrix`, proyector multimodal `mmproj-F16.gguf` |
| Idiomas soportados | Ingles, chino, multilingue (segun model card; lista completa no disponible) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16) y GGUF (`gguf/`) |

## Arquitectura y entrenamiento

La arquitectura de base es un Sparse-MoE multimodal de la familia Qwen4 (`qwen4_moe`), con torre de vision para entrada de imagen y texto y capacidad declarada de comprension de video. Sobre ese base, inclusionAI aplica CalibFlow, un metodo de merging anclado al modelo base: los diez especialistas comparten el tronco Qwen/Qwen4-35B-A3B, por lo que la fusion se restringe a los deltas introducidos por cada especialista en lugar de promediar checkpoints completos. Los diez expertos son tres checkpoints completos en BF16 (Swift, ThinkingCap y Agent-Venus-35BA3B) y siete adaptadores PEFT LoRA o quirurgicos (StyleTune, Fable-5-Coder, pi-adapted, opencode-adapted-xhigh-preview, Pi-Hermes-Concise-LoRA, Claude-Opus-Reasoning-Distilled y temporal-s1). El proceso no requiere reentrenamiento ni altera el coste de inferencia respecto al modelo base.

Los dominios cubiertos por los expertos son matematicas y razonamiento general, SWE y "thinking" eficiente, GUI y computer-use, seguridad, escritura, codigo, agentes de codigo tipo harness (pi, opencode), razonamiento destilado y comprension temporal de video. La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO, por lo que esos datos se consideran no disponibles. La evaluacion publicada se realizo en BF16 con `max_tokens=8192` y thinking habilitado donde aplica; TVGBench-Halo se evaluo con `effort=low` y `max_tokens=4096`.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de pensamiento (etiquetas think) habilitable segun la evaluacion del autor.
- Razonamiento matematico: MATH-500 de 83,00 frente a 79,60 del base.
- Generacion de codigo: HumanEval+ 90,85 y LiveCodeBench 50,86, con experto especifico de coder (Fable-5-Coder) fusionado.
- Ingenieria de software y agentes de codigo: adaptadores para harness pi y opencode incluidos en la fusion.
- Tool calling y function calling: BFCL-v3 con AST Acc de 86,29 y BFCL-v3 Multi-Turn de 37,75.
- Capacidades de agente y computer-use: entrenamiento GUI procedente de Agent-Venus-35BA3B (ScreenSpot-Pro).
- Vision y multimodalidad: MMMU 77,78, MMBench-EN 92,00 y MMStar 80,13; pipeline `image-text-to-text`.
- Comprension de video: TVGBench-Halo (video OOD) 36,22.
- Seguridad y ciberseguridad: SecEval 78,00 y CTI-MCQ 74,40.
- Escritura controlada: StyleTune-100 (anti-slop) 99,78.
- Instrucciones y formato: IFEval 81,70.
- Multilingue: ingles, chino y otros idiomas (lista no disponible).
- Despliegue con proyector multimodal (`mmproj-F16.gguf`) para entornos GGUF.

## Casos de uso

- Asistente de programacion en CI/CD: el adaptador opencode-adapted-xhigh-preview y el experto coder permiten generar y revisar parches con tool calling (BFCL-v3 de 86,29) en pipelines de integracion continua.
- Agente de computer-use y automatizacion de GUI: el componente Agent-Venus-35BA3B aporta capacidades de navegacion de pantalla y clics que sirven para RPA sobre aplicaciones de escritorio o web.
- Revision de seguridad de codigo y triaje de amenazas: SecEval 78,00 y CTI-MCQ 74,40 lo hacen adecuado para tareas de analisis de vulnerabilidades y clasificacion de inteligencia de amenazas.
- Tutoria y resolucion de matematicas: el experto Swift eleva MATH-500 a 83,00, util para asistentes de estudio con modo de razonamiento activado.
- Atencion al cliente multimodal con imagenes: el soporte `image-text-to-text` y MMMU 77,78 permiten responder consultas que incluyen capturas o fotos de productos.
- Analisis de video para vigilancia o revision de contenido: TVGBench-Halo de 36,22 cubre casos de deteccion de eventos en video fuera de distribucion.
- Generacion de contenido editorial con control de estilo: StyleTune-100 de 99,78 permite redaccion larga evitando el estilo "IA genérico".
- Despliegue local en portatil o estacion de trabajo: las builds GGUF Q4_K_M y Q8_0 con `mmproj-F16.gguf` permiten ejecutar el modelo en llama.cpp, Ollama o LM Studio sin GPU de datacenter.

## Benchmarks y rendimiento

| Benchmark | Base (Qwen4-35B-A3B) | Uni-Merge 10in1 | Delta |
|---|---:|---:|---:|
| C-Eval | 59,81 | 76,08 | +16,27 |
| IFEval | 76,34 | 81,70 | +5,36 |
| MMMU | 76,78 | 77,78 | +1,00 |
| MMBench-EN | 91,40 | 92,00 | +0,60 |
| MMStar | 79,60 | 80,13 | +0,53 |
| HaluEval | 75,33 | 75,50 | +0,17 |
| SecEval | 60,60 | 78,00 | +17,40 |
| CTI-MCQ | 63,00 | 74,40 | +11,40 |
| MATH-500 | 79,60 | 83,00 | +3,40 |
| HumanEval+ | 87,80 | 90,85 | +3,05 |
| LiveCodeBench | 48,00 | 50,86 | +2,86 |
| BFCL-v3 Multi-Turn (800 eps) | 35,13 | 37,75 | +2,63 |
| BFCL-v3 (AST Acc) | 84,27 | 86,29 | +2,02 |
| TVGBench-Halo (video OOD) | 34,63 | 36,22 | +1,59 |
| StyleTune-100 (anti-slop) | 99,34 | 99,78 | +0,44 |

Resumen agregado declarado por el autor: promedio de General-9 (6 benchmarks con mejora publicada) de 76,54 a 80,53 (+3,99) y promedio de 9 benchmarks especialistas de 65,82 a 70,79 (+4,98). Condiciones de evaluacion: BF16 con `max_tokens=8192` y thinking donde aplica; TVGBench-Halo a `effort=low, max_tokens=4096`; BFCL-v3 Multi-Turn promediado sobre cuatro suites (Base, MissFunc, MissParam, LongContext).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El repo pesa 218,1 GB (incluye BF16 mas GGUF Q8_0 y Q4_K_M). Con cuantizacion Q4_K_M el peso rondaria decenas de GB, pero el dato no esta confirmado en la informacion.
- GPU recomendadas: no disponibles. Por tamano de checkpoint BF16, un despliegue comodo requiere GPUs de datacenter tipo A100/H100 80 GB o multi-GPU; el sufijo A3B sugiere activaciones de ~3B que reducen el coste por token, sin verificar.
- Cabe en GPU de consumo: no confirmado; las builds GGUF Q4_K_M y Q8_0 estan orientadas a llama.cpp, Ollama y LM Studio, lo que suele habilitar ejecucion en GPU de consumo con suficiente VRAM, sin datos numericos del autor.
- Opciones de despliegue: transformers con safetensors BF16; llama.cpp, Ollama y LM Studio con GGUF (`gguf/`); vLLM y TGI no mencionados; el repo es `endpoints_compatible`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Uni-Merge-Qwen4-35B-A3B-General-10in1 | 35B totales / ~3B activos (ID, sin verificar) | No disponible | SecEval 78,00; C-Eval 76,08; HumanEval+ 90,85; MMMU 77,78 | Apache-2.0 | Hugging Face, GGUF oficiales |
| Qwen/Qwen4-35B-A3B (base) | 35B / ~3B activos (ID) | No disponible | SecEval 60,60; C-Eval 59,81; HumanEval+ 87,80; MMMU 76,78 | Apache-2.0 | Hugging Face |
| inclusionAI/Agent-Venus-35BA3B | 35B / ~3B activos (ID) | No disponible | Especialista el GUI y seguridad; integrado en la fusion | Apache-2.0 | Hugging Face |
| bottlecapai/ThinkingCap-Qwen4-35B-A3B | 35B / ~3B activos (ID) | No disponible | Especialista el SWE y thinking eficiente; integrado en la fusion | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks de un tercer modelo independiente de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion: HaluEval mejora solo +0,17 (75,50), por lo que la propension a generar contenido falso no se reduce significativamente frente al base.
- Sesgos: la model card no documenta analisis de sesgos; al estar entrenado principalmente en ingles y chino, puede degradar en otros idiomas.
- Contexto: la longitud de contexto no esta publicada, lo que impide garantizar fiabilidad en conversaciones o documentos largos.
- Agentes y multi-turno: BFCL-v3 Multi-Turn sigue en 37,75, un valor bajo que limita fiabilidad en cadenas largas de llamadas a herramientas.
- Video: TVGBench-Halo de 36,22 indica rendimiento debil en video fuera de distribucion.
- Licencia: Apache-2.0 en todos los componentes fusionados, lo que permite uso comercial con atribucion; conviene verificar terminos de cada especialista fuente en casos de redistribucion.
- Fusion de pesos: no hay validacion independiente de que las ganancias declaradas se mantengan en condiciones de cuantizacion GGUF Q4_K_M o Q8_0.
- Tamaño del repositorio: 218,1 GB requieren almacenamiento y ancho de banda considerables para descarga.
- El recuento de parametros no esta verificado por Hugging Face; no inferir VRAM o tamaño de pesos a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1
- GGUF oficiales: https://huggingface.co/inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1/tree/main/gguf
- Pagina del proyecto: https://www.inclusion-ai.org/Uni-merge/
- Repositorio del toolkit: https://github.com/inclusionAI/Uni-merge
- Paper: https://arxiv.org/abs/2612.38977
- PDF: https://arxiv.org/pdf/2612.38977
- Coleccion Uni-Merge: https://huggingface.co/collections/inclusionAI/uni-merge
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Especialista Agent-Venus-35BA3B: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- Especialista ThinkingCap: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Especialista StyleTune: https://huggingface.co/Gryphe/Qwen4-35B-A3B-StyleTune
- Contacto: yelan.lj@antgroup.com, yanhong.sjtu@gmail.com
