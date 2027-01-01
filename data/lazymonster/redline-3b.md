# lazymonster/redline-3b

## Resumen

Redline-3B es un asistente de escritura de pesos abiertos especializado en corrección de errores gramaticales (GEC) y edición mínima de texto, desarrollado por el usuario lazymonster. Se construye sobre el modelo base Qwen/Qwen2.5-3B-Instruct mediante dos adaptadores LoRA de rango 16 (alpha 32, aproximadamente 114 MB cada uno en Safetensors o 58 MB en GGUF F16) que se enrutan según el modo de edición solicitado: gramática, claridad, concisión y registro académico.

El modelo aplica ediciones quirúrgicas preservando la voz del autor, en lugar de reescribir el borrador con prosa genérica. Su relevancia reside en que el enrutado por adaptadores evita la interferencia destructiva observada al fusionar linealmente LoRA no alineados (la fusión 50/50 y 60/40 redujo el F0.5 en datos no vistos de 0,606 a 0,312), con un coste de memoria prácticamente nulo.

La ficha se basa en la model card publicada en Hugging Face; el modelo tiene 0 descargas y 0 likes en el momento de la consulta y el tamaño del repositorio es de 0,4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptadores LoRA y enrutado por modos |
| Parametros totales | Base Qwen2.5-3B-Instruct (3B) más dos adaptadores LoRA r=16, alpha=32 (~114 MB cada uno en Safetensors) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Safetensors (adaptadores), GGUF F16 (58 MB por adaptador) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (PEFT), GGUF |

## Arquitectura y entrenamiento

Redline-3B utiliza un esquema de enrutado multi-adaptador sobre un único modelo base Qwen/Qwen2.5-3B-Instruct. Se incluyen dos adaptadores LoRA: `adapters/grammar-academic` (receta `v3_human`), entrenado con revisiones 100 % humanas de `grammarly/coedit` (excluyendo la tarea `paraphrase`), ediciones de arXiv y Wikipedia de `wanyu/IteraTeR` y entre un 23 % y un 30 % de pares de identidad; y `adapters/clarity-conciseness` (receta `rlvr_v2`), entrenado con SFT sobre pares de edición mínima y una segunda etapa de GRPO con RLVR y reproducción explícita de SFT de identidad.

La innovación técnica principal es el enrutado entre adaptadores en lugar de la fusión lineal. Según las ablaciones del autor, la fusión lineal causó interferencia destructiva entre subespacios LoRA no alineados y redujo el F0.5 no visto de 0,606 a 0,312. El enrutado permite seleccionar el adaptador adecuado para cada modo (gramática, académico, claridad, concisión) sin interferencias y con un coste de memoria casi nulo.

## Capacidades

- Corrección de errores gramaticales, ortográficos, de puntuación y de colocación en inglés con edición mínima.
- Adaptación de registro académico formal sin clichés propios de texto generado por IA.
- Mejora de claridad (pronombres ambiguos, verbos enterrados, cláusulas enredadas).
- Reducción de verbosidad y redundancia.
- Preservación de identidad: deja intactas las frases que ya cumplen el estándar del modo solicitado (100 % en el benchmark no visto `heldout_v2`).
- Cuatro modos explícitos: `grammar`, `clarity`, `conciseness` y `academic`.
- Soporte de inferencia en PyTorch + PEFT mediante carga de adaptadores y `set_adapter`.
- Soporte de ejecución autohospedada en CPU mediante llama.cpp con pesos GGUF.
- No dispone de capacidades de visión, audio, tool calling ni razonamiento multi-paso documentadas.

## Casos de uso

- Corrección gramatical en revisión editorial: aplicar el modo `grammar` a manuscritos o artículos para corregir errores objetivos sin alterar el estilo del autor, gracias a la alta preservación de identidad (100 % en frases ya correctas).
- Asistencia a la escritura en investigación: usar el modo `academic` para convertir borradores informales en prosa de registro académico con cambios mínimos, adecuado para prepints y revisión de pares.
- Edición de artículos de Wikipedia o enciclopedias: el adaptador se entrenó con ediciones humanas de Wikipedia y arXiv de `IteraTeR`, por lo que encaja en flujos de revisión de contenido colaborativo.
- Pulido de correos y documentación técnica en inglés: aplicar los modos `clarity` y `conciseness` para eliminar ambigüedad y verbosidad en guías internas o comunicaciones.
- Evaluación de pipelines de corrección gramatical: el modelo puede actuar como referencia o componente en pipelines de comparación con métricas ERRANT F0.5.
- Despliegue en entornos sin GPU: con los adaptadores GGUF F16 de 58 MB sobre llama.cpp, cabe en portátiles y servidores de CPU para asistencia de escritura local.
- Integración en herramientas de escritorio tipo linter: al ser un modelo de 3B con adaptadores ligeros, puede incorporarse a extensiones de editor que ejecuten inferencia local.

## Benchmarks y rendimiento

Los benchmarks se evaluaron con ERRANT 3.0.2, usando F0.5 a nivel de edición y preservación de identidad (porcentaje de frases limpias sin modificar).

Benchmark no visto `heldout_v2` (40 frases, sin solapamiento):

