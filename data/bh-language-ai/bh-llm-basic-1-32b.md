# BH-Language-AI/bh-llm-basic-1-32b

## Resumen

BH-LLM-Basic-1-32B es un adaptador LoRA (entrenado con QLoRA) sobre el modelo base Qwen/Qwen2.5-32B-Instruct, desarrollado por BH-Language-AI (Kolektiv d.o.o. y Gamatrade d.o.o.) para conversación genérica de alta calidad en bosnio e inglés. El adaptador se entrenó con QLoRA en 4 bits NF4, con rango 32 y alpha 64, sobre 24.987 muestras curadas de chat genérico (bosnio e inglés, anonimizadas), durante 2 épocas y con longitud de secuencia 1536.

El modelo resuelve la necesidad de un asistente conversacional de calidad en bosnio, un idioma con poca cobertura en modelos abiertos, manteniendo además un buen rendimiento en inglés. Se distribuye como adaptador PEFT (archivos safetensors, 1,1 GB) que debe cargarse sobre el modelo base Qwen2.5-32B-Instruct, lo que permite reutilizar las capacidades del base (razonamiento, código, tool calling) con un ajuste específico para bosnio.

Su relevancia radica en que es el miembro más grande de la colección BH-LLM-Basic y en que, a diferencia de otros adaptadores, se ha hecho público recientemente. El autor reporta resultados en conjuntos internos (bosnio 40/43, inglés 29/30, golden 87/101) que no son benchmarks públicos y no deben compararse directamente con tablas estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-32B-Instruct) con adaptador LoRA (PEFT) |
| Parametros totales | ~32,8 mil millones (modelo base Qwen2.5-32B-Instruct); adaptador LoRA r32/alpha 64 sobre todas las capas lineales |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la ficha (el entrenamiento usó secuencia 1536 con packing; el contexto nativo depende del base Qwen2.5-32B-Instruct) |
| Tipos de cuantizacion | QLoRA 4-bit NF4 para entrenamiento; inferencia en 4-bit (BitsAndBytes) o bf16 tras fusionar el adaptador |
| Idiomas soportados | bosnio (bs) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el base Qwen/Qwen2.5-32B-Instruct |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 y alpha 64 con dropout 0,05 aplicado a todas las capas lineales del transformer Qwen2.5-32B-Instruct. El entrenamiento se realizó con QLoRA sobre la variante `unsloth/Qwen2.5-32B-Instruct-bnb-4bit` (4 bits, 19,2 GB) en 2× NVIDIA L40S. El conjunto de datos consta de 24.987 muestras curadas de chat genérico en bosnio e inglés, anonimizadas y sin datos internos de empresa, con secuencia 1536 y packing, 2 épocas, batch global 16 y learning rate 1e-4. La pérdida bajó de 1,87 a 0,81.

No se reporta información sobre RLHF, DPO ni otras fases de alineación adicionales. El autor advierte que el adaptador se entrenó sobre un base en 4 bits y recomienda, para máxima calidad en despliegue, fusionar el adaptador en el base bf16. No se documentan innovaciones técnicas específicas más allá del ajuste QLoRA.

## Capacidades

- Generación de texto conversacional en bosnio e inglés.
- Razonamiento y respuesta a preguntas de propósito general, heredados del base Qwen2.5-32B-Instruct.
- Generación de código y matemáticas (capacidades del base; no evaluadas específicamente en el adaptador).
- Soporte de tool calling / function calling y uso en agentes (capacidad del base; el adaptador no la modifica explícitamente).
- Conversaciones multi-turno con contexto gestionado por el base.
- Capacidad multilingüe limitada a bs y en según la ficha (el base soporta más idiomas, pero el adaptador se entrenó solo en bs/en).
- No se mencionan modos de razonamiento extendido (thinking), visión ni audio.

## Casos de uso

- Atención al cliente en bosnio: el adaptador está ajustado para chat genérico en bosnio, por lo que puede gestionar conversaciones multi-turno con usuarios bosnios manteniendo calidad de respuesta; se apoya en el contexto del base Qwen2.5-32B-Instruct.
- Asistentes empresariales bilingües bs/en: para organizaciones que operan en Bosnia y necesitan un asistente que responda con fluidez en ambos idiomas, con datos de entrenamiento anonimizados y sin datos internos de empresa.
- Generación de contenido y resúmenes en bosnio: redacción de correos, informes y resúmenes en bosnio con calidad superior a la del base sin ajuste, según los resultados internos reportados.
- Integración en agentes con tool calling: al heredar las capacidades del base Qwen2.5-32B-Instruct, puede integrarse en pipelines de agentes que requieran llamadas a funciones, siempre que se añadan guardrails propios.
- Prototipado de chatbots para mercados de habla bosnia: el adaptador es ligero (1,1 GB) y se carga sobre el base, lo que facilita iterar sobre el ajuste sin redistribuir el modelo completo.
- Evaluación y fine-tuning posterior: al ser un adaptador PEFT, sirve como punto de partida para ajustes específicos de dominio en bosnio sin reentrenar el base de 32B.
- Sistemas de soporte interno con datos sensibles: el autor indica que los datos de entrenamiento están anonimizados y sin datos internos de empresa, lo que facilita su uso en entornos corporativos con requisitos de privacidad.