| Modelo | F0.5 global | Precisión | FP | Grammar | Clarity | Conciseness | Academic | Identidad preservada |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Base Qwen/Qwen2.5-3B-Instruct | 0,365 | 0,352 | 35 | 0,972 | 0,417 | 0,204 | 0,194 | 4/8 (50 %) |
| SFT v2 | 0,521 | 0,600 | 10 | 0,833 | 0,208 | 0,366 | 0,484 | 8/8 (100 %) |
| RLVR v2 (GRPO + Identity Replay) | 0,500 | 0,632 | 7 | 0,909 | 0,208 | 0,455 | 0,000 | 8/8 (100 %) |
| SFT v3 (100 % datos humanos) | 0,580 | 0,765 | 4 | 0,938 | 0,000 | 0,238 | 0,698 | 8/8 (100 %) |
| Redline-3B (enrutado por modos) | 0,606 | 0,727 | 6 | 0,938 | 0,208 | 0,455 | 0,698 | 8/8 (100 %) |

Benchmark diagnóstico `diagnostic_v1` (60 frases):

| Modelo | F0.5 global | Precisión | FP | Identidad preservada |
|---|---:|---:|---:|---:|
| google/flan-t5-base (zero-shot) | 0,159 | 0,217 | 18 | 9/12 (75 %) |
| grammarly/coedit-xl (3B) | 0,255 | 0,247 | 58 | 7/12 (58 %) |
| grammarly/coedit-large (770M) | 0,350 | 0,375 | 30 | 8/12 (67 %) |
| vennify/t5-base-grammar-correction | 0,367 | 0,727 | 3 | 11/12 (92 %) |
| Qwen/Qwen2.5-7B-Instruct | 0,393 | 0,370 | 58 | 5/12 (42 %) |
| Qwen/Qwen2.5-3B-Instruct | 0,398 | 0,370 | 63 | 4/12 (33 %) |
| Redline-3B (enrutado por modos) | 0,622 | 0,722 | 10 | 11/12 (92 %, 100 % con guardrails) |

Desglose por adaptador en datos no vistos: `grammar` 0,938 F0.5 con precisión 1,000; `academic` 0,698 F0.5; `clarity` 0,595 F0.5 con precisión 1,000 en ediciones diagnósticas; `conciseness` 0,643 F0.5 principal y 0,455 no visto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al usar el modelo base Qwen2.5-3B-Instruct en fp16 junto con dos adaptadores LoRA de ~114 MB cada uno, el modelo completo necesita del orden de 6-7 GB de memoria si el base se carga en fp16 (estimación orientativa basada en el tamaño del base y los adaptadores; no confirmada por el autor).
- GPU recomendadas: cualquier GPU con capacidad de ejecutar Qwen2.5-3B-Instruct en fp16 (por ejemplo RTX 3090, RTX 4090, A100, H100); no se indican recomendaciones específicas en la información disponible.
- GPU de consumo: el modelo base de 3B en fp16 entra en GPUs de consumo como RTX 3090 o RTX 4090; los adaptadores añaden un coste marginal de memoria (unos 114 MB cada uno en Safetensors).
- Opciones de despliegue: PyTorch + transformers + PEFT; llama.cpp con pesos GGUF (incluidos adaptadores GGUF F16 de 58 MB) para CPU o autohospedado.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (F0.5 según benchmarks del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Redline-3B | 3B + dos LoRA r=16 | No disponible | 0,606 no visto / 0,622 diagnóstico | Apache 2.0 | Hugging Face (lazymonster/redline-3b) |
| grammarly/coedit-xl | 3B | No disponible | 0,255 diagnóstico | No disponible | Hugging Face |
| grammarly/coedit-large | 770M | No disponible | 0,350 diagnóstico | No disponible | Hugging Face |
| vennify/t5-base-grammar-correction | ~220M | No disponible | 0,367 diagnóstico | No disponible | Hugging Face |
| Qwen/Qwen2.5-3B-Instruct (base) | 3B | No disponible | 0,398 diagnóstico / 0,365 no visto | Apache 2.0 | Hugging Face |

Redline-3B supera en F0.5 a los modelos GEC comparados y al base, manteniendo una preservación de identidad muy superior (92-100 % frente a 33-58 % del base y coedit-xl).

## Limitaciones y advertencias

- Alcance lingüístico limitado al inglés; no hay soporte multilingüe documentado.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que limita la validación independiente del modelo.
- Los benchmarks se realizaron en conjuntos pequeños (40 y 60 frases) y con métricas ERRANT F0.5; podrían no reflejar el rendimiento en producción a gran escala.
- El modo `academic` del adaptador RLVR v2 obtuvo 0,000 F0.5 en datos no vistos; el correcto funcionamiento del modo académico depende del adaptador `grammar-academic`.
- El modo `clarity` obtiene 0,208 F0.5 en datos no vistos `heldout_v2`, lo que indica un rendimiento reducido en ese escenario.
- Riesgo de alucinación o edición no solicitada si no se aplican guardrails (la tasa de preservación de identidad baja del 100 % al 92 % sin guardrails en el diagnóstico).
- Restricción de licencia: Apache 2.0 permite uso comercial, pero el modelo base se rige por la licencia de Qwen/Qwen2.5-3B-Instruct (Apache 2.0); no hay más restricciones documentadas.
- La información sobre longitud de contexto y latencia no está disponible en la model card, por lo que no deben asumirse valores.

## Enlaces

- Repositorio modelo: https://huggingface.co/lazymonster/redline-3b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Dataset: https://huggingface.co/datasets/grammarly/coedit
- Dataset: https://huggingface.co/datasets/wanyu/IteraTeR_human_sent
- Dataset: https://huggingface.co/datasets/wanyu/IteraTeR_full_sent