## Benchmarks y rendimiento

Resultados en conjuntos internos, decodificación greedy (muestras pequeñas, no son benchmarks públicos):

| Modelo | Bosnio (43) | Inglés (30) | Golden (101) |
|---|---|---|---|
| base Qwen2.5-32B-Instruct | — | — | — |
| 1-32B (este adaptador) | 40/43 (93,0%) | 29/30 (96,7%) | 87/101 (86,1%) |

No se han publicado resultados de benchmarks públicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor advierte explícitamente de que estos números provienen de conjuntos internos pequeños y no deben compararse directamente con tablas públicas.

## Requisitos de hardware

- VRAM estimada para inferencia: el base Qwen2.5-32B-Instruct en 4 bits ocupa aproximadamente 19,2 GB (según el autor); en bf16 completo, alrededor de 64 GB. El adaptador añade 1,1 GB.
- GPU recomendadas: 2× NVIDIA L40S fue el hardware de entrenamiento; para inferencia en 4 bits se requiere al menos una GPU con ~24 GB (p. ej. RTX 4090, L4) o superior (A100 40/80 GB, H100) para bf16.
- Cabe en GPU de consumo: en cuantización 4 bits sí cabe en RTX 4090 (24 GB) con margen ajustado; en bf16 no cabe en GPU de consumo.
- Opciones de despliegue: transformers + PEFT + BitsAndBytes (según el ejemplo de la model card); el base puede servirse con vLLM o TGI tras fusionar el adaptador en bf16; no se documenta soporte GGUF/llama.cpp para el adaptador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BH-LLM-Basic-1-32B | ~32,8B (base) + LoRA | no disponible (base Qwen2.5-32B) | Interno: bs 93,0%, en 96,7%, golden 86,1% | Apache-2.0 | Hugging Face (adaptador) |
| Qwen2.5-32B-Instruct (base) | ~32,8B | 128K tokens (según Qwen2.5, no confirmado en la ficha) | No reportado en la ficha | Apache-2.0 | Hugging Face |
| BH-LLM-Basic-1-9B | ~9B (base) | no disponible | no disponible en la ficha | Apache-2.0 | Hugging Face |
| BH-LLM-Basic-1-4B | ~4B (base) | no disponible | no disponible en la ficha | Apache-2.0 | Hugging Face |

La comparativa con modelos externos de la misma categoría (asistentes en bosnio) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Entrenado sobre un base en 4 bits; para máxima calidad en despliegue se recomienda fusionar el adaptador en el base bf16.
- Evaluado en conjuntos internos pequeños (43/30/101), no en benchmarks públicos; no comparar directamente con tablas públicas.
- No es un modelo de alineación de seguridad; requiere guardrails propios en producción.
- Riesgo de alucinación heredado del base Qwen2.5-32B-Instruct; no se reportan mitigaciones específicas.
- Cobertura lingüística limitada a bosnio e inglés según la ficha; el adaptador no se entrenó para otros idiomas.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base Qwen2.5-32B-Instruct también es Apache-2.0, por lo que no hay restricciones adicionales conocidas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un modelo recién publicado y poco validado por la comunidad.
- Los espejos en GitCode, AtomGit, CSDN y similares no se actualizan; la única versión oficial es la de Hugging Face (posibles correcciones como el tokenizer de 2026-12-05 pueden faltar en los espejos).

## Enlaces

- Hugging Face: https://huggingface.co/BH-Language-AI/bh-llm-basic-1-32b
- Colección BH-LLM-Basic: https://huggingface.co/collections/BH-Language-AI/bh-llm-basic
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-32B-Instruct
- Modelo relacionado (base de partida citado): https://huggingface.co/alphaedge-ai/Qwen3.5-2B-bos-32768
- BH-LLM-Basic-1-2B: https://huggingface.co/BH-Language-AI/bh-llm-basic-1-2b
- BH-LLM-Basic-1-4B: https://huggingface.co/BH-Language-AI/bh-llm-basic-1-4b
- BH-LLM-Basic-1-9B: https://huggingface.co/BH-Language-AI/bh-llm-basic-1-9b
- Benchmark CUA (ScreenSpot-Pro): DOI https://doi.org/10.5281/zenodo.24732632
- Repositorio CUA: https://github.com/gamai-io/cua
- Evidencia gama-mandate: DOI https://doi.org/10.5281/zenodo.24732646
